# Working on Last Light Radio

Keep the [game](fallout-mod/CANON.md) and [graphic novel](graphic-novel/PITCH.md) timelines separate. Check the [release hold](docs/evidence/first-walk.md) before planning new work.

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
      lens-last-sighting.md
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

## Evidence

[Project records](docs/evidence/README.md) and [handoff](HANDOFF.md).
