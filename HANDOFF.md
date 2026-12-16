# Last Light Radio: Engineering and Creative Handoff Log

Status: `AUTHOR-APPROVED DIRECTION` for repository initialization and storage hold; `WORKING DRAFT` for layout/quest planning updates (2026-12-15)

## 1. Value

[Frank's collectibles](fallout-mod/quests/frank-keepsakes.md) include Steve. The 403 engraving is established. [Just me and Steve](fallout-mod/dialogue/frank-and-steve.md) sets up the reveal in Frank's own inventory (Ruling 044). [Profile audit](docs/evidence/frank-keepsakes.md) completed under the storage hold. No items have been installed or playtested.

[Frank voice preview](docs/evidence/frank-voice-preview.md) decoded successfully. The original remains in Downloads. [Five private calls](docs/evidence/frank-radio.md) are installed. The service registered 154 blocks. Game-side verification is pending a fresh launch and save load.

[Frank Doyle](fallout-mod/mercers.md#frank-doyle) is the radio operator for Reilly's Rangers in the Capital Wasteland. The Rangers tune in often. Frank was already a Ranger when he first called. He calls regularly, occasionally under fire or with another Ranger telling him to focus on the fight (Rulings 030-033). His terrible timing is a recurring gag. The Mercers only find his requested record after he dies. In the Ruling 037 draft, Frank never met them in person. [The Last Request](fallout-mod/dialogue/frank-the-last-request.md) is an optional private goodbye found on his body. Frank requested Trooper's *We're Here for a Good Time (Not a Long Time)* (Ruling 040). [Frank dies at the first start of Reilly's Rangers](fallout-mod/quests/frank-doyle.md) regardless of relationship progress (Ruling 035). The quest check is installed and needs playtesting.

[Frank's private joke](fallout-mod/dialogue/frank-song-titles.md) is established in Ruling 041. The three sample calls are drafts. How Frank knows those songs stays unexplained (Ruling 042).

[A good time](fallout-mod/dialogue/frank-a-good-time.md) is a pre-quest script for Ruby and Frank. His holotape recalls her warning. The call is optional and has a local recording.

Frank's quest is [A Good Time (Not a Long Time)](fallout-mod/quests/frank-doyle.md). Ruby's [alternate line](fallout-mod/dialogue/frank-the-last-request.md#alternate-ending-under-consideration) is still a draft.

[Frank's scheduling prototype](fallout-mod/quests/frank-doyle.md) covers Ruling 036 and a draft of optional tape delivery. Tests pass offline. The live listening receipt and quest status need verification before connecting the later story stages. Audio production remains deferred. Ruling 038 fixes the end of the private listening scene. Kit and Ruby sit together in silence after Frank signs off.

[Ruling 024](RULINGS.md#ruling-024---two-days-away) establishes Len's two-day trading errand. Kit gave permission and Ruby opposed it. [Day four](fallout-mod/mercers.md#the-fourth-day) marks Ruby's breakdown. Who searched and when they found the ghoul remain open.

[Ruling 022](RULINGS.md#ruling-022---first-words-lens-clicker-and-the-two-radio-endings) corrects Ruby's first words, Len's pitch counter, the slogan and hosting. Release always ends the station. Only a surviving Kit can choose a farewell on release. Confrontation keeps the station on air. [Len's interests and Ruby's island rule](characters/len-mercer.md#growing-up-on-the-island) are settled in Ruling 023. [Childhood scenes](characters/len-childhood.md) remain proposals.

[The Mercer family story](fallout-mod/mercers.md) brings together the current timeline, voices, family history and quest spoilers.

[Ruling 009](RULINGS.md#ruling-009---how-len-joined-the-mercer-family) establishes how Kit and Ruby adopted Len at four. The [Arizona timeline](docs/evidence/kit-route.md#lens-rescue) remains provisional.

[Kit's reason for broadcasting](characters/kit-mercer.md#why-kit-takes-the-night-shift) goes back to his childhood on the road. [Ruling 025](fallout-mod/mercers.md#the-first-broadcast) fixes the sequence. Kit spent the fourth night getting the transmitter working. Ruby made the first broadcast on the fifth morning, a plea for Len. The Mercers never received a reply about Len. Listeners asked them to put out word about their own loved ones. Those requests were one reason Kit and Ruby stayed on the air (Ruling 027). Their broadcasts helped reunite many families (Ruling 028). Many settlements carry the broadcasts or host relays because the station helps find missing people (Ruling 029).

[Fallout voice direction](radio/PROGRAMMING.md#fallout-voices) records Kit's Texan Western drawl and Ruby's Tennessee or Alabama twang. Birthplaces remain open.

[Ruby's past](characters/ruby-mercer.md#before-the-radio) stays off the air. Her mother died when the NCR destroyed her tribe. Years later she told Kit only part of the story. He never presses her for more.

The [working timeline](docs/evidence/kit-route.md#lens-rescue) now covers the founding of Rubicon Trading Company (Ruling 010). Ruby stayed with Kit's crew after recovering and fit in immediately. The two soon struck out on their own. [Dale Barton took over](docs/evidence/kit-route.md#dale-barton) after the rescue. Ruby proposed restoring the lighthouse to give Len a home (Ruling 012). They had [seen it on a Point Lookout run](characters/kit-mercer.md#the-lighthouse) and Kit already wanted to broadcast from it (Ruling 013). [Ruby had always wanted to settle down and raise children](characters/ruby-mercer.md#a-home-for-len). The disagreement gave her an opening to suggest it (Ruling 014). Ruby would talk about wanting children. She never discussed the medical cause that prevented her from having biological children (Ruling 015). Ruby recognized the shock on Len's face from her own experience. They bonded instantly (Rulings 016 and 017). Len never spoke again after the rescue (Ruling 018). He used a Morse code clicker. Ruby immediately believed the ghoul carrying it was Len. The ghoul picked up the clicker but never uses it. Its silence tells Kit it isn't Len. The player can later find Len's skeleton in the same abandoned house (Ruling 020). That same ghoul killed Len while he was scavenging. Whether anyone learns this remains open (Ruling 021). In this draft Kit and Ruby found four-year-old Len in 2259, about three years after starting Rubicon. Len would be 22 in 2277 and 26 in 2281. Dale's estimated age is based on appearance.

This handoff log tracks what has actually been built, verified, and left open in the Last Light Radio repository. Anyone resuming work can see immediately which files exist, what was found on external partitions, what remains unmounted or unverified, and which recommendations await Aaron Marchant's final lock before production proceeds.

---

## 2. Mechanism

- **Inputs**: Authorized initialization brief (2026-12-15), follow-up direction & recommendation notes (2026-12-15), GitHub repository state checks, and read-only local/external partition audits.
- **Steps**:
  1. Create and verify `aaronmarchant96-max/last-light-radio` as `PRIVATE` on `main` (2026-12-15) before expanding planning records.
  2. Measure live partition headroom (`df -BM`) and enforce the binary import hold while drives sit near safety floors.
  3. Search mounted local and external drives read-only for `Kit Mercer at Dusk.png` and log verified in-place SHA-256 hashes for staged tracks in `<external-games-volume>/Games/TTW/RadioDominion/music-inbox/` without duplicating files.
  4. Separate `AUTHOR-APPROVED DIRECTION` rules from `WORKING DRAFT` recommendations in [`RULINGS.md`](RULINGS.md) (Ruling 007), [`graphic-novel/panel-manifests/ruined-house-layout-plan.md`](graphic-novel/panel-manifests/ruined-house-layout-plan.md), and [`fallout-mod/quests/homestead-basement-quest-draft.md`](fallout-mod/quests/homestead-basement-quest-draft.md).
- **Outputs**: Sanitized repository on branch `main` authorized for `PUBLIC` visibility under Ruling 008 (2026-12-16) with verified storage/hash evidence and zero binary bloat.
- **Guarantees**: Zero edits made to `rei-ai`, `thulans-production`, game installations, or external media directories; zero unfinalized recommendations silently promoted to locked canon.
- **Limits**: Large binary imports, Git LFS uploads, audio downloads, and duplicate asset copies are suspended until disk headroom above safety floors (`2 GB` on root; `1 GB` on Games partition) is expanded.

---

### Completed Checkpoints (2026-12-15 to 2026-12-16)

- `OK` Verified GitHub CLI authentication (`aaronmarchant96-max`) and initialized `https://github.com/aaronmarchant96-max/last-light-radio` on `main` (2026-12-15).
- `OK` Independently verified live partition headroom (`df -BM`):
  - Root (`<root-volume>`): `3,023 MB` available (`975 MB` usable above `2,048 MB` safety reserve).
  - External Games (`<external-games-volume>`): `1,316 MB` available (`292 MB` usable above `1,024 MB` safety reserve).
- `OK` Searched all mounted partitions read-only for `Kit Mercer at Dusk.png`: confirmed absent on currently mounted local drives; logged title, intermediate-reference role, and search-before-regeneration requirement in [`assets/ASSET_MANIFEST.md`](assets/ASSET_MANIFEST.md).
- `OK` Verified in-place SHA-256 digests for nine `.mp3` tracks staged in `<external-games-volume>/Games/TTW/RadioDominion/music-inbox/` (4 of the initial 7 tracks plus 5 additional supplied tracks) and established Suno as original music source in [`music/TRACK_MANIFEST.md`](music/TRACK_MANIFEST.md) without copying binaries.
- `OK` Sanitized local workstation paths from repository history and switched `aaronmarchant96-max/last-light-radio` to `PUBLIC` per Author Ruling 008 (2026-12-16) while retaining proprietary author rights.
- `OK` Recorded Ruling 007 in [`RULINGS.md`](RULINGS.md), preserving recommendations (`120`-page working target, silent ending lock, Capital Wasteland farmhouse location, and dynamic non-essential survival mechanics) explicitly as `WORKING DRAFT` awaiting final author lock.
- `OK` Authored lightweight ruined-house geography and five-anchor layout blueprint in [`graphic-novel/panel-manifests/ruined-house-layout-plan.md`](graphic-novel/panel-manifests/ruined-house-layout-plan.md).
- `OK` Authored Fallout homestead basement branching and four-way dynamic survival draft in [`fallout-mod/quests/homestead-basement-quest-draft.md`](fallout-mod/quests/homestead-basement-quest-draft.md).

---

### Open Tasks and Decisions Awaiting Final Author Lock

1. **Author Lock Decisions on Current `WORKING DRAFT` Recommendations**:
   - Confirm whether to lock the graphic novel working page target at **`120` pages** (within `100-140`).
   - Confirm whether to lock the mirrored final page of *The Light Never Went Out* as **completely silent** (zero dialogue, narration, explanatory text, or thought bubbles).
   - The [lighthouse layout](fallout-mod/homestead/last-light-island.md) remains a draft. The first [measurements](docs/evidence/last-light-island.md) are verified. No plugin has been built.
   - Survival mechanics, survivor dialogue and light behavior remain open. Ruling 022 settles the radio outcomes.
2. **Remote / Unmounted Asset Lookups (Zero-Download Audit)**:
   - Locate `Kit Mercer at Dusk.png` on Beelink, Google Drive, or unmounted storage and record its SHA-256 hash, pixel dimensions, source, and version in [`assets/ASSET_MANIFEST.md`](assets/ASSET_MANIFEST.md).
   - Confirm permanent external audio archive location and locate *When Washington Was Green*, *Even the Coyotes Don't Sing Tonight*, and plain-text lyric/style-prompt sheets for import into `music/lyrics/` and `music/style-prompts/`.
3. **Storage Relief Before Binary / LFS Work**:
   - Free or allocate external storage headroom above the `1 GB` / `2 GB` reserves before moving unmodified audio masters or generating `PROOF-001` visual plates.

---

## 3. Evidence

Verification transcripts, live `df -BM` partition tables, and SHA-256 records are maintained in:

- [`docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
- [`docs/evidence/STORAGE_AND_ASSET_AUDIT_2026-12-15.md`](docs/evidence/STORAGE_AND_ASSET_AUDIT_2026-12-15.md)
