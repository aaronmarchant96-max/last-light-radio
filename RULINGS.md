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

### RULING 045 - The Rubicon Ramblers

- **Date** 2026-12-17
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- Ruby asks Kit about coffee after two days of silence. Weeks later she sings again when he picks out a tune her mother sang. They later sing it to Len.
- Kit and Ruby perform as the Rubicon Ramblers while running Rubicon Trading Company. Their on-air banter begins between songs on the road. See [the caravan years](fallout-mod/mercers.md#the-rubicon-ramblers) and [working dates](docs/evidence/kit-route.md).
- Kit's given name remains open. Ruby keeps her military service private.

---

### RULING 046 - The uncredited Point Lookout record

- **Date** 2026-12-17
- **Authority** Aaron Marchant
- **Status** `AUTHOR-APPROVED DIRECTION` for the Fallout adaptation
- "Y'all Come Back Now, Ya Hear?" is a postwar Point Lookout recording. Keep the artist and record label unknown. Its possible connection to the hostile swamp locals stays a suspicion. Preserve the invitation or warning joke.
- Kit says the record appeared in the studio one morning. [Installed introduction](docs/evidence/record-chronology.md#studio-introduction).

---

### RULING 047 - Len's last sighting

2026-12-17. Aaron retired the captive ghoul arc for Fallout. The player investigates Len's last known appearance and finds a skeleton, a few belongings and a nearby ghoul with something resembling a clicker. The sight alone does not establish who owned the object or how the person died.

This replaces earlier basement, killer identification, captivity, confrontation and release outcomes wherever they conflict, including those in Rulings 020 through 022. Keep Len's Morse history and the family's first broadcasts. The graphic novel is unchanged.

[Review and open details](docs/evidence/len-search.md)
### RULING 048 - What the player tells the Mercers

2026-12-17. Aaron confirmed Len's death and three player choices for Fallout. The investigation in Ruling 047 leads to the decision at the lighthouse. The cause of death and the identity of the object the ghoul carries remain open.

- Give Kit and Ruby closure. The station continues and new dialogue opens. A new song is under consideration.
- Lie that Len is still out there. The Mercers keep hoping and broadcasting.
- Ridicule Len's disappearance and the years the Mercers spent looking for him. They stop broadcasting forever.

The [dialogue](fallout-mod/dialogue/lens-last-sighting.md) and [implementation plan](docs/evidence/len-search.md) are drafts. The graphic novel remains separate.

### RULING 049 - Edmonton and the caravan

[Ruling 067](#ruling-067---frank-and-ellie) supersedes the account of Frank's origins, his relationship to Ellie and their departure.

2026-12-19. Aaron confirmed [Frank's Edmonton history](fallout-mod/mercers.md#frank-doyle) for the Fallout adaptation. Frank exhausted his own rations paying his sick fee and chose to walk out. When the ghouls attacked, he saved his younger sister Ellie and left the caravan to die. He never went back or told anyone. His memories do not establish whether anyone else survived.

Frank is a rifleman and explosives expert with Reilly's Rangers. This supersedes the job title in Ruling 032 and establishes Edmonton as his home under Ruling 044. Keep the 403 engraving unexplained and the calls under fire.

Leave the cause of Frank's incapacity, his route from Montana to the Capital Wasteland and any Edmonton connection to Ronto open. The [earlier account](archive/frank-edmonton-early.md) is historical.

### RULING 050 - Winter beneath West Edmonton Mall

2026-12-19. Aaron confirmed that the small settlement occupies the vast mall and an extensive tunnel system through the caves below. Residents use the tunnels for travel, storage and warmth on the coldest days. The source of heat remains open.

### RULING 051 - Working life in Edmonton

2026-12-19. Aaron confirmed [Edmonton's work and recovery rules](fallout-mod/mercers.md#frank-doyle) for the Fallout adaptation. Western Canada's best-run settlement is prosperous and demanding. Residents change jobs to suit their abilities and work until they can no longer contribute. There is no traditional retirement. The six-month recovery window depends on covering wages and food. Care from family and friends is voluntary.

When funding or the six months run out, residents still unable to work may leave alone or volunteer as bait to draw out trogs, mutated wolverines and mutated moose as crews clear the next area. Edmonton honours the volunteers. Their direct kin receive discounts on goods for two years. This supersedes the earlier account that families received nothing. Frank chose to leave alone.

### RULING 052 - Growing up in West Edmonton Mall

2026-12-19. Aaron established consumerism as a defining part of [postwar Edmonton](fallout-mod/mercers.md#frank-doyle). Two centuries of life inside the mall have changed what generations of residents consider important. The two-year discount for direct kin in Ruling 051 is one expression of those values. Specific customs remain open.

Aaron approved this wording for Edmonton. Its placement remains open.

> Everyone contributes according to their ability. Everyone is remembered according to their sacrifice.

### RULING 053 - Calgary and West Ed

2026-12-19. Aaron chose West Ed as the common name for the settlement at West Edmonton Mall. [Calgary](fallout-mod/alberta.md#c-town) occupies a small walled district in the southwest. Southland Leisure Centre is city hall. A new western cowboy culture and strong Stampede traditions shape the city.

Calgary is a major agricultural trading power known for brahmin breeding, livestock trading, steaks, tatos, razorgrain and a mutated beetroot. Its food and music are wonders of the postwar world.

### RULING 054 - The Stanley Cup

2026-12-19. Aaron confirmed that [the Stanley Cup](fallout-mod/alberta.md#the-stanley-cup) in Last Light's Fallout continuity is genuine. Calgary and West Ed compete in hockey every year for the privilege of holding it for one year. Both cities fiercely protect it and cherish it as a symbol of hope and a connection to the world before the war.

How the Cup survived and reached Alberta, team names, match rules and security arrangements remain open.

### RULING 055 - Hockey fame in Alberta

2026-12-19. Aaron established [hockey players](fallout-mod/alberta.md#the-most-famous-people-in-alberta) as Alberta's most revered celebrities, above politicians, war heroes and musicians. Hockey is largely unfamiliar in the postwar American wasteland. The scale of the players' fame baffles Americans.

### RULING 056 - The One Great Game

2026-12-19. Aaron established a small [cult in Alberta](fallout-mod/alberta.md#the-one-great-game) whose members worship Wayne Gretzky as a god and believe he will return for the One Great Game. The cult's name, rituals and interpretation of the game remain open.

### RULING 057 - The sacred rink in Red Deer

2026-12-19. Aaron established the [old Red Deer Rebels rink](fallout-mod/alberta.md#the-sacred-rink-in-red-deer) as the cult's headquarters. The arena is run down. Members take extraordinary care of the ice because they believe Gretzky will return to play the One Great Game there. Pilgrims come from across Canada to admire its beauty.

### RULING 058 - C-Town

2026-12-19. Aaron chose [C-Town](fallout-mod/alberta.md#c-town) as the postwar name of the settlement in southwest Calgary. A local nickname survived as the city's name. References to Calgary in Rulings 053 and 054 refer to C-Town.

### RULING 059 - Winter in West Ed and C-Town

2026-12-19. Aaron established [the conditions that shape each city's residents](fallout-mod/alberta.md#winter-in-the-two-cities). West Ed endures extreme cold and faces fewer encounters with raiders and dangerous wildlife than C-Town. Both dangers remain present.

Radiation has intensified C-Town's Chinooks. Temperatures can rise from -17 C to +20 C overnight and stay warm for weeks. The warmth attracts many raider tribes and gangs. C-Town lives under constant threat of attack.

### RULING 060 - C-Town's slogan

2026-12-19. Aaron chose "Through hell or high water" for [C-Town](fallout-mod/alberta.md#c-town), inspired by Calgary's determination to hold the Stampede after the 2013 floods.

### RULING 061 - Who holds power in Alberta

2026-12-19. Aaron established the political cultures of the two settlements.

- [C-Town](fallout-mod/alberta.md#c-town) practises frontier libertarianism. Residents own their herds, land and rifles and have a personal stake in local food and music. The wall and city hall grew out of voluntary cooperation. The slogan expresses the promise neighbours make to one another while fiercely guarding their independence.
- [West Ed](fallout-mod/alberta.md#west-ed) is a consumer-fascist oligarchy. Ruling families control the tunnels, heat and supply ledgers. They reward compliance, consumption and meeting quotas. They decide how to measure ability and what a sacrifice earns a family.

### RULING 062 - Making a living in Alberta

2026-12-19. Aaron established the cost of [C-Town's independence](fallout-mod/alberta.md#c-town). It has no real government. Southland Leisure Centre serves as a meeting place. Residents grow food, defend their crops and enjoy a drink together. Their reluctance to surrender authority leaves the settlement stagnant, with little collective ambition. Few residents become rich despite the volume of agricultural trade.

In [West Ed](fallout-mod/alberta.md#west-ed), a resident who knows how to work within the system can become very wealthy. The ruling families retain political control.

### RULING 063 - Meetings at Southland

2026-12-19. Aaron established that a respected member of [C-Town](fallout-mod/alberta.md#c-town) holds community meetings to discuss plans for the settlement's future. The role is informal. Residents rarely carry those plans out.

### RULING 064 - Clayton Jennings

2026-12-19. Aaron named [Clayton Jennings](fallout-mod/alberta.md#clayton-jennings) as the resident who holds the meetings in Ruling 063. Locals point visitors his way when they ask for the mayor. His role remains informal.

### RULING 065 - Clayton's complaint

2026-12-19. Aaron established that [Clayton Jennings](fallout-mod/alberta.md#clayton-jennings) constantly complains about the lack of progress in C-Town, even though he alone has enough informal authority to get the town moving.

### RULING 066 - Kylar Kennedy

2026-12-19. Aaron named [Kylar Kennedy](fallout-mod/alberta.md#kylar-kennedy) as the artist behind "Bring Stanley Home". He is C-Town's most famous musician and tours across Canadian provinces. He has never been to the United States.

### RULING 067 - Frank and Ellie

2026-12-19. [Frank Doyle](fallout-mod/mercers.md#frank-doyle) grew up in C-Town and went to West Ed for adventure and economic opportunity. He met Ellie there and took her under his wing. Ellie fell ill. As her six-month deadline approached, they left together on the next caravan to Montana, hoping to reach the Capital Wasteland. The rescue during the ghoul attack and Frank's guilt remain as established in Ruling 049.

### RULING 068 - Frank asks for Kylar Kennedy

2026-12-19. Frank requests Kylar Kennedy's "Raise One High, Alberta" on Last Light Radio. The [call](fallout-mod/dialogue/frank-long-calls.md#raise-one-high-alberta) is a draft. Ruling 040 still governs the Trooper record.

### RULING 069 - First independent walk

2026-12-20. Freeze new regions and catalogue expansion until someone unfamiliar with Last Light can install it, tune in and walk for thirty uninterrupted minutes through the daytime to After Midnight change without an obvious repeat or technical seam. Prioritize packaging, stability, rotation, audio joins and the [independent test](docs/evidence/first-walk.md). Keep Len, Margaret and the unedited walk near the top of the player page. Leave the walk marked pending until recorded.

### RULING 070 - Frank, Ellie, West Ed at 18, and the surviving caravan

2026-12-20. Clarifies Ruling 067 and Ruling 049: Frank was born in C-Town and moved to West Ed at 18 in hopes of a better life, where he met Ellie and took her under his wing. When Ellie fell ill and the six-month deadline ran up, he left with her instead of volunteering as bait, travelling with a caravan headed to Montana. During the ghoul horde attack, instead of helping fight, Frank grabbed Ellie and ran. They reached the Capital Wasteland with Frank always believing the caravan died. In reality, the caravan survived with casualties and believed Frank and Ellie died too.

### RULING 071 - Separate 2281 Mojave catalog and scripts

2026-12-20. Post-Ruling 069 design direction: the Mojave Wasteland (2281) will use a separate catalog and scripts from the Capital Wasteland (2277), reflecting Kit and Ruby four years older (~64) and carrying forward the passage of time (no live 2277 calls such as Frank Doyle after Reilly's Rangers, and natural homes for 2281-era material such as Buck Ramsey's live Freeside recording, Bruce Isaac, Lindon Kelly, Silver Peak relays, and Dale Barton / Rubicon Trading Company callbacks). Implementation and scripting remain frozen until the independent walk in Ruling 069 passes.

### RULING 072 - Terrain-aware signal (dead zones and interference)

2026-12-20. Post-Ruling 069 design direction: use `LastLightState.txt` and external playback processing (never fighting FNV's native radio engine) to adapt Last Light's signal by terrain:
- **High ground / Lighthouse dock:** cleanest, warmest full-bandwidth signal (plus optional subtle clear-skywave lift during *After Midnight* on Mojave ridges).
- **Open wasteland / settlements:** baseline broadcast sound.
- **Light interiors:** slight high-end roll-off (~5.5 kHz) and minor dip (~-1.5 dB).
- **Deep underground (metros, vaults, caves):** tighter AM bandpass (~350 Hz-2.8 kHz), ~-4 dB dip, and rising static floor without killing dialogue intelligibility.
- **MDPL-13 / Mothership Zeta crash site:** subtle distance-faded bleed of the repeating *Theta* signal beneath the broadcast prior to completing Zeta, enabling discovery by ear without a quest marker.
Use slow hysteresis (2-3s crossfades, 10-15s minimum cooldown) and never restart playback at doorways. Implementation remains frozen until Ruling 069 passes.

### RULING 073 - Maggie Sullivan and regional record labels

2026-12-20. Updates provisional artist surname and consolidates fictional record labels (metadata/scripts only; no active broadcast audio changed under Ruling 069):
- **Maggie Sullivan and the Crooked Nails** replaces *Maggie Doyle* so the Commonwealth singer is not confused with Frank Doyle. Existing voiced `nails1`/`nails2` audio still says *Doyle* and awaits re-recording post-Ruling 069.
- **Lucky Seven Records** — *Betty Bell and the Timekeepers* (*Tick-Tock Baby*, 1957).
- **Silver State Records** (Reno, Nevada) — *Vincent Moretti* (*Two Tickets Tomorrow*, 1959).
- **Shelter-Tone Records** — *Buck Ramsey and the Civil Defenders* (*Duck, Cover & Fight!*, 2063).
- *Y'all Come Back Now, Ya Hear?* (Point Lookout) remains unlabelled by design.

### RULING 074 - Danny Dean & The Sundowners (Comet Press, 1957)

2026-12-20. Assigns *Kiss Me Before the Bomb Drops* to **Danny Dean & The Sundowners** on **Comet Press** (`1957`, revised from proposed `1962`; male lead matches the actual staged recording rather than the initial *Dolores Dean* draft). Metadata/scripts only; active 202/205-block audio untouched until listening approval.

### RULING 075 - Last Light Island skiff transportation

2026-12-20. Establishes two-stage skiff travel for Last Light Island via a separate connector plugin (`LLRIslandFerry.esp`, leaving `LastLightIsland.esp` at zero overrides and Tobar's *Duchess Gambit* ferry untouched):
- **Initial access (Point Lookout only):** A moored skiff at an unused corner of the Point Lookout ferry pier takes the player to `LLRIslandDockRef`, and the island skiff returns to Point Lookout.
- **Post-meeting unlock (Capital Wasteland):** Once the player meets Kit or Ruby on the island (`LLRMetMercers = 1`), a direct skiff at the Capital Wasteland Riverboat Landing (`DLC04RiverboatLanding`, `0x06000E13`) becomes enabled, and the island skiff offers a destination choice between Point Lookout and Capital Wasteland (or staying).
- **Crossing presentation:** Fade to black (`DLC04FadeToandFromBlackISFX`) with dock water/oar audio and a **60-minute** in-game time lapse (with clean `GameDaysPassed` midnight rollover).

### RULING 076 - Kit's confidence and the first broadcast holotape

2026-12-21. Aaron approved two ways into [Len's last sighting](fallout-mod/quests/lens-last-sighting.md#how-the-player-learns-about-the-first-broadcast). A Speech check can earn Kit's confidence about the family's first broadcast. Players can also find the recording in the lighthouse studio regardless of the check. Hearing the tape opens a follow-up with Kit. Basic questions about Len and the ability to offer sympathy remain available without a check. Speech 45, exact lines and placement are working proposals. Ruling 025 still governs the timing of Ruby's appeal.

## 3. Evidence

The full source brief and storage audit establishing Rulings 001 through 007 are cataloged in:

- [`docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
- [`docs/evidence/STORAGE_AND_ASSET_AUDIT_2026-12-15.md`](docs/evidence/STORAGE_AND_ASSET_AUDIT_2026-12-15.md)
