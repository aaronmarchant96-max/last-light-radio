# Point Lookout ferry-dock berth and harbor signpost

Visitors reach Mercer Landing through Tobar's Duchess Gambit ticket trip, then a separate pier skiff. The two-way skiff crossing worked on December 23, 2026, but the previous berth placed a 152 u two-post island gate across the tilted, splintered `DLC04Boardwalk17D` ramp (`(-3870, -6440, -1589.5)`), with duplicate warm lights and the skiff jammed partly under `17D`'s overhang.

## What changed (December 23, 2026 — flat `17E` harbor berth redesign)

1. **Moved the entire berth south off tilted `17D` (`Y > -6550.3`) onto `DLC04Boardwalk17E`'s flat west rim (`X = -3936.7`, stringer `X = -3941.0`, water `Z = -1700`):**
   - Every deck-standing prop's Z height was verified by a 5-point (4-corner + center) triangle raycast against `DLC04Boardwalk17E:3` (`spread = 0.29..1.88 u`), eliminating missing-plank gaps and floating bases.
   - Leaves **>280 u** of unobstructed main boardwalk (`X = -3885..-3580`), clears `17D`'s jagged south overhang (`Y = -6550.3`) by 38+ u on deck, and clears Nadine/Tobar scene markers (`Y = -6852 / -6886`) by 53+ u.

2. **Redesigned `FerrySign.nif` (`238,034` bytes) + `ferry.dds` (`8,388,736` bytes) in `ferry_sign.py`:**
   - Replaced the 152 u two-post billboard with a **single-post cantilevered Chesapeake harbor signpost** (`OBND = (-79, -10, 0, 8, 10, 139)`): one bolted weathered oak mooring post (`z = 0..132`, post-only Havok box `16 x 16 x 132 u` in `island_models.py`), a wrought-iron cross-arm + **overhead tension stay rod** extending west (`-X`) over the water, and a **double-sided** `68 x 42 u` 3-plank harbor sign (`SKIFF TO / MERCER / LANDING / LAST LIGHT RADIO / 101.7 FM`) with the circular `studioflag.dds` lighthouse medallion cleanly inset on BOTH `-Y` (Duchess Gambit approach) and `+Y` (Point Lookout approach) faces.
   - Layered wood grain *under* the painted cream/red lettering so strokes never cut across text, and restored `RECT['lamp'] = (1800, 1158, 2040, 1336)` against `harbor.dds`'s warm glow swatch.
   - Removed duplicate warm light `0F000809`; kept a single soft `WARM_LIGHT` (`0F000805`, `xscl = 0.40`) directly beneath the signpost's hooded bulb.

3. **Standing Placement Rule — grounded berth fittings (`0A003E25`, reusing existing `meshes/llr/` harbor assets):**
   - `0F000803` (`LLRFerryToIsland` skiff): `(-4014.0, -6680.0, -1680.0)`, yaw `0` deg -- parallel along `17E`'s straight west edge; return `XTEL` lands at `(-3890.0, -6680.0, -1637.0)`, yaw `90` deg east onto flat deck.
   - `0F000807` (`LLRFerrySign`): `(-3926.0, -6596.0, -1639.2)`, yaw `0` deg (`5-pt spread = 0.29 u`) -- post bolted on solid rim by the bow; arm hangs double-sided board west over the skiff bow.
   - `0F000805` (`WARM_LIGHT`, `xscl = 0.40`): `(-3967.0, -6596.0, -1535.2)` -- single warm pool under the signpost hood.
   - `0F000810` & `0F000811` (`LLRFerryPierCleat` -> `llr\PierCleat.nif`): `(-3928.0, -6632.0, -1642.4)` and `(-3928.0, -6752.0, -1645.0)`, yaw `90` deg -- bow and stern tie-off cleats along the timber lip.
   - `0F000812` (`LLRFerryMooringRope` -> `llr\MooringRope.nif`): `(-3902.0, -6632.0, -1642.3)`, yaw `20` deg (`5-pt spread = 0.33 u`) -- coiled line stowed neatly beside the bow cleat.
   - `0F000813` & `0F000814` (`LLRFerryTireBumper` -> `llr\TireBumper.nif`): `(-3946.0, -6642.0, -1675.3)` and `(-3946.0, -6722.0, -1671.2)`, yaw `90` deg -- rubber fenders cushioning the skiff hull against `17E`'s stringer beam (`X = -3941.0`) with rope loops resting flush on the deck lip (`X = -3932`).
   - `0F000815` (`LLRFerryBaitChest` -> `llr\BaitChest.nif`): `(-3902.0, -6776.0, -1645.0)`, yaw `90` deg (`5-pt spread = 1.88 u`) -- Kit's stern crossing chest, holding `0F000804` (`GraveLantern`) flush on its flat `Z = 27.0` lid at `(-3902.0, -6772.0, -1618.0)`.

`LLRIslandFerry.esp` remains script-free, touches zero vanilla Point Lookout `REFR`s, keeps `TaleOfTwoWastelands.esm` (`0A000802`/`0A003E25`) and `LastLightIsland.esp` (`0E000810`/`0E000811`/`0E0008D5`) byte-exact, and disables only static `0E000994`. `LastLightIsland.esp` was not modified.

## Reproduction & Verified Checksums

From `Games/TTW`:

```sh
export PYTHONHASHSEED=0
export PYTHONPATH="/media/aaron/FA601A4A601A0E4F/Games/TTW/tmp/llr-night/lib:$HOME/repos/last-light-radio/fallout-mod/scripts"
python3 -B "$HOME/repos/last-light-radio/fallout-mod/scripts/ferry_sign.py" /tmp/ferry-v2
python3 -B "$HOME/repos/last-light-radio/fallout-mod/scripts/build_ferry.py" /tmp/ferry-v2
sha256sum /tmp/ferry-v2/LLRIslandFerry.esp /tmp/ferry-v2/meshes/llr/FerrySign.nif /tmp/ferry-v2/textures/llr/ferry.dds
```

Installed into `Games/TTW/mods/Last Light - Mercer Landing/` on December 23, 2026 (two deterministic builds matched; Save 41 load order restored in `TTW-LLR-Mercer-Landing/{plugins,loadorder}.txt`):

- `LLRIslandFerry.esp` SHA-256 `e31966d6cf2519d00202886f2526d0935b29960afc334f43af966c99da8de963` (`3,378` bytes)
- `meshes/llr/FerrySign.nif` SHA-256 `fdcebbf045911ad08e1513b1f51e7556cb7f31a6036766e6e6cfa3db16480b1d` (`238,034` bytes)
- `textures/llr/ferry.dds` SHA-256 `445f514dedfc884e53f04d5b8df9bc7ffa371c9b30cc166f8ceed69749fc6dba` (`8,388,736` bytes)
- `LastLightIsland.esp` SHA-256 `f5c8b76605e216987d7bf9b735f5d065a4ecd97854288c46e9bc843663fc393c` (untouched pre-NAVI build)

Rollback copies remain in `Games/TTW/backups/llr-ferry-signs-20261223/`. Launched under `TTW-LLR-Mercer-Landing` via Steam 22380 on December 23, 2026 at 09:20 CST (`FalloutNV.exe` PID `1355101`); Aaron inspected the redesigned `17E` berth in game at 09:25 CST and confirmed it looks great.
