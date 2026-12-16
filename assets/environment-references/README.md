# Environment Visual References Directory

Status: `WORKING DRAFT` (ruin-first architectural specification pending layout lock)

## 1. Value

In *The Light Never Went Out*, the farmhouse itself is the measuring stick of Kit Mercer's mind. This directory stores spatial blueprints, camera anchor specifications, lighting state notes, and prop continuity guides so the idealized home and the true ruin occupy the exact same physical room.

---

## 2. Mechanism

- **Inputs**: Ruin-first architecture rule and five recurring camera anchors defined in [`../../graphic-novel/STYLE_CONTRACT.md`](../../graphic-novel/STYLE_CONTRACT.md).
- **Steps**:
  1. Specify the ruined house floorplan and fixed lens positions first:
     - Breakfast table
     - Kitchen window (green rural view -> scorched trees and orange sky)
     - Mirror
     - Radio desk (working station illusion -> broken, disconnected ham radio)
     - Porch light (burning beacon illusion -> long-broken fixture)
  2. Document prop dualities (cooked steak vs. raw scavenged meat; hot coffee vs. filthy stagnant liquid; occupied Ruby chair vs. empty chair).
  3. Register any external blockout renders or reference photographs by SHA-256 digest in [`../ASSET_MANIFEST.md`](../ASSET_MANIFEST.md).
- **Outputs**: Deterministic room and prop continuity specs for proof and chapter panels.
- **Guarantees**: Prevents spatial drift between early domestic panels and late revelation panels.
- **Limits**: Zero environment renders were generated or imported during the 2026-12-15 repository initialization.

---

## 3. Evidence

Architectural rules and proof gates live in:

- [`../../graphic-novel/STYLE_CONTRACT.md`](../../graphic-novel/STYLE_CONTRACT.md)
- [`../ASSET_MANIFEST.md`](../ASSET_MANIFEST.md)
- [`../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
