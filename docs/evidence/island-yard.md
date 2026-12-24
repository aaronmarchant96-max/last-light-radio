# Behind the lighthouse

The shed and mast now have level ground. The controls and tools sit beside the generator, leaving room to walk along the lighthouse side.

## Next visit

Launch Steam 22380 with TTW-LLR-Yard-Test. This copies the Sleep Studio profile and saves and enables Last Light - Island Yard Test instead. Walk around the shed from below, check the doorway and mast feet, then walk past the controls. Check the grass and the loose wrench after physics settles. These checks remain open.

## December 21 evidence

OBS recording 2026-12-21 16-13-38.mp4 shows exposed mast feet at 13 seconds, a console on the slope at 26 seconds and a suspended shed at 30 seconds. The new yard uses one ordinary drum in place of the toxic pile. Water radiation was not changed.

From Games/TTW run sha256sum on "mods/Last Light - Island Yard Test/LastLightIsland.esp". Installed digest 22d6ba8ca59963e3f2401c652c36cf25f97bcee4b76b9252d341af486b9f14e9.

Compare tmp/llr-sleep-studio/dock.esp and tmp/llr-yard/LastLightIsland.esp with llr_records.records using WRLD REFR LAND CELL NPC_ PACK NAVM. Four LAND records changed. The only changed reference base was 0905. Dock records and routine packages matched. Decode the center LAND VHGT as a float offset and 33 rows of 33 signed deltas, carrying each row start to the next row and multiplying by eight. All 119 vertices at X 2944 through 3712 and Y 1408 through 3456 read 208. This verifies terrain, not rendered contact.
