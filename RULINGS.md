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
  1. **Historical draft. Rulings 020 and 022 supersede Kit's knowledge and the ending below.** The preferred active quest concept (`WORKING DRAFT`) places a captive feral ghoul in the Mercers' homestead basement: Ruby found it and believes it is their missing son Len without proof, while Kit doubts its identity but maintains the illusion for Ruby's happiness. Four player outcomes are outlined: leave the secret alone, kill the ghoul without consent, release the ghoul, or confront the couple (leading Kit to accept reality, end the broadcast, and potentially perform a final live farewell duet with Ruby).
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
  3. **Feral Ghoul Permanent Ambiguity (superseded by Ruling 020)**: In the Fallout homestead quest, the captive feral ghoul's true identity must remain permanently ambiguous -- the player never receives absolute confirmation that it is Len.
  4. **Storage Headroom Binary Hold**: While partition headroom remains near safety floors (`2 GB` reserve on root; `1 GB` reserve on the external Games partition), work is restricted to lightweight documentation, narrative development, manifest preparation, and layout planning. Large binary imports, Git LFS uploads, and duplicate asset copies are suspended until storage capacity is addressed.
  5. **Recommendations Retained as `WORKING DRAFT` (Pending Final Author Lock)**: Per RULING 002, the following four design recommendations are recorded for active planning as `WORKING DRAFT` and are **not** yet locked decisions:
     - Graphic novel length target (`100-140` pages proposed range; `120` pages working target).
     - Complete silence lock on the graphic novel's mirrored final page (zero dialogue, narration, explanatory text, or thought bubbles).
     - Mercer homestead proposed location (isolated farmhouse in the Capital Wasteland away from major settlements, pending TTW settlement/encounter mod cell conflict check).
     - Ruling 022 supersedes the radio outcomes only. Dynamic non-essential survival mechanics for the "release the feral ghoul" quest branch (Kit and Ruby non-essential during the attack, four survival outcomes, unique survivor aftermath dialogue, dynamic radio/porch-light state updates, and permanent outcome recording).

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

