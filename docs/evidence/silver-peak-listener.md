# Silver Peak listener test

The first listener scene is available as a separate mod enabled only in TTW-LastLight-Test. Its files passed local checks. Placement, sound and pickup still need a game test.

## Test in the game

TTW-LastLight-Test has its own copies of the Point Lookout autosave and companion file. Leave the main profile alone. To avoid spoilers, defer this test until after the first Mojave visit or use a separate tester. In the test profile only, load the copied save and use the console command below.

```text
coc SLSilverPeakMineShackINT
```

Check the table with two bottles and the star cap. Confirm the paper is reachable, opens the intended text and stays collected on reentry. The radio should play at the table with the Pip-Boy off and fade with distance. Listen across the loop boundary. Test the Pip-Boy separately for overlap and leave the cell to check the sound stops. Remove the test profile or disable both entries and return to the pre-test save.

## Construction and evidence

The profile's active overrides examined for cell 0015737E matched the base cell data. The plugin repeats that cell unchanged to group three new temporary references. No existing reference is replaced. The table is 001575F1. Nearby bottles and cap set the surface estimate. Positions are inferred from records, not verified in a rendered scene.

The builder uses the vanilla paper model from 001629CA, radio mesh from 00101F43 and sound settings from 00092C56. The game supports [placed sound emitters](https://geckwiki.com/index.php/Sound). The isolated mono mix uses Mercers clips 58, 38, 53, 62, 55, 47 and KitDay/kit31.wav. It runs 60.15 seconds at 22050 Hz, -24.2 LUFS and -4.9 dB true peak.

Run from Games/TTW. Supply a new output directory for each build. The builder refuses to overwrite one. Two local builds matched byte for byte.

```bash
scripts="$HOME/repos/last-light-radio/fallout-mod/scripts"
python3 -B "$scripts/build_listener.py" ../tmp/listener-rebuild
python3 -B "$scripts/check_listener.py" ../tmp/listener-rebuild
cd 'mods/Last Light - The People Listening'
sha256sum LastLightListeners.esp Sound/fx/LastLight/SilverPeak.wav
```

```text
202253b4739de8cf9e72a22308916afee300d1470c3424c59fb426eaefb2a968  LastLightListeners.esp
c66d6695f477bb00d9e45375ee5142f20c831c4cfacfd8f033e50d97db624228  Sound/fx/LastLight/SilverPeak.wav
```
