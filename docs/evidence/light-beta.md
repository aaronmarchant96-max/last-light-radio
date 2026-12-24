# Light beta candidate, December 22, 2026

Private package only. No public upload.

## Build

From Games/TTW:

    export PYTHONPATH=/home/aaron/repos/last-light-radio/fallout-mod/scripts
    python3 -B "$PYTHONPATH/package_light_beta.py" \
      "mods/Last Light - Mercer Landing" \
      releases/private/light-beta-0.1

The packager reads the live Mercer Landing folder, checks plugin masters against `profiles/TTW-LLR-Mercer-Landing/plugins.txt`, writes a new island zip, and hardlinks the existing portable 0.1 archives. It refuses to overwrite an existing island zip. It stops if Games free space is under 1400 MB.

## Archives

    f7673b636f4926593af475bbe997bd07b5879cc1397f4c5e8515555fa3cba491  Last-Light-Mercer-0.1-island.zip
    2e018f8267d010fc25e167796b4970f4e56dd1ab4b66722fecc066b01b7fbe4a  Last-Light-Portable-0.1-runtime.zip
    827739f5fc467ab150a3d15a324d05053ea02513e5ba7f078dfec24376c82ced  Last-Light-Portable-0.1-bank.zip

The island zip is 32910801 bytes and 191 files. Extracted files matched the live Mercer Landing folder byte for byte. `ISLAND-SHA256SUMS` lists those 191 files.

Portable archive hashes match `releases/private/portable-0.1/SHA256SUMS`. The runtime zip has 47 files. The bank zip has 190 files. Installed Portable Alpha matched both archives, with no extra files.

## Live plugin hashes

    f5c8b76605e216987d7bf9b735f5d065a4ecd97854288c46e9bc843663fc393c  LastLightIsland.esp
    aea743d25ab53933c0047c0c8570566b19da9b693bc1f070c871e4169f1dabfe  LLRStudio.esp
    ec1e5acca251f4a760656501b78dd9733c5bbb6afd1764ad4f1a80b2579db608  LLRKitVisit.esp
    267a9d7b5921baa244f3e4f314e087af5eab39ef59433c09086a2a02e2f063f5  LLRIslandFerry.esp
    ce29438d8e3f805c1912a92215e3c6fa91ca80138037aceab971308c609ed878  LLRRubyVisit.esp
    155117a3dc2613f417d5d33383762c0d96846d2b05dfb0c9895e9ed6925e26b2  CustomPipboyRadio.esm

Mercer Landing `plugins.txt` ends with `CustomPipboyRadio.esm`, `LastLightIsland.esp`, `LLRStudio.esp`, `LLRKitVisit.esp`, `LLRIslandFerry.esp`, `LLRRubyVisit.esp`.

## Checks run for this candidate

- `build_ruby_visit.py check` validated 11 voice files and 8 topics.
- `check_ruby_handoff.py` found Kit and Ruby on the visit voice types.
- `stage_shore.py --check` exited 0. The printed hash `4d64e90a6e2ab7fe44bec0d0c6a0e81c0d336017a159a6eebafaebb097e587da` is the rebuilt shore plugin before navigation apply. The installed plugin remains `f5c8b766...`.
- `check_island_nav.py` confirmed the nav plugin added `0xdb1` and `0xdb2`.
- `check_shore_meshes.py` passed the listed shore meshes.
- Portable `verify.py` verified 189 packaged audio files, 193 available blocks, and 5000 transitions with 173 distinct blocks. The first verify run failed because `tmp/portable/audio.so` lacked `set_level`. Rebuilding that scratch library from `portable/audio.c` restored the check.

## Not run

- Clean-profile install of this candidate
- Normal skiff arrival and return
- Independent 30-minute midnight walk
- Native Windows
- In-game Last Call inventory after the remap
- Greenhouse and shed actor walks
- Publication

The game was left running on TTW-LLR-Mercer-Landing. This packaging pass did not relaunch it.

## December 22 punch-list pass

The later punch-list audit is in [beta-punch-list.md](beta-punch-list.md). The island zip still matched the live Mercer folder. Plugin order on the live profile already places `LastLightIsland.esp` before the visit and ferry plugins. `LLRStudio.esp` remains a visit master. xEdit Check for Errors reported missing light templates on the greenhouse, generator shed, and studio test cell. The island plugin is master-flagged. The live round trip still needs a restart.
