# Fallout Mod Dialogue Directory

Status: `WORKING DRAFT` (zero dialogue trees locked as of 2026-12-15)

## 1. Value

This directory stores in-person conversation trees for Kit and Ruby Mercer at their homestead, keeping interactive player-character dialogue separate from pre-recorded radio broadcast monologues and handovers.

---

## 2. Mechanism

- **Inputs**: Character voice invariants ([`../../characters/kit-mercer.md`](../../characters/kit-mercer.md), [`../../characters/ruby-mercer.md`](../../characters/ruby-mercer.md)) and quest branches ([`../quests/README.md`](../quests/README.md)).
- **Steps**:
  1. Draft topic trees in plain UTF-8 Markdown labeled `WORKING DRAFT`.
  2. Maintain subtle tonal continuity between Ruby and Kit's cheerful/reflective radio personas and their guarded domestic behavior before and after the player discovers the basement.
  3. Require explicit human review before sending any approved line to voice synthesis ([`../../integrations/elevenlabs/README.md`](../../integrations/elevenlabs/README.md)).
- **Outputs**: Structured dialogue scripts mapping conditions, player prompts, NPC responses, and disposition transitions.
- **Guarantees**: Draft dialogue lines are never promoted to final canon or dispatched for paid voice generation without Aaron Marchant's sign-off.
- **Limits**: No GECK export files or synthesized `.ogg`/`.lip` files are stored in Git.

---

## 3. Evidence

Governance rules for draft dialogue and voice synthesis boundaries are documented in:

- [`../../RULINGS.md`](../../RULINGS.md) (Rulings 002, 005, 006)
- [`../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
