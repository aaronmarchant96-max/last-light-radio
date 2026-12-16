# REI Integration Boundary

Status: `AUTHOR-APPROVED DIRECTION` (link-only, read-only World Memory boundary as of 2026-12-15)

## 1. Value

REI handles pre-spend model routing and structured context selection as a standalone engineering platform. Keeping Last Light Radio connected to REI strictly through documented data boundaries -- without copying REI code into this creative repository -- prevents version drift and protects both projects' independence.

---

## 2. Mechanism

- **External Repository Reference**: [`https://github.com/aaronmarchant96-max/rei-ai`](https://github.com/aaronmarchant96-max/rei-ai) (do not copy, fork, or vendor `rei-ai` source files here; do not modify `rei-ai` from Last Light Radio workflows without separate authorization).
- **Inputs**: Selected story notes or read-only world-event candidates filtered through the epistemic rules in [`../../radio/newsroom/README.md`](../../radio/newsroom/README.md).
- **Steps**:
  1. Route selected source material through REI for offline script drafting assistance only when explicitly invoked by Aaron Marchant.
  2. Land any resulting text in Last Light Radio as a `WORKING DRAFT` Markdown file subject to human editorial review.
  3. Enforce the **Read-Only World Memory Invariant**: Any optional interface reading from a REI World Memory store must operate strictly read-only (`GET` / query snapshot only; zero writes, mutations, or schema changes) unless and until Aaron Marchant issues a separate dated ruling authorizing write integration.
- **Outputs**: Plain-text `WORKING DRAFT` broadcast segments awaiting human editing before voice synthesis.
- **Guarantees**: Zero autonomous promotion to canon; zero live in-game inference calls; zero secrets stored in this directory.
- **Limits**: No live endpoints, API keys, or paid routing calls are configured or executed in this repository handoff.

---

## 3. Evidence

Boundary authority and verification records live in:

- [`../../RULINGS.md`](../../RULINGS.md) (Rulings 002 and 006)
- [`../../radio/newsroom/README.md`](../../radio/newsroom/README.md)
- [`../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
