# Light beta punch list, December 22, 2026

The current Mercer Landing package is already staged. The remaining private-beta gate is a live console-free round trip after restart. Publication stays on hold.

## What a tester still has to see

FalloutNV was left running on TTW-LLR-Mercer-Landing. This pass did not relaunch the game and did not choose a save. At 23:11 local the same session was still writing lighthouse actor ticks on game day `8.102211`. The last `LOAD` line remained `7.989360`. The autosave remained the 21:09 pair. The Pip-Boy station played Maybe at 23:11 and then went idle.

After the next restart, the walk still needs:

- ordinary skiff arrival from Point Lookout and the return trip
- Ruby talk and nearby hellos
- Kit carrying Last Call
- dock radio audio with the personal radio off
- greenhouse and shed walking
- save, quit, reload, and return without `coc`

## Plugin masters and Studio

Live Mercer `plugins.txt` and `loadorder.txt` both end with:

    CustomPipboyRadio.esm
    LastLightIsland.esp
    LLRStudio.esp
    LLRKitVisit.esp
    LLRIslandFerry.esp
    LLRRubyVisit.esp

`LastLightIsland.esp` loads before `LLRKitVisit.esp` and `LLRIslandFerry.esp`. `LLRStudio.esp` still loads before `LLRKitVisit.esp`.

`LLRKitVisit.esp` still masters `LLRStudio.esp`. Its GREETING override keeps Studio quest `0E000801` and adds Kit visit quest `10000800`. `LLRRubyVisit.esp` keeps those two quests and adds `11000800`. Removing the Studio master without rebuilding both visit plugins would leave unresolved GREETING links. A rebuild would also change visit form IDs and voice filenames. The live plugins were left unchanged while the game was open.

The four unpaired Studio files are lab lines, not island visit lines:

    Sound/Voice/LLRStudio.esp/MaleOld01/LLRVisit_GREETING_00000805_1.ogg
    Sound/Voice/LLRStudio.esp/FemaleOld01/LLRVisit_GREETING_00000806_1.ogg
    Sound/Voice/LLRStudio.esp/MaleOld01/LLRVisit_LLRStage_00000807_1.ogg
    Sound/Voice/LLRStudio.esp/FemaleOld01/LLRVisit_LLRStage_00000808_1.ogg

Each Studio INFO uses GetIsID on `LLRLabKit` `0E000803` or `LLRLabRuby` `0E000804`. None of those four files has a LIP. The island archive ships `LLRStudio.esp` and does not ship those OGGs.

Installed hashes stayed:

    f5c8b76605e216987d7bf9b735f5d065a4ecd97854288c46e9bc843663fc393c  LastLightIsland.esp
    aea743d25ab53933c0047c0c8570566b19da9b693bc1f070c871e4169f1dabfe  LLRStudio.esp
    ec1e5acca251f4a760656501b78dd9733c5bbb6afd1764ad4f1a80b2579db608  LLRKitVisit.esp
    267a9d7b5921baa244f3e4f314e087af5eab39ef59433c09086a2a02e2f063f5  LLRIslandFerry.esp
    ce29438d8e3f805c1912a92215e3c6fa91ca80138037aceab971308c609ed878  LLRRubyVisit.esp

## Check for Errors

FNVEdit GUI was not opened over the running game. The same xEdit 4.1.5f checker ran as `xDump.exe -fnv -check` from `Games/TTW/downloads/xEdit.4.1.5f.7z`. Scratch files are in `Games/TTW/tmp/llr-xdump`.

From that folder, with a 32-bit Wine prefix:

    wine xDump.exe -fnv -check -q -d:"Z:\media\aaron\FA601A4A601A0E4F\Games\TTW\tmp\llr-xdump\Data\\" PLUGIN

Results:

- `CustomPipboyRadio.esm`: All Done, no reported errors
- `LLRKitVisit.esp`: All Done, no reported errors
- `LLRIslandFerry.esp`: All Done, no reported errors
- `LLRRubyVisit.esp`: All Done, no reported errors
- `LastLightIsland.esp`: greenhouse `0E000C34` and generator shed `0E000B6C` are missing required `LTMP` light templates
- `LLRStudio.esp`: studio test cell `0E000800` is missing required `LTMP`

The lighthouse interior `0E000812` has `LTMP`. No NAVM error was reported.

## ESM master-flag test

`LastLightIsland.esp` is master-flagged. Header flags are `0x1`. The four navmeshes are:

- `0E000B1B` in lighthouse interior `0E000812`
- `0E000D80` in dock cell `0E0008D9`
- `0E000DB1` in greenhouse `0E000C34`
- `0E000DB2` in generator shed `0E000B6C`

A one-byte unflagged copy with flags `0x0` produced the same two `LTMP` findings and no NAVM error. That is a file check. The in-game comparison still needs a load, exit, reload, and return after restart. Exterior yard navigation is still only the dock mesh.

`preview1` remains the older Floor Test archive. Its island plugin is not master-flagged.

## Package boundary

`Last-Light-Island-0.1-preview1.zip` is still the December 21 Floor Test snapshot, SHA256 `e0ca75fd273185428eacafcd7b4e173403c043a13b6e2c5299dd838f0fdae80c`. It was left in place as that earlier archive.

The current Mercer pack is already `Games/TTW/releases/private/light-beta-0.1`. The island zip still matches the live Mercer Landing folder, 191 files, SHA256 `f7673b636f4926593af475bbe997bd07b5879cc1397f4c5e8515555fa3cba491`.

Shared-file boundary in that candidate:

- the island zip supplies `CustomPipboyRadio.esm`
- the island zip does not supply `ln_LastLight.txt`
- the portable runtime supplies `NVSE/Plugins/scripts/ln_LastLight.txt` and does not supply `CustomPipboyRadio.esm`
- Radio Dominion 101.7 also supplies `CustomPipboyRadio.esm` and a different `ln_LastLight.txt`
- the beta install leaves Radio Dominion disabled

The live Mercer profile still has Radio Dominion 101.7 enabled. That is the development machine, not the beta install.

## Public Nexus items, not blocking a private beta

These were not run:

- clean install on a second machine
- native Windows test of the packaged ZIPs, including the portable radio companion

Known deferred limit: hosts still have no exterior yard navmesh from the lighthouse to the greenhouse or shed.

Permissions pass on the staged archives:

- island zip: 5 ESP, 1 ESM, dock-radio scripts, 53 meshes, 13 textures, 98 voice files, 14 ambient WAVs
- portable runtime: companion binaries and `ln_LastLight.txt`
- portable bank: 189 local audio files and `station.json`
- ten station music clips still name optional game tracks that come from the installed game
- the portable archives omit the base station plugin and four mixes containing commercial recordings
- Nexus pages already disclose AI-assisted build/code, Suno Pro music, and synthesized voices
- `music/RIGHTS.md` still asks for a file-by-file clearance before public bundling

No public upload was made.
