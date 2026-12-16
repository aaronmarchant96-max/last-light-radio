# Fallout Mod Scripts Directory

Status: `UNVERIFIED` for existing external schedule-switching build; `WORKING DRAFT` for repository source tracking

## 1. Value

This directory tracks plain-text script specifications and GECK/xNVSE source logic governing Last Light Radio's broadcast scheduling, reputation checks, and quest state transitions in *Fallout: Tale of Two Wastelands*.

---

## 2. Mechanism

- **Inputs**: Broadcast timing rules ([`../../radio/PROGRAMMING.md`](../../radio/PROGRAMMING.md)) and quest state machines ([`../quests/README.md`](../quests/README.md)).
- **Steps**:
  1. Import and audit the plain-text source of the reported `00:00` to `06:00` (*After Midnight*) and `06:00` to `00:00` (Daytime) switching controller once verified from the external game environment.
  2. Specify deterministic state logic for unfinished automatic reputation recognition (`WORKING DRAFT`) and permanent station shutdown if the player triggers the confrontation ending.
  3. Record in-game verification steps across midnight and 06:00 save/wait/fast-travel edge cases.
- **Outputs**: Versioned plain-text script files and test protocols.
- **Guarantees**: Compiled binary plugins (`.esp`, `.esm`) and game saves remain excluded from Git via [`.gitignore`](../../.gitignore).
- **Limits**: No script source files were imported during the 2026-12-15 initialization; existing local switching behavior remains `UNVERIFIED` until playtested.

---

## 3. Evidence

Reported baseline script status is logged in:

- [`../STATUS.md`](../STATUS.md)
- [`../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
