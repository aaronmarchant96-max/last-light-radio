---
status: AUTHOR-APPROVED_DIRECTION_PENDING_REFERENCE_LOCKS
authority: ../RULINGS.md; CANON.md; PITCH.md
scope: Standalone graphic novel (The Light Never Went Out) only; excludes Fallout mod continuity
aesthetic: Cinematic photorealism; zero baked-in lettering
human_approval: Required with SHA-256 asset hashes before locking any production reference
---

# Graphic Novel Visual Style Contract (*The Light Never Went Out*)

## 1. Value

A psychological horror story about fractured perception only works if the physical spaces and faces feel undeniably real before they begin to slip. This style contract turns the approved visual direction for *The Light Never Went Out* into testable production rules so every generated or composited panel shares consistent architecture, believable human anatomy, and disciplined camera placement.

(Note on governance lineage: This document adopts the structural contract discipline of `thulans-production/docs/GRAPHIC_NOVEL_STYLE_CONTRACT.md`, while explicitly rejecting the heavy-ink Gothic-industrial aesthetic of Thulans in favor of standalone cinematic photorealism.)

---

## 2. Mechanism

### Status Language

- `AUTHOR-APPROVED DIRECTION`: Approved by Aaron Marchant in [`../RULINGS.md`](../RULINGS.md); governs all visual development.
- `WORKING DRAFT`: Open production calibration awaiting proof review.
- `UNVERIFIED`: Candidate external reference file not yet checksum-locked in [`../assets/ASSET_MANIFEST.md`](../assets/ASSET_MANIFEST.md).

Detail in a prompt or manifest never converts an unapproved asset into a locked reference.

### Visual Thesis (`AUTHOR-APPROVED DIRECTION`)

> Domestic warmth rendered with photographic physical honesty, eroding along fixed camera sightlines until only the ruin underneath remains.

Five governing pillars:

1. **Cinematic Photorealism Throughout**: Natural skin pores, believable age lines, distinct asymmetrical human faces, accurate lens depth-of-field, and tangible surface materials (wood grain, chipped enamel, dust, condensation, corroded metal, worn cotton). Reject comic ink outlines, cel shading, painterly abstraction, or stylized caricature.
2. **Ruin-First Architectural Lock**: Design and lock the true ruined farmhouse geometry *first* (wall dimensions, window mullions, doorway clearances, table placement, radio desk footprint). Build the early idealized home by restoring surfaces atop that exact spatial skeleton so early and late panels align bone-for-bone.
3. **Fixed Camera Anchor Discipline**: Return repeatedly to five locked camera positions so the reader feels perceptual erosion through comparison rather than camera trickery:
   - **Anchor A -- Breakfast Table**: Two-chair framing showing Kit, Ruby's chair, plates, and mugs.
   - **Anchor B -- Kitchen Window**: Sightline past interior sill to the trees and sky outside (shifting from green foliage and soft daylight to scorched trunks and orange sky).
   - **Anchor C -- Mirror**: Tight interior reflection plane where Kit's perceived health eventually gives way to his weathered, malnourished, tooth-missing reality.
   - **Anchor D -- Radio Desk**: Framing the microphone, ham transceiver, desk lamp, listener letters, and disconnected cabling.
   - **Anchor E -- Porch Light**: Exterior/threshold fixture framing the bulb, socket, siding, and surrounding dark.
4. **Viewpoint and Contradiction Grammar**:
   - Never stage Ruby in an angle Kit could not see or inhabit; as trauma surfaces, Ruby's lighting, eye-line, or stillness becomes subtly uncanny before vanishing into an empty chair.
   - Never depict an active broadcast tower wave, functioning power meter, or remote listener confirming transmission.
   - Let image and dialogue diverge deliberately: warm, ordinary conversation spoken over raw scavenged meat, stagnant liquid, or dead wiring.
5. **Clean Plate Rule (Zero Baked-In Text)**:
   - Every generated or rendered panel master must be completely free of speech balloons, caption boxes, sound effects, or rendered typography.
   - Compose all lettering in a separate, non-destructive vector/layout pass over approved clean plates.

### Initial Production Proof Gate (`AUTHOR-APPROVED DIRECTION`)

Full chapter rendering is gated behind author approval of a bounded five-part proof package (`WORKING DRAFT` specification in [`panel-manifests/README.md`](panel-manifests/README.md)):

1. **Scene Proof -- Early State**: Kitchen / radio room rendered in perceived intact warmth using locked layout geometry.
2. **Scene Proof -- Late State**: Identical camera and room geometry revealing the ruined house, disconnected ham radio, and empty chair.
3. **Kit Identity Stage 1 (Perceived Healthy)**: Natural, rested older host matching early domestic scenes.
4. **Kit Identity Stage 2 (Intermediate Erosion)**: Transitional wear and psychological strain. (Existing realistic Kit portrait is a candidate reference here; `UNVERIFIED` until imported and SHA-256 hashed.)
5. **Kit Identity Stage 3 (True Reflection)**: Severely weathered, malnourished, missing teeth, filthy clothing, preserving unmistakable facial identity continuity with Stages 1 and 2.

Invariants for initialization: Do not generate or approve new artwork automatically without explicit author authorization and human hash sign-off.

---

## 3. Evidence

Rulings, proof manifest templates, and asset tracking backing this contract live in:

- [`../RULINGS.md`](../RULINGS.md) (Rulings 002, 003, 004)
- [`panel-manifests/README.md`](panel-manifests/README.md)
- [`../assets/ASSET_MANIFEST.md`](../assets/ASSET_MANIFEST.md)
- [`../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
