# Last Light Radio Newsroom: Epistemic and Reporting Contract

Status: `AUTHOR-APPROVED DIRECTION` (2026-12-15)

## 1. Value

Nothing breaks immersion in a role-playing world faster than a radio host omnisciently announcing a secret conversation the player just had inside a sealed vault five minutes ago. This contract enforces strict real-world journalism plausibility on every news dispatch drafted for *The Wasteland Wire* and related segments, ensuring Kit and Ruby only report what rural broadcasters could plausibly hear, doubt, or misinterpret.

---

## 2. Mechanism

### Three-Layer Epistemic Separation (`AUTHOR-APPROVED DIRECTION`)

Every candidate news item must distinguish three separate states before drafting:

1. **World Truth**: What actually occurred in the game state or narrative timeline.
2. **Character Knowledge**: What witnesses and travellers could physically observe and carry to a settlement or relay point, and what ultimately reaches Kit or Ruby.
3. **Character Belief**: How Kit or Ruby interprets incomplete, delayed, or biased reports through their own temperament, cautiousness, and blind spots.

### Hard Exclusion and Plausibility Filters (`AUTHOR-APPROVED DIRECTION`)

A candidate world event passes into a draft newsroom script **only** if it satisfies every check below:

- **Exclude Private Quests**: Covert dealings, sealed-interior outcomes, and personal quest choices without public spectacle are never reported.
- **Exclude Companion Conversations**: Private dialogue between the player and companions is completely invisible to the station.
- **Exclude Unwitnessed Events**: If no surviving witness saw the event and had a path to spread word, no report exists.
- **Six-Hour Rumour Latency Minimum**: Potential sightings must be **at least six in-game hours old** (`age >= 6.0 in-game hours`) before airplay eligibility, and must still be framed on air as **rumours**, unconfirmed traveller talk, or second-hand reports rather than verified fact.
- **Proximity Is Not Proof**: The player merely walking near an NPC, settlement, or radio tower never constitutes proof that an action was witnessed or reported.
- **Four-Point Validation Gate**: Before approving any news dispatch, validate:
  1. *Active Timeline*: Event aligns chronologically with current world state.
  2. *Location*: Event took place where witnesses could plausibly observe and survive.
  3. *Witnesses*: Named or plausible class of witnesses (caravan guards, scavengers, settlement patrols) existed at the scene.
  4. *Transmission Opportunity*: Sufficient travel time or courier/ham-relay path existed for word to reach the Mercer station.

### Operational Boundary

- **Inputs**: Curated, read-only world-event candidates routed for offline script drafting (see [`../../integrations/rei/README.md`](../../integrations/rei/README.md)).
- **Outputs**: Human-reviewed `WORKING DRAFT` news dispatches for offline ElevenLabs synthesis and Beelink mixing.
- **Limits**: Zero paid inference calls, zero live autonomous broadcast generation, and zero game-state modifications are authorized in this repository handoff.

---

## 3. Evidence

Authoritative ruling and integration boundaries are recorded in:

- [`../../RULINGS.md`](../../RULINGS.md) (Ruling 006)
- [`../../integrations/rei/README.md`](../../integrations/rei/README.md)
- [`../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
