# The Theta Signal listening review

Use Downloads/Theta-Take2-Review/Listen.html to hear any line of the complete second take in context. Transcript.txt includes notes and Theta.vtt contains cue-level captions.

## Method

The local Games/tmp/curiosities/theta/close19/review.py joins voice.json and marks.json from reel1, reel2c and close19, adding the preceding wave frame counts divided by 48000. Each of the 122 dialogue entries matched complete.md at the displayed whole second. This checks production text, without independent word-level transcription. Three additional entries cover music and tape. Captions end at the earlier of the marked duration or next cue. The closing music runs through the fade.

## Evidence

The original The Theta Signal - Full Episode - Take 2.mp3 and the audio extracted from Listen.html match SHA256 0d7c6b4ffcc6c42aa5bc09ffcad1394515aa671a74d23cca4dc56db21f1ecc7a. All 125 caption intervals are positive and nonoverlapping. JavaScript syntax passed node --check. Browser playback remains untested.

Run from close19 with the adjacent reel folders present. The last step regenerates the three local outputs.

```sh
f="$HOME/The Theta Signal - Full Episode - Take 2.mp3"
sha256sum "$f"
ffprobe -v error -show_format -show_streams "$f"
ffmpeg -nostats -i "$f" -af ebur128=peak=true -f null - 2>review.log
python3 review.py
```

The MP3 reports 606.096 seconds, 48 kHz stereo, 192 kb/s. The source wave ends at 606.065 seconds. Integrated loudness measured -17.2 LUFS, range 3.8 LU and true peak -2.0 dBTP. Maximum three-second loudness was -14.6 LUFS ending at 405.1 seconds.

Median FFmpeg S readings sampled every 100 ms in interior windows, excluding transitions, follow below. The listening page uses each cue start through the next start, excluding the first three seconds of playback.

| Seconds inclusive | Median LUFS |
| --- | --- |
| 3-24 | -16.9 |
| 28-210 | -17.8 |
| 214-379 | -18.1 |
| 382-460 | -18.1 |
| 464-472 | -24.25 |
| 476-587 | -17.55 |
| 591-601 | -16.3 |
