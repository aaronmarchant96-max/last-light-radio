# Finding the boat at night

A lantern marks the lower landing. The rowboat is scenery until the crossing is implemented. Check the ramp on foot in both directions before building the route.

## Boarding test

Steam 22380 with TTW-LLR-Boarding-Test uses copied Workshop Yard saves. Look along the plank edges and check for a step, sideways tilt or collision snag. The next route follows [Ruling 075](../../RULINGS.md#ruling-075---last-light-island-skiff-transportation).

## Local measurements

From Games/TTW use backups/llr-interior-review-20261221/geom.py on boat03a.nif and dlc04boardwalk05.nif. The hull reaches 60 units east of its origin and the scaled boardwalk reaches 92.16 units west of X 98. Shifting the boat from X -53 to -66 changes the projected separation from -1.16 to 11.84. Lower deck height is 23 + 11 times 0.36. These are mesh estimates. Confirm in game.

The first Boarding Test build matched tmp/llr-boarding/LastLightIsland.esp SHA-256 2c2ff93075089770076b23be3ece8af3151a64e651debc0a47b11c87ad37faac. Compared with tmp/llr-porch, only exterior references 0994 and 09A3 through 09A5 changed or were added.

Run PYTHONPATH=/home/aaron/repos/last-light-radio/fallout-mod/scripts python3 -B tmp/llr-ferry/pier.py to list nearby Point Lookout references. Inspect the west edge of 0A002F73 near (-3940,-6227) first. Rock 0A006473 is east. Tobar's markers and the steamboat are farther south. This survey reads PointLookout.esm alone. Confirm water depth, railings and winning overrides before placing anything.

## Daylight pass

The December 21 OBS clip 16-59-07 shows the sideways buoys and flooded skiff at 00:16 through 00:20 and a return up the ramp at 00:31 through 00:35. Check the skiff waterline, the two upright channel markers and both upper lanterns after relaunch.

In Games/TTW compare tmp/llr-boarding/channel.esp with the first build using llr_records.records and tags WRLD REFR. Changed references are 08D7, 08D8, 0994 and 08FB. The south light pair adds 09A6 and 09A7. Ramp 0993 matched. The installed channel build SHA-256 is 20fce1e88c2cb229d03e9a29d81e1c1f4025c2d06da9d068cbca60626cd49dda. PointLookout.esm has nine placements of 0A002BFF. The island uses that model at scale 0.55 and Z -20. Boat03a collision extends down 27 units from the new Z 20 origin. Actual visible water inside the hull needs inspection.

## Evening seats

On the left walking from the lighthouse, two lawn chairs overlook the channel. The shared crate holds two beers, crisps, a lantern, a pencil and the First Star scorecard. Try both seats at dusk, inspect the loose items after physics settles and walk the boarding lane. Kit and Ruby have no outdoor schedule yet.

From Games/TTW run PYTHONPATH=/home/aaron/repos/last-light-radio/fallout-mod/scripts python3 -B tmp/llr-boarding/evening.py. The comparison with channel.esp found ten added references 09A8 through 09B1 and note 0BB8. Existing inspected records matched. The installed Boarding Test plugin matched evening.esp byte for byte, SHA-256 0880b7c159700e4654c78fa12c2560cbb2eb4d16636267e8a53f128534df2710.
