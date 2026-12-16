# ElevenLabs Voice Synthesis and Offline Mixing Boundary

Status: `AUTHOR-APPROVED DIRECTION` (governance gate); `UNVERIFIED` (Kit baseline audio hashes); `WORKING DRAFT` (Ruby voice planned, not implemented)

## 1. Value

Synthesized vocal performances give Kit and Ruby Mercer consistent broadcast presence across long looping radio editions, provided every spoken line is human-reviewed first, mixed carefully offline, and documented transparently for rights compliance.

---

## 2. Mechanism

- **Inputs**: Human-reviewed and approved broadcast or dialogue scripts from [`../../radio/`](../../radio/PROGRAMMING.md) and [`../../fallout-mod/dialogue/`](../../fallout-mod/dialogue/README.md).
- **Steps**:
  1. Require explicit human sign-off on every script before dispatching text to ElevenLabs (zero unreviewed or automated paid generation).
  2. Record non-secret voice profile metadata (character assignment, model version, stability/style parameters, subscription tier date, and rights verification status) without ever storing API keys or account credentials.
  3. Transfer rendered stems to the Beelink mixing workflow for offline mastering, music bed integration, and OBS capture review.
- **Current Character Voice Baseline (2026-12-15)**:
  - **Kit Mercer**: Uses an ElevenLabs voice in the reported `50:32` daytime and `32:35` *After Midnight* baseline builds (`UNVERIFIED` playtest and audio checksum state).
  - **Ruby Mercer**: New ElevenLabs voice selection and daytime hosting lines are **planned, not yet implemented** (`WORKING DRAFT`).
- **Outputs**: Offline voice stems stored in approved external storage and logged by SHA-256 digest prior to any mod packaging.
- **Guarantees**: Open AI disclosure per [`../../music/RIGHTS.md`](../../music/RIGHTS.md); zero API keys or unapproved `.wav`/`.ogg` binaries committed to Git.
- **Limits**: Zero paid ElevenLabs API calls are authorized or executed by this repository initialization.

---

## 3. Evidence

Baseline voice status and disclosure rules are recorded in:

- [`../../fallout-mod/STATUS.md`](../../fallout-mod/STATUS.md)
- [`../../music/RIGHTS.md`](../../music/RIGHTS.md)
- [`../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
