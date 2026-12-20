# Wasteland Curiosities listening copy

The excerpt opens with Kit identifying the station and bringing Walter back on air. It ends after Walter describes his search. The transcript follows the production script and uses approximate cue times.

Aaron Marchant selected this AI-assisted fictional broadcast for the public portfolio. Both roles use Pocket TTS. The edit retains the 11.32-second return from break and the complete 168.271-second Walter interview mix from part two. A short fade follows the last line. The remaining fraction of a second is silence. No game audio, theme music or voice reference files are included. This preview grants no reuse rights.

## Verification

Run from the repository root with FFmpeg. Expect 34,560,000 decoded bytes at 48,000 frames per second, two channels, two bytes per sample. That is exactly 180 seconds.

    ffmpeg -v error -i samples/theta.mp3 -f s16le - | wc -c
    sha256sum samples/theta.mp3
    6b2016cf0ceedaef00a724ac06efc547a7180e6a685595513c7633e3b6f3d770  samples/theta.mp3

The source broadcast mix SHA256 was `71586b0e1e77c678678be76c24f37ad2ebc12c15a5eb1325664733fcd5e24dc3`. The raw production sessions remain private.
