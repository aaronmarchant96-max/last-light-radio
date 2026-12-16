# Fallout Mod Quests Directory

Status: `WORKING DRAFT` (preferred basement quest concept; stages and implementation unlocked)

## 1. Value

This directory holds quest design documents, stage tables, and branching logic for the *Fallout: Tale of Two Wastelands* adaptation of Last Light Radio, keeping the active homestead basement storyline cleanly isolated from archived concepts.

---

## 2. Mechanism

- **Active Quest Direction (`WORKING DRAFT`)**:
  - **Premise**: Kit and Ruby built Last Light Radio to reach their missing son Len after he left to scavenge for food and parts. Ruby found a feral ghoul and believes without proof that it is Len; Kit doubts it is Len but sustains the illusion in their homestead basement because Ruby is happy again.
  - **Branching Structure**:
    1. *Leave the secret alone*: Broadcast continues; player carries the disturbing truth behind on-air domestic mentions of Len.
    2. *Kill the ghoul without consent*: Kit and Ruby become hostile and attack the player.
    3. *Release the ghoul*: The feral ghoul attacks the Mercers (NPC survival rules and combat mechanics remain open for design).
    4. *Confront the couple*: Kit accepts reality, kills the ghoul himself, and shuts down Last Light Radio, concluding with a proposed unique live farewell duet (*The Last Light*) written and sung by Kit and Ruby for Len.
- **Inputs**: Author-approved quest stage IDs, homestead layout specifications, and dialogue checks.
- **Steps**: Author quest designs here as `WORKING DRAFT` Markdown specs before translating any logic into GECK scripts.
- **Outputs**: Reviewable stage graphs, variable state tables, and radio station shutdown conditions (active draft: [`homestead-basement-quest-draft.md`](homestead-basement-quest-draft.md)).
- **Guarantees**: Never merges elements from the superseded missing-son investigation preserved in [`../../archive/fallout-quest-missing-son-investigation.md`](../../archive/fallout-quest-missing-son-investigation.md).
- **Limits**: Exact quest IDs, skill/speech thresholds, world location, and stage scripts are not locked until Aaron Marchant approves them in [`../../RULINGS.md`](../../RULINGS.md).

---

## 3. Evidence

Quest ruling and archived predecessor records live in:

- [`../../RULINGS.md`](../../RULINGS.md) (Ruling 005)
- [`../../archive/fallout-quest-missing-son-investigation.md`](../../archive/fallout-quest-missing-son-investigation.md)
- [`../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
