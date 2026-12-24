# Lighthouse routines — Step 1 safe test room

Baseline `TTW-LLR-Studio` (`v8.8.5`) and `mods/Last Light - Island Test/` are untouched. Step 1 is staged in an isolated profile and separate mod copy so Step 1.2 (continuous `18:45–20:15` baseline watch) and Step 1.3 (ESM-flag navmesh check) can run without risking the Studio build or saves.

## Isolated test room (2026-12-21)

- **Profile:** `Games/TTW/profiles/TTW-LLR-Routines-Test/` (config files copied from `TTW-LLR-Studio`; **only** `llrroadrunner85.fos` and `llrroadrunner85.nvse` copied into `saves/`).
- **Mod copy:** `Games/TTW/mods/Last Light - Island Routines Test/` (exact copy of `Last Light - Island Test/`, keeping filenames `LastLightIsland.esp`, `LLRKitVisit.esp`, `sound/`, `textures/`, and existing FormIDs).
- **`modlist.txt` diff:** Disabled `-Last Light - Island Test` and enabled `+Last Light - Island Routines Test` right above it (CRLF preserved).
- **Load-order fix:** `TTW-LLR-Studio/{plugins,loadorder}.txt` currently list `LLRKitVisit.esp` *before* its master `LastLightIsland.esp`. `TTW-LLR-Routines-Test/{plugins,loadorder}.txt` orders `LLRStudio.esp` (`0x12`) → `LastLightIsland.esp` (`0x13`) → `LLRKitVisit.esp` (`0x14`).
- **Disk headroom:** `/` `12G` free, Games partition `6.6G` free.
- **Running process note:** `FalloutNV.exe` (PID `818335`) was left running untouched; close it before launching `TTW-LLR-Routines-Test` or `FNVEdit`.

### Baseline manifest (`backups/llr-routines-test-baseline-20261221/SHA256SUMS`)

| File | SHA-256 |
|---|---|
| `mods/Last Light - Island Test/LastLightIsland.esp` | `caef3ad0a95051a07a272fcb219db25bf2cf25d9bfb44b557877bcd9fcec0f11` |
| `mods/Last Light - Island Test/LLRKitVisit.esp` | `ec1e5acca251f4a760656501b78dd9733c5bbb6afd1764ad4f1a80b2579db608` |
| `profiles/TTW-LLR-Studio/saves/llrroadrunner85.fos` | `427c6d8265b7017d364eb8081f18a1829b61ce48cb9831f50eb562a4fe6c0531` |
| `profiles/TTW-LLR-Studio/saves/llrroadrunner85.nvse` | `802e93ae22b1e8a2fbccbbc202b5cf0f1517da3eeafe98f3d5f4d80ce5fae6a4` |

`backups/llr-routines-test-baseline-20261221/` also stores copies of `TTW-LLR-Studio/{plugins.txt,loadorder.txt,modlist.txt}`.

### Staged ESM-flagged test copy (NOT yet installed)

- **Path:** `backups/llr-routines-test-baseline-20261221/esm-test/LastLightIsland.esp`
- **SHA-256:** `0dcfef41e7e55880b1ae1831baceb1ae604fb0b2a5ab6446b034bf35d3903f5d`
- **Verified diff:** Exactly 1 byte changed (offset `8`, `TES4` header flags `0x00000000` → `0x00000001`). Masters remain the 14 `.esm`s (no `.esp` masters), so when enabled MO2 sorts `LastLightIsland.esp` to **`0x12`**, `LLRStudio.esp` to **`0x13`**, and `LLRKitVisit.esp` to **`0x14`**.

### Active NVSE fix DLL audit (`TTW-LLR-Studio`)

Active DLLs: `ZeGaryHax.dll` (`GECK Extender`), `NVTF.dll` (`10.61`), `kNVSE.dll` (`47`), `ui_organizer.dll` (`2.30`), `johnnyguitar.dll` (`5.28`), `ShowOffNVSE.dll` (`1.84`), `nvse_stewie_tweaks.dll` (`10.05`), `jip_nvse.dll` (`57.30`), `ttw_nvse.dll` (`3.3.3b`). No explicit non-ESM navmesh fix INI toggle was found in `Stewie Tweaks`, `JIP LN`, `JohnnyGuitar`, `ROOGNVSE`, or `ShowOff` configs, so Step 1.3 must be verified empirically in `FNVEdit` and in game.

