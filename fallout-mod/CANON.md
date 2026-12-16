# Fallout Mod Continuity Specification (*Fallout: Tale of Two Wastelands*)

Status: `AUTHOR-APPROVED DIRECTION` (continuity independence and station reality); `WORKING DRAFT` (preferred basement quest, ages, homestead location, dialogue, and implementation)

## 1. Value

In its game adaptation for *Fallout: Tale of Two Wastelands*, Last Light Radio is a real, functioning broadcast station transmitting music, wasteland news, and married warmth across the ruins. Unlike the standalone graphic novel, Kit and Ruby Mercer can both exist as living people whom the player can listen to on the road and visit at their homestead -- turning cheerful on-air mentions of their son Len into an interactive moral discovery.

---

## 2. Mechanism

### Adaptation Invariants (`AUTHOR-APPROVED DIRECTION`)

1. **Real Transmitter, Real Couple**: Last Light Radio broadcasts an active signal receivable in *Fallout: Tale of Two Wastelands*. Kit and Ruby Mercer can appear as real, living non-player characters.
2. **Separation from Graphic Novel Twist**: Never automatically import the broken-radio or imaginary-Ruby revelation from *The Light Never Went Out* into the Fallout mod.
3. **Lineage**: Originated from an earlier station concept named Radio Dominion (recorded as historical provenance in [`../archive/radio-dominion-origin-note.md`](../archive/radio-dominion-origin-note.md)).
4. **Slogan and Tone**: Retains *"A little light in the darkness."* Daytime programming is lively and witty; nighttime (*After Midnight*) is intimate and haunting; married-couple banter and shift handovers bridge the two shifts.

### Cast Parameters in Mod Continuity (`WORKING DRAFT` where noted)

- **Kit Mercer**: Older nighttime host (suggested age 58; exact age unlocked, `WORKING DRAFT`). Reflective, dryly funny. Uses ElevenLabs voice `Wyatt` (`0.86` speed on *After Midnight*) in the external `LastLight` build (`INSTALLED / PARTIALLY VERIFIED`).
- **Ruby Mercer**: Older daytime presenter and Kit's wife (suggested age 55; exact age unlocked, `WORKING DRAFT`). Cheerful, quick-witted. New voice model and full daytime hosting remain planned, not yet implemented (`WORKING DRAFT`).
- **Len Mercer**: Their adult son who left to scavenge for food and radio parts and never returned (`WORKING DRAFT`).

### Preferred Quest Concept: The Homestead Basement (`WORKING DRAFT`)

- **Proposed Location (`WORKING DRAFT` recommendation)**: An isolated farmhouse in the **Capital Wasteland**, away from major settlements; exact worldspace cell remains undecided until compatibility with installed TTW settlement and encounter mods is checked.
- **Setup**: Kit and Ruby built Last Light Radio hoping their signal would reach Len. Later, Ruby found a feral ghoul and became convinced without proof that it is Len. Kit doubts the creature's identity, yet maintains the illusion and keeps it confined in their homestead basement because caring for it made Ruby happy again.
- **Permanent Identity Ambiguity (`AUTHOR-APPROVED DIRECTION` -- Ruling 007)**: The feral ghoul's true identity must remain permanently ambiguous. The player never receives absolute confirmation of whether it is Len.
- **Dramatic Payoff**: Innocent, affectionate broadcast remarks about looking after Len at home become deeply disturbing once the player visits the homestead and discovers what is downstairs.
- **Four Branching Outcomes (`WORKING DRAFT` -- full matrix in [`quests/homestead-basement-quest-draft.md`](quests/homestead-basement-quest-draft.md))**:
  1. **Leave the secret alone**: The station continues broadcasting normally, while the player carries the knowledge of what lies beneath the house.
  2. **Kill the alleged Len without consent**: Kit and Ruby turn hostile toward the player.
  3. **Release the feral ghoul**: The ghoul attacks Kit and Ruby. Recommended mechanical design (`WORKING DRAFT`, pending final author lock): dynamic non-essential survival where neither Mercer is protected by essential status, the player may intervene or stand back, any survival permutation (Kit, Ruby, both, or neither) is permanently recorded with unique survivor aftermath dialogue, and both the radio station and porch light respond to the resulting quest state.
  4. **Force Kit to accept reality**: Kit accepts reality, kills the ghoul himself, and ends the broadcast. Proposed closing performance: a unique final live farewell duet (*The Last Light*) written and sung by Kit and Ruby for Len.
- **Non-Merge Invariant (`AUTHOR-APPROVED DIRECTION`)**: Do not merge this basement feral-ghoul storyline with the archived earlier missing-son investigation quest ([`../archive/fallout-quest-missing-son-investigation.md`](../archive/fallout-quest-missing-son-investigation.md)). Exact quest stages, worldspace coordinates, dialogue trees, and script implementations remain `WORKING DRAFT` until author approval.

---

## 3. Evidence

Baseline installation status, rulings, and archived quest provenance live in:

- [`STATUS.md`](STATUS.md)
- [`quests/README.md`](quests/README.md)
- [`../RULINGS.md`](../RULINGS.md) (Rulings 001 and 005)
- [`../archive/fallout-quest-missing-son-investigation.md`](../archive/fallout-quest-missing-son-investigation.md)
- [`../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
