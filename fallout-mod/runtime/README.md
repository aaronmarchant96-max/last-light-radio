# Live Runtime Snapshots

Read-only backup snapshots copied on 2026-12-24 from `/media/aaron/FA601A4A601A0E4F/Games/TTW/` so every script, NVSE hook, and metadata manifest lives in version control alongside `fallout-mod/scripts/`.

- `director/` -- `RadioDominion/LastLight/` Python scheduler & tests (`director.py`, `test_director.py`, etc., after removing `Raise One High, Alberta`).
- `portable/` -- `mods/Last Light - Portable Alpha/` Python runtime (`station.py`, `rotation.py`, `playback.py`), `station.json` (`201` clips / `188` files), and NVSE scripts.
- `island-nvse/` -- `mods/Last Light - Mercer Landing/NVSE/` scripts (`ln_LastLightFerry.txt`, `FerryCross.txt`, `FerryArrive.txt`, `InteriorFix.txt`, dock `PortableTick.txt`, plus dev logger snapshots `ln_LastLightDay.txt`, `DayActor.txt`, `DayTick.txt` -- excluded from Nexus zips).

## External Binaries Intentionally Kept Out of Git

- Packaged zips (`Last-Light-Portable-0.1-bank.zip`, `-runtime.zip`, `Last-Light-Mercer-0.1-island.zip`): `/media/aaron/FA601A4A601A0E4F/Games/TTW/releases/private/light-beta-0.1/`
- Audio masters & `bank/`: `/media/aaron/FA601A4A601A0E4F/Games/TTW/RadioDominion/LastLight/` and `mods/Last Light - Portable Alpha/LastLight/bank/`
- Frozen pre-NAVI plugin `LastLightIsland.esp` (`f5c8b76605e216987d7bf9b735f5d065a4ecd97854288c46e9bc843663fc393c`) & compiled NIF/DDS mods: `mods/Last Light - Mercer Landing/`
- Rendered trailers: `/home/aaron/Videos/Last-Light-Radio-Mercer-Landing-Trailer-v6.mp4` (`v5` also preserved)
- 22 Nexus screenshots: `/home/aaron/Pictures/Last-Light-Mercer-Nexus-Pack/`
- Raw OBS captures: `/home/aaron/2026-12-*.mp4`
- BSA-extracted Pip-Boy SFX (trailer-only, never redistributed): conversation scratch `trailer/pb_sfx/`
