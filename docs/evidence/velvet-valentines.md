# My Heart's Got No Discretion

The stereo listening copy keeps the recorded fade. The Velvet Valentines is a proposed credit. The visible style prompt specifies 1942 and leaves the fictional release date open.

## Extraction

The source player shows 4:34. Audio crosses -48 dB at 1.507 seconds. The copy starts at 1.250 seconds and runs to the end of the capture. The fade is still measurable near the end, so the final fraction of the original master is unverified.

## Verification

In Games/TTW/RadioDominion/music-inbox/Velvet-Valentines run `sha256sum -c SHA256SUMS`. The copy decoded fully at 48 kHz stereo. Duration was 274.291 seconds, integrated loudness -17.2 LUFS and true peak -3.5 dBFS.

```text
ac7d5f6b784c8aec55bfd3e60a74019e1df0ae44e4c2c4733c9ebb2125efba20  2026-12-17 00-48-16.mp4
f87e1cb4882fb9062b2e39ccb5bc1563b87458d6032bd20724e8345569188630  My-Hearts-Got-No-Discretion.flac
```

## Station mixes

The Velvet Valentines now play on both shifts. [Kit and Ruby introduce the song by day and Kit introduces it alone after midnight](../../radio/velvet-valentines.md).

Both copies use the same title for repeat protection. The Beelink rendered the host lines. Ruby's laugh is a synthetic "Heh, heh." The broadcast copies use 44.1 kHz mono with a 60 ms fade at the recorded endpoint and 430 ms of silence afterward. The stereo source is unchanged. The song samples match exactly from 15.77 seconds in day.wav and 16.29 in night.wav. Daytime measured -19.1 LUFS and night measured -19.0 LUFS. Each peaked at -2 dBFS.

The [director patch](../../fallout-mod/scripts/velvet-valentines.patch) applies to the originals backed up in LastLight/VelvetValentines/original. The staged tests passed with 19 daytime and 11 night titles. The installed service logged 157 blocks and passed Frank's checks. In-game listening remains open.

From Games/TTW run

```bash
python3 -B RadioDominion/LastLight/test_director.py
python3 -B ~/repos/last-light-radio/fallout-mod/scripts/check_frank_radio.py
cd RadioDominion/LastLight
sha256sum director.py test_director.py
cd VelvetValentines
sha256sum -c SHA256SUMS
```

```text
1796aef042bbb9fa37c3e442b7e87a15985611cb932e8b6426bb8785cacd0d6a  director.py
2830720308f666aeb53f9969d853a30d51184c57beb364a1e2592a1ace107d8d  test_director.py
a642bbc71856a83dde6ddb7b4ff0c98ea3455b3058cc08f77e80eebb741de053  day.wav
4b14ac18942dd3d1970c29aa925b7a242e75629e8ec117abb257cb50d666d18b  night.wav
```
