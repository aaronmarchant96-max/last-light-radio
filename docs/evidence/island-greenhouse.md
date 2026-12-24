# Ruby's greenhouse

Walk south from the garden to find Ruby's seed book and four beds of maize, peppers, beans and Xander root. The far door leads toward the shore.

## First visit

Launch Steam 22380 with TTW-LLR-Greenhouse-Test. This copies the shed profile and saves. Try both doors in both directions, inspect the floor and planting heights, pick a crop from each bed and read the book. The new room has no navigation for visiting actors. Lighting, harvest behavior and door alignment still need in-game checks.

## December 21 build

From Games/TTW run PYTHONPATH=/home/aaron/repos/last-light-radio/fallout-mod/scripts python3 -B tmp/llr-greenhouse/check.py. Compare the result with sha256sum 'mods/Last Light - Island Greenhouse Test/LastLightIsland.esp'. Both matched b4fdfaed52c5abac19efc977c6b4421f0f222376bd3bb4caf8e82d5600358d51.

The comparison against tmp/llr-shed added 51 records. Doors B6D and B6E link to B6F and B70 and back. Ground samples at X 1280 to 2048 and Y -512 to 1024 read 144 on both sides of the cell boundary. Door offsets and planter positions follow the local FalloutNV.esm examples around 12AEC7. The original greenhouse uses an exterior world. This version uses a separate interior room.

## Floor and door corrections

Aaron found no floor and undersized doors. TTW-LLR-Floor-Test is queued with a copy of the greenhouse saves. Start outside the greenhouse and try both entrances, walk the perimeter and check the shed doorway. An existing save inside the old room may resume below the floor.

From Games/TTW run PYTHONPATH=/home/aaron/repos/last-light-radio/fallout-mod/scripts python3 -B tmp/llr-floor/check.py. The installed Last Light - Island Floor Test plugin matched 14ee0c884125f44a57bbf23e0bbe17156030eec5fa6cde970a228ea28adf28d5. The 24 floor references cover 1024 by 1536 units at Z 8. Both greenhouse shells and four doors use scale 1.125. Both shed doors and shells use scale 1. The exterior greenhouse center moved south 256 units. Collision and perceived size remain unconfirmed in game.
