# Crates for the Westbound

Status: `DRAFT / OFF-AIR` — Parked behind [Ruling 069](../../RULINGS.md#ruling-069---first-independent-walk). Not registered in the active 202-block station.

- **Placement:** Daytime or early-evening rotation (natural fit after *Letters from the Wasteland*).
- **Canon links:** Part of the quiet relay trio alongside [Three Clicks from the Ridge](../after-midnight/three-clicks-from-the-ridge.md) (*Ruth*) and [Snow off the Switchhouse](snow-off-the-switchhouse.md) (*Pete & Nora*), grounding [Ruling 029](../../RULINGS.md#ruling-029) through ordinary people rather than technical exposition.
- **Target runtime:** ~27.3 s (24.4 s est. speech + 2.9 s gaps).

## Script

[Previous record fades out. Quiet, clean booth room tone.]

**RUBY:** Got a note from Sal down at the grain depot this morning.

**KIT:** Good news, or is he complaining again?

**RUBY:** Little of both. Says he's still copying our names onto the shipping crates for the drivers heading west.

**KIT:** And the complaint?

**RUBY:** Wants us to turn down that accordion record. Says it wakes up the bunkhouse.

**KIT:** Tell him we'll play it twice tomorrow.

[Next record cues quietly.]

## TTS-Ready Clip Map

| Clip ID | Speaker | Est. Audio | Gap After | Tone / Delivery Note | Exact Plain-Text TTS Input |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `sal_01_ruby.wav` | RUBY | ~4.2 s | 0.4 s | Casual, fond, glancing at a scrap of paper | Got a note from Sal down at the grain depot this morning. |
| `sal_02_kit.wav` | KIT | ~2.7 s | 0.4 s | Dry, amused, already knows the answer | Good news, or is he complaining again? |
| `sal_03_ruby.wav` | RUBY | ~7.4 s | 0.4 s | Warm, steady appreciation | Little of both. Says he's still copying our names onto the shipping crates for the drivers heading west. |
| `sal_04_kit.wav` | KIT | ~1.4 s | 0.4 s | Brief, wry prompt | And the complaint? |
| `sal_05_ruby.wav` | RUBY | ~5.8 s | 0.5 s | Holding back a small smile | Wants us to turn down that accordion record. Says it wakes up the bunkhouse. |
| `sal_06_kit.wav` | KIT | ~2.9 s | 0.8 s (tail) | Easy, affectionate mischief | Tell him we'll play it twice tomorrow. |

## Production Notes

- Use a **single continuous clean room-tone bed** (`~-60 dBFS`, bump-free like `room3`/`room4`).
- Level-match short prompt **`sal_04_kit.wav`** by **RMS** and gently tame any opening peak transient.
