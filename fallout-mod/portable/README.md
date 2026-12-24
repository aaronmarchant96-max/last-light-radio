# Last Light Radio private test

Open the game and tune to Last Light Radio on the Pip-Boy. The station starts with the game and keeps its place when you tune away. You need no separate music player or background service.

## Installation

Use a separate Mod Organizer 2 profile with local saves and the working Last Light station installed. This add-on depends on the existing TTW setup, CustomPipboyRadio.esm, xNVSE, JIP LN and JohnnyGuitar. Install both archives as separate mods. Give the runtime priority over the original ln_LastLight.txt. Copy both the .fos and .nvse save files into the test profile before starting Mod Organizer. Launch New Vegas through the usual script extender setup.

The companion runs inside Windows or the game's Proton environment. It reads LastLightPortableState.txt in the game directory. The game must be able to write there. The old service reads a different file. The ten optional game tracks come from the installed game. Missing tracks drop out of rotation.

The station keeps one history per game directory and user across saves. Under %LOCALAPPDATA%/LastLightRadio look in the numbered folder for radio.log and settings.json. Volume is independent of the in-game slider. Set volume from 0 to 100 and restart the game. The default is 45. To roll back, close the game and return to the original profile.

Private alpha only. Native Windows testing and content clearance remain open. The two archives omit the base station plugin and four mixes containing commercial recordings.

## Verification

See docs/evidence/portable-radio.md in the Last Light Radio source repository for the test results and rebuild steps.
