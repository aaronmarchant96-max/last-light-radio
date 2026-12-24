# Last Light Radio: Music Track Manifest

Status: `AUTHOR-APPROVED DIRECTION` (Suno source & master preservation rule); `WORKING DRAFT` / `UNVERIFIED` (unconfirmed permanent audio archive root, pending lyric/prompt text imports, and redistribution clearance)

## 1. Value
[Lindon Kelly](../characters/lindon-kelly.md) sings two separate songs, Blackwater Ferry and The Marsh Takes. [Recording status](../docs/evidence/lindon.md).

Original songs give Last Light Radio an emotional memory that outlasts any single news segment or comic page. This manifest catalogs every existing and proposed song across the project -- tracking lyrics, style prompts, Suno generation provenance, versions, rights clearance, external paths, and verified SHA-256 digests -- without copying heavy binary masters while disk headroom is constrained.

---

## 2. Mechanism

- **Established Source and Structure (`AUTHOR-APPROVED DIRECTION` -- Ruling 007)**:
  - **Suno** is the established source for Last Light Radio's original music.
  - Repository layout under `music/` preserves plain-text original lyrics in [`lyrics/`](lyrics/README.md), arrangement prompts in [`style-prompts/`](style-prompts/README.md), rights rules in [`RIGHTS.md`](RIGHTS.md), and track provenance in this `TRACK_MANIFEST.md`.
  - Unmodified original audio masters must be preserved externally without destructive re-encoding.
- **Storage Hold Invariant (`AUTHOR-APPROVED DIRECTION`)**:
  - The permanent canonical external audio archive location remains unconfirmed (nine `.mp3` files are currently staged in `<external-games-volume>/Games/TTW/RadioDominion/music-inbox/`, where usable space above the `1 GB` floor is ~`292 MB`).
  - Do **not** download large audio files, duplicate existing `.mp3`/`.wav` files, or commit binary masters to Git/LFS until storage capacity has been addressed.
- **Outputs**: Auditable SHA-256 provenance ledger for all original songs and supplied drafts.
- **Guarantees**: Never claims an absent song is generated or cleared without direct file and policy evidence; explicitly excludes third-party vanilla Fallout tracks symlinked in `borrowed-tracks/`.

### A. Initial Seven Named Tracks (Updated with 2026-12-15 External Audit)

| ID | Title | Lyrics / Prompt Source | Generation Tool | Creation / Staged Date | Version | Rights Status | External File Path | Verified SHA-256 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `LLR-TRK-001` | *When Washington Was Green* | `ABSENT` (pending import to `music/lyrics/` & `music/style-prompts/`) | Suno | `UNKNOWN` | `UNVERIFIED` | Author lyrics proprietary; Suno tier redistribution check pending (`RIGHTS.md`) | `ABSENT` on mounted drives (external archive unconfirmed) | `PENDING` |
| `LLR-TRK-002` | *Christmas in the World We Knew* | `ABSENT` (pending text import to `music/lyrics/` & `music/style-prompts/`) | Suno | `2026-12-15` (staged mtime) | Staged MP3 (`4,717,376` B; `196.2s` in `cue.txt`) | Author lyrics proprietary; Suno tier redistribution check pending (`RIGHTS.md`) | `<external-games-volume>/Games/TTW/RadioDominion/music-inbox/Christmas_in_the_World_We_Knew.mp3` | `7567871d8798b7e624a9c63175a6fdc765de48c438779f0763f7ff8763741472` |
| `LLR-TRK-003` | *The Devil Won't Take Me Home* | `ABSENT` (pending text import; host intro at `AfterMidnight/devil-introduction.txt`) | Suno | `2026-12-15` (staged mtime) | Staged MP3 (`6,579,288` B; `273.98s` in `cue.txt`) | Author lyrics proprietary; Suno tier redistribution check pending (`RIGHTS.md`) | `<external-games-volume>/Games/TTW/RadioDominion/music-inbox/The_Devil_Wont_Take_Me_Home.mp3` | `a8a457d1d59c80c45585e197ebfc4128378308e444f65213ca7682e8b118baab` |
| `LLR-TRK-004` | *Even the Coyotes Don't Sing Tonight* | `ABSENT` (pending import to `music/lyrics/` & `music/style-prompts/`) | Suno | `UNKNOWN` | `UNVERIFIED` | Author lyrics proprietary; Suno tier redistribution check pending (`RIGHTS.md`) | `ABSENT` on mounted drives (external archive unconfirmed) | `PENDING` |
| `LLR-TRK-005` | *The Lantern in the Valley* | `ABSENT` (pending text import; host intro at `AfterMidnight/lantern-introduction.txt`) | Suno | `2026-12-15` (staged mtime) | Staged MP3 (`7,257,006` B; `302.22s` in `cue.txt`) | Author lyrics proprietary; Suno tier redistribution check pending (`RIGHTS.md`) | `<external-games-volume>/Games/TTW/RadioDominion/music-inbox/The_Lantern_in_the_Valley.mp3` | `8a76c4af45c7b73bd579684b44d3f5fbf51dbbb6e03b2338792990bdc1f00edb` |
| `LLR-TRK-006` | *Leave a Candle in the Window* | `ABSENT` (pending text import; intro/outro logged in `obs-latest-1215/`) | Suno (OBS trim noted in `last-light-playback.txt`) | `2026-12-15` (staged mtime) | Staged MP3 (`6,705,303` B; `279.26s` in `cue.txt`) | Author lyrics proprietary; Suno tier redistribution check pending (`RIGHTS.md`) | `<external-games-volume>/Games/TTW/RadioDominion/music-inbox/Leave_a_Candle_in_the_Window.mp3` | `c45f7c743c664cb283654f6a26af94e298c1f0abe1c9d16e332e9f8389e19b45` |
| `LLR-TRK-007` | *The Last Light* | Retired confrontation duet concept. The optional release farewell has no assigned music. | Unproduced | `N/A` | `0.1-concept` | Concept proprietary to Aaron Marchant | `NONE` | `NONE` |

