// Standalone streaming decoder. The callback owns the decoder while running.
#define MINIAUDIO_IMPLEMENTATION
#define MA_NO_ENGINE
#define MA_NO_RESOURCE_MANAGER
#define MA_NO_NODE_GRAPH
#define MA_NO_ENCODING
#define MA_NO_GENERATION
#include "miniaudio.h"
#ifdef _WIN32
#define API __declspec(dllexport)
#define OPEN ma_decoder_init_file_w
typedef wchar_t pathchar;
#else
#define API __attribute__((visibility("default")))
#define OPEN ma_decoder_init_file
typedef char pathchar;
#endif

static ma_device device;
static ma_decoder decoder;
static int opened, ready;
static ma_uint64 remaining;
static ma_uint32 finished;
static float volume;
static unsigned target_level;

API void set_level(float gain) {
    if (!(gain >= 0 && gain <= 1)) return;
    __atomic_store_n(&target_level, (unsigned)(gain * 65536.f), __ATOMIC_RELEASE);
}

static void render(ma_device *dev, void *output, const void *input, ma_uint32 frames) {
    (void)dev;
    (void)input;
    ma_uint64 got = 0;
    float *samples = output;
    ma_uint64 request = remaining < frames ? remaining : frames;
    if (request) ma_decoder_read_pcm_frames(&decoder, output, request, &got);
    const float target = __atomic_load_n(&target_level, __ATOMIC_ACQUIRE) / 65536.f;
    for (ma_uint64 i = 0; i < got; i++) {
        volume += (target - volume) * .00032f;
        samples[i] *= volume;
    }
    memset(samples + got, 0, (frames - got) * sizeof(*samples));
    remaining -= got;
    if (got < request || !remaining) __atomic_store_n(&finished, 1, __ATOMIC_RELEASE);
}

API int done(void) { return __atomic_load_n(&finished, __ATOMIC_ACQUIRE); }

API void stop(void) {
    if (!opened) return;
    if (ready && ma_device_is_started(&device)) ma_device_stop(&device);
    ma_decoder_uninit(&decoder);
    opened = 0;
}

API void close_audio(void) {
    stop();
    if (ready) ma_device_uninit(&device);
    ready = 0;
}

API double duration(const pathchar *file) {
    ma_decoder probe;
    ma_uint64 frames = 0;
    if (OPEN(file, NULL, &probe) != MA_SUCCESS) return -1;
    ma_decoder_get_length_in_pcm_frames(&probe, &frames);
    double seconds = (double)frames / probe.outputSampleRate;
    ma_decoder_uninit(&probe);
    return seconds;
}

API int begin(const pathchar *file, double offset, double seconds, float level, int test) {
    stop();
    ma_decoder_config config = ma_decoder_config_init(ma_format_f32, 1, 44100);
    if (OPEN(file, &config, &decoder) != MA_SUCCESS) return -1;
    opened = 1;
    if (offset > 0 && ma_decoder_seek_to_pcm_frame(&decoder, (ma_uint64)(offset * 44100)) != MA_SUCCESS) {
        stop();
        return -2;
    }
    remaining = (ma_uint64)(seconds * 44100 + .5);
    set_level(level);
    volume = test ? level : 0;
    __atomic_store_n(&finished, 0, __ATOMIC_RELEASE);
    if (test) {
        float buf[1024];
        int nonzero = 0;
        for (int i=0; i<100 && !done(); ++i) {
            render(NULL, buf, NULL, 1024);
            for (int j=0;j<1024;j++) if (buf[j] != 0) nonzero = 1;
        }
        stop();
        return nonzero;
    }
    if (!ready) {
        ma_device_config cfg = ma_device_config_init(ma_device_type_playback);
        cfg.playback.format = ma_format_f32;
        cfg.playback.channels = 1;
        cfg.sampleRate = 44100;
        cfg.dataCallback = render;
        if (ma_device_init(NULL, &cfg, &device) != MA_SUCCESS) { stop(); return -3; }
        ready = 1;
    }
    if (ma_device_start(&device) != MA_SUCCESS) { stop(); return -4; }
    return 0;
}
