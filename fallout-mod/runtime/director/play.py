import math
import pathlib
import signal
import subprocess
import sys
import time
import wave

state = pathlib.Path('../steam-library/steamapps/common/Fallout New Vegas/LastLightState.txt')
travel = state.with_name('LastLightTravel.txt')
resume = state.with_name('LastLightResume.txt')
tracks = {'0': 'RadioDominion/LastLight/DayMaster.wav',
          '1': 'mods/Radio Dominion 101.7/Sound/songs/lastlight/night/LastLightAfterMidnight.wav'}


def position(day, hour, scale, duration):
    # Align each edition to its first broadcast. Carry completed days across loops.
    start = 0 if hour < 6 else 6
    return ((math.floor(day) * 24 + hour - start) * 3600 / scale) % duration


def stop(player):
    if player and player.poll() is None:
        player.terminate()
        try:
            player.wait(timeout=2)
        except subprocess.TimeoutExpired:
            player.kill()
            player.wait()


def run():
    lengths = {}
    for key, path in tracks.items():
        with wave.open(path) as audio:
            lengths[key] = audio.getnframes() / audio.getframerate()
    player = current = None
    last = time.monotonic()
    epoch = last
    previous = None
    interrupted = None
    travel_until = 0
    seen = time.time_ns()
    try:
        saved_key, saved_seek, saved_time = resume.read_text().split()
        resume.unlink()
    except (OSError, ValueError):
        saved_key = None
    try:
        while True:
            time.sleep(.25)
            now = time.monotonic()
            key = None
            jump = False
            fresh = False
            offset = now - epoch
            try:
                try:
                    stamp = travel.stat().st_mtime_ns
                    if stamp > seen:
                        seen = stamp
                        travel_until = now + 120
                        travel_ticks = 0
                except FileNotFoundError:
                    pass
                if time.time() - state.stat().st_mtime < 5:
                    fields = state.read_text().split()
                    key = fields[0]
                    if len(fields) == 4:
                        hour, day, scale = map(float, fields[1:])
                        if not (0 <= hour <= 24 and math.isfinite(day) and 0 < scale <= 10000):
                            raise ValueError
                        clock = (math.floor(day) * 24 + hour) * 3600 / scale
                        if previous is not None:
                            delta = clock - previous
                            jump = abs(delta) > 6
                            if now < travel_until and delta > 6:
                                print('Fast travel, keeping playback', flush=True)
                                jump = False
                                travel_until = 0
                            elif now < travel_until and delta != 0:
                                travel_ticks += 1
                                if travel_ticks >= 3:
                                    travel_until = 0
                        previous = clock
                        if key in tracks:
                            offset = position(day, hour, scale, lengths[key])
                    elif len(fields) != 1:
                        raise ValueError
                    if key != current:
                        travel_until = 0
                    fresh = True
                    last = now
                elif now < travel_until and current:
                    continue
            except (OSError, ValueError, IndexError):
                if now - last < 5:
                    continue
                key = None
            if key not in tracks:
                key = None
            # Lost heartbeat pauses playback. An explicit retune or clock jump still resyncs.
            if not fresh and current:
                interrupted = (current, (seek + now - started) % lengths[current])
            if fresh and interrupted:
                prior_key, prior_offset = interrupted
                if prior_key == key and not jump:
                    offset = prior_offset
                    print('Heartbeat resumed, continuing edition', key, flush=True)
                interrupted = None
            # A completed edition wraps even if the game clock paused or skipped ahead.
            status = player.poll() if player is not None else None
            if key and key == current and not jump and status == 0:
                offset = 0.0
                print('Broadcast finished, looping edition', key, flush=True)
            if key != current or (key and (jump or status is not None)):
                stop(player)
                current = key
                player = None
                if key:
                    if key == saved_key and 0 <= time.time() - float(saved_time) < 10:
                        offset = float(saved_seek) + time.time() - float(saved_time)
                    saved_key = None
                    started = now
                    seek = offset % lengths[key]
                    print('Edition', key, 'offset', round(seek, 2), flush=True)
                    player = subprocess.Popen(['ffplay', '-loglevel', 'error', '-nodisp',
                        '-volume', '45', '-autoexit', '-ss', str(seek), tracks[key]])
    finally:
        stop(player)


if __name__ == '__main__':
    signal.signal(signal.SIGTERM, lambda *_: sys.exit())
    run()
