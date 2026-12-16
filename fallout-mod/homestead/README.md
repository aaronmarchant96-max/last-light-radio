# Fallout Mod Homestead Directory

Status: `WORKING DRAFT` (worldspace location and interior layout unlocked as of 2026-12-15)

## 1. Value

The Mercer homestead is where the player steps inside the warm voices heard on Last Light Radio and uncovers the secret kept in the basement. This directory holds cell layout plans, prop lists, and environmental storytelling notes for that location in *Fallout: Tale of Two Wastelands*.

---

## 2. Mechanism

- **Inputs**: Quest requirements ([`../quests/README.md`](../quests/README.md)) and character profiles ([`../../characters/`](../../characters/kit-mercer.md)).
- **Steps**:
  1. **Worldspace Selection (`WORKING DRAFT` recommendation)**: Candidate setting is an isolated farmhouse in the **Capital Wasteland**, positioned away from major settlements. Keep the exact exterior cell undecided until compatibility against installed *Tale of Two Wastelands* settlement and encounter mods is audited.
  2. Document interior zones: upstairs living quarters and functioning broadcast room (reflecting Kit and Ruby's married warmth and reactive exterior porch light) contrasted with the secured basement holding the captive feral ghoul whose true identity remains permanently ambiguous (`AUTHOR-APPROVED DIRECTION`).
  3. Specify navmesh, door lock tiers, non-essential combat flags for the dynamic survival release encounter (`WORKING DRAFT`), and reactive porch-light enable/disable states before building cells in the editor.
- **Outputs**: Cell design documents and asset dependency checklists.
- **Guarantees**: Distinguishes the functioning mod homestead from the ruined, disconnected farmhouse of the graphic novel ([`../../graphic-novel/CANON.md`](../../graphic-novel/CANON.md)).
- **Limits**: Binary `.esp`/`.esm` plugin files and third-party mesh/texture archives are excluded by [`.gitignore`](../../.gitignore).

---

## 3. Evidence

Continuity boundaries and baseline mod status live in:

- [`../CANON.md`](../CANON.md)
- [`../STATUS.md`](../STATUS.md)
- [`../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
