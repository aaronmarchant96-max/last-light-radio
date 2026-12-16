# Last Light Radio: Evidence Ledger Index

Status: `AUTHOR-APPROVED DIRECTION` (2026-12-15)

## 1. Value

Every factual claim in this repository -- whether about a repository setting, an audio runtime, an existing portrait file, or a quest script -- must point to verifiable proof or explicitly declare that proof is not yet present. This directory holds those supporting records so main documents stay clear and readable without hiding uncertainty.

---

## 2. Mechanism

- **Inputs**: Handoff briefs, SHA-256 file hashes, command verification logs, and playtest audit outputs.
- **Steps**: Add dated evidence ledgers here whenever baseline state is captured, binaries are hashed in external storage, or mod builds are tested. Link claims in root and subdirectory documents directly to the matching ledger section.
- **Outputs**: Reproducible audit trail separating verified repository facts from `UNVERIFIED` external reports.
- **Guarantees**: Zero fabricated file paths, invented checksums, or unverified runtime claims in main documentation.
- **Limits**: Evidence files never contain secrets, API tokens, or personal credentials.

---

## 3. Evidence

Active evidence documents in this directory:

- [`HANDOFF_2026-12-15_LEDGER.md`](HANDOFF_2026-12-15_LEDGER.md) -- Initialization brief ledger, GitHub privacy verification record, reported mod snapshot figures, and initial absent-file inventory.
- [`STORAGE_AND_ASSET_AUDIT_2026-12-15.md`](STORAGE_AND_ASSET_AUDIT_2026-12-15.md) -- Live `df -BM` partition headroom verification, `Kit Mercer at Dusk.png` search record, and verified SHA-256 digests for external `music-inbox/` tracks and TTW `LastLight` build metadata.
