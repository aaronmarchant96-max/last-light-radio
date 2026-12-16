# Frank Doyle voice preview

The latest voice download on December 16, 2026 matches the opening words of Frank's voice prompt. Speaker identity and performance have not been checked by ear.

## File check

Voice 1.2 - _A natural, authentic Ameri....mp3
477144 bytes, MP3, 44100 Hz mono, 192000 bits/s. Reported duration 19.879167 seconds. Full decode succeeded. Mean volume -17.9 dB and peak -0.2 dB.

SHA-256 0ba1da476a8a453c14704909bb496e84e1ed049517895b41daedf68fc3fa43b6

To reproduce, set f to the local preview path and run:

```sh
sha256sum "$f"
ffprobe -v error -show_entries stream=codec_name,sample_rate,channels,duration,bit_rate "$f"
ffmpeg -nostdin -xerror -hide_banner -i "$f" -af volumedetect -f null -
```
