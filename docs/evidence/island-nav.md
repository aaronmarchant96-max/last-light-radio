# Greenhouse and shed walking paths

Kit and Ruby can now path inside Ruby's greenhouse and the generator shed. The rooms themselves are unchanged. The live game still has the previous plugin loaded, so this waits for the next restart.

## What was added

Steam 22380, TTW-LLR-Mercer-Landing. The greenhouse floor stays at Z 8. The path uses the east lane between the roof supports and the beds, then a cross aisle to Ruby's desk. Both greenhouse doors have landing triangles. The shed path stays in the center aisle from the interior landing. Existing lighthouse and dock meshes were left as they were.

This does not yet give the hosts a yard route from the lighthouse to either building. Exterior navigation is still only the dock mesh.

## Checks

From Games/TTW:

    python3 -B /home/aaron/repos/last-light-radio/fallout-mod/scripts/stage_shore.py --check
    python3 -B /home/aaron/repos/last-light-radio/fallout-mod/scripts/check_island_nav.py tmp/llr-nav/before.esp "mods/Last Light - Mercer Landing/LastLightIsland.esp"
    PYTHONPATH="/home/aaron/repos/last-light-radio/fallout-mod/scripts:$PWD/tmp/llr-night/lib" python3 -BWignore /home/aaron/repos/last-light-radio/fallout-mod/scripts/check_shore_meshes.py

Two builds with PYTHONHASHSEED=0 matched. Relative to the rain-barrel plugin, only the header, shed door B51, greenhouse doors B6F and B70, and new meshes DB1 and DB2 changed. Greenhouse furniture, beds, lamps, and floor tiles stayed byte-identical. The profile audit still flags four unpaired Studio voice files.

Installed while the game was running. After restart, enter the greenhouse by both doors, walk the east lane to the desk, then enter the shed and walk to the workbench. Actor travel on those paths is unverified until that walk.

Rollback: restore `backups/llr-nav-20261222/before.esp` as LastLightIsland.esp and keep the previous plugin timestamp.

    4d64e90a6e2ab7fe44bec0d0c6a0e81c0d336017a159a6eebafaebb097e587da  before LastLightIsland.esp
    f5c8b76605e216987d7bf9b735f5d065a4ecd97854288c46e9bc843663fc393c  LastLightIsland.esp
