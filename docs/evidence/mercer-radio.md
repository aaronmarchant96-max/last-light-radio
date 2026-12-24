# Music on the dock

Kit and Ruby can hear their own broadcast from the bench. The player can walk away or tune another station.

## Setup

Launch Steam 22380 through Mod Organizer with TTW-LLR-Mercer-Landing. Keep Last Light - Mercer Landing above Last Light - Portable Alpha. The four override files must stay together. Reapply them after rebuilding the landing mod. The existing archive is unchanged.

PortableTick samples player position every quarter second in LastLightIsland.esp cell 000008D9 with the personal radio off. The companion applies distance gain to one stream. Reference 000008FA is at 1310, 2009, 293.84. Update station.py if it moves. Gain peaks at 68 percent within 130 units and reaches zero at 820. Passive listening leaves the personal tuning flag false. There is no directional panning or wall occlusion.

## Checks

The game was open during staging. After restart check LastLightPortableState.txt for dock and three coordinates, listen at the table and bench, switch to Last Light without a restart or echo, then another station for silence from the table. Check that leaving the pier fades the sound.

From fallout-mod/portable set W to the Games drive TTW/tmp/portable/dock build directory and run python3 verify.py with the Portable Alpha mod directory as argument. Passed 189 files, 193 blocks, 5000 transitions and the simulated distance and single-stream checks. The Windows library exports set_level. Installed SHA-256 values follow.

```
37a3bb66d75637c6df29a7a5b815052d4d84ba4bdbc10dbec9fa135826a6dd73  LastLight/station.py
bda3dc8f2ba05e9ca9c80e63fdaebef2b2e69c1c215ac311b0ce2214cfffdecc  LastLight/playback.py
37d54e8eb11817c075c3642042ce25431c4ab9b8a86c086c96c0497f7cd600ab  LastLight/audio.dll
327d930af8b7a4e14cd15d3b0e4ba502bbe30cb20d3ec3ed76f3107eac4edbc4  NVSE/user_defined_functions/LastLight/PortableTick.txt
14c6183ad910bea97ac1c93d59ec1b43ea4469d066b30ce4db82e3c1460ac168  LastLightIsland.esp
```

## December 22 restart

Keep playback.py on the virtual Data path with absolute(). Resolving the path to the overlay hid station.json in Portable Alpha. After restarting Mercer Landing the companion log at 21:42:04 UTC reported 203 blocks ready. The portable tests passed again. Dock listening and the reported 46 FPS near Kit remain unverified. Use the greenhouse aisle evidence for the current island hash.
