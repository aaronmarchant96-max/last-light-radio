# Last Light Radio: Master Continuity Boundary

Status: `AUTHOR-APPROVED DIRECTION` (2026-12-15)

## 1. Value

Last Light Radio tells two distinct stories built around the same family and the same promise of companionship in the dark. This file defines what both versions share and where they deliberately diverge, so writers, artists, and engineers never contaminate one version with the rules of the other.

---

## 2. Mechanism

### Status Vocabulary Invariant

Every section and downstream file in this repository carries one of four governing labels:

- `AUTHOR-APPROVED DIRECTION`: Explicitly approved by Aaron Marchant. Changes require a dated entry in [`RULINGS.md`](RULINGS.md).
- `WORKING DRAFT`: Active creative or technical draft awaiting human review and lock.
- `HISTORICAL OPTION`: Superseded design preserved in [`archive/`](archive/README.md); excluded from active continuity.
- `UNVERIFIED`: Reported asset, duration, or external installation state that has not yet been independently verified or checksum-logged in this repository.

Rule of promotion: No automated agent or draft document may silently promote a suggestion, draft dialogue line, or generated asset to final canon.

### Shared Identity Across Both Continuities (`AUTHOR-APPROVED DIRECTION`)

The following core elements belong to Last Light Radio as a whole:

1. **Station Name and Slogan**: Last Light Radio -- *"Your companion through the darkest of nights."*
2. **Core Family Triad**:
   - **Kit Mercer**: Daytime co-host and sole host of *After Midnight*; reflective, dryly funny, gentle companion through the dark hours.
   - **Ruby Mercer**: Kit's wife; warm, witty, cheerful daytime co-host.
   - **Len Mercer**: Their adult son, whose absence or uncertain fate anchors the emotional weight of the household.
3. **Emotional Contrast**: Daytime warmth, domestic routine, and married familiarity contrasted against nighttime isolation, memory, and quiet dread.
4. **Musical Identity**: Original nostalgic, haunting acoustic and Americana-inflected songs cataloged in [`music/TRACK_MANIFEST.md`](music/TRACK_MANIFEST.md).

### Continuity Divergence Matrix (`AUTHOR-APPROVED DIRECTION`)

| Dimension | Original Graphic Novel (*The Light Never Went Out*) | Game Adaptation (*Fallout: Tale of Two Wastelands* Mod) |
| :--- | :--- | :--- |
| Governing file | [`graphic-novel/CANON.md`](graphic-novel/CANON.md) | [`fallout-mod/CANON.md`](fallout-mod/CANON.md) |
| Intellectual property | 100% original standalone work; zero third-party setting elements required | Non-commercial mod adaptation set in *Fallout: Tale of Two Wastelands* |
| Broadcast reality | Broken, disconnected ham radio; zero signal reaches any listener during the story | Functioning broadcast station receivable across the wasteland (`UNVERIFIED` in-game test state) |
| Ruby Mercer's status | Once real, now part of Kit's imagined domestic perception; her chair is physically empty | Can appear as a real, living character alongside Kit at their homestead |
| Kit Mercer's condition | Severely malnourished, weathered survivor filtering a ruined house through trauma | Living older broadcaster running a functioning station with Ruby |
| Len Mercer's fate | Uncertain; basement may hold remains or an unidentified creature, never conclusively identified as Len | The player can find Len's skeleton in the abandoned house where the Mercers found the ghoul carrying his clicker (Ruling 020) |
| World catastrophe | Never explained; fate of wider humanity is never definitively established | Established post-war nuclear wasteland timeline of the host game |

### Cross-Contamination Prohibitions (`AUTHOR-APPROVED DIRECTION`)

1. Never import the broken-radio or imaginary-Ruby twist from the graphic novel into the Fallout mod automatically.
2. Never import Fallout faction names, Vault references, Pip-Boy mechanics, or wasteland jargon ("ghoul", "caps", "rad") into the standalone graphic novel.
3. Never merge the preferred darker basement quest draft ([`fallout-mod/quests/README.md`](fallout-mod/quests/README.md)) with the archived missing-son investigation quest ([`archive/fallout-quest-missing-son-investigation.md`](archive/fallout-quest-missing-son-investigation.md)).

---

## 3. Evidence

Source rulings and baseline handoff records supporting these continuity boundaries are preserved in:

- [`RULINGS.md`](RULINGS.md)
- [`docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