## Baseline interior references (`LastLightIsland.esp`, `v8.8.5`)

Verified from `audit_lighthouse_routines.py` and direct record dump (`LLRIslandInterior` `0x0E000812`):

| Local Ref | Type | Base | Flags | Position `(X, Y, Z)` | Yaw |
|---|---|---|---|---|---:|
| `0824` | `ACHR` | `0E000803` (`LLRIslandKit`) | `0x0400` | `(1700.0, 1920.0, 6124.0)` | `100.0°` |
| `0825` | `ACHR` | `0E000804` (`LLRIslandRuby`) | `0x0400` | `(2010.0, 1880.0, 6124.0)` | `285.0°` |
| `085A` | `REFR` | `00015854` (`STAT Chair01`) | `0x0000` | `(1820.0, 1865.0, 6148.0)` | `339.0°` |
| `085B` | `REFR` | `00015854` (`STAT Chair01`) | `0x0000` | `(1890.0, 2032.0, 6148.0)` | `180.0°` |
| `086A` | `REFR` | `0005E516` (`CONT DeskWoodTop01Container`) | `0x0000` | `(2046.0, 1710.0, 6122.0)` | `90.0°` |
| `0874` | `REFR` | `0008D34D` (`FURN SubSingleBed01DirtyR`) | `0x0000` | `(1740.0, 2200.0, 6159.0)` | `0.0°` |
| `0875` | `REFR` | `0008D34C` (`FURN SubSingleBed01DirtyL`) | `0x0000` | `(1895.0, 2220.0, 6159.0)` | `0.0°` |
| `0A46` | `REFR` | `0006B54A` (`STAT SubDiningTableDirty01`) | `0x0000` | `(1855.0, 1960.0, 6122.0)` | `0.0°` |
| `0A51` | `REFR` | `0007FC0E` (`FURN CookStove`) | `0x0000` | `(1722.0, 1756.0, 6122.0)` | `230.0°` |
| `0882` | `REFR` | `0005E516` (`CONT DeskWoodTop01Container`) | `0x0000` | `(1828.0, 1810.0, 8698.0)` | `0.0°` |
| `0883` | `REFR` | `0005E516` (`CONT DeskWoodTop01Container`) | `0x0000` | `(2012.0, 1810.0, 8698.0)` | `0.0°` |
| `0884` | `REFR` | `00015854` (`STAT Chair01`) | `0x0000` | `(1828.0, 1725.0, 8724.0)` | `0.0°` |
| `0885` | `REFR` | `00015854` (`STAT Chair01`) | `0x0000` | `(2012.0, 1725.0, 8724.0)` | `0.0°` |

Current `PACK`s: `B40` `LLRKitRest` (5h, 7d), `B41` `LLRKitSupper` (19h, 1d), `B42` `LLRKitChores` (13h, 3d), `B43` `LLRKitHome` (255, 0), `B44` `LLRRubyRest` (23h, 7d), `B45` `LLRRubySupper` (19h, 1d), `B46` `LLRRubyChores` (9h, 3d), `B47` `LLRRubyHome` (255, 0).

## Candidate chair `FURN` markers (`FalloutNV.esm`, Step 2.2 prep)

| FormID | EDID | `OBND` | `MNAM` (raw) | `MODL` |
|---|---|---|---|---|
| `000157F2` | `Chair01F` | `(-18, -21, -26, 24, 66, 99)` | `0x40000004` | `Furniture\Chair01.NIF` |
| `00015854` | `Chair01` (`STAT`, current) | `(-18, -21, -26, 18, 20, 28)` | `None` | `Furniture\Chair01.NIF` |
| `0006B556` | `SubDiningChairDirtyTableL` | `(-65, -17, 0, 30, 91, 127)` | `0x40000001` | `Furniture\Suburban\SubDiningChairDirtyT.NIF` |
| `0006B557` | `SubDiningChairDirtyTableR` | `(-33, -17, 0, 61, 91, 127)` | `0x40000002` | `Furniture\Suburban\SubDiningChairDirtyT.NIF` |
| `0006F8C2` | `Chair01TableL` | `(-64, -21, -26, 31, 82, 99)` | `0x40000001` | `Furniture\Chair01.NIF` |
| `0006F8C3` | `Chair01TableR` | `(-32, -24, -26, 63, 82, 99)` | `0x40000002` | `Furniture\Chair01.NIF` |

