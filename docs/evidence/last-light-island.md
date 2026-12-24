# Lighthouse inspection, 2026-12-16

The existing tower provides a starting layout for the island. These measurements cover selected pieces only.

## Reproduce

Open the installed PointLookout.esm in FNVEdit. Find the named base records, follow Referenced By to each placed REFR and inspect DATA position and rotation. Match the low six hex digits because load order changes the prefix. Values below use degrees converted from stored radians. All listed placements have zero pitch and roll.

| Reference | Base after DLC04Lighthouse | X | Y | Z | Yaw |
|---|---|---:|---:|---:|---:|
| 00C1A2 | 01 | 19632 | -20624 | -80 | 345 |
| 00DD3D | LightMech01 | 19631.2676 | -20624.1855 | 3386.1584 | 350 |
| 00DD3F | Light01 | 19630.9668 | -20625.3164 | 3506.1584 | 175 |
| 010848 | Interior01 | 1920 | 1968 | 6120 | 270 |
| 010870 | SecretDoor01 | 1920 | 1968 | 6120 | 270 |
| 010849 | InteriorStairs | 1920 | 1968 | 6120 | 0 |
| 010855 | InteriorStairs | 1920 | 1968 | 6404 | 180 |

Keep interior and exterior coordinates separate. The exterior mechanism and tower belong to different cell groups. Search script source for DLC04LighthouseLightFXQuest, DLC04LighthouseLightFXTrigger01SCRIPT and DLC04LighthouseSecretDoorSCRIPT. Stage 10 and 20 calls exist. Rotation and door behavior in a new cell remain untested.

Compare ApplyEdition.txt WriteStringToFile calls with director.py read_clock() and its ValueError handler. Both tuned and off records contain four fields. A fifth fails tuple unpacking. Inspect the clip selection starting at kind = 'music' and the ffplay command before changing scheduling.

## SHA-256 from read-only inspection

- PointLookout.esm c27a7530cd80aa2adf1c1c7cd91bc45830b235ead569af0061cc41ec7fff4c7a
- director.py f6f433a19958bd05be1feb1bc9ded1319c40d066ee4b4e8a896336c3e93d959e

## First Playable Visit build (2026-12-20, isolated in `TTW-LLR-Studio`)

Built standalone `LastLightIsland.esp` (`74,045` bytes, `42` records, `0` overrides, `0` scripts, `9` validated `LAND` heightmaps, `2-way` persistent `XTEL` door link) using [build_island.py](../../fallout-mod/scripts/build_island.py) and validated with [check_island.py](../../fallout-mod/scripts/check_island.py).

- **Worldspace:** `LLRLastLightIsland` (`3×3` exterior cells around `(0,0)`, island plateau `Z=256`, seabed ring `Z=-512`, water plane `Z=0.0`, no distant LOD yet).
- **Dock:** Two `DLC04Boardwalk05` (`0x0A002F68`) pier segments with `LLRIslandDockRef` (`XMarkerHeading`) + `COCMarkerHeading` facing east (`+X`, yaw `90°`) toward the tower door.
- **Tower exterior (new `REFR`s, exact relative offsets):** `DLC04Lighthouse01` at `(2048, 2048, 506)` yaw `345°`, script-free cloned `LLRIslandLighthouseMech` at `(-0.73, -0.19, +3466.16)` yaw `350°`, `DLC04LighthouseLight01` at `(-1.03, -1.32, +3586.16)` yaw `175°`, script-free cloned `LLRIslandDoor` (`XSCL=0.98`) at `(-696.81, -190.66, -250.61)` yaw `164.3°`.
- **Interior cell:** `LLRIslandInterior` (reuses `DLC04LighthouseInterior01`, both `InteriorStairs`, `StairsEnd01`, `InteriorRails`, `InteriorSupports`, `InteriorSupportsDoor`, script-free locked placeholder `LLRIslandSecretDoor`, and persistent `LLRIslandDoor` linked bidirectionally to the exterior tower door).
- **Staged only in `TTW-LLR-Studio`** (backup at `backups/llr-island-stage-20261220/`); `TTW-LastLight-Test` and `Rule the world.esm` index `27` untouched.
- **Test in-game (after closing current game):** Launch MO2 with `--profile TTW-LLR-Studio run -e "New Vegas"`, then `coc LLRIslandDock` (or `coc LLRIslandInterior`). In-game visual/collision test pending.

```
63528d679f7c30fb6412f04cf7ca02cf510d1c4438efbff95acc6fc6c9ac6876  mods/Last Light - Island Test/LastLightIsland.esp
```

*(Collision-clear v6 + 9-flight stair v7 passes 2026-12-20, backups in `backups/llr-island-v{5,6}-20261220/`, locked verified snapshot at `backups/llr-island-v7-verified-20261220/`: exact 3D `OBND` collision audit cleared **all interior overlaps (`0` unintended hits)** across ground floor & upper studio, separated exterior pier/boat/wreck/shack/generator/fuel/mast/garden/trees, and added the **3 missing intact spiral stair + rail flights (`6688`, `7540`, `8108`)**. In-game `v7` screenshot showed `DLC04LighthouseInteriorRails` still floating visibly—ready for visual alignment in GECK. Overwrite guard added to `build_island.py` (refuses to overwrite an existing `LastLightIsland.esp` without `--force`).)*

## Handcrafted Editing Toolchain (2026-12-20, Games partition only)

