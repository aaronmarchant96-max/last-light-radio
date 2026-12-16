# Initialization Baseline and Evidence Ledger (2026-12-15)

Status: `AUTHOR-APPROVED DIRECTION` for repository setup; `UNVERIFIED` for external binary/game snapshot metrics

## 1. Value

This ledger records the exact boundary between what was verified directly during the 15 December 2026 repository creation and what was reported in the creative handoff brief without attached binary files or live playtest logs.

---

## 2. Mechanism

Each entry classifies a baseline claim by verification method:

- **Verified directly**: Confirmed via authenticated CLI query or local filesystem check during initialization.
- **Reported (`UNVERIFIED`)**: Documented accurately from the 2026-12-15 Prompthound Labs handoff brief, with missing local files and pending playtests explicitly flagged.

---

## 3. Evidence

### A. GitHub Repository Creation and Privacy Verification (Verified Directly)

Executed on 2026-12-15 prior to writing or pushing any story material:

1. Account check (`gh api user --jq .login`):
   - Result: `aaronmarchant96-max` (`OK`)
2. Pre-creation existence check (`gh repo view aaronmarchant96-max/last-light-radio`):
   - Result: Exit code 1 (`Could not resolve to a Repository with the name 'aaronmarchant96-max/last-light-radio'.`) (`OK`)
3. Private creation (`gh repo create aaronmarchant96-max/last-light-radio --private --description "Original psychological horror graphic novel, Fallout radio mod, music and narrative development."`):
   - Result: Created `https://github.com/aaronmarchant96-max/last-light-radio` (`OK`)
4. Pre-content visibility verification (`gh repo view aaronmarchant96-max/last-light-radio --json nameWithOwner,visibility,url`):
   - `nameWithOwner`: `aaronmarchant96-max/last-light-radio`
   - `visibility`: `PRIVATE`
   - `url`: `https://github.com/aaronmarchant96-max/last-light-radio`

Reproduction command for visibility audit:

```bash
gh repo view aaronmarchant96-max/last-light-radio --json nameWithOwner,visibility,url,defaultBranchRef
```

### B. Reported Fallout Mod Snapshot Metrics (`UNVERIFIED` -- Pending Playtest and Checksum Audit)

Source: Prompthound Labs / Last Light Radio handoff brief (2026-12-15), Section 03.

| Metric / Component | Reported Baseline Value | Repository Verification State |
| :--- | :--- | :--- |
| Predecessor station origin | Originated from Radio Dominion | `UNVERIFIED` (historical note archived) |
| Target platform | *Fallout: Tale of Two Wastelands* | `UNVERIFIED` (no game files imported) |
| Daytime looping edition runtime | `50:32` (50 minutes, 32 seconds) | `UNVERIFIED` (audio master not in repo; not playtested) |
| After Midnight looping edition runtime | `32:35` (32 minutes, 35 seconds) | `UNVERIFIED` (audio master not in repo; not playtested) |
| Combined broadcast runtime | `1:23:07` (1 hour, 23 minutes, 7 seconds; `50:32 + 32:35 = 83:07`) | Arithmetic verified (`OK`); audio files and in-game playback `UNVERIFIED` |
| Kit Mercer voice implementation | ElevenLabs synthesized voice in prepared loops | `UNVERIFIED` (voice ID and audio hashes not imported) |
| Schedule switching (`00:00` to `06:00`) | Installed in local mod build | `UNVERIFIED` (not playtested at snapshot) |
| Automatic reputation recognition | Unfinished | Confirmed incomplete per brief |
| Ruby Mercer new voice and daytime hosting | Planned, not implemented | Confirmed unimplemented per brief |

### C. Absent Binary and Source File Inventory (As of 2026-12-15 Initialization)

In accordance with Section 04 ("Import only files the agent actually has permission and access to. Do not bundle existing Fallout recordings, inherited mod assets or generated music/voices without verifying redistribution rights"), zero binary assets were imported during initialization:

1. **Candidate Realistic Kit Portrait**: Reported as an existing candidate intermediate-state reference for the graphic novel. File path and SHA-256 hash: `ABSENT / PENDING AUTHOR IMPORT`.
2. **Music Masters and Lyric Source Files**: Seven named tracks (*When Washington Was Green*, *Christmas in the World We Knew*, *The Devil Won't Take Me Home*, *Even the Coyotes Don't Sing Tonight*, *The Lantern in the Valley*, *Leave a Candle in the Window*, and *The Last Light* duet concept). Audio masters, lyric sheets, and SHA-256 hashes: `ABSENT / PENDING AUTHOR IMPORT`.
3. **Fallout Plugin and Script Sources**: `.esp`/`.esm` files, GECK script sources, and prepared broadcast `.ogg`/`.wav` streams. Status: `EXCLUDED BY .gitignore / EXTERNAL STORAGE ONLY`.

### D. External Repository Non-Modification Audit

- `github.com/aaronmarchant96-max/thulans-production` (local clone): Read-only inspection of `README.md`, `RULINGS.md`, and `docs/GRAPHIC_NOVEL_STYLE_CONTRACT.md` for documentation discipline reference. Zero edits.
- `github.com/aaronmarchant96-max/rei-ai` (local clone): Linked by URL reference only (`https://github.com/aaronmarchant96-max/rei-ai`). Zero code copied; zero edits.
- Visibility note (2026-12-16): Repository initialized and verified as `PRIVATE` on 2026-12-15; switched to `PUBLIC` on 2026-12-16 under Author Ruling 008 after stripping local workstation paths.
