# Three Clicks from the Ridge (Rev. 2)

Status: `DRAFT / OFF-AIR` — Parked behind [Ruling 069](../../RULINGS.md#ruling-069---first-independent-walk). Not registered in the active 202-block station.

- **Placement:** Midnight **Shift Handover** (Day → *After Midnight*, while Ruby hands off before Kit goes solo per Ruling 022). Do not place inside the solo *After Midnight* loop.
- **Canon links:** Humanizes a voluntary relay watcher ([Ruling 029](../../RULINGS.md#ruling-029)), ties into the cold-night skywave lift ([Ruling 072](../../RULINGS.md#ruling-072---terrain-aware-signal-dead-zones-and-interference)), and leaves a quiet opening for a 2281 Mojave callback ([Ruling 071](../../RULINGS.md#ruling-071---separate-2281-mojave-catalog-and-scripts)). Renamed from *Marge* to **Ruth** to avoid confusion with *Margaret* on *Somewhere the Sun Still Shines*.
- **Target runtime:** ~25.2 s (22.0 s est. speech + 3.2 s gaps; optional +0.5 s breath before `ridge_05_kit` and `ridge_06_ruby` for ~26–27 s).

## Script

[Previous record fades out. Quiet, clean booth room tone.]

**KIT:** Ruth is up on the ridge. We're coming through clear tonight.

**RUBY:** She say anything?

**KIT:** Never does. Just tapped the switch three times on the hour.

**RUBY:** Same as last year.

**KIT:** It's cold enough tonight we'll carry clear past the mountains. Good chance somebody out there finally hears a name they know.

**RUBY:** Good. Then let's keep the light on for her, too.

[Next record cues quietly.]

## TTS-Ready Clip Map

| Clip ID | Speaker | Est. Audio | Gap After | Tone / Delivery Note | Exact Plain-Text TTS Input |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `ridge_01_kit.wav` | KIT | ~4.0 s | 0.4 s | Quiet, steady warmth | Ruth is up on the ridge. We're coming through clear tonight. |
| `ridge_02_ruby.wav` | RUBY | ~1.3 s | 0.4 s | Soft, knowing | She say anything? |
| `ridge_03_kit.wav` | KIT | ~4.3 s | 0.5 s | Gentle, unhurried | Never does. Just tapped the switch three times on the hour. |
| `ridge_04_ruby.wav` | RUBY | ~1.6 s | 0.6 s | Quiet recognition, not pity | Same as last year. |
| `ridge_05_kit.wav` | KIT | ~7.6 s | 0.5 s | Looking out into the dark, hopeful without overplaying it | It's cold enough tonight we'll carry clear past the mountains. Good chance somebody out there finally hears a name they know. |
| `ridge_06_ruby.wav` | RUBY | ~3.2 s | 0.8 s (tail) | Warm, plain resolve | Good. Then let's keep the light on for her, too. |

## Production Notes (from WAV Seam Audit)

- Use a **single continuous clean room-tone bed** (`~-60 dBFS`, bump-free like `room3`/`room4`) across all six clips so digital-black tails don't pump.
- Watch short clips **`ridge_02_ruby.wav`** and **`ridge_04_ruby.wav`**: gently tame any sharp opening transient and level-match by **RMS** (not just peak) so they sit smoothly with Kit's lines.
