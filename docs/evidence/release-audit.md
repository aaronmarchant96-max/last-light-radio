# What the installed build contains

The island has working door links on paper. Only the lighthouse has a walking surface for the actors. The safe next experiment is a round trip out the front door and back.

## Scope and reproduction

December 22, 2026. Read-only observations of TTW-LLR-Portable-Alpha on this machine. From the repository root run the commands below. A review status of 1 is expected for this snapshot. The script inspects the four named folders and five plugins. It does not resolve the whole virtual filesystem, archives, every record type, engine order, conflicts or identical records. It assumes our existing small plugin format and local reciprocal teleport design. Endpoint counts are specific to this version. Review changes to them.

    export T=/media/aaron/FA601A4A601A0E4F/Games/TTW
    python3 -B fallout-mod/scripts/audit_release.py "$T"
    export W="$T/tmp/portable" TMPDIR="$T/tmp/portable"
    python3 -B fallout-mod/portable/verify.py "$T/mods/Last Light - Portable Alpha"

The second command sequence requires the developer audio.so from compile.sh. Two runs with station seed 2277 verified 189 files, 193 blocks without game music and 5000 transitions with 173 distinct blocks each. Earlier runs randomized the station seed despite seeding Python globally. The corrupt history warning is deliberate. See [the live test](portable-radio.md) for archive hashes and audio observations.

## Interpretation

- Both profile files end with LLRStudio.esp, LLRKitVisit.esp, CustomPipboyRadio.esm, LLRIslandFerry.esp, LastLightIsland.esp. Compare with portable/profile.py. No proof which component wrote this order. A successful load does not establish the effective order. Get an in-engine index for each plugin using GetModIndex and compare with FNVEdit launched under the same profile. The order helper passed synthetic valid, missing child, missing master and reversed cases.
- NAVM parent is the containing cell group. The low 24 bits of its local ID are 000B1B. build_island.py freight_lift emits separate gate and call button pairs. XTEL links BC4/BC6 and BC5/BC7 share the lighthouse cell. Outside, the ferry links 802/803 in its own plugin. These checks say nothing about arrival collision or AI decisions. Start 255 is the unspecified schedule hour. PACK rows describe offers, not selected behavior.
- package_island.py is the older 13-file Floor-Test check. Compare its FILES list against the Night folder below. It does not build Night. The two portable archives contain only the portable folder. The only shared relative path among these four folders is the clock override.
- Inspect strings in CustomPipboyRadio.esm for NexusMyMusic and songs/mymusic. Inspect NVSE/Plugins/scripts/ln_LastLightFrank.txt in Radio Dominion 101.7. The dependency supplies quest signals and the station. Its Sound/songs/lastlight/night/LastLightAfterMidnight.wav alone is 202035050 bytes. Check all references and test an isolated omission before deciding whether to retain it. Do not assume redistribution rights.
- Voice counts match relative stems under Sound/Voice/plugin/voice type, ignoring case. Check reachability of the four Studio lines in xEdit. No timing, transcript or performance judgment comes from matching stems.

## Installed audit output

Plugin hashes are SHA-256. The review lines are findings to investigate.

```
Last Light - Island Night Pass 106 files 77523880 bytes
Last Light - Studio Lab 5 files 280414 bytes
Radio Dominion 101.7 12 files 202483102 bytes
Last Light - Portable Alpha 237 files 853014280 bytes
Review shared path nvse/plugins/scripts/ln_lastlight.txt
LastLightIsland.esp e00d2c6666353954129d31c4e0812adc9cd6eb2a0ab64f578f24e251d580a4c7 master False {'DOOR': 5, 'NPC_': 2, 'PACK': 15, 'CELL': 53, 'REFR': 609, 'ACHR': 2, 'NAVM': 1, 'WRLD': 1}
LLRKitRest start 7 hours 7
LLRKitSupper start 19 hours 1
LLRKitStudio00 start 0 hours 6
LLRKitStudio16 start 16 hours 2
LLRKitStudio20 start 20 hours 4
LLRKitChores start 14 hours 2
LLRKitHome start 255 hours 0
LLRRubyRest start 22 hours 7
LLRRubySupper start 19 hours 1
LLRRubyStudio06 start 6 hours 4
LLRRubyStudio11 start 11 hours 1
LLRRubyStudio14 start 14 hours 5
LLRRubyStudio21 start 21 hours 1
LLRRubyChores start 10 hours 1
LLRRubyHome start 255 hours 0
NAVM 0xe000b1b parent LLRIslandInterior
Teleport endpoints 12
LLRKitVisit.esp ec1e5acca251f4a760656501b78dd9733c5bbb6afd1764ad4f1a80b2579db608 master False {'DIAL': 11, 'INFO': 12, 'QUST': 1}
Voice pairs 16 of 16
LLRIslandFerry.esp 267a9d7b5921baa244f3e4f314e087af5eab39ef59433c09086a2a02e2f063f5 master False {'DOOR': 2, 'WRLD': 2, 'CELL': 3, 'REFR': 5}
Teleport endpoints 2
LLRStudio.esp aea743d25ab53933c0047c0c8570566b19da9b693bc1f070c871e4169f1dabfe master False {'NPC_': 2, 'CELL': 1, 'REFR': 9, 'ACHR': 2, 'DIAL': 2, 'INFO': 4, 'QUST': 1}
Voice pairs 0 of 4
CustomPipboyRadio.esm 155117a3dc2613f417d5d33383762c0d96846d2b05dfb0c9895e9ed6925e26b2 master True {'QUST': 1, 'WRLD': 1, 'CELL': 1, 'REFR': 1}
REVIEW Review non-master navmesh in LastLightIsland.esp
REVIEW plugins.txt LLRKitVisit.esp needs earlier LastLightIsland.esp
REVIEW loadorder.txt LLRKitVisit.esp needs earlier LastLightIsland.esp
REVIEW plugins.txt LLRIslandFerry.esp needs earlier LastLightIsland.esp
REVIEW loadorder.txt LLRIslandFerry.esp needs earlier LastLightIsland.esp
REVIEW Review unpaired voice files in LLRStudio.esp
```
