# Last Light Radio: Broadcast Programming Guide

Status: `AUTHOR-APPROVED DIRECTION` (format, slogan, shift contrast, and six core segments); `UNVERIFIED` (installed runtime builds)

## 1. Value

Last Light Radio feels like a real marriage on the air rather than a random playlist with voiceovers. By dividing the broadcast day between Ruby Mercer's bright, witty daytime company and Kit Mercer's quiet, haunting after-midnight vigil -- linked by affectionate shift handovers, recurring news and history segments, and original songs -- the station creates an emotional bond before the audience ever learns what the couple has lost.

---

## 2. Mechanism

### Station Identity (`AUTHOR-APPROVED DIRECTION`)

- **Station Name**: Last Light Radio (evolved in the Fallout mod baseline from predecessor station Radio Dominion).
- **Slogan**: *"A little light in the darkness."*
- **Structural Pillars**: Married-couple banter, shift handovers, curated original music, and grounded storytelling/news segments.
- **Continuity Usage**:
  - In the **Fallout mod**, these editions play as real looping radio broadcasts (`50:32` daytime and `32:35` *After Midnight* reported installed, `1:23:07` combined; `UNVERIFIED` playtest state).
  - In the **graphic novel** (*The Light Never Went Out*), snippets of this programming reflect what Kit *believes* he and Ruby are broadcasting over a broken, disconnected ham radio that reaches nobody.

### Broadcast Editions and Schedule

| Edition | Primary Host | Schedule Window (Mod) | Tonal Register | Implementation Status |
| :--- | :--- | :--- | :--- | :--- |
| **Daytime Edition** ([`daytime/`](daytime/README.md)) | Ruby Mercer (planned) / Kit baseline | `06:00` - `00:00` | Lively, warm, witty, domestic energy | `50:32` loop installed (`UNVERIFIED`); Ruby voice & hosting planned, not yet implemented |
| **After Midnight** ([`after-midnight/`](after-midnight/README.md)) | Kit Mercer | `00:00` - `06:00` | Intimate, unhurried, reflective, haunting | `32:35` loop installed (`UNVERIFIED`); switching script installed (`UNVERIFIED`) |
| **Shift Handovers** | Kit & Ruby Mercer | Dawn / Midnight transitions | Affectionate married banter, coffee/meal talk, quiet mentions of Len and the porch light | `WORKING DRAFT` (pending Ruby voice implementation) |

### Six Established Broadcast Segments (`AUTHOR-APPROVED DIRECTION`)

1. **The Wasteland Wire**: Grounded regional dispatches and verified or carefully qualified traveller rumours, governed strictly by the epistemic rules in [`newsroom/README.md`](newsroom/README.md).
2. **Footprints in the Dust**: Stories of travellers, survival tracks, places passed through, and human endurance along lonely roads.
3. **Records from the Ruins**: Musical introductions, song histories, and reflections connecting recovered or remembered music to life before and after the fall.
4. **The Midnight Hour**: Kit's signature deep-night monologue block -- quiet companionship, dry humour, and unflinching reflection for anyone awake in the dark.
5. **Letters from the Wasteland**: Listener correspondence read and answered on air. (In the Fallout mod, reflects community reach; in the graphic novel, listener letters may be Kit's own fabrication.)
6. **This Day Before the War**: Short historical vignettes and everyday memories from the world that existed before ruin, sharpening the contrast between ordinary memory and present loss.

### Production Pipeline Boundary (`AUTHOR-APPROVED DIRECTION`)

Prepared broadcasts are authored, reviewed, synthesized, and mixed offline -- never generated autonomously live inside the game runtime.

---

## 3. Evidence

Reported loop durations, newsroom constraints, and song catalogs are documented in:

- [`newsroom/README.md`](newsroom/README.md)
- [`../music/TRACK_MANIFEST.md`](../music/TRACK_MANIFEST.md)
- [`../fallout-mod/STATUS.md`](../fallout-mod/STATUS.md)
- [`../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
