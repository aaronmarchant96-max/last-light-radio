# Lighthouse visit on December 20, 2026

The downstairs desk is a safer starting place for the hosts. A fresh visit also lets us check the stairs without loading positions from an earlier build.

## What changed

Run the game through Mod Organizer with `--profile TTW-LLR-Studio run -e "New Vegas"`. At the main menu use `coc LLRIslandInterior`. Avoid Continue from older builds when testing. Local reference 0842 was a railing in v7 and is a flight of stairs in v8.

The session started at 16:45 before v8 was installed at 17:02. Temporarily hiding 13000844 isolated the floating ground-floor railing. It was restored before saving Llrv7beforerefresh. Its live Z was 6179.81 and yaw 12.06 degrees, compared with 6712 and zero degrees in v7. The cause of the displacement is unconfirmed. The lower rail looked aligned on a clean v8 entry.

Ruby went unconscious on fresh v8 entry. Both hosts started at Z 8686 in the plugin but were found downstairs near Z 6121 after entry. The upper deck needs a separate collision inspection. The new ground-floor placements avoid that drop.

## Reproduction and checksums

From Games/TTW run the following with an unused output directory.

```sh
python3 -B ~/repos/last-light-radio/fallout-mod/scripts/build_island.py tmp/island-check-81
sha256sum tmp/island-check-81/LastLightIsland.esp
cmp tmp/island-check-81/LastLightIsland.esp 'mods/Last Light - Island Test/LastLightIsland.esp'
```

The pre-edit rebuild matched installed v8 byte for byte. Comparing the 415335-byte files after substituting only the two 24-byte ACHR DATA fields produced identical bytes. Local 0824 starts at (1700,1920,6124) facing 100 degrees and 0825 at (2010,1880,6124) facing 285 degrees.

Verified SHA-256 values for LastLightIsland.esp under Games/TTW/backups follow.

```
63528d679f7c30fb6412f04cf7ca02cf510d1c4438efbff95acc6fc6c9ac6876  llr-island-v7-verified-20261220
b0bef156a1f63a9fa669a4d0a618fea98fe3ee44ab9ab0e2b6193115770ff758  llr-island-v8-20261220
8b9cbcf2319dd9866d08c51dbf81610e4f3b220f96e451fa087f1cd1ac7c089f  llr-island-v8.1-20261220
```

On clean v8.1 entry both hosts stood by the desk. Console getpos z returned 6124.00 for Kit and 6122.03 for Ruby. The lower railing appeared aligned from the entrance. The full climb and companion routing remain untested. Both Llrstudio81.fos and Llrstudio81.nvse were present under profiles/TTW-LLR-Studio/saves.

Aaron observed the missing floor at the top of the stairs. In fallout-mod/scripts/build_island.py inspect the upper studio block beginning at SZ = 8679. The two desks at Y 1980 straddle the tower center (1920,1968). The builder assumes Interior06 supports them and places no separate solid platform. The original Point Lookout upper markers at (1787,1803,8693) and (2087,1826,8693) are farther south. Check the outline in the editor and test footing there before choosing the booth footprint. The markers alone do not establish a safe surface.
