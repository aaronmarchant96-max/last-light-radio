# Storage Headroom and External Asset Audit (2026-12-15)

Status: `AUTHOR-APPROVED DIRECTION` (storage hold and search-first policy); `UNVERIFIED` (unmounted locations for `Kit Mercer at Dusk.png` and permanently confirmed audio archive root)

## 1. Value

Before generating new artwork or moving large media files across drives that are nearly full, the project needs exact measurements of free disk space and an honest inventory of which files already exist on mounted partitions. This audit records live partition headroom, the search result for `Kit Mercer at Dusk.png`, and SHA-256 digests for audio tracks located on the external Games volume without copying or duplicating any binary data.

---

## 2. Mechanism

- **Inputs**: Read-only `df -BM`, `find`, and `sha256sum` queries across mounted `<root-volume>`, `<external-games-volume>`, and `<dialectic-volume>` partitions (local paths normalized per Ruling 008).
- **Steps**:
  1. Measure available megabytes on root and external partitions and subtract mandatory safety floors (`2,048 MB` on root; `1,024 MB` on external Games partition).
  2. Execute a case-insensitive search for `Kit Mercer at Dusk.png` (`*kit*mercer*` and `*dusk*.png`) across all mounted filesystems.
  3. Compute in-place `sha256sum` hashes on staged original MP3 files discovered in `<external-games-volume>/Games/TTW/RadioDominion/music-inbox/` and summarize external `LastLight` baseline evidence from `<local-evidence-dir>/ttw-qol/`.
- **Outputs**: Reproducible storage headroom figures and external SHA-256 ledger.
- **Guarantees**: Zero binary files were copied, downloaded, moved, or committed to Git during this audit.
- **Limits**: Unmounted drives, remote workstations (such as Beelink), and cloud storage (such as Google Drive) were not queried over the network during this local pass.

---

## 3. Evidence

### A. Independently Verified Partition Headroom (`df -BM`, 2026-12-15 16:07 CST)

| Logical Volume | Role | Total (`1M`) | Used (`1M`) | Available (`1M`) | Safety Reserve | Usable Above Reserve |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `<root-volume>` | Root / Workspace NVMe | `81247M` | `74053M` | `3023M` (~`2.95 GiB`) | `2048M` (`2 GiB`) | **`975M` (~`0.95 GiB`)** |
| `<external-games-volume>` | External Games Partition | `160166M` | `158850M` | `1316M` (~`1.29 GiB`) | `1024M` (`1 GiB`) | **`292M` (~`0.29 GiB`)** |
| `<dialectic-volume>` | Dialectic Loop Volume | `7964M` | `2642M` | `4897M` (~`4.78 GiB`) | `1024M` (`1 GiB`) | `3873M` (~`3.78 GiB`) |

Operational consequence: Because usable headroom above safety floors is ~`292 MB` on the Games partition and ~`975 MB` on root, all large binary imports, Git LFS uploads, audio downloads, and duplicate asset copies remain strictly suspended until storage capacity is expanded or cleaned up.

Reproduction command template:

```bash
df -BM <root-volume> <external-games-volume> <dialectic-volume>
```

### B. Search Record for Candidate Portrait `Kit Mercer at Dusk.png`

Executed across mounted local and external volumes on 2026-12-15:

```bash
find <root-volume> <external-volumes> -iname "*kit*mercer*" -o -iname "*dusk*.png" 2>/dev/null
```

- **Result**: Zero image matches on currently mounted local or external partitions.
- **Status**: `ABSENT ON MOUNTED LOCAL DRIVES` (`UNVERIFIED` external location -- check Beelink workstation, Google Drive, or unmounted backup media before generating any replacement).
- **Required fields upon location**: SHA-256 hash, pixel dimensions, generation source, and version.

### C. External Audio Staging Audit (`<external-games-volume>/Games/TTW/RadioDominion/music-inbox/`)

Nine `.mp3` files were located in-place in the TTW staging inbox (permanent canonical external audio archive path remains unconfirmed). SHA-256 digests verified directly on 2026-12-15:

