# Fallout Mod Quests Directory

Status: `WORKING DRAFT` (preferred basement quest concept; stages and implementation unlocked)

## 1. Value

This directory holds quest design documents, stage tables, and branching logic for the *Fallout: Tale of Two Wastelands* adaptation of Last Light Radio, keeping the active homestead basement storyline cleanly isolated from archived concepts.

---

## 2. Mechanism

- **Active Quest Direction (`WORKING DRAFT`)**:
  - **Premise** Kit alone approved a two-day trading trip. Len went exploring near the docks. Kit and Ruby found a feral ghoul in an abandoned house. The ghoul had killed Len there during his detour and picked up his Morse code clicker. Ruby believed it was Len. Kit knew from the silence that it wasn't. The player can later discover Len's skeleton in the same house.
  - **Branching Structure**:
    1. *Leave the secret alone*: Broadcast continues; player carries the disturbing truth behind on-air domestic mentions of Len.
    2. *Kill the ghoul without consent*: Kit and Ruby become hostile and attack the player.
    3. *Release the ghoul*. Releasing the ghoul ends broadcasting permanently, regardless of who survives. Only on this branch, if Kit survives and chooses to say goodbye, he may deliver one final broadcast.
    4. *Confront Kit*. Kit tells Ruby the truth and puts the ghoul down himself. Last Light Radio continues broadcasting. There is no farewell.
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
