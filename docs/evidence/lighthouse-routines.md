# Why the hosts get stuck

There are two separate issues to test. The chairs cannot be used and several intended destinations miss floor-level navigation. The record inspection cannot establish which obstruction caused a particular collision.

## Reproduce the inspection

From Games/TTW run the [read-only inspector](../../fallout-mod/scripts/audit_lighthouse_routines.py) against the installed Studio island and local game masters.

    python3 -B /home/aaron/repos/last-light-radio/fallout-mod/scripts/audit_lighthouse_routines.py

Baseline v8.8.5, SHA-256 caef3ad0a95051a07a272fcb219db25bf2cf25d9bfb44b557877bcd9fcec0f11. No game or save writes. IDs below are local to the file being read. Samples from Fallout3.esm are the installed TTW conversion. FalloutNV.esm supplies separate New Vegas comparisons. These are file reads, not a merged winning override report. Check conflicts in xEdit before authoring. No continuous playtest has been performed for this plan.

## Results

[The home builder](../../fallout-mod/scripts/island_home.py) sets the same four package types for each actor. [The island builder](../../fallout-mod/scripts/build_island.py) assigns them in Rest, Supper, Chores, Home order with a hardcoded stride of four. Rest and Supper use Sleep and Eat. Chores and Home use the same sandbox template. In a nominal 24 hours that leaves 16 hours per actor to sandbox, including three labeled chores. A valid higher-priority package can change actual behavior. No package targets the booth. The booth copy says Kit hosts through 06:00. His current Rest begins at 05:00.

The inspector walks the interior NAVM adjacency graph from door 821 at triangle 49. All 247 triangles are connected by index. For each marker it interpolates surface height in projected triangles and accepts a vertical difference up to 40 game units. On a miss it measures horizontal distance to the nearest edge among connected triangles with all three vertices in the same height band. The tolerance is a diagnostic choice. It does not simulate engine snapping, the actor capsule, animation offsets, slope rules or dynamic collision.

| Local ID | Current purpose | Center at X, Y | Floor projection or edge distance |
|---|---|---|---|
| B30 | Kit rest | 1904, 2135 | Triangle 35 |
| B31 | Ruby rest | 1736, 2108 | Miss, 37.2 |
| B32 | Kit supper | 1821, 1832 | Miss, 84.2 |
| B33 | Ruby supper | 1893, 2068 | Miss, 25.6 |
| B34 | Kit chores | 2090, 2110 | Miss, 23.8 |
| B35 | Ruby chores | 1654, 1990 | Triangle 70 |
| B36 | Kit home | 1720, 1950 | Miss, 53.4 |
| B37 | Ruby home | 2000, 1850 | Triangle 37 |

These are area centers. A radius can still contain valid destinations. Kit's work radius is 84 while the bench origin at 2046, 1710 is roughly 402 units away. Navigation also projects through the bed and bench origins. An origin is not a collision hull. Inspect the actual entry arrows and collision before cutting any holes.

Dining 85A/85B and booth 884/885 use STAT Chair01 (15854). Beds 874/875 and stove A51 are FURN. Bench 86A and studio desks 882/883 are CONT. Inspect Chair01TableL/R (6F8C2/6F8C3), SubDiningChairDirtyTableL/R (6B556/6B557) and Chair01F (157F2) in FalloutNV.esm. Confirm available approach directions and align the seat to the table. Check [Bethesda's population tutorial](https://geckwiki.com/index.php/Bethsoft_Tutorial_NPC_population) for marker behavior.

The installed island has a clear TES4 master bit. Its builder repurposes the Point Lookout mesh, strips two door links, retains spatial data and writes one door link. See [TTW conversion guidance](https://geckwiki.com/index.php?title=TTW_Mod_Conversion_Package_and_Guidelines) and [Bethesda's navmesh tutorial](https://geckwiki.com/index.php/Bethsoft_Tutorial_Navmesh) for the risk. This is not proof of a runtime failure. Check [cell finalization](https://geckwiki.com/index.php/Finalize_Cell_NavMeshes) and [pathing tests](https://geckwiki.com/index.php?title=Pathing_Tests) after every geometry pass.

## Shipped examples to inspect side by side

| Actor | Specific observation | Application |
|---|---|---|
| Billy Creel and Maggie | MegBillyCreelReadWithMaggie9x4 and MegMaggieReadWithBilly9x4 both start at 09 for four hours. Each targets a different placed Chair01F, 06003FE7 and 06003CCB. | Match windows and assign separate usable furniture. |
| Gob | MegGobSweep21x3 targets 0606A02F, a GobSweep idle marker, for three hours from 21 with a condition. | Give work a location, action and limit. |
| Nova | MegNovaTalkBillyCreel targets 06003B5A with conditions. | One actor initiates toward a chosen partner. |
| Easy Pete and Trudy | EasyPeteChairPackage8x4 targets HotelChair01F. GSTrudyAtBarPackage8x12 targets BarKeep with a condition. | Both seated leisure and standing jobs can have exact targets. |

The Megaton conversation records demonstrate compatible branches. HELLO 06017663 tests Maggie as speaker and Billy as target, then links to MegatonTalk1. Response 06004147 reverses them and links to MegatonTalk2. Response 06017690 switches them back. All reference ConvMegaton 0600413C. This shows how the records fit together. It does not prove a particular random branch fires during reading time. Use [conversation topic rules](https://geckwiki.com/index.php?title=Conversation_Tab), [two-actor scripting](https://geckwiki.com/index.php/How_to_script_conversation_between_two_or_more_NPCs) and the [Dialogue package](https://geckwiki.com/index.php?title=Dialogue_Package). Avoid unrestricted [StartConversation](https://geckwiki.com/index.php?title=StartConversation) because the initiator can seek out the target.

## Test interpretation

Use [package selection](https://geckwiki.com/index.php/How_Are_Packages_Evaluated), [Sandbox](https://geckwiki.com/index.php?title=Sandbox_Package), [Eat](https://geckwiki.com/index.php/Eat_Package), [Sleep](https://geckwiki.com/index.php/Sleep_Package) and [Use Item At](https://geckwiki.com/index.php/Use_Item_At_Package) to check schedule and object choice. In game log GetIsCurrentPackage against candidate packages and GetCurrentAIProcedure for behavior. Keep [runtime package codes](https://geckwiki.com/index.php/GetCurrentAIPackage) separate from the raw PKDT byte in the inspector.