Note: Low-nibble `MNAM` bits match entry sides (`0x01` Front, `0x02` Behind, `0x04` Right); confirm exact visual arrow direction and pivot height in GECK Render Window before locking `Chair01TableL/R` vs `SubDiningChairDirtyTableL/R`.

## Step 1.2 — Baseline `18:45–20:15` watch (`TTW-LLR-Routines-Test`, unflagged `0x13`)

After closing the running game, launch `TTW-LLR-Routines-Test` (via `.next_profile` + Steam `22380`, or MO2 `--profile TTW-LLR-Routines-Test`), load `llrroadrunner85`, and test both a fresh `coc LLRIslandInterior` and `llrroadrunner85` at normal timescale. Repeat with player by the door and beside the table, plus observe a bed exit and first stair turn.

```text
set gamehour to 18.75

; Kit (0x13000824 unflagged; 0x12000824 when ESM-flagged)
prid 13000824
GetCurrentAIProcedure
GetIsCurrentPackage 13000B40
GetIsCurrentPackage 13000B41
GetIsCurrentPackage 13000B42
GetIsCurrentPackage 13000B43
GetPos x
GetPos y
GetPos z
GetAngle z

; Ruby (0x13000825 unflagged; 0x12000825 when ESM-flagged)
prid 13000825
GetCurrentAIProcedure
GetIsCurrentPackage 13000B44
GetIsCurrentPackage 13000B45
GetIsCurrentPackage 13000B46
GetIsCurrentPackage 13000B47
GetPos x
GetPos y
GetPos z
GetAngle z
```

## Step 1.3 — ESM-flag navmesh check (only in `Last Light - Island Routines Test`)

1. Copy `backups/llr-routines-test-baseline-20261221/esm-test/LastLightIsland.esp` into `mods/Last Light - Island Routines Test/LastLightIsland.esp` (verify SHA-256 `0dcfef41...`).
2. Open `FNVEdit` in `TTW-LLR-Routines-Test`: verify load order (`LastLightIsland.esp` at `0x12`, `LLRStudio.esp` at `0x13`, `LLRKitVisit.esp` at `0x14`), check overrides and `NAVM`/`NAVI` info.
3. Launch `TTW-LLR-Routines-Test`, load `llrroadrunner85` (and fresh `coc LLRIslandInterior`), verify Kit & Ruby (`12000824`/`12000825`), Kit's visit dialogue, exit the lighthouse door, reload, and revisit.
4. To restore the unflagged baseline in the test room: copy `mods/Last Light - Island Test/LastLightIsland.esp` back into `mods/Last Light - Island Routines Test/LastLightIsland.esp`.

## Phase 1 Implementation (2026-12-21 — installed ONLY in `Last Light - Island Routines Test`)

Original Studio (`mods/Last Light - Island Test/`, `caef3ad0...`) and `LLRKitVisit.esp` (`ec1e5acc...`) remain untouched. Phase 1 backup & matching 1-byte ESM-flagged copy are saved in `backups/llr-routines-phase1-20261221/`.

- **Built plugin:** `mods/Last Light - Island Routines Test/LastLightIsland.esp` (`446,401` bytes, `517` records, `0` overrides, `0` scripts, `49` `LAND`s, `2-way` `XTEL` OK)
- **Unflagged SHA-256:** `b169866889f991369f1365391e983f177f2d3933fd77210492d84432f2ec6f4a`
- **Staged ESM-flagged SHA-256 (`backups/llr-routines-phase1-20261221/esm-test/`):** `9b25c8374a09396e4bde3b460a2a8a6cccf5020c33354a11dcb4b63b7c691c2a` (1-byte diff at offset `8`: `0x00 -> 0x01`)
- **Disk headroom:** `/` `12G` free, Games `6.5G` free.

