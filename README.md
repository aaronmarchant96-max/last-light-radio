# Last Light Radio

> "Your companion through the darkest of nights."

## 1. Value

Kit and Ruby Mercer put an old lighthouse transmitter to work when their son Len went missing. No one called with news of Len. Instead, listeners asked the Mercers to help find their own loved ones. Those requests kept Last Light Radio on the air.

### Read the family story

Start with [The Mercers of Last Light Radio](fallout-mod/mercers.md). It includes story spoilers. The [broadcast guide](radio/PROGRAMMING.md) introduces the hosts and their shows. The [family decisions](RULINGS.md) distinguish established events from drafts.

| Explore | Reading |
|---|---|
| The family | [Kit](characters/kit-mercer.md), [Ruby](characters/ruby-mercer.md), [Len](characters/len-mercer.md) and [childhood scenes](characters/len-childhood.md) |
| Their home | [Last Light Island](fallout-mod/homestead/last-light-island.md) and [the basement quest](fallout-mod/quests/homestead-basement-quest-draft.md) |
| Frank on the radio | [A Good Time](fallout-mod/dialogue/frank-a-good-time.md), [Steve](fallout-mod/dialogue/frank-and-steve.md) and [the song titles](fallout-mod/dialogue/frank-song-titles.md) |
| Frank's story | [A Good Time (Not a Long Time)](fallout-mod/quests/frank-doyle.md), [his last recording](fallout-mod/dialogue/frank-the-last-request.md) and [his belongings](fallout-mod/quests/frank-keepsakes.md) |
| Music and news | [Track catalog](music/TRACK_MANIFEST.md) and [newsroom](radio/newsroom/README.md) |

Aaron Marchant's [Fallout adaptation](fallout-mod/CANON.md) and [graphic novel](graphic-novel/PITCH.md) tell separate stories. This repository contains writing, plans and testable scheduling code. The island and quests are still in development. No game installer or audio is included.

Rights notice: All original text, characters, lyrics, music concepts, and narrative designs are proprietary to Aaron Marchant. No open-source license is granted. Third-party trademarks and game frameworks remain the property of their respective owners.

---

## 2. Mechanism

### Continuity Separation Invariant

Shared thematic DNA lives at the root of this repository, while facts that hold true in only one medium live in isolated subdirectories.

- **Inputs**: Author-approved creative briefs, reviewed broadcast scripts, lyric sheets, style contracts, and verified asset checksums.
- **Steps**:
  1. Check [`CANON.md`](CANON.md) and [`RULINGS.md`](RULINGS.md) before drafting or editing material.
  2. Assign every document and claim one of four explicit status labels:
     - `AUTHOR-APPROVED DIRECTION`: Approved by Aaron Marchant as governing creative direction.
     - `WORKING DRAFT`: Active development material open to revision; not locked canon.
     - `HISTORICAL OPTION`: Superseded concept retained in `archive/` for provenance only.
     - `UNVERIFIED`: Reported baseline state or external file lacking independent verification or local checksum proof.
  3. Place standalone comic material under [`graphic-novel/`](graphic-novel/PITCH.md) and game adaptation material under [`fallout-mod/`](fallout-mod/CANON.md).
  4. Record actual repository changes, open tasks, and verification steps in [`HANDOFF.md`](HANDOFF.md).
- **Outputs**: Version-controlled Markdown specifications, panel manifests, dialogue drafts, and SHA-256 asset registries.
- **Guarantees**:
  - No automated assistant or contributor may silently promote a suggestion, draft line, or generated file to final canon.
  - The graphic novel's broken-radio and imagined-spouse truth is never automatically imported into the playable game station.
  - Superseded quest concepts remain archived in [`archive/`](archive/README.md) and are never merged into active drafts.
- **Limits**:
  - This repository holds text specifications, manifests, documentation and source code for offline tests.
  - Secrets, credentials, game binaries, save files, and unapproved audio or image binaries are excluded by [`.gitignore`](.gitignore).
  - Large audio masters and approved artwork binaries must reside in approved external storage or quota-checked large-file tracking after human sign-off and rights verification.

### Repository Layout

```text
last-light-radio/
  README.md
  CANON.md
  RULINGS.md
  HANDOFF.md
  .gitignore
  characters/
    kit-mercer.md
    ruby-mercer.md
    len-mercer.md
  graphic-novel/
    PITCH.md
    CANON.md
    STYLE_CONTRACT.md
    chapters/
    panel-manifests/
      ruined-house-layout-plan.md
  fallout-mod/
    CANON.md
    STATUS.md
    quests/
      homestead-basement-quest-draft.md
    dialogue/
    homestead/
    scripts/
  radio/
    PROGRAMMING.md
    daytime/
    after-midnight/
    newsroom/
  music/
    TRACK_MANIFEST.md
    RIGHTS.md
    lyrics/
    style-prompts/
  assets/
    ASSET_MANIFEST.md
    character-references/
    environment-references/
  integrations/
    README.md
    rei/
    dialectic/
    elevenlabs/
  archive/
    README.md
    fallout-quest-missing-son-investigation.md
    radio-dominion-origin-note.md
  docs/
    evidence/
      README.md
      HANDOFF_2026-12-15_LEDGER.md
      STORAGE_AND_ASSET_AUDIT_2026-12-15.md
```

---

## 3. Evidence

All baseline initialization claims, reported runtime durations, absent-file ledgers, external repository boundaries, and verification commands are recorded one level deeper in:

- [`docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
- [`docs/evidence/README.md`](docs/evidence/README.md)
- [`HANDOFF.md`](HANDOFF.md)
