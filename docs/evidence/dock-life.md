# Dock playtest

The Mercers have a place to share a beer beside the water. The opposite side has a fishing bench and radio, leaving the middle open for boarding.

## Placement checks

The first dock test used TTW-LLR-Dock-Life. It copies TTW-LLR-Boarding-Test and switches the island mod to Last Light - Island Dock Life. Use the copied llrdockbeforechairs01 save to check the ramp in both directions, sit and stand at each seat, and inspect the reel, tabletop and lights after physics settles. These checks remain pending.

The local audit reads placed references and uses mesh bounds with approximations for chairs, rod, bench feet and small props. It excludes light sources and the hanging strand. It checks 21 objects against deck edges, supports and each other. The support tolerance is -0.55 to +1 game unit. No overlap or height flags remained. The clear interval runs from 1787.24 to 1987.18 along Y. The nearest other checked object to any of the five seat entry points was 37.9 units away. These measurements do not test animation paths or physics.

## Local reproduction

Run from Games/TTW/tmp/llr-dock-art on the Games drive with the installed meshes and local audit scripts.

```bash
export PYTHONPATH=/home/aaron/repos/last-light-radio/fallout-mod/scripts
python3 -B build.py
python3 -B audit.py
sha256sum '../../mods/Last Light - Island Dock Life/LastLightIsland.esp'
```

Built and staged SHA-256 was 648131688bad0f4b7c211c966ffc04909a241ce86c1c19da85609af82f770d6f. The build comparison retained all scanned record IDs and found changes only to placed references among the types scanned.

## Island lights

The shed bench now faces the shore. Strings mark the greenhouse entrance, shed yard and mast path. The next launch uses TTW-LLR-Island-Strings, copied from Dock Life.

The lantern mesh translates its lowest vertex from -8.713 to -0.014. The four placements now use the entrance floor, desk, crate and visible spool top directly. Verify contacts and lighting in game.

Run lights.py then lights_audit.py with the environment above. The comparison found five edited references and twelve additions. The bench yaw is 180 degrees. All four terrain samples under each new post matched the intended height, 144 at the greenhouse and 208 elsewhere. The dock audit reported no overlaps or height flags. The staged Island Strings plugin SHA-256 was 97b89c2309590c5313c13d72a01e7ae4be539cc56e404480c428c9e675c53e91.

## Listener board

Nell's letter and drawing now share the wall with a pinned coastal chart. Check the view below the stairs in the queued Island Strings profile. The board stays centered at its original position and scales from 1.22 to 1.10.

Run board.py in the same local environment against the previous Island Strings build, then run island_prints.print_run with a temporary output directory. The board was the only changed reference in the comparison. The 940 by 1216 crop at (1108, 0) in the 2048 square texture matched the resized source pixel for pixel. Other print textures and the normal map matched the previous files. The earlier plugin digest above is superseded.

Installed SHA-256 values

    3eddc4156c00eb86832156aa816fa73933cb72e7ca5d08919a08c4425f3091fa  LastLightIsland.esp
    7f6760087eb57aa9cf4fc334db7e1d0f98dda0e9ddaf0c722d9a5862804a877f  print4.dds

## Launch checkpoint

December 21, 2026. Dock Life remains the last selected profile. Island Strings is queued for the next Steam 22380 launch. The installed plugin and texture matched both listener board hashes above. The new build has not been verified in game.

From the Games/TTW directory, verify the queue before launch. The launcher consumes the queue once.

```bash
cat .next_profile
grep selected_profile mo2/ModOrganizer.ini
grep -Fx '+Last Light - Island Strings' <(tr -d '\r' < profiles/TTW-LLR-Island-Strings/modlist.txt)
cd 'mods/Last Light - Island Strings'
sha256sum LastLightIsland.esp textures/llr/print4.dds
```

Expected queue is TTW-LLR-Island-Strings. Before launch the selected profile was TTW-LLR-Dock-Life. After launch check for TTW-LLR-Island-Strings in ModOrganizer.ini.

## Screenshot session

Island Strings launched through Steam. Nine private screenshots and a preview are in ~/Pictures/Last-Light-Island-Strings. Review the dark board and greenhouse views before selecting public images.