### Verified Binary & Geometry Changes
1. **Usable persistent `FURN` chairs (zero FormID shifts):**
   - `085A` (Kit south dining seat): `Chair01TableL` (`0x0006F8C2`), `(1820, 1865, 6148)`, yaw `0°`, Persistent (`0x0400`, Group 8). Left entry opens west to `(1768, 1865)` (`Chair01.NIF` marker `[-51.9, -0.5, -26.0]`).
   - `085B` (Ruby north dining seat): `Chair01TableL` (`0x0006F8C2`), `(1890, 2046, 6148)`, yaw `180°`, Persistent (`0x0400`, Group 8). Left entry opens east to `(1942, 2046)` — opposite aisle from Kit, +14 units knee clearance north of table `Y=2004`.
   - `0884` & `0885` (upstairs studio seats): `Chair01F` (`0x000157F2`), `(1828/2012, 1725, 8724)`, yaw `0°`, Persistent (`0x0400`, Group 8).
2. **Root-cause `NAVM` fix in `island_home.navigation()`:**
   - Inspection of inherited Point Lookout `NAVM` (`0x0A011834`) revealed vertices `v[3..10]` plunged to `Z=5736..6071` directly under our closed dining area & beds (Point Lookout's secret basement ramp), causing all ground-floor dining chairs & `5/8` markers to miss `Z=6120`.
   - Flattened `v[3..10]` to `Z=6120.0` and severed the inaccessible underground north cellar edge (`tri 6 <-> tri 22`), leaving `v[11..16], v[225]` untouched so `NVGD.minZ` stays `5736.0`.
   - **Graph reach from door `0x821` tri `49`:** `240 / 247` (severed inaccessible cellar tris: `[8, 9, 10, 11, 12, 22, 230]`).
3. **All 8 routine markers (`B30..B37`) + both dining chairs on connected `Z=6120` floor (`0` misses):**
   - `B30` `(1904, 2135)` → tri `35` (`6127.6`), `B31` `(1736, 2108)` → tri `1` (`6120.0`)
   - `B32` `(1768, 1865)` → tri `7` (`6120.0`), `B33` `(1942, 2046)` → tri `71` (`6122.7`)
   - `B34` `(1985, 1710)` → tri `73` (`6120.9`, right at repair bench `086A`), `B35` `(1654, 1990)` → tri `70` (`6120.3`)
   - `B36` `(1768, 1930)` → tri `3` (`6120.0`), `B37` `(2000, 1850)` → tri `37` (`6120.7`)
   - Chairs: `085A` center & L-entry → tri `7` (`6120.0`); `085B` center → tri `2` (`6120.0`), L-entry → tri `71` (`6122.7`).
4. **Supper packages (`B41` Kit, `B45` Ruby) targeting exact chairs:**
   - Cloned `EasyPeteChairPackage8x4` (`0x0010655E`: Travel `type=6`, `WeaponsUnequipped=1`) with `PLDT = (0, chair_fid, 0)` and `PSDT = (255, 255, 0, 19, 1)`.
   - `0803` (Kit), `0804` (Ruby), and both `WEAP` records (`Last Call` `080E` + `The Road Runner`) verified byte-identical to `v8.8.5`.
5. **Rebuild-safe GECK navmesh workflow:**
   - Added [export_interior_navm.py](../../fallout-mod/scripts/export_interior_navm.py) and `interior_navm.bin` / `interior_navm.json` loader in `island_home.py` so any future GECK navmesh edits survive `build_island.py --force`.

### Remaining Checks (Interactive Game / GECK Required)
- Close running `FalloutNV.exe` (PID `831899`) and launch `TTW-LLR-Routines-Test`.
- **Supper acceptance test:** Load `llrroadrunner85`, run `set gamehour to 18.95`, verify Kit (`13000824`) walks to `085A`, Ruby (`13000825`) walks to `085B`, both holster weapons, sit facing each other across the table, stand cleanly at `20:00`, and clear cleanly if the player occupies a seat or blocks an approach.
- **Visual GECK check:** Open `LLRIslandInterior` in `GECK (Extender)` on `TTW-LLR-Routines-Test` to visually confirm `Chair01TableL` arrows, table/knee clearance, Ruby's holstered shotgun on back, finalize `NAVM` if cutting furniture footprints, and export via `export_interior_navm.py`.
- **ESM-flag test:** Swap in `backups/llr-routines-phase1-20261221/esm-test/LastLightIsland.esp`, verify in `FNVEdit` and in game (load/exit/reload/revisit) before promoting to `TTW-LLR-Studio`.
