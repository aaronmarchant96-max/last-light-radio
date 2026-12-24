# More room to explore

Two sandy paths lead out from the yard to a northern headland and a wider southern shore. Walk both paths and check for obstacles and grass in game.

## December 21 build

Steam 22380 with TTW-LLR-Expanded-Test uses a copy of the Yard Test saves. The installed Last Light - Island Expanded Test/LastLightIsland.esp has SHA256 2a1d05e14d0293e27cd319a54b77bc81f372f5483a7d8b111f8a7ec0b61a7591.

From Games/TTW run PYTHONPATH=/home/aaron/repos/last-light-radio/fallout-mod/scripts python3 -B tmp/llr-expanded/measure.py to rebuild the staged plugin and coast.png. Compare with tmp/llr-yard/LastLightIsland.esp. Flood fill from grid point (18,16) over four adjacent above-water vertices counted 493 before and 972 after. Limiting change to 64 per 128 horizontal units yielded 480 and 965. Shared cell heights matched. This estimates terrain extent only. Furniture, collision and actor movement are outside the measurement.
