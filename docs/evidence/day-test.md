# One day with Kit and Ruby

The couple now have a shared breakfast, supper and an hour at their dock chairs in a separate test build. The first thing to watch is whether Ruby can leave her booth, join Kit at seven, then follow him outside and get back upstairs at nine.

## How to run the experiment

Use TTW-LLR-Day-Test through Steam 22380 and Mod Organizer 2 with --profile TTW-LLR-Day-Test run -e "New Vegas". The test owns copies of the island and four related plugin files, including two timestamp overrides for the Studio and Radio Dominion plugins. Keep the portable runtime, original Radio Dominion and Studio assets enabled. The original Night island mod is disabled only here. This is a private test profile. No switch was queued. The profile contains a copy of llrpreradio01 and its matching companion save. Use new slots only. Also test a fresh visit because the two dock chairs changed from temporary to persistent references.

| Time | Kit | Ruby |
|---|---|---|
| 00 to 05 | Studio | Sleep |
| 05 to 06 | Studio | Home |
| 06 to 07 | Breakfast | Breakfast |
| 07 to 10 | Sleep | Studio |
| 10 to 11 | Sleep | Chores |
| 11 to 12 | Sleep | Studio |
| 12 to 14 | Sleep | Home |
| 14 to 16 | Chores | Studio |
| 16 to 18 | Studio | Studio |
| 18 to 19 | Home | Studio |
| 19 to 20 | Supper | Supper |
| 20 to 21 | Dock | Dock |
| 21 to 22 | Studio | Studio |
| 22 to 24 | Studio | Sleep |

The changes shift two physical booth starts by one hour. Radio programming is unchanged. Both actors retain their original seven-hour sleep windows and share the same bed at separate times. Meals target the dining chairs. Dock time targets the chairs beside the spool. There are no new drinking, eating or repair animations. Chores still use the existing interior markers. The stairs remain available. There is no forced elevator use.

## What counts as evidence

Inspect the game folder's nvse.log for the three Day scripts, then LLRDayTest.log for LOAD and ACT rows. The scripts request a sample every three seconds during gameplay. Use [GetCurrentFurnitureRef](https://geckwiki.com/index.php?title=GetCurrentFurnitureRef) to distinguish each chair from its neighbor and [GetCurrentAIProcedure](https://geckwiki.com/index.php?title=GetCurrentAIProcedure) for travel. [WriteStringToFile](https://geckwiki.com/index.php/WriteStringToFile) appends to the test log. Archive the log between sessions. Leave these diagnostic scripts out of public builds.

Start with 18:45 to 21:15 without waiting, steering, enabling fast time or forcing packages. Follow through the door, observe which side of each chair is used and check the return trip. Repeat with the player outside before departure. Test 05:45 to 07:15 and both sleep transitions. Finally watch a continuous 24 hours at normal timescale. At timescale 30 this is 48 minutes outside menus. Repeat after saving and fully exiting. Watch actual animations even when the log reports furniture use.

The report reads the most recent LOAD and summarizes observed furniture states. Six nearby travel samples are a review prompt. An unloaded actor, obstruction, conversation or time jump can give misleading samples. Summary coverage alone cannot prove an uninterrupted day. Check for missing intervals and inspect video. Do not infer a passed test from a missing log.

## Local verification

Run from Games/TTW. stage_day.py is for a new profile only. It refuses to replace an existing test. The dedicated generator option is build(daily=True). The default build stays identical to Night.

    S=/home/aaron/repos/last-light-radio/fallout-mod/scripts
    python3 -B "$S/test_day.py"
    python3 -B "$S/audit_release.py" . --profile TTW-LLR-Day-Test
    python3 -B "$S/report_day.py" "../steam-library/steamapps/common/Fallout New Vegas/LLRDayTest.log"

The first two checks ran on December 22, 2026. The report passed synthetic tests and read the first live samples below. The audit still returns review status for four older Studio lines without matching lip files. GECK finalization remains unverified. The saved order and timestamps match. Compare both lists again on exit.

All 835 old records remain. Changes are the master flag and next ID in the header, two actor package lists, the exterior door link, two chair persistence flags and two existing shift packages. Added D80 through D84 for the exterior mesh and four packages. The exterior mesh has 12 connected triangles with reciprocal edges and one door triangle. The landing and points 60 units west of each chair lie on it. Those points approximate entry positions. GECK collision and animation checks are outstanding. No exterior route to the garden, shed or headland is claimed. The seven teleport pairs remain reciprocal.

Original Night SHA-256 e00d2c6666353954129d31c4e0812adc9cd6eb2a0ab64f578f24e251d580a4c7

Installed test files in intended order with SHA-256 below.
    155117a3dc2613f417d5d33383762c0d96846d2b05dfb0c9895e9ed6925e26b2  CustomPipboyRadio.esm
    c5dc154ef8142a14fab410f4cb90d0b5e58c53d0e58d95f2befed36b1bea9f44  LastLightIsland.esp
    aea743d25ab53933c0047c0c8570566b19da9b693bc1f070c871e4169f1dabfe  LLRStudio.esp
    ec1e5acca251f4a760656501b78dd9733c5bbb6afd1764ad4f1a80b2579db608  LLRKitVisit.esp
    267a9d7b5921baa244f3e4f314e087af5eab39ef59433c09086a2a02e2f063f5  LLRIslandFerry.esp
    b2dc1a4ab7277f4779e2acc1abee7f56bf09e4cb06a6b874e64ec569d8873aaa  NVSE/Plugins/scripts/ln_LastLightDay.txt
    b87ea177b8468d089bbaa1ab6337063016801076d72869f6164df60ed1ab9fa2  NVSE/user_defined_functions/LastLight/DayActor.txt
    b13e691c264aa1305f5a705fda5a74c63e084153776d28f30faa821fb49007e6  NVSE/user_defined_functions/LastLight/DayTick.txt


## First live launch

Steam 22380 and Proton Experimental launched TTW-LLR-Day-Test. The copied llrpreradio01 loaded. The radio logged Ready 203 blocks. The first in-game sample at about 23:16 showed Kit seated in the studio and Ruby asleep in the shared bed. The runtime indices put the island before both dependents. These are observations after loading, without evidence of the preceding walk.

    LOAD 6.968398 island 19 studio 20 visit 21 ferry 22
    ACT 6.969434 23.2664 0 13000812 13000B4A 17 13000884 1825.3 1722.2 8698.0 3 0
    ACT 6.969434 23.2664 1 13000812 13000B44 8 13000874 1822.3 2224.2 6121.9 0 3

## First observed breakfast

Aaron saw both at the table. The day 7 log shows Kit leaving the booth at 06:00 and descending from Z 8698 through 8026, 7166 and 6291 to the dining floor. Ruby was first recorded seated around 06:15 and Kit around 06:55. Both remained seated through 06:59. Repeated identical clock samples count once. At the scheduled 07:00 change this leaves roughly five game minutes together. Check an earlier handoff for Kit before changing the broadcast schedule. A pre-breakfast travel warning for Ruby near the bed at 05:52 cleared by breakfast.

    ACT 7.260606 6.2545 1 13000812 13000D82 17 1300085B 1891.1 2046.5 6122.0 3 0
    ACT 7.288425 6.9222 0 13000812 13000D81 17 1300085A 1818.9 1864.5 6122.0 3 0
