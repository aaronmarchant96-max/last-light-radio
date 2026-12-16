# Graphic Novel Panel Manifests Directory

Status: `WORKING DRAFT` (proof specification defined; zero art generated during initialization)

## 1. Value

Panel manifests tie each scripted comic panel to its exact camera anchor, perceptual stage, clean-plate image hash, and separate lettering overlay. Starting with a single bounded proof manifest prevents wasted art generation before the farmhouse geometry and Kit Mercer's face are locked.

---

## 2. Mechanism

- **Inputs**: Locked ruined-house spatial plan, [`../STYLE_CONTRACT.md`](../STYLE_CONTRACT.md) rules, and human-approved reference hashes from [`../../assets/ASSET_MANIFEST.md`](../../assets/ASSET_MANIFEST.md).
- **Steps**:
  1. Define the `PROOF-001` manifest covering the mandatory five-part proof gate:
     - `PROOF-001-SCENE-EARLY`: Kitchen / radio scene in perceived domestic warmth.
     - `PROOF-001-SCENE-LATE`: Identical camera angle revealing the ruined room, disconnected ham radio, and empty chair.
     - `PROOF-001-KIT-STAGE-1`: Kit Mercer perceived healthy state.
     - `PROOF-001-KIT-STAGE-2`: Kit Mercer intermediate erosion state (candidate existing realistic portrait pending SHA-256 registration).
     - `PROOF-001-KIT-STAGE-3`: Kit Mercer true reflection (severely weathered, malnourished, missing teeth, filthy clothes).
  2. Record generation tool, seed/settings, clean-plate confirmation (zero baked-in text), storage path, SHA-256 hash, and Aaron Marchant's sign-off date before marking any reference locked.
- **Outputs**: Deterministic layout plans and per-chapter panel manifests ([`ruined-house-layout-plan.md`](ruined-house-layout-plan.md), `proof-001.md`, `chapter-01-panels.md`, ...).
- **Guarantees**: No further artwork is generated or promoted during repository initialization or while the storage binary hold is active.
- **Limits**: Binary image files are excluded from standard Git commits by [`.gitignore`](../../.gitignore) until approved for external storage or quota-checked Git LFS.

---

## 3. Evidence

Proof gate authority and absent-asset notes are documented in:

- [`../../RULINGS.md`](../../RULINGS.md) (Ruling 004)
- [`../../assets/ASSET_MANIFEST.md`](../../assets/ASSET_MANIFEST.md)
- [`../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
