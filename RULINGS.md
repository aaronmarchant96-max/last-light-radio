# Last Light Radio: Author Rulings Ledger

Status: `AUTHOR-APPROVED DIRECTION` (Initialized 2026-12-15)

## 1. Value

Creative projects drift when casual suggestions get mistaken for settled decisions. This file records every binding creative, visual, and technical decision approved by Aaron Marchant, with its date and scope, so anyone working on Last Light Radio knows exactly what is fixed and what remains open.

---

## 2. Mechanism

- **Inputs**: Explicit human-authority decisions from Aaron Marchant.
- **Steps**: Append a numbered ruling with date, status, scope, decision text, and explicit open items. If a later decision changes an earlier one, mark the earlier ruling superseded and reference the new number rather than erasing history.
- **Outputs**: Immutable decision audit trail governing [`CANON.md`](CANON.md), [`graphic-novel/`](graphic-novel/CANON.md), [`fallout-mod/`](fallout-mod/CANON.md), [`radio/`](radio/PROGRAMMING.md), and [`music/`](music/TRACK_MANIFEST.md).
- **Guarantees**: Only human-approved decisions carry `AUTHOR-APPROVED DIRECTION`. Everything marked open remains `WORKING DRAFT` until a new dated ruling locks it.
- **Limits**: Detailed drafting never converts a provisional idea into a locked ruling.

---

### RULING 001: Dual-Continuity Separation and Original IP Independence
- **Date**: 2026-12-15
- **Authority**: Aaron Marchant (Prompthound Labs)
- **Status**: `AUTHOR-APPROVED DIRECTION`
- **Scope**: Repository-wide governance
- **Decision**:
  1. Last Light Radio is preserved as an independent creative project maintaining two strictly separated continuities: the standalone original graphic novel (*The Light Never Went Out*) and the *Fallout: Tale of Two Wastelands* radio/quest adaptation.
  2. No Fallout intellectual property is necessary for, or permitted inside, the graphic novel continuity.
  3. The graphic novel's broken-radio and imaginary-Ruby truth must not be imported automatically into the Fallout mod, where Last Light Radio operates as a functioning station and Kit and Ruby can be real characters.
  4. No open-source license is granted; Aaron Marchant retains author rights, subject to applicable third-party rights.

---

### RULING 002: Anti-Promotion and Epistemic Labeling Rule
- **Date**: 2026-12-15
- **Authority**: Aaron Marchant
- **Status**: `AUTHOR-APPROVED DIRECTION`
- **Scope**: Documentation, scripts, art assets, audio tracks, and agent workflows
- **Decision**:
  1. All materials must carry one of four explicit labels: `AUTHOR-APPROVED DIRECTION`, `WORKING DRAFT`, `HISTORICAL OPTION`, or `UNVERIFIED`.
  2. No agent may silently promote a suggestion, draft dialogue, or generated asset to final canon.
  3. Drafts must never be claimed as generated, playtested, or installed without verifiable evidence and file checksums.
  4. Documentation discipline follows the structured contract model established in `github.com/aaronmarchant96-max/thulans-production` (specifically `docs/GRAPHIC_NOVEL_STYLE_CONTRACT.md`), without adopting Thulans visual styling.

---

### RULING 003: Graphic Novel Narrative Truth (*The Light Never Went Out*)
- **Date**: 2026-12-15
- **Authority**: Aaron Marchant
- **Status**: `AUTHOR-APPROVED DIRECTION` (narrative premise locked; exact chapter count, page count, final script, and artwork remain `WORKING DRAFT`)
- **Scope**: `graphic-novel/`
- **Decision**:
  1. All perception in *The Light Never Went Out* is filtered through Kit Mercer.
  2. The reader initially perceives an ordinary, warm rural household and independent radio station run by Kit (night) and his wife Ruby (day), keeping the porch light on for their adult son Len.
  3. Ruby was once real, but during the story she is part of Kit's imagined domestic life and grows increasingly uncanny as his trauma-filtered illusion erodes. Her chair is physically empty.
  4. Last Light Radio in the graphic novel is a broken, disconnected ham radio. No broadcast reaches an audience during the story, and listener letters may be Kit's own fabrication.
  5. Kit's true physical reflection is severely weathered, malnourished, missing teeth, and dressed in filthy clothes; perceived steak is raw scavenged meat; perceived coffee is filthy stagnant liquid; the house is a ruin.
  6. Len's fate remains permanently uncertain. The basement may contain remains or an unidentified creature, which must never be conclusively identified as Len.
  7. Never explain the wider catastrophe or definitively establish the fate of all humanity.
  8. The ending confronts the disconnected radio and empty chair, mirroring the opening without the illusion (silent final composition preferred, pending locked script), preserving the title's irony that the light endured only in Kit's perception.

