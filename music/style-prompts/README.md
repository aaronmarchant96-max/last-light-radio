# Music Style Prompts Directory

Status: `WORKING DRAFT` (awaiting author prompt import as of 2026-12-15)

## 1. Value

Keeping instrumentation, vocal register, tempo, and arrangement prompts in versioned text files ensures Last Light Radio's musical sound stays cohesive across sessions and reproducible when songs are re-arranged or remixed.

---

## 2. Mechanism

- **Inputs**: Arrangement briefs and Suno/Gemini style prompts supplied by Aaron Marchant.
- **Steps**:
  1. Store per-track or station-wide style specifications as plain UTF-8 Markdown files linked to [`../TRACK_MANIFEST.md`](../TRACK_MANIFEST.md).
  2. Record exact tool version, model tier, negative constraints, and generation date whenever an audio take is produced externally.
  3. Keep instrumentation descriptors grounded in physical acoustic instruments and era-appropriate warmth without referencing third-party trademarked franchises when used for the standalone graphic novel soundtrack.
- **Outputs**: Reproducible style prompt specifications.
- **Guarantees**: Separates creative prompt specifications from API credentials or paid generation scripts.
- **Limits**: Zero paid generation is authorized during repository initialization, and zero prompt files were supplied in the initial handoff brief.

---

## 3. Evidence

Catalog status and rights verification gates are recorded in:

- [`../TRACK_MANIFEST.md`](../TRACK_MANIFEST.md)
- [`../RIGHTS.md`](../RIGHTS.md)
- [`../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
