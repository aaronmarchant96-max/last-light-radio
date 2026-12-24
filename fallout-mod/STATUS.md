# Fallout mod status

The local Pip-Boy station runs on the development machine. A public installation package and an independent walk through midnight are pending. New regions and catalogue additions are frozen until that test passes.

[Current inventory and test procedure](../docs/evidence/first-walk.md)

## Historical snapshot, December 15

Status: `UNVERIFIED` / `PARTIALLY VERIFIED` (updated 2026-12-15 with local TTW external audit; zero game binaries imported)

## 1. Value

Mod development breaks down when planned ideas, untested installations, and playtested features get mixed together. This status board tracks the exact engineering state of the *Fallout: Tale of Two Wastelands* Last Light Radio adaptation, explicitly distinguishing external builds and `WORKING DRAFT` design recommendations from playtested deliverables.

---

## 2. Mechanism

- **Inputs**: Reported snapshot state from the 2026-12-15 creative handoff, read-only audit of `<external-games-volume>/Games/TTW/RadioDominion/LastLight/` and `<local-evidence-dir>/ttw-qol/`, and active quest planning recommendations.
- **Steps**: Track every mod subsystem across clear states (`PLANNED`, `WORKING DRAFT`, `INSTALLED / PARTIALLY VERIFIED`, `INSTALLED / UNVERIFIED`, and `PLAYTEST VERIFIED`). Upgrade an item to `PLAYTEST VERIFIED` only after logging full in-game test results and asset SHA-256 hashes in [`../docs/evidence/`](../docs/evidence/README.md).
- **Outputs**: Honest readiness assessment for Aaron Marchant prior to any future packaging or policy review.
- **Guarantees**: No subsystem is reported as fully verified without documented test evidence; recommendations are never promoted to locked canon without Aaron Marchant's explicit ruling.
- **Limits**: Zero changes to any local game installation or external media folder were authorized or executed during this update.

### Subsystem Status Matrix (2026-12-15 Updated Snapshot)

| Subsystem | Current State | Verified External Details and Remaining Gaps |
| :--- | :--- | :--- |
| **Daytime Looping Broadcast** | `INSTALLED / PARTIALLY VERIFIED` | Initial brief reported `50:32`; external `LastLight/cue.txt` after 2026-12-15 16:01 update spans `3573.26s` (`59:33`, `DayMaster.wav` on Games partition). Short audible correlation (`0.954`--`0.992`) logged in `last-light-playback.txt`; full end-to-end loop playtest pending. |
| **After Midnight Looping Broadcast** | `INSTALLED / PARTIALLY VERIFIED` | Initial brief reported `32:35`; external `AfterMidnight/cue.txt` spans `2289.45s` (`38:09`). Mocked clock seek correlation (`0.978`) logged; full nocturnal playtest pending. |
| **Combined Radio Loop Total** | `INSTALLED / UNVERIFIED` | Reported snapshot `1:23:07` (`50:32 + 32:35`), updated external cues ~`1:37:42`; full in-game day/night cycle transitions remain unverified. |
| **Kit Mercer Synthesized Voice** | `INSTALLED / PARTIALLY VERIFIED` | External `station-guide.md` confirms ElevenLabs voice `Wyatt` (`0.86` speed on *After Midnight*). Redistribution/tier review pending ([`../music/RIGHTS.md`](../music/RIGHTS.md)). |
| **Schedule Switching (`00:00` - `06:00`)** | `INSTALLED / UNVERIFIED` | Polls `GameHour` every 5 seconds (`ApplyEdition.txt` / `play.py`); mocked clock tested, natural midnight/06:00 crossover and fast-travel durability still unverified. |
| **Automatic Reputation Recognition** | `WORKING DRAFT` (Unfinished) | Public reputation feed not yet connected (`station-guide.md` notes modest recognition fallback). |
| **Daytime hosting** | `AUTHOR-APPROVED DIRECTION` | Kit and Ruby co-host. Kit hosts *After Midnight* alone. This describes the writing brief, independent of the recorded audio inventory. |
| **Mercer Homestead Cell & NPCs** | `WORKING DRAFT` | [Point Lookout lighthouse](homestead/last-light-island.md) proposed. Landing site and playable layout remain open. |
| **[Search for Len](quests/lens-last-sighting.md)** | Design only | No playable stages verified |

---

## 3. Evidence

Baseline claims, local TTW evidence digests, and storage audit records supporting this table live in:

- [`../HANDOFF.md`](../HANDOFF.md)
- [`../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
- [`../docs/evidence/STORAGE_AND_ASSET_AUDIT_2026-12-15.md`](../docs/evidence/STORAGE_AND_ASSET_AUDIT_2026-12-15.md)
