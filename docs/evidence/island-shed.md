# Kit's generator workshop

The shed faces the lighthouse. Inside, Kit keeps a workbench, a toolbox, spare electronics and his maintenance log. The turbine stays outdoors.

## First visit

Launch Steam 22380 with TTW-LLR-Shed-Test. The profile copies the expanded island saves. Check the west entrance and return trip, daylight below the walls, workbench activation, log pickup, loose objects, lighting and motor volume. This room has no actor navigation. Outdoor routines remain future work.

## December 21 build

From Games/TTW run PYTHONPATH=/home/aaron/repos/last-light-radio/fallout-mod/scripts python3 -B tmp/llr-shed/check.py. Compare the staged plugin to mods/Last Light - Island Shed Test/LastLightIsland.esp with sha256sum. Both matched a598dfc31d3ab57ac9ff43a24d0add2384966ddd9068fe578e72791fb070788e.

The record comparison found 20 additions and one modified existing reference, 0903. Persistent doors B50 and B51 link to each other. The interior landing is (0,164,10) and the yard return is (3020,1782,218). Placement follows the local FalloutNV.esm examples in tmp/llr-shed/pairs.py. File inspection does not establish runtime alignment or usability.