---

### RULING 004: Graphic Novel Visual Contract and Proof-First Gate
- **Date**: 2026-12-15
- **Authority**: Aaron Marchant
- **Status**: `AUTHOR-APPROVED DIRECTION` (visual rules approved; production reference locks pending human sign-off and SHA-256 hashes)
- **Scope**: `graphic-novel/STYLE_CONTRACT.md`, `assets/`
- **Decision**:
  1. Aesthetic is cinematic photorealism throughout with natural, distinctive faces and believable physical materials -- explicitly rejecting heavy-ink or stylized comic aesthetics.
  2. Lock the ruined house physical layout first, then construct its idealized perceived versions across repeated camera positions: breakfast table, kitchen window, mirror, radio desk, and porch light.
  3. Visual progression tracks Kit's perceptual shift (from healthy bodies and green views to weathered bodies, uncanny Ruby, scorched trees, orange skies, and ruin); the external world has not necessarily changed during the story -- Kit's perception has.
  4. Never depict Ruby independently of Kit's viewpoint, and never objectively establish a working station or real audience. Dialogue and image increasingly contradict one another.
  5. Keep all generated artwork free of baked-in lettering; compose balloons and captions separately.
  6. Production begins with a bounded visual proof: one early and one late version of the same kitchen/radio scene, plus three consistent Kit identity stages. The existing realistic Kit portrait is a candidate intermediate-state reference only (`UNVERIFIED` local hash), not a finalized identity atlas.

---

### RULING 005: Fallout Mod Quest Direction and Archival Separation
- **Date**: 2026-12-15
- **Authority**: Aaron Marchant
- **Status**: `AUTHOR-APPROVED DIRECTION` for archival separation; `WORKING DRAFT` for preferred darker quest mechanics, stages, location, and dialogue
- **Scope**: `fallout-mod/`, `archive/`
- **Decision**:
  1. The preferred active quest concept (`WORKING DRAFT`) places a captive feral ghoul in the Mercers' homestead basement: Ruby found it and believes it is their missing son Len without proof, while Kit doubts its identity but maintains the illusion for Ruby's happiness. Four player outcomes are outlined: leave the secret alone, kill the ghoul without consent, release the ghoul, or confront the couple (leading Kit to accept reality, end the broadcast, and potentially perform a final live farewell duet with Ruby).
  2. The earlier missing-son investigation concept (capture, slavery, escape, death returning home, and its three truth/hope endings) is moved to [`archive/fallout-quest-missing-son-investigation.md`](archive/fallout-quest-missing-son-investigation.md) as a `HISTORICAL OPTION`.
  3. The two quest versions must never be merged.

---

### RULING 006: Newsroom Epistemic Guardrails and Infrastructure Boundaries
- **Date**: 2026-12-15
- **Authority**: Aaron Marchant
- **Status**: `AUTHOR-APPROVED DIRECTION`
- **Scope**: `radio/newsroom/`, `integrations/`, `music/`
- **Decision**:
  1. Newsroom drafting must strictly separate world truth, character knowledge, and character belief.
  2. Private quests, companion conversations, and unwitnessed events are excluded from broadcast reporting. Potential sightings must be at least six in-game hours old and treated as rumours; player proximity alone is never proof of reporting. Timeline, location, witnesses, and transmission opportunity must all be validated.
  3. Prepared broadcasts are pre-authored and mixed offline, not live autonomous in-game generation.
  4. External infrastructure projects (such as `rei-ai` and SkyrimNet/Dialectic) remain separate repositories linked by interface notes rather than copied code. The optional REI World Memory interface remains strictly read-only until separately authorized, and native SkyrimNet/Dialectic memory systems must be preserved intact.
  5. Third-party audio, game recordings, and unverified AI-generated assets must not be bundled without redistribution rights verification and open AI disclosure compliance.

