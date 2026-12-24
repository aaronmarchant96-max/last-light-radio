# Ruby's greenhouse

The lamps mark the growing beds from either entrance. The walking lane runs east of the roof supports. Ruby's desk gets a separate warm light.

## Implementation

Steam 22380, TTW-LLR-Mercer-Landing. The four leaning posts belong to the shared shell and its collision. The local bed centers moved to x = -128 and 268. Each bed kept its eight crop offsets. The planter half-width is 116 and the measured eastmost support edge below the clamp is about 26. The nominal gap is 126 units. The lamps use a new local mesh and steady amber light. The doors, floor, exterior, schedules and navigation records remain unchanged.

The later [navigation pass](island-nav.md) added a greenhouse mesh. After restart check both entry sightlines, walk around the posts to the work desk and inspect crop detail and lamp clamps. No live visual test yet.

## Evidence

From Games/TTW with S set to fallout-mod/scripts run the following.

    python3 -B "$S/stage_shore.py" --check
    PYTHONPATH="$S:$PWD/tmp/llr-night/lib" python3 -BWignore "$S/check_shore_meshes.py"
    python3 -B "$S/audit_release.py" . --profile TTW-LLR-Mercer-Landing

Two builds with PYTHONHASHSEED=0 matched. Installed checks passed for the plugin and mesh bounds including 672 lamp vertices. The profile audit still flags four unpaired studio voice files. Relative to tmp/shore/glass/before.esp only the header and references B77 through B9D changed. Seven records added. For rollback restore that backup as LastLightIsland.esp with the Aisles plugin timestamp and remove the new BedLamp.nif. Keep the four portable overrides.

    170578b6cee79f607c546adcb2bd78cbb125da6f7f2d1d0586daaa96ebb0e8f7  LastLightIsland.esp
    de92250bbdbb411c1b6f079227b9a4aad63475c8a264731db0a70499858408d3  meshes/llr/BedLamp.nif
