# Character Visual References Directory

Status: `WORKING DRAFT` (text specification sheets only; binary images excluded until hash-locked)

## 1. Value

This directory holds plain-text visual reference briefs and anatomical consistency notes for Kit Mercer (across his three perceptual stages), Ruby Mercer (from natural warmth to uncanny erosion), and any supporting silhouettes, ensuring faces remain grounded, photorealistic, and consistent across panels.

---

## 2. Mechanism

- **Inputs**: Character profiles ([`../../characters/`](../../characters/kit-mercer.md)), [`../../graphic-novel/STYLE_CONTRACT.md`](../../graphic-novel/STYLE_CONTRACT.md), and registered hashes in [`../ASSET_MANIFEST.md`](../ASSET_MANIFEST.md).
- **Steps**:
  1. Document permanent facial bone structure, eye color, scars, hair patterns, and wardrobe details in Markdown reference sheets.
  2. Link each reference sheet to its external binary file path and verified SHA-256 digest in [`../ASSET_MANIFEST.md`](../ASSET_MANIFEST.md).
  3. Confirm human sign-off from Aaron Marchant before locking any character sheet for chapter production.
- **Outputs**: Textual identity specifications paired with external checksummed clean plates.
- **Guarantees**: Prevents silent substitution of candidate portraits (such as `LLR-AST-CHR-001`, the existing realistic Kit portrait) as finalized production atlases without review.
- **Limits**: Raw image binaries remain ignored by [`.gitignore`](../../.gitignore) unless explicitly authorized for Git LFS after quota verification.

---

## 3. Evidence

Candidate portrait status and visual rules are documented in:

- [`../ASSET_MANIFEST.md`](../ASSET_MANIFEST.md)
- [`../../graphic-novel/STYLE_CONTRACT.md`](../../graphic-novel/STYLE_CONTRACT.md)
- [`../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