| Filename (`music-inbox/`) | Size (Bytes) | Modified (Local) | Verified SHA-256 |
| :--- | :--- | :--- | :--- |
| `Christmas_in_the_World_We_Knew.mp3` | `4717376` | `2026-12-15 08:05` | `7567871d8798b7e624a9c63175a6fdc765de48c438779f0763f7ff8763741472` |
| `The_Devil_Wont_Take_Me_Home.mp3` | `6579288` | `2026-12-15 08:30` | `a8a457d1d59c80c45585e197ebfc4128378308e444f65213ca7682e8b118baab` |
| `The_Lantern_in_the_Valley.mp3` | `7257006` | `2026-12-15 08:30` | `8a76c4af45c7b73bd579684b44d3f5fbf51dbbb6e03b2338792990bdc1f00edb` |
| `Leave_a_Candle_in_the_Window.mp3` | `6705303` | `2026-12-15 08:39` | `c45f7c743c664cb283654f6a26af94e298c1f0abe1c9d16e332e9f8389e19b45` |
| `My_Atomic_Sweetheart.mp3` | `3948079` | `2026-12-15 07:30` | `0c5984b525c561bb3c0e3bb3b218adbe7501baed589b386d041bf9ab5581997d` |
| `Under_Forgiving_Skies.mp3` | `3742443` | `2026-12-15 07:35` | `2f589b25ce585b9a3fa4b04e248beaf98a9c9d1c7b8b42862f06939663587a5d` |
| `Snow_on_the_Wasteland.mp3` | `4765028` | `2026-12-15 07:48` | `b5b36277582f6209aa0d9088c893cff907a20d7c193b53df101044ee0f4ab2f8` |
| `Kiss_Me_Before_the_Bomb_Drops.mp3` | `3862879` | `2026-12-15 07:56` | `e4412dc8bf3a1c5a7760fe9c77f6d40be597d577903524a85df83e1c59357447` |
| `Duck_Cover_and_Fight.mp3` | `5075849` | `2026-12-15 16:01` | `ef44c6f3c5791bd9be7f94dfdb9f8867db2a0a832290c658a3f7f257ed823424` |

Tracks from initial catalog still absent on mounted drives:

- *When Washington Was Green* (`ABSENT` in `music-inbox/` and `cue.txt`)
- *Even the Coyotes Don't Sing Tonight* (`ABSENT` in `music-inbox/` and `cue.txt`)
- *The Last Light* (unproduced farewell duet concept)

Vanilla game symlink audit (`RadioDominion/borrowed-tracks/` and `AfterMidnight/cue.txt`):

- `anything.mp3`, `bigiron.mp3`, `happy.mp3`, and `jingle.mp3` in `borrowed-tracks/` symlink directly to locally installed *Tale of Two Wastelands* and *Fallout: New Vegas* licensed audio files; `Blue Moon`, `Johnny Guitar`, and `Stars of the Midnight Range` appear in `AfterMidnight/cue.txt`. Per [`../../music/RIGHTS.md`](../../music/RIGHTS.md), these third-party licensed game recordings must never be imported into this repository or bundled in any mod distribution.

### D. Local TTW Station Build Inspection (`RadioDominion/LastLight/` & `<local-evidence-dir>/ttw-qol/`)

Read-only inspection of `station-guide.md`, `cue.txt`, `AfterMidnight/cue.txt`, `last-light-1215.txt`, and `last-light-playback.txt` established:

1. **Kit Voice Profile**: Uses ElevenLabs voice `Wyatt`; *After Midnight* applies `0.86` speed with calmer delivery settings and longer breathing spaces.
2. **In-Game Clock Selector**: Polls game clock (`GameHour`) every 5 seconds (`00:00` to `06:00` -> *After Midnight*; `06:00` to `00:00` -> Daytime). Preliminary daytime playback correlation (`0.954`--`0.992`) and mocked clock seek (`0.978` on *After Midnight*) were logged on 2026-12-15 (`last-light-playback.txt`), while natural live midnight/06:00 transition and in-game travel durability remain `UNVERIFIED`.
3. **Cue Sheet Snapshot Note**: Following a 16:01 local update inserting `Duck, Cover & Fight!`, `LastLight/cue.txt` ends at `3573.26s` (`59:33`, `DayMaster.wav` = `315,193,528` bytes), while `AfterMidnight/cue.txt` ends at `2289.45s` (`38:09`). Both editions remain external and subject to full playtest verification.
