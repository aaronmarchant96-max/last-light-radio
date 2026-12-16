# External Integrations and Production Pipeline Boundaries

Status: `AUTHOR-APPROVED DIRECTION` (2026-12-15)

## 1. Value

Last Light Radio draws on specialized external tools for script routing, voice synthesis, music creation, and offline audio mixing without duplicating infrastructure code or turning a curated story into unsupervised live generation. This directory defines the strict boundaries between this creative repository and every external tool in the workflow.

---

## 2. Mechanism

### Offline Prepared-Broadcast Pipeline (`AUTHOR-APPROVED DIRECTION`)

```text
[Selected World / Story Material] (Read-Only)
       |
       v
[REI Routing] (External repo: github.com/aaronmarchant96-max/rei-ai)
       |
       v
[WORKING DRAFT Script + Newsroom Epistemic Filter]
       |
       v
[Human Review & Sign-Off by Aaron Marchant]
       |
       +---> [ElevenLabs Voice Synthesis] (Reviewed scripts only; Kit uses Wyatt)
       |
       +---> [Suno Original Music] (Lyrics, prompts & unmodified masters preserved; music/TRACK_MANIFEST.md)
       |
       v
[Beelink Offline Audio Mixing + OBS Capture Workflow]
       |
       v
[Prepared Looping Broadcast Editions] (Offline masters; NOT live autonomous generation)
```

### Hard Integration Guarantees and Limits (`AUTHOR-APPROVED DIRECTION`)

1. **Link, Never Copy**: External infrastructure (especially `rei-ai`) lives in its own repository and is referenced by interface documentation only -- never copied or vendored here.
2. **Offline Preparation Only**: Prepared broadcasts (`50:32` daytime, `32:35` *After Midnight*) are authored, reviewed, synthesized, and mixed offline on Beelink hardware, with OBS capture forming part of the reported production workflow. They are **not** live autonomous runtime generation.
3. **Read-Only Memory Boundaries**: Optional REI World Memory access stays strictly read-only until separately authorized, and native SkyrimNet / Dialectic memory systems remain untouched.
4. **Zero Paid Calls or Game Mutations in Handoff**: This repository initialization authorizes zero paid API inference, zero voice/music purchases, and zero edits to external repositories or installed games.
5. **Credential Hygiene**: Zero API keys, `.env` files, voice tokens, or private logs may enter this repository.

### Subdirectory Index

- [`rei/README.md`](rei/README.md) -- Read-only routing and World Memory interface boundary with `rei-ai`.
- [`dialectic/README.md`](dialectic/README.md) -- Preservation boundary for native SkyrimNet / Dialectic memory systems.
- [`elevenlabs/README.md`](elevenlabs/README.md) -- Human-review gate, voice profile tracking, and rights boundary for ElevenLabs synthesis.

---

## 3. Evidence

Governing rulings and external repository non-modification audits live in:

- [`../RULINGS.md`](../RULINGS.md) (Ruling 006)
- [`../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
