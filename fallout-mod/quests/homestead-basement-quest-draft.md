# Homestead Basement Quest Design and Dynamic Survival Matrix

Status: `WORKING DRAFT` (incorporates `AUTHOR-APPROVED DIRECTION` ghoul ambiguity rule alongside `WORKING DRAFT` recommendations for Capital Wasteland farmhouse location and dynamic non-essential survival mechanics)

## 1. Value

Visiting the voices behind Last Light Radio should turn warm, familiar broadcast companionship into a haunting moral choice with lasting consequences in the world. This specification maps the player's discovery of the captive feral ghoul in the Mercer basement across four distinct choices -- ensuring that neither the ghoul's identity nor the couple's survival is reduced to an artificial script rail.

---

## 2. Mechanism

### Core Narrative Invariants

1. **Setup (`WORKING DRAFT`)**: Kit and Ruby Mercer built Last Light Radio at an isolated farmhouse (proposed location: **Capital Wasteland**, away from major settlements; exact exterior cell pending TTW settlement/encounter mod compatibility audit) hoping their signal would guide home their adult son Len, who left to scavenge for food and parts.
2. **The Household Secret (`WORKING DRAFT`)**: Ruby found a feral ghoul and believes it is Len without proof; Kit doubts its identity inwardly but maintains the shared household belief in the basement because Ruby is happy again. Casual radio mentions of caring for Len at home shift from heartwarming to unsettling once the player visits.
3. **Permanent Identity Ambiguity (`AUTHOR-APPROVED DIRECTION` -- Ruling 007)**: No terminal entry, holotape, medical scan, birthmark, or quest stage may ever provide absolute confirmation of whether the feral ghoul is Len.

### Decision and Consequence Matrix (`WORKING DRAFT`)

| Branch | Player Decision | Immediate Encounter Behavior | Radio Station State | Homestead Porch Light | Permanent Aftermath |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Leave Alone** | Depart or keep silent about the basement | No combat; couple remains friendly/guarded | Continues normal Daytime / *After Midnight* schedule | Remains burning | Player carries the secret behind unchanged cheerful/reflective broadcasts |
| **2. Unconsented Kill** | Kill the captive ghoul without confronting/convincing Kit | Kit and Ruby immediately turn hostile toward the player | Shuts down permanently if hosts die (or goes dark upon hostility) | Extinguished if couple falls | Hostile tragedy; no farewell broadcast |
| **3. Release the Ghoul** *(Recommended Dynamic Survival)* | Unlock/open basement confinement without resolving belief | Feral ghoul attacks Kit and Ruby; **neither Mercer is marked Essential**; player may intervene or stand back | Responds dynamically to survivor state (see 4-way survival table below) | Responds dynamically to survivor state | Permanent survival/death flags and unique survivor aftermath dialogue |
| **4. Force Kit to Accept Reality** | Confront the couple through evidence/speech checks | Kit accepts reality, puts the ghoul down himself, and ends the station | Permanent shutdown following proposed final live duet (*The Last Light*) | Extinguished after final sign-off | Somber surviving couple at silent homestead; unique post-broadcast dialogue |

### Recommended Dynamic Survival Sub-Matrix for Branch 3 (`WORKING DRAFT` -- Pending Final Author Lock)

During the Branch 3 release encounter, essential protection is stripped from both Kit and Ruby (`SetEssential 0`), allowing emergent combat resolution depending on whether and how fast the player intervenes:

| Survival Outcome | Kit State | Ruby State | Aftermath Dialogue (`WORKING DRAFT`) | Radio Station Response | Porch Light State |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **3A. Both Survive** | Alive | Alive | Shaken recognition of what happened; fractured grief depending on who killed the ghoul | Suspended or altered bereavement state (`WORKING DRAFT` choice to lock) | Extinguished (vigil broken) |
| **3B. Only Kit Survives** | Alive | Dead | Devastated, quiet solitary grief; Kit blames himself for sustaining the illusion that killed Ruby | Daytime ends; station either goes permanently dark or plays a single stripped farewell (`WORKING DRAFT`) | Extinguished |
| **3C. Only Ruby Survives** | Dead | Alive | Broken shock over losing both Kit and the creature she believed was Len | Broadcast ends permanently (transmitter unoperated) | Extinguished (or left eerily on if unmaintained -- `WORKING DRAFT` choice) |
| **3D. Both Die** | Dead | Dead | None (silent homestead interior) | Dead air / station permanently removed from active broadcast | Extinguished or abandoned static state (`WORKING DRAFT` choice) |

### Limits and Open Gates

- Exact Capital Wasteland cell coordinates remain undecided until load-order conflict inspection against installed TTW settlement and encounter mods.
- Dynamic survival rules, speech thresholds, and post-survival radio behavior remain `WORKING DRAFT` recommendations awaiting Aaron Marchant's final lock in [`../../RULINGS.md`](../../RULINGS.md).
- Do **not** merge any stage or clue from [`../../archive/fallout-quest-missing-son-investigation.md`](../../archive/fallout-quest-missing-son-investigation.md).

---

## 3. Evidence

Governing rulings and homestead planning notes live in:

- [`../../RULINGS.md`](../../RULINGS.md) (Rulings 005 and 007)
- [`../CANON.md`](../CANON.md)
- [`../homestead/README.md`](../homestead/README.md)
- [`../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