### RULING 009 - How Len joined the Mercer family

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation only
- **Decision** Kit and Ruby owned a small caravan company with a few hired guards. In a settlement devastated by the Legion, Len's dying mother entrusted her four-year-old son to Kit. He nodded, carried Len to Ruby and hurried the caravan away before explaining. Kit and Ruby raised Len as their adopted son.
- **Open** The [proposed chronology and location](docs/evidence/kit-route.md#lens-rescue), exact dialogue and adult ages remain working drafts.

---

### RULING 010 - Rubicon Trading Company

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- **Decision** Kit and Ruby named their family caravan business Rubicon Trading Company. The name plays on Ruby's name and Julius Caesar crossing the Rubicon.
- **Open** The founding year remains provisional.

---

### RULING 011 - Dale Barton takes over

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `SUPERSEDED` by Ruling 012
- **Decision** Dale Barton took over running Rubicon Trading Company when Kit and Ruby started Last Light Radio.
- **Open** The year, ownership terms and [history of the trading routes](docs/evidence/kit-route.md#dale-barton) remain open.

---

### RULING 012 - Giving Len a home

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation. Supersedes Ruling 011.
- **Decision** After rescuing Len, Kit and Ruby wanted to cut all ties with the Legion. Dale wanted to keep trading because the Legion paid well and the roads were safer. Ruby took Kit aside. She cared about Dale and would not ask him to risk his life for their convictions. They handed him Rubicon Trading Company and set out to give Len a home in the old lighthouse they had talked about restoring.
- **Open** Exact dialogue, dates, journey east and the [island layout](fallout-mod/homestead/last-light-island.md) remain provisional.

---

### RULING 013 - The first sight of the lighthouse

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- **Decision** Kit and Ruby ran routes through Point Lookout before they found Len. They passed a run-down but livable lighthouse with a few swamplurks. Kit became determined to restore it and broadcast from the tower using supplies he had salvaged and traded for over the years.
- **Open** The [travel dates](docs/evidence/kit-route.md#lens-rescue) and first broadcast date remain provisional.

---

### RULING 014 - Why Ruby spoke up

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- **Decision** Ruby had always wanted children and a settled home where she could care for them. With Len in their lives, Kit and Dale at odds over Legion trade and the lighthouse still vacant, she saw her chance to make that life possible. She took Kit aside and proposed the handover.
- **Open at the time** Clarified by Ruling 015.

---

### RULING 015 - Ruby's privacy

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- **Decision** Ruby rarely volunteered how much she wanted children but spoke freely when the subject came up. She could not have biological children for medical reasons. She never discussed the cause. Leave the diagnosis unspecified.

---

### RULING 016 - Ruby welcomes Len

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- **Decision** Ruby took Len into her arms immediately, without asking any questions. She loved him with all her heart from that first moment. This clarifies the rescue in Ruling 009.

---

### RULING 017 - Recognition

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- **Decision** Ruby recognized the shock on Len's face. She remembered how it felt when Kit found her on the road. She and Len bonded instantly.

---

### RULING 018 - Len's speech after the rescue

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- **Decision** Len never spoke again after Kit rescued him at age four.
- **Open** The cause remains unspecified. Ruling 019 establishes how Len communicated.

---

### RULING 019 - Len's clicker

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- **Decision** Len carried a clicker to communicate in Morse code. Kit and Ruby found a feral ghoul carrying Len's Morse code clicker. Ruby immediately believed it was Len. The clicker alone cannot establish the ghoul's identity. This updates the discovery in Ruling 005. Ruling 020 later resolves Len's fate.
- **Open** Resolved by Ruling 020.

---

### RULING 020 - The silent clicker

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation only. Supersedes the uncertainty in Rulings 005, 007 and 019.
- **Decision** The feral ghoul picked up Len's clicker. It remains completely silent and never uses it. Ruby recognizes the clicker and believes she has found Len. Kit knows from the silence that the ghoul is not his son. The player can later discover Len's skeleton in the abandoned house where the Mercers found the ghoul.
- **Open** Ruling 021 establishes how Len died. How the player identifies the remains and what Ruby learns remain undecided.

---

### RULING 021 - Len's death

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- **Decision** (Trip details superseded by Ruling 024.) While Len was scavenging for supplies, the feral ghoul killed him and picked up his clicker. Kit and Ruby later took that same ghoul home.
- **Open** Whether the player or either parent learns which ghoul killed Len remains undecided.

---

### RULING 022 - First words, Len's clicker and the two radio endings

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation. Supersedes conflicting branch outcomes in Rulings 005 and 007 and earlier station descriptions.
- After two days of silence Ruby asked Kit, "How do you like your coffee, sweetheart?"
- Len never spoke again after the rescue. He discovered Morse code by watching Kit and tapping a pen to copy him. The family later acquired a baseball pitch counter. It became the clicker Len carried to communicate in Morse code.
- The station slogan is "Your companion through the darkest of nights." Kit and Ruby co-host daytime programming. Kit hosts *After Midnight* alone.
- Releasing the ghoul ends broadcasting permanently, regardless of who survives. Only on this branch, if Kit survives and chooses to say goodbye, he may deliver one final broadcast.
- When confronted, Kit tells Ruby the truth and puts the ghoul down himself. Last Light Radio continues broadcasting. There is no farewell.

---

### RULING 023 - Len on the island

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Len loves cartography, maps of distant places, old shipping routes and his parents' stories of life on the road. He loves boats, especially ferries.
- Ruby forbids him to leave the island while growing up. Len longs for adventure and is terrified of the cultists.
- He enjoys hunting, loves dogs and has tamed wild dogs on the island.
- Ruling 024 establishes how he left the island.

---

### RULING 024 - Two days away

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation. Revises the errand in Ruling 021 and resolves the departure in Ruling 023.
- Kit gave Len permission to take the ferry, trade for supplies, avoid unfamiliar places and come home within two days. Ruby did not give permission. Kit believed Len had to learn to survive on the road. Ruby knew the risks and wanted him safe on the island.
- Len took a short detour to explore an abandoned house near the docks, beyond earshot of his clicker. The ghoul that killed him picked it up.
- The decision to let Len go became a point of contention. By the end of the fourth day Ruby broke down. The silence that had once comforted them became unbearable.
- **Open** The dates of departure and first broadcast, who went searching, when the search began and when they found the ghoul remain undecided.

---

### RULING 025 - The first broadcast

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Kit spent the fourth night after Len left getting the lighthouse transmitter working. On the morning of day five, Ruby made the first broadcast, a plea for Len.
- The calendar date, Ruby's exact words and the search timeline remain open.

---

### RULING 026 - No word about Len

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- The Mercers never received a response about Len. Ruling 027 establishes what some listeners asked for. The timing remains open.

---

### RULING 027 - Why they kept broadcasting

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Listeners asked Kit and Ruby to put out word about their own loved ones. Those requests were one reason the Mercers kept broadcasting.

---

### RULING 028 - Families reunited

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Kit and Ruby helped reunite many families through their broadcasts. No listener ever brought them news of Len.

---

### RULING 029 - Why settlements carry Last Light Radio

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Many settlements across the wastes welcome Last Light broadcasts or host relays because the Mercers help people find missing loved ones. Individual sites and relay operators remain open.

---

### RULING 030 - Frank Doyle calls in

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Frank Doyle was a regular Last Light Radio listener. Access to Reilly's radios let him call Kit and Ruby regularly.

---

### RULING 031 - Frank's affiliation

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Frank Doyle is a member of Reilly's Rangers in the Capital Wasteland. His membership gives him access to the radios he uses to call Last Light Radio.

---

### RULING 032 - Frank on the air

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Frank Doyle is the radio operator for Reilly's Rangers. On some calls, listeners hear gunfire as Frank comes under fire or hear another Ranger telling him to focus on the fight.

---

### RULING 033 - The Rangers tune in

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Frank was already a Ranger when he first called Last Light Radio. Reilly's Rangers are frequent listeners.

---

### RULING 034 - Frank's timing and the missing record

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Frank is an avid listener who always calls at the worst possible moment. His timing is a recurring joke.
- On one call he requests a record the Mercers do not own. They only find a copy after Frank dies.
- **Open** The record, how Frank dies, what happens when the record turns up and whether Frank ever meets the Mercers in person.

---

### RULING 035 - Frank's last call

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Frank dies during the Statesman Hotel crisis when the player first triggers Reilly's Rangers in the Capital Wasteland. His death does not depend on his relationship with the Mercers, calls heard, record requests or station progress.
- This settles the timing in Ruling 034. No final call is required. The song, any meeting in person and how the Mercers learn the news remain open.

---

### RULING 036 - What the listeners know

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Remember whether the player heard Frank before the quest. His death is independent of that history. Keep Kit and Ruby unaware for several broadcasts. The player may learn first.
- A later tribute can recall Frank's calls for familiar listeners. For other listeners, introduce him without assuming they heard him. The record and tribute remain for later.

---

### RULING 037 - The Last Request

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `WORKING DRAFT` for the Fallout adaptation
- Frank and the Mercers never meet in person. The player may find [The Last Request](fallout-mod/dialogue/frank-the-last-request.md) on Frank's body at the Statesman Hotel and bring it to the Mercers. His usual interruption is absent. His recording and the later tribute are separate.
- This proposes an answer to the meeting question in Rulings 034 and 035. The exact room and the alternate source of news remain open.

---

### RULING 038 - Silence after Frank's goodbye

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- After "Frank out," Kit and Ruby sit together in silence. The scene ends there. No dialogue, music or tribute follows within the scene.

---

### RULING 039 - Frank's quest title

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- The exact [quest title](fallout-mod/quests/frank-doyle.md) is `A Good Time (Not a Long Time)`. The holotape remains `Frank Doyle - The Last Request`.
- Ruby's [alternate closing line](fallout-mod/dialogue/frank-the-last-request.md#alternate-ending-under-consideration) is a draft. Ruling 038 remains in effect. Kit is silent in either version.

---

### RULING 040 - Frank's record

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Frank requested Trooper's *We're Here for a Good Time (Not a Long Time)*. His joke to Ruby and the quest title `A Good Time (Not a Long Time)` both echo it.
- The Mercers have no 1970s music in their collection when he asks. They find the record only after he dies. This resolves the record choice in Rulings 034 through 036. The tribute remains open.

---

### RULING 041 - Frank's private joke

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Frank is the only person in his circle who knows this music from the 1970s. He slips different song titles into ordinary conversation. Kit and Ruby routinely miss the references.
- The individual calls are drafts. Ruling 042 settles how to handle the origin of Frank's knowledge.

---

### RULING 042 - How does Frank know those songs?

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Never explain how Frank knows the music of the 1970s. Leave it to the player's imagination, even after his death.

---

### RULING 043 - Frank's home and keepsakes

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Frank is from what remains of Alberta. Give players a subtle Canadian reference and let them collect his belongings, including Steve, his pet rock. Leave his musical knowledge unexplained.
- The [item designs and placement](fallout-mod/quests/frank-keepsakes.md), including a small 403 mark, are proposals.

---

### RULING 044 - Just me and Steve

- **Date** 2026-12-16
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Frank occasionally mentions Steve on air without explaining who he is. The player discovers the pet rock in Frank's own inventory under the name Steve.
- The 403 engraving on Frank's pick and occasional Canadian expressions hint at his origins. No hometown is specified. This settles those details of Ruling 043.

---

## 3. Evidence

The full source brief and storage audit establishing Rulings 001 through 007 are cataloged in:

- [`docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
- [`docs/evidence/STORAGE_AND_ASSET_AUDIT_2026-12-15.md`](docs/evidence/STORAGE_AND_ASSET_AUDIT_2026-12-15.md)
