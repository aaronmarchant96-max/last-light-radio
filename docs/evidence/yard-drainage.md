# Rainwater and firewood

The barrels collect runoff from the generator shelter. A flat chopping block supports the usable hatchet near the split wood.

## Placement

Steam 22380, TTW-LLR-Mercer-Landing. Installed while the game was running. After restart look along the south eave, check the pipe joints and walk around the barrels. Check the hatchet after physics settles and after a reload. An existing save can retain the weapon's earlier position. Water flow is decorative.

## Evidence

Two builds with PYTHONHASHSEED=0 matched. From Games/TTW run stage_shore.py --check and check_shore_meshes.py as described in [the greenhouse checks](greenhouse-aisle.md). Both passed. The installed barrel pipe ends at local (0,38,165). Both outlets align at world Y 2245, Z 373, X 3420 and 3650. Block collision reaches world Z 254. The weapon starts flat at Z 256 with room for its collision margin.

Only the header, canopy bounds and references CC5, CC6, CC8 and CC9 changed. D97 is new. To roll back restore LastLightIsland.esp and meshes/llr/PowerBay.nif from tmp/shore/yard/before and remove meshes/llr/ChoppingBlock.nif.

    fd9aadb68cdd76f2ace116854fb6585a440b21d4553d5d9a03db874dcb030f48 meshes/llr/PowerBay.nif
    1c1461f1611a7b30590f2029bbeeea78133e0bdbd2e9f380ae039d5d4d7993f3 meshes/llr/ChoppingBlock.nif
    4d64e90a6e2ab7fe44bec0d0c6a0e81c0d336017a159a6eebafaebb097e587da LastLightIsland.esp
