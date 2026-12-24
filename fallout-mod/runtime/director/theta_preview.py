"""One queued in-game audition. Leave the regular scheduler's history alone."""
import subprocess
import time
import wave

def audition(path, read_clock, command, stop):
    with wave.open(str(path)) as audio:
        length = audio.getnframes() / audio.getframerate()
    clip = dict(key='0', source=str(path), start=0., length=length)
    player = None
    offset = 0.
    try:
        while offset < length:
            try:
                sample = read_clock()
            except (OSError, ValueError):
                sample = None
            now = time.monotonic()
            if player is not None:
                if player.poll() is not None:
                    if player.returncode or now-started+offset < length-1:
                        raise RuntimeError('Theta test playback stopped early')
                    break
                if not sample or not sample[0]:
                    stop(player)
                    player = None
                    offset += now-started
                    continue
            elif sample and sample[0]:
                print('On air The Theta Signal test', round(offset,2), flush=True)
                player = subprocess.Popen(command(clip,offset))
                started = now
            time.sleep(.15)
        path.rename(path.with_name('reviewed.wav'))
        print('Theta test finished. Returning to rotation.', flush=True)
    finally:
        stop(player)