The capture session used the console to change viewpoint and time, then restored collision, menus and field of view and reloaded the lighthouse autosave. The saved files matched the backup under Games/TTW/tmp/llr-shots/backup/saves. A 1568 by 882 crop removes the frame counter from the 1600 by 900 captures. Verify with unzip -t ~/Pictures/Last-Light-Island-Strings.zip.

Archive SHA-256
    b4c20c1ceb3906cefd150cc54a607a375469bbc9852897c7dbd5950d57a286b4  /home/aaron/Pictures/Last-Light-Island-Strings.zip

## Island radio walk

The lighthouse and scheduled broadcasts now run together in TTW-LLR-Island-Radio. This private test still depends on the local playback service. Resume gameplay after switching windows so the game can send the clock again.

Steam 22380 opened the cloned Island Strings profile with Radio Dominion 101.7 enabled and CustomPipboyRadio.esm after YUPTTW.esm. The save llrpreradio01 is upstairs by Kit. On December 21 the Pip-Boy showed Last Light Radio. The tuning file changed from off to 0 at game hour 23.273481. At 18:13:23 local time the service logged Duck, Cover & Fight! Both Fallout and ffplay were unmuted on sink 52 with OBS monitoring that output. Switching away stopped the heartbeat at 18:13:36. Recorded audio and the midnight transition remain unverified.

From Games/TTW check the active profile and playback with the game running.

```bash
grep selected_profile mo2/ModOrganizer.ini
cat '../steam-library/steamapps/common/Fallout New Vegas/LastLightState.txt'
journalctl --user -u last-light-radio -n 5
pactl list short sink-inputs
sha256sum 'mods/Radio Dominion 101.7/CustomPipboyRadio.esm' 'mods/Last Light - Island Strings/LastLightIsland.esp'
```

    155117a3dc2613f417d5d33383762c0d96846d2b05dfb0c9895e9ed6925e26b2  CustomPipboyRadio.esm
    3eddc4156c00eb86832156aa816fa73933cb72e7ca5d08919a08c4425f3091fa  LastLightIsland.esp

## Night walk footage

The recording shows Last Light selected on the Pip-Boy, Kit speaking in the booth, a walk outside and the night broadcast. The source is Aaron's 2026-12-21 18-16-09.mp4. The trip down the stairs takes roughly 30 seconds, from about 00:26 to 00:56. A small freight lift with a call switch at each landing is a proposal only. Keep the stairs available.

Local edit files are under Games/TTW/tmp/llr-walk. The render.sh script uses film.filter and the coast screenshot in Pictures for the opening. It crops the desktop, edits a skipped line and the stair descent, and retimes short portions around the load and console overlays. Audio comes from the OBS mix with two crossfades and 5.5 dB gain. This edited walkthrough does not count as the independent uninterrupted station test.

Verified a full decode of the 119.2 second 1280 by 720 export and compared the Downloads copy byte for byte. SHA-256 follows.

    a7409560a8fb2d2b32472a00b88e252085b2727567703b6f6d8a8a4c8ab2a630  /home/aaron/Downloads/Last-Light-Radio-Island-Walk.mp4

## Freight lift

The next playtest adds a shortcut between the entrance and the studio. Use the gate or its button. The stairs remain open. Travel uses a direct floor change without an animated cab.

Steam 22380 has TTW-LLR-Island-Lift queued once. It copies Island Radio, keeps the radio and conversation plugins, and enables Last Light - Island Lift in place of Island Strings. No changes to the running profile. Load llrpreradio01 upstairs. Test the gate down and button up, then the button down and gate up. Check the view, clearance, radio, stairs and return to the pier. In-game tests are pending.

Run from Games/TTW with the locally installed masters and build scripts.

```bash
export PYTHONPATH=/home/aaron/repos/last-light-radio/fallout-mod/scripts
python3 -B tmp/llr-lift/check.py
sha256sum 'mods/Last Light - Island Lift/LastLightIsland.esp'
(cd tmp/llr-dock-art && PYTHONPATH=. python3 -B ../llr-lift/probe.py)
```

Four new door definitions and four persistent references use local IDs BC0 through BC7. The comparison found 666 unchanged prior records excluding the plugin header. Both paired links land at (1920,1640,8702) upstairs or (1995,1460,6126) downstairs. The entrance wall sample at the gate center was X 2092.1. The studio deck surface is Z 8698.

Installed SHA-256

    7d24bec777472c963cda2835e9c08b49296eecf37e94d4a0ae36b0d8de8fef71
