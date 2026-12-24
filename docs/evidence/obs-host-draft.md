# Private host trailer draft from the newest OBS clips

A short private cut that shows Kit and Ruby from the December 23 evening recordings, then closes on the Last Light title. It is a look at what those clips can do. It is not a release trailer.

## What the cut uses

The picture comes from five OBS recordings in `/home/aaron/`:

- `2026-12-23 18-48-28.mp4`, Kit in the bedroom
- `2026-12-23 18-49-35.mp4`, Kit close
- `2026-12-23 18-51-02.mp4`, studio banner and Ruby at the desk
- `2026-12-23 18-52-28.mp4`, Ruby speaking
- `2026-12-23 18-53-07.mp4`, Ruby at the console

The song is `Games/TTW/RadioDominion/music-inbox/The_Lantern_in_the_Valley.mp3`. The close uses `/home/aaron/Downloads/Last-Light-Title-Card.png`.

Order, about 32 seconds: studio banner, Ruby at the desk, Kit wide, Kit close, Ruby at the console, Ruby's greeting, Ruby's door line, banner again, black, title card. The greeting subtitle reads `Well, look who made it! I'm Ruby. You hungry?` The door subtitle reads `Pull the door till you hear it click, honey.`

## How it was made

Each game shot was cropped to remove the window title bar and the FPS counter (`crop=1280:698:0:22`), scaled back to 1280x720, and cut at 30 fps. On the two speaking shots the floating `Ruby Mercer` name was covered. Those shots already had the compass and meters hidden. The game subtitles were left on so the lines stay readable.

Game audio is muted except for those two Ruby lines. Lantern runs under the whole piece and ducks while she speaks. The file is `/home/aaron/Downloads/Last-Light-OBS-Host-Draft.mp4`.

## Limits

This pass checked sampled frames and loudness meters. It did not play the finished file end to end with sound. The activation crosshair is still visible on several shots. Kit does not speak in the clips used here. Publication stays on hold.

## Evidence

Measured on December 23, 2026 after the final remux:

- duration `32.200` seconds
- size `9839755` bytes
- SHA-256 `4194d0f3575131ed448a02739622a86aa39e10cf069f0200b267a537ce186b2a`
- loudness mean `-20.8 dB`, peak `-2.5 dB`
- review stills under `Games/TTW/tmp/llr-trailer-cut/review/`

```bash
ffprobe -v error -show_entries format=duration,size -of default=nw=1 "/home/aaron/Downloads/Last-Light-OBS-Host-Draft.mp4"
ffmpeg -i "/home/aaron/Downloads/Last-Light-OBS-Host-Draft.mp4" -af volumedetect -f null -
sha256sum "/home/aaron/Downloads/Last-Light-OBS-Host-Draft.mp4"
```
