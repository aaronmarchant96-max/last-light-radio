# Lighthouse studio landing

The spiral needs an open path to the upper room. The studio now occupies the southern landing so people can reach the desks without crossing the open shaft.

## How the floor works

The GECK Extender 0.53 overhead view of LLRIslandInterior showed the grate on the south side and the equipment over the northern flight. The Point Lookout StairsEnd02 collision surface reaches local Z 317 above 8380. The new surface at 8698 clears it by one unit. FacRmFloor01 (00018EE1) has a 256 by 256 collision plane. At quarter scale the five rows use 8, 10, 12, 12 and 14 tiles, centered at X 1920. The north edge stops at Y 1868. The builder places these after the previous reference range to preserve existing numbers.

GECK also displayed duplicate exterior names after removing punctuation and minus signs. The builder encodes both grid axes as nonnegative indices. The dock and interior commands are unchanged.

## Reproduction

From Games/TTW run the following with an unused output directory. The pre-edit builder and plugin are in backups/llr-deck-82. GECK was used for inspection. The builder writes the actual edits.

```sh
export PYTHONPATH="$HOME/repos/last-light-radio/fallout-mod/scripts"
python3 -B "$PYTHONPATH/build_island.py" tmp/check-landing
python3 -B backups/llr-deck-82/verify.py backups/llr-deck-82/LastLightIsland.esp tmp/check-landing/LastLightIsland.esp
sha256sum tmp/check-landing/LastLightIsland.esp
```

The record comparison included the header and counted 309 before and 365 after. All original reference numbers and base links survived. The 56 additional records are floor tiles. Studio save llrbeforedeck predates the edit.

The installed v8.2 plugin matched a second build in backups/llr-island-v8.2-20261220. SHA-256 was 347ddc1b746eeda17db82a5ad9d9ecea3276769ad10f0dd1f872701a6f5f41ad. Launch with --profile TTW-LLR-Studio run -e "New Vegas" and use coc LLRIslandInterior from the menu. On a fresh load, placing the player at (1920,1700,8710) left them standing on the landing. Movement across the desk area to the stair opening was visible. No full ascent or host path test was made. Check the wooden shelf orientation at the west end. Kit and Ruby still start downstairs.

## December 20 clearance pass

The upper landing needs a clear approach from the spiral. In v8.2, hiding the console, kettle, sign and red light exposed a frame with no door or destination. The Studio save llrbeforeclearance was made before that test.

Version 8.3 uses the original small metal door model as a fixed panel at (1921,1555,8694), yaw 270 and scale 0.91. It has no teleport. The console and tape machine stand to either side. The wooden shelf, its two records, floor radio, kettle, red light and plaque are retired upstairs. Their IDs stay unused.

To check the release from Games/TTW, run the following.

```sh
(cd backups/llr-island-v8.3-20261220 && sha256sum -c SHA256SUMS)
cmp backups/llr-island-v8.3-20261220/LastLightIsland.esp 'mods/Last Light - Island Test/LastLightIsland.esp'
```

The plugin SHA-256 is 281300b375e48f60e9c1ee05005dc7585c777c33838efa07594d0084c609fe59. Comparing parsed records with v8.2 showed only the header and local references 0889 and 088A changed among surviving records. The new records are 080D and 0A38. Removed records are 088B, 088C, 088E, 088F, 089A, 089C and 089F.

The live upper room showed the metal panel seated in the frame, equipment on either side and the wooden shelf gone. Studio contains both llrlanding83.fos and llrlanding83.nvse. The full staircase was not traversed in this check.

## Upper door clearance

The upstairs tape machine crowded the rear panel. Disabling reference 1300088A in Studio cleared the opening. Both llrlanding831 save files were verified. Version 8.3.1 omits local reference 088A and reserves its number. All remaining parsed records except the header data matched v8.3. The installed plugin matched the backup byte for byte. The live test used the console before replacing the file.

From Games/TTW run `(cd backups/llr-island-v8.3.1-20261220 && sha256sum -c SHA256SUMS)`. Plugin SHA-256 is 199548f8b145cd2042893861f14dad7ddc1f2879f3d2d14b646a50783aaae9ed.