---

### RULING 007: Asset Search-First Policy, Suno Music Source, Storage Hold, and Recommendation Boundaries
- **Date**: 2026-12-15
- **Authority**: Aaron Marchant
- **Status**: `AUTHOR-APPROVED DIRECTION` (items 1--4); `WORKING DRAFT` boundaries enforced on unfinalized recommendations (item 5)
- **Scope**: `assets/`, `music/`, `graphic-novel/`, `fallout-mod/`, storage safety
- **Decision**:
  1. **Candidate Kit Portrait (`Kit Mercer at Dusk.png`)**: The existing realistic portrait is titled `Kit Mercer at Dusk.png`. It is an intermediate character reference, not a finalized character atlas. Kit must remain photorealistic, visually distinctive, and recognizable across generations. Agents must search external/remote storage for `Kit Mercer at Dusk.png` before generating any replacement, and record its SHA-256 hash, pixel dimensions, source, and version once located.
  2. **Suno Original Music Source**: Suno is the established source for Last Light Radio's original music under `music/` (`TRACK_MANIFEST.md`, `lyrics/`, `style-prompts/`, plus `RIGHTS.md`). Original lyrics, style prompts, and unmodified audio masters must be preserved; permanent external archive storage remains to be confirmed before downloading or moving large audio libraries.
  3. **Feral Ghoul Permanent Ambiguity**: In the Fallout homestead quest, the captive feral ghoul's true identity must remain permanently ambiguous -- the player never receives absolute confirmation that it is Len.
  4. **Storage Headroom Binary Hold**: While partition headroom remains near safety floors (`2 GB` reserve on root; `1 GB` reserve on the external Games partition), work is restricted to lightweight documentation, narrative development, manifest preparation, and layout planning. Large binary imports, Git LFS uploads, and duplicate asset copies are suspended until storage capacity is addressed.
  5. **Recommendations Retained as `WORKING DRAFT` (Pending Final Author Lock)**: Per RULING 002, the following four design recommendations are recorded for active planning as `WORKING DRAFT` and are **not** yet locked decisions:
     - Graphic novel length target (`100-140` pages proposed range; `120` pages working target).
     - Complete silence lock on the graphic novel's mirrored final page (zero dialogue, narration, explanatory text, or thought bubbles).
     - Mercer homestead proposed location (isolated farmhouse in the Capital Wasteland away from major settlements, pending TTW settlement/encounter mod cell conflict check).
     - Dynamic non-essential survival mechanics for the "release the feral ghoul" quest branch (Kit and Ruby non-essential during the attack, four survival outcomes, unique survivor aftermath dialogue, dynamic radio/porch-light state updates, and permanent outcome recording).

---

### RULING 008: Public Repository Visibility and Path Sanitization
- **Date**: 2026-12-16
- **Authority**: Aaron Marchant
- **Status**: `AUTHOR-APPROVED DIRECTION`
- **Scope**: Repository visibility, Git history hygiene, intellectual property notice
- **Decision**:
  1. Supersedes the initial private-only setup restriction in RULING 001 solely as to GitHub repository visibility: `aaronmarchant96-max/last-light-radio` is authorized to be switched to `PUBLIC`.
  2. Before switching visibility to `PUBLIC`, local workstation paths, mount UUIDs, and block-device identifiers must be replaced with portable logical placeholders (`<local-workspace>`, `<external-games-volume>`, `<dialectic-volume>`) across a clean commit history.
  3. Public repository visibility does **not** grant an open-source license or authorize binary asset redistribution; Aaron Marchant retains full proprietary author rights in all original characters, prose, scripts, lyrics, music concepts, and designs, subject to third-party rights.

---

## 3. Evidence

The full source brief and storage audit establishing Rulings 001 through 007 are cataloged in:

- [`docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
- [`docs/evidence/STORAGE_AND_ASSET_AUDIT_2026-12-15.md`](docs/evidence/STORAGE_AND_ASSET_AUDIT_2026-12-15.md)
