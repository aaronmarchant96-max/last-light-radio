# Fallout Mod Continuity Specification (*Fallout: Tale of Two Wastelands*)

Status: `AUTHOR-APPROVED DIRECTION` (continuity independence and station reality); `WORKING DRAFT` (preferred basement quest, ages, homestead location, dialogue, and implementation)

## 1. Value

[The Mercer family story](mercers.md) brings together the current timeline, voices, family history and quest spoilers.

In its game adaptation for *Fallout: Tale of Two Wastelands*, Last Light Radio is a real, functioning broadcast station transmitting music, wasteland news, and married warmth across the ruins. Unlike the standalone graphic novel, Kit and Ruby Mercer can both exist as living people whom the player can listen to on the road and visit at their homestead -- turning cheerful on-air mentions of their son Len into an interactive moral discovery.

---

## 2. Mechanism

### Adaptation Invariants (`AUTHOR-APPROVED DIRECTION`)

1. **Real Transmitter, Real Couple**: Last Light Radio broadcasts an active signal receivable in *Fallout: Tale of Two Wastelands*. Kit and Ruby Mercer can appear as real, living non-player characters.
2. **Separation from Graphic Novel Twist**: Never automatically import the broken-radio or imaginary-Ruby revelation from *The Light Never Went Out* into the Fallout mod.
3. **Lineage**: Originated from an earlier station concept named Radio Dominion (recorded as historical provenance in [`../archive/radio-dominion-origin-note.md`](../archive/radio-dominion-origin-note.md)).
4. **Slogan and Tone**: Retains *"Your companion through the darkest of nights."* Kit and Ruby co-host the daytime show. Kit hosts *After Midnight* alone.
5. **Rubicon Trading Company** was Kit and Ruby's family caravan business. The name plays on Ruby's name and Julius Caesar crossing the Rubicon (Ruling 010). [Dale Barton](../docs/evidence/kit-route.md#dale-barton) took over after the Mercers rescued Len. They cut ties with the Legion and decided to restore the lighthouse as a home for Len (Ruling 012).

### Cast Parameters in Mod Continuity (`WORKING DRAFT` where noted)

- **Kit Mercer**: Daytime co-host and solo host of *After Midnight* (about 60 in the 2277 timeline draft; exact age unlocked, `WORKING DRAFT`). Reflective, dryly funny. Uses ElevenLabs voice `Wyatt` (`0.86` speed on *After Midnight*) in the external `LastLight` build (`INSTALLED / PARTIALLY VERIFIED`).
- **Ruby Mercer** Daytime co-host with Kit and his wife. Warm and quick-witted. About 60 in the provisional 2277 timeline.
- **Len Mercer**: Kit and Ruby [adopted Len at four](../characters/len-mercer.md#how-len-joined-the-family) during their caravan years (Ruling 009). Len never spoke again after the rescue (Ruling 018). Only Kit gave him permission for a two-day ferry trip to trade for supplies. Len took a detour near the docks (Ruling 024).

### Preferred Quest Concept: The Homestead Basement (`WORKING DRAFT`)

- **Location** The family home is a lighthouse at Point Lookout. The [island layout](homestead/last-light-island.md) is a working draft.
- **Setup** Kit spent the fourth night getting the transmitter working. Ruby made the first broadcast on the fifth morning, a plea for Len. Kit and Ruby found a feral ghoul in an abandoned house. The ghoul had killed Len there during his detour and picked up his Morse code clicker. Ruby believed it was Len. Kit knew from the silence that it wasn't.
- **Len's fate (Ruling 020)** The ghoul stays completely silent and never uses the clicker. The player can later find Len's skeleton in that same house.
- **Dramatic Payoff**: Innocent, affectionate broadcast remarks about looking after Len at home become deeply disturbing once the player visits the homestead and discovers what is downstairs.
- **Four branches** See the [quest matrix](quests/homestead-basement-quest-draft.md) for which mechanics remain open.
  1. **Leave the secret alone**: The station continues broadcasting normally, while the player carries the knowledge of what lies beneath the house.
  2. **Kill the alleged Len without consent**: Kit and Ruby turn hostile toward the player.
  3. *Release the ghoul*. Releasing the ghoul ends broadcasting permanently, regardless of who survives. Only on this branch, if Kit survives and chooses to say goodbye, he may deliver one final broadcast.
  4. *Confront Kit*. Kit tells Ruby the truth and puts the ghoul down himself. Last Light Radio continues broadcasting. There is no farewell.
- **Non-Merge Invariant (`AUTHOR-APPROVED DIRECTION`)**: Do not merge this basement feral-ghoul storyline with the archived earlier missing-son investigation quest ([`../archive/fallout-quest-missing-son-investigation.md`](../archive/fallout-quest-missing-son-investigation.md)). Exact quest stages, worldspace coordinates, dialogue trees, and script implementations remain `WORKING DRAFT` until author approval.

---

## 3. Evidence

Baseline installation status, rulings, and archived quest provenance live in:

- [`STATUS.md`](STATUS.md)
- [`quests/README.md`](quests/README.md)
- [`../RULINGS.md`](../RULINGS.md) (Rulings 001 and 005)
- [`../archive/fallout-quest-missing-son-investigation.md`](../archive/fallout-quest-missing-son-investigation.md)
- [`../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
