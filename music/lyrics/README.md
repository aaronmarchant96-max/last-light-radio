# Song Lyrics Directory

Status: `WORKING DRAFT` (awaiting author lyric file import as of 2026-12-15)

## 1. Value

This directory holds the human-authored and edited UTF-8 Markdown lyric sheets for every Last Light Radio original song cataloged in [`../TRACK_MANIFEST.md`](../TRACK_MANIFEST.md).

---

## 2. Mechanism

- **Inputs**: Original lyrics supplied or approved by Aaron Marchant.
- **Steps**:
  1. Store one Markdown file per track using slugged filenames matching the manifest ID (for example, `001-when-washington-was-green.md`, `007-the-last-light.md`).
  2. Include frontmatter or header lines specifying track ID, authorship date, continuity scope (Fallout mod, standalone graphic novel, or shared), and status (`WORKING DRAFT` vs. `AUTHOR-APPROVED DIRECTION`).
  3. Update [`../TRACK_MANIFEST.md`](../TRACK_MANIFEST.md) whenever a lyric sheet is added or revised.
- **Outputs**: Versioned lyric sources decoupled from audio generation tools.
- **Guarantees**: No agent invents or overwrites canonical song lyrics silently.
- **Limits**: Zero lyric files were supplied in the 2026-12-15 initialization brief; all seven initial entries await author text import.

---

## 3. Evidence

Track inventory and absent-source records are maintained in:

- [`../TRACK_MANIFEST.md`](../TRACK_MANIFEST.md)
- [`../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