### B. Additional Staged Original Tracks Discovered in `music-inbox/` (Preserved per Section 04)

**Ricky Sparks & The Isotopes** is the approved in-world artist credit for *My Atomic Sweetheart* (`LLR-TRK-008`).
[Buck Ramsey and the Civil Defenders](../fallout-mod/quests/yesterdays-news.md) released *Duck, Cover & Fight!* in 2063. Buck Ramsey follows it with [They Don't Make 'Em Like Me Anymore!](../docs/evidence/buck-live.md), live in Freeside in 2281. See the [working release chronology](../docs/evidence/record-chronology.md).


| ID | Title | Lyrics / Prompt Source | Generation Tool | Staged Date | Version | Rights Status | External File Path | Verified SHA-256 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `LLR-TRK-008` | *My Atomic Sweetheart* | `ABSENT` (pending text import) | Suno (`UNVERIFIED` per-file metadata) | `2026-12-15` | Staged MP3 (`3,948,079` B; `161.7s` in `cue.txt`) | Redistribution clearance pending (`RIGHTS.md`) | `<external-games-volume>/Games/TTW/RadioDominion/music-inbox/My_Atomic_Sweetheart.mp3` | `0c5984b525c561bb3c0e3bb3b218adbe7501baed589b386d041bf9ab5581997d` |
| `LLR-TRK-009` | *Under Forgiving Skies* | `ABSENT` (pending text import) | Gemini (confirmed by Aaron)  | `2026-12-15` | Archived, removed from both rotations. MP3 (`3,742,443` B; `153.13s` in `cue.txt`) | Redistribution clearance pending (`RIGHTS.md`) | `<external-games-volume>/Games/TTW/RadioDominion/music-inbox/Under_Forgiving_Skies.mp3` | `2f589b25ce585b9a3fa4b04e248beaf98a9c9d1c7b8b42862f06939663587a5d` |
| `LLR-TRK-010` | *Snow on the Wasteland* | `ABSENT` (pending text import) | Suno (`UNVERIFIED` per-file metadata) | `2026-12-15` | Staged MP3 (`4,765,028` B; `198.4s` in `cue.txt`) | Redistribution clearance pending (`RIGHTS.md`) | `<external-games-volume>/Games/TTW/RadioDominion/music-inbox/Snow_on_the_Wasteland.mp3` | `b5b36277582f6209aa0d9088c893cff907a20d7c193b53df101044ee0f4ab2f8` |
| `LLR-TRK-011` | *Kiss Me Before the Bomb Drops* | `ABSENT` (pending text import) | Suno (`UNVERIFIED` per-file metadata) | `2026-12-15` | Staged MP3 (`3,862,879` B; `160.82s` in `cue.txt`) | Redistribution clearance pending (`RIGHTS.md`) | `<external-games-volume>/Games/TTW/RadioDominion/music-inbox/Kiss_Me_Before_the_Bomb_Drops.mp3` | `e4412dc8bf3a1c5a7760fe9c77f6d40be597d577903524a85df83e1c59357447` |
| `LLR-TRK-012` | *Duck, Cover & Fight!* | `ABSENT` (pending text import) | Suno (`UNVERIFIED` per-file metadata) | `2026-12-15` | Staged MP3 (`5,075,849` B; `211.41s` in `cue.txt`) | Redistribution clearance pending (`RIGHTS.md`) | `<external-games-volume>/Games/TTW/RadioDominion/music-inbox/Duck_Cover_and_Fight.mp3` | `ef44c6f3c5791bd9be7f94dfdb9f8867db2a0a832290c658a3f7f257ed823424` |

---

## 3. Evidence

Verified SHA-256 measurements, partition headroom checks, and third-party vanilla audio exclusion notes live in:

- [`RIGHTS.md`](RIGHTS.md)
- [`../RULINGS.md`](../RULINGS.md) (Ruling 007)
- [`../docs/evidence/STORAGE_AND_ASSET_AUDIT_2026-12-15.md`](../docs/evidence/STORAGE_AND_ASSET_AUDIT_2026-12-15.md)