All tools installed strictly on `/media/aaron/FA601A4A601A0E4F/Games/`; MO2 entries added to `TTW/mo2/ModOrganizer.ini` (backup at `backups/llr-mo2-tools-20261220/`). `GECK Extender` is enabled only in `TTW-LLR-Studio` (`TTW-LastLight-Test` untouched). `TTW-LLR-Studio/GECKCustom.ini` sets `bAllowMultipleMasterLoads=1` and `bAllowMultipleEditors=1`.

- **GECK (official Steam AppID `22480`):** `steam-library/steamapps/common/Fallout New Vegas/Geck.exe` (`f66a3625e3f65c5cf1eca1470c6e3b7a9ce1b11adcef6c0e8b04c4644fe4e8c7`)
- **GECK Extender `v0.53` (Nexus `64888`):** `TTW/downloads/Geck_Extender_0.53.zip` (`2ec2f9d83f4de57224d214f2f4648e49907538093dc2b24d12aa27824e59d698`), extracted to `TTW/mods/GECK Extender/NVSE/Plugins/ZeGaryHax.dll` (`32c6b1df170e7a1944ece50017e1df8f2365e5a6fc046206a66ecbdbc12d1b2c`). MO2 entry **`GECK (Extender)`** launches `nvse_loader.exe -editor`.
- **FNVEdit (`xEdit 4.1.5f`, GitHub official):** `TTW/downloads/xEdit.4.1.5f.7z` (`54c014da621f83f06a64fd92ddb8e32ed3082d1c65f543dc1c4e432130dced08`), trimmed lean (`126 MB`) in `TTW/tools/FNVEdit/`. MO2 entry **`FNVEdit`** launches `FNVEdit64.exe -fnv`.
- **Protected baseline:** `backups/llr-island-v7-verified-20261220/LastLightIsland.esp` (`63528d679f7c30fb6412f04cf7ca02cf510d1c4438efbff95acc6fc6c9ac6876`).
- **Disk after install:** Games partition **`7.9G` free (`96%`)**, root `/` **`13G` free (`84%`)**.

## v8 Structural Repair Pass (2026-12-20, installed in `TTW-LLR-Studio`)

Rebuilt `LastLightIsland.esp` (`415,335` bytes, `308` records, `0` overrides, `0` scripts, `49` `LAND`s, `24` `ATXT`/`VTXT` layers, `2-way` `XTEL` OK) from [build_island.py](../../fallout-mod/scripts/build_island.py) (`--force`); `v7` verified baseline left untouched, `v8` backed up at `backups/llr-island-v8-20261220/`.

```
b0bef156a1f63a9fa669a4d0a618fea98fe3ee44ab9ab0e2b6193115770ff758  mods/Last Light - Island Test/LastLightIsland.esp
```

- **Native staircase assembly:** `extract_pl_lighthouse_assembly()` pulls every structural `REFR` transform directly from `PointLookout.esm` (`0x0A00F05A`), including `9` `Stairs`, `9` `Rails`, `8` `Supports`, `1` `SupportsDoor`, `4` `Shutter`, and script-free `LLRIslandSecretDoor`. Only the 3 `Broke` pairs (`6688`, `7540`, `8108`) are swapped to intact equivalents at the raw `REFR` yaw (`0, 180, 0, 180, 0, 180, 0, 180, 0`), with `Rails` kept at native `+24 Z`.
- **NIF inspection finding:** Extracted `PointLookout - Main.bsa` NIFs (`dlc04lighthouseinterior{stairs,rails,stairsbroke,railsbroke}.nif`): intact `Stairs`/`Rails` share `root_rot = -102.8°` and matching angular sweeps (`-80°..+100°`, radii `309` / `217`); `StairsBroke`/`RailsBroke` have `root_rot = +77.2°` (exact `+180°` opposite) with identical raw vertices. Because `v7` `REFR`s already matched `PointLookout.esm` bit-for-bit, **GECK (Extender)** 3D inspection is the next step to identify the floating railing `RefID` directly in the Render Window before building `NAVM` or AI packages.
- **Exact `OBND` grounding & ground-floor layout:** Removed `CardTable01` (`0` remaining). Replaced with wooden `DeskWoodTop01Container` broadcasting desk at center `(1855, 1960, 6122)` (clear of `StairsEnd01` foot `Y<=1756`), grounded `Chair01` (`+26`), `SubSingleBed01DirtyR`/`L` (`+37`), `DLC03WoodenCrate01Tesla` (`+17`), `ToolboxContainer` (`+15`), `CoffeeKettle` (`+15`), `CoffeeMug01` (`+8`), `GraveLantern` (`+8`). Zones separated: left radio/shelves/tape/records, NE repair bench/tools/console, north storage crates, NW sleeping area, south entrance lantern + framed notice.
- **Balanced custom `LIGH` records (zero overrides):** `LLRLightCrateSoft` (`0x0E000809`, `rad=192`, `FNAM=1.30`, `-35%` vs `2.00`), `LLRLightStairWarm` (`0x0E00080A`, `rad=240`, `FNAM=1.15`, `6` placed along stair wall + entry + studio fill), `LLRLightWindowCool` (`0x0E00080B`, `rad=210`, `FNAM=0.75`, `4` pulled inward from native shutters), `LLRLightDeskTask` (`0x0E00080C`, `rad=160`, `FNAM=1.45`, ground & studio desks).
- **3D `OBND` furniture collision check:** `52` furniture/prop `REFR`s checked → **`0` solid-object overlaps** (only light bulb `DLC04RedLight01` overlaps plaque `FramedQuote01` intentionally).
