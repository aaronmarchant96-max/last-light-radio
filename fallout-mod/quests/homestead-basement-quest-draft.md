# Retired basement draft

Historical only. [Len's last sighting](lens-last-sighting.md) replaces this entire draft under Ruling 047.

Rulings 020 through 022 establish Len's fate and the radio outcomes for release and confrontation. Encounter mechanics remain in draft.

## 1. Value

Ruby recognized her son's clicker. Kit recognized the silence. The player can discover what happened to Len and decide whether to confront the couple.

---

## 2. Mechanism

### Core Narrative Invariants

1. **Setup** Kit allowed Len a two-day ferry trip to trade for supplies. Ruby opposed it. Len strayed into an unfamiliar house near the docks, beyond earshot of his clicker. Ruby broke down at the end of day four. Kit spent the fourth night getting the transmitter working. Ruby made the first broadcast on the fifth morning, a plea for Len. The search timeline is open.
2. **The household secret** Kit and Ruby found a feral ghoul in an abandoned house. The ghoul had killed Len there during his detour and picked up his Morse code clicker. Ruby believed it was Len. Kit knew from the silence that it wasn't. Kit keeps quiet because caring for the ghoul makes Ruby happy again.
3. **The basement** The ghoul remains completely silent. Never play clicks, Morse messages or vocal sounds from it.
4. **The abandoned house** The player can later find Len's skeleton where the couple found the ghoul. The discovery confirms his death. How the player identifies Len and whether they can establish which ghoul killed him remain open (Ruling 021). Kit already knows the ghoul is not Len. Do not assume he knows where Len died.

### Decision and Consequence Matrix (`WORKING DRAFT`)

| Branch | Player Decision | Immediate Encounter Behavior | Radio Station State | Homestead Porch Light | Permanent Aftermath |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Leave Alone** | Depart or keep silent about the basement | No combat; couple remains friendly/guarded | Continues normal Daytime / *After Midnight* schedule | Remains burning | Player carries the secret behind unchanged cheerful/reflective broadcasts |
| **2. Unconsented Kill** | Kill the captive ghoul without confronting/convincing Kit | Kit and Ruby immediately turn hostile toward the player | Shuts down permanently if hosts die (or goes dark upon hostility) | Extinguished if couple falls | Hostile tragedy; no farewell broadcast |
| **3. Release the ghoul** | Open the basement confinement | The ghoul attacks the Mercers. Survival mechanics remain in draft. | Permanent shutdown in every outcome. Only a surviving Kit may choose one farewell. | Open | Record the survivors and whether Kit chose to say goodbye. |
| **4. Confront Kit** | Ask Kit to tell Ruby | Kit tells Ruby the truth and puts the ghoul down himself. | Broadcasting continues. No farewell. | Open | The family faces the truth together. |

### Recommended Dynamic Survival Sub-Matrix for Branch 3 (`WORKING DRAFT` -- Pending Final Author Lock)

During the Branch 3 release encounter, essential protection is stripped from both Kit and Ruby (`SetEssential 0`), allowing emergent combat resolution depending on whether and how fast the player intervenes:

| Survival Outcome | Kit State | Ruby State | Aftermath Dialogue (`WORKING DRAFT`) | Radio Station Response | Porch Light State |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **3A. Both survive** | Alive | Alive | Both face the aftermath. | Permanent shutdown. Kit may choose one farewell. | Open |
| **3B. Kit alone survives** | Alive | Dead | Kit grieves Ruby. | Permanent shutdown. Kit may choose one farewell. | Open |
| **3C. Ruby alone survives** | Dead | Alive | Ruby grieves Kit. | Permanent shutdown. No farewell. | Open |
| **3D. Neither survives** | Dead | Dead | No survivor dialogue. | Permanent shutdown. No farewell. | Open |

### Limits and Open Gates

- The exact landing site near Point Lookout awaits a load-order conflict check.
- The exact survival mechanics, dialogue checks and light behavior are open. The radio rules in Ruling 022 apply to every survival outcome.
- Do **not** merge any stage or clue from [`../../archive/fallout-quest-missing-son-investigation.md`](../../archive/fallout-quest-missing-son-investigation.md).

---

### Radio outcome checks

For release, test all four survival states. In both states where Kit survives, test accepting and declining a farewell. All six paths end in permanent silence. A chosen farewell plays once before shutdown. Reloading a save after shutdown must never replay it. For confrontation, check that regular programming continues across the next host change and a reload. No farewell should be queued.

## 3. Evidence

Governing rulings and homestead planning notes live in:

- [`../../RULINGS.md`](../../RULINGS.md) (Rulings 005 and 007)
- [`../CANON.md`](../CANON.md)
- [`../homestead/README.md`](../homestead/README.md)
- [`../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
