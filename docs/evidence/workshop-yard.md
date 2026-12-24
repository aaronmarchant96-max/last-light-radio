# A clear approach to the shed

The workshop now faces the garden path. The lantern marks the entrance, with a bench and firewood on one side and supplies behind a short fence on the other.

## Next visit

Steam 22380 is queued for TTW-LLR-Workshop-Yard with copied Floor Test saves. The copied profile loads LLRStudio.esp and LastLightIsland.esp before LLRKitVisit.esp. Enter from the garden, try the door without jumping and walk back to the lighthouse. Inspect the return landing, props, lighting and path texture. The private preview archive still contains the prior layout.

## December 21 evidence

OBS 2026-12-21 16-50-27.mp4 shows the bare yard at 00:09 and the tight approach at 01:06 through 01:13. The shed center moved from (3328,1792) to (3712,1728). The exterior door moved from (3023,1779) to (3722,1423). The new return position is (3722,1228,222).

From Games/TTW run PYTHONPATH=/home/aaron/repos/last-light-radio/fallout-mod/scripts python3 -B tmp/llr-porch/check.py. The staged and installed Last Light - Island Workshop Yard plugin matched SHA-256 25985c8f2549263dec87741087ff48c1bdcd150b5dcbd125a30a7fb242e03616. All 99 terrain vertices in the new rectangle were at 208. The 13 new reference centers were at least 162 units from the path centerline. This measures origins, not collision edges. In-game verification remains open.
