# Last Light Radio: Visual and Media Asset Manifest

Status: `WORKING DRAFT` / `UNVERIFIED` (updated 2026-12-15; zero binary assets bundled in Git during storage hold)

## 1. Value

Photorealistic graphic novel production fails when character faces drift between pages or unapproved test renders sneak into final layouts. This manifest acts as the single hash-locked gatekeeper for every character portrait, ruined-house floorplan, environment reference, and clean panel plate across Last Light Radio.

---

## 2. Mechanism

- **Inputs**: Candidate visual references, layout blockouts, and clean-plate panel masters stored on approved external storage (or quota-verified Git LFS once disk headroom allows).
- **Steps**:
  1. **Search Before Regenerating (`AUTHOR-APPROVED DIRECTION` -- Ruling 007)**: Before generating any replacement for an existing candidate asset (specifically `Kit Mercer at Dusk.png`), search all external and remote storage locations first.
  2. Log every located asset with its unique ID, continuity scope, generation source, version, pixel dimensions, external storage path, and exact `sha256sum` digest.
  3. Keep every entry marked `WORKING DRAFT` or `UNVERIFIED` until Aaron Marchant inspects the clean plate (verifying zero baked-in lettering and compliance with [`../graphic-novel/STYLE_CONTRACT.md`](../graphic-novel/STYLE_CONTRACT.md)) and approves it as a locked reference.
  4. Enforce the **Storage Headroom Hold**: Do not copy duplicate binaries, upload to Git LFS, or import large media while root (`975 MB` above `2 GB` reserve) and the Games partition (`292 MB` above `1 GB` reserve) remain near safety floors.
- **Outputs**: Cryptographically unambiguous registry of visual references.
- **Guarantees**: Human approval and exact SHA-256 hashes are mandatory before any production reference lock takes effect. Kit Mercer remains photorealistic, visually distinctive, and recognizable across generations.
- **Limits**: Image and project binaries (`*.png`, `*.jpg`, `*.webp`, `*.psd`, `*.blend`, `*.exr`) remain excluded from Git by [`.gitignore`](../.gitignore).

### Registered Visual Reference Candidates and Proof Slots (As of 2026-12-15)

| Asset ID | Title / Role | Continuity | Status | Source & Version | Dimensions | Storage Path | SHA-256 | Human Approval |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `LLR-AST-CHR-001` | `Kit Mercer at Dusk.png` -- Intermediate character reference (**not** the finalized character atlas) | Graphic Novel | `UNVERIFIED` (Not found on mounted local partitions; check Beelink / Google Drive / unmounted storage before any regeneration) | `PENDING LOCATION` (record source & version once found) | `PENDING LOCATION` | `UNCONFIRMED` (verified absent on mounted `<root-volume>` and `<external-games-volume>` on 2026-12-15) | `PENDING LOCATION` | Approved as intermediate candidate role only; atlas not locked |
| `LLR-AST-ENV-001` | Ruined Farmhouse Master Layout (physical geography plan & 5 fixed camera anchors; text blueprint in `graphic-novel/panel-manifests/ruined-house-layout-plan.md`) | Graphic Novel | `WORKING DRAFT` (Text blueprint prepared; visual blockout pending) | Not yet rendered | `N/A` | Text spec: `graphic-novel/panel-manifests/ruined-house-layout-plan.md` | `NONE` | Pending visual blockout & sign-off |
| `LLR-AST-PRF-001` | Proof Scene -- Early Perceived Kitchen / Radio Room (clean plate, zero lettering) | Graphic Novel | `WORKING DRAFT` (Planned) | Not yet produced | `NONE` | `NONE` | `NONE` | Pending creation & sign-off |
| `LLR-AST-PRF-002` | Proof Scene -- Late True Ruined Kitchen / Disconnected Ham Radio / Empty Chair (clean plate) | Graphic Novel | `WORKING DRAFT` (Planned) | Not yet produced | `NONE` | `NONE` | `NONE` | Pending creation & sign-off |
| `LLR-AST-PRF-003` | Proof Identity -- Kit Mercer Stage 1 (Perceived Healthy; photorealistic & recognizable) | Graphic Novel | `WORKING DRAFT` (Planned) | Not yet produced | `NONE` | `NONE` | `NONE` | Pending creation & sign-off |
| `LLR-AST-PRF-004` | Proof Identity -- Kit Mercer Stage 2 (Intermediate Erosion; anchored to `Kit Mercer at Dusk.png` once located) | Graphic Novel | `WORKING DRAFT` (Gated on locating `LLR-AST-CHR-001`) | Pending location of `Kit Mercer at Dusk.png` | `NONE` | `NONE` | `NONE` | Pending location & sign-off |
| `LLR-AST-PRF-005` | Proof Identity -- Kit Mercer Stage 3 (True Reflection: weathered, malnourished, missing teeth, filthy clothes; same facial structure) | Graphic Novel | `WORKING DRAFT` (Planned) | Not yet produced | `NONE` | `NONE` | `NONE` | Pending creation & sign-off |

---

## 3. Evidence

Visual contract rules, storage measurements, and mounted-filesystem search logs live in:

- [`../graphic-novel/STYLE_CONTRACT.md`](../graphic-novel/STYLE_CONTRACT.md)
- [`../graphic-novel/panel-manifests/ruined-house-layout-plan.md`](../graphic-novel/panel-manifests/ruined-house-layout-plan.md)
- [`../RULINGS.md`](../RULINGS.md) (Rulings 004 and 007)
- [`../docs/evidence/STORAGE_AND_ASSET_AUDIT_2026-12-15.md`](../docs/evidence/STORAGE_AND_ASSET_AUDIT_2026-12-15.md)
