# Night pass checkpoint

The island radio walk works. The lift is staged. The new lights, props and transport are still in development.

## Local reproduction

The repo is /home/aaron/repos/last-light-radio. Read /home/aaron/AGENTS.md where available. Keep game assets, scratch, dependencies and caches on the Games partition. At handoff root had 9.5 GB free and Games had 5.5 GB. Maintain the 1 GB floor and stop root writes near 2 GB. Do not reset the dirty tree.

Run the failing generator locally. PyFFI 2.2.3 is already in the scratch lib directory. No reinstall needed.

```bash
cd /media/aaron/FA601A4A601A0E4F/Games/TTW
cat .next_profile
grep selected_profile mo2/ModOrganizer.ini
sha256sum 'mods/Last Light - Island Lift/LastLightIsland.esp'
systemctl --user is-active last-light-radio.service
cd tmp/llr-night
export PYTHONPATH="$PWD/lib:/home/aaron/repos/last-light-radio/fallout-mod/scripts"
python3 -BWignore -c "import island_models as m; m.build(m.Path('out'))"
```

The first failure is in island_models.py at line 152 in emit('Sweep','turn'). BSShaderNoLightingProperty.shader_flags has no setter. Inspect lib/pyffi/object_models/xml/bit_struct.py at populate_attribute_values. Try shader.shader_flags.populate_attribute_values(value, data) and check the type of shader_flags_2 before assigning it. Handle the lit shader branch too. This is a proposed fix, untested. The generator only defines Sweep, Beacon and Landing so far. A partial texture output under out is not a working mesh. Check readback, animation controllers, face orientation, bounds, visibility, alpha, texture paths and missing collision in game. Decorative geometry currently has no collision.

The original print sheet is fallout-mod/art/night-sheet.png. It is a four by three grid. Two rows of eight artists then the couple, postcard, route map and listener photos. Inspect tmp/llr-night/preview.jpg. The repo .gitignore now allows the sheet. The generator and sheet are untracked. The active island builder is fallout-mod/scripts/build_island.py, backed up as tmp/llr-night/before.py. island_home.py owns six interior sound loops and NEXT 0xC35. island_prints.py packs the existing posters. Integrate new files into the build and packaging paths. Allocate fresh IDs and raise NEXT as required. Preserve the placement order and old IDs. The older check_island.py expects only two door links and is stale. tmp/llr-lift/check.py compares Lift against Strings, so adapt a copy to compare the next pass against Lift.

## Measurements and source files

Under Games/TTW, tmp/llr-dock-art/objects is the local object list. mesh.py, bounds.py and the inspected models are beside it. Include parent transforms and rigid body rotations when checking coordinates. Use the game's installed resources by reference. The tower light center is near (2319,2047,4092). The existing mast is at (3328,3072,208) with a red light at Z 2168. Avoid doubling the existing light. The provisional headland around X 2048 to 2176 and Y 3584 to 3712 has terrain vertices at Z 168. Check tree and path clearance. Low mist candidates are 0x9AE91 and 0xA4C64. TapeMachine01 is an activator, so inspect its script before reuse.

The island skiff is local 0994 at (-66,1850,20). The island lower deck is about Z 26.72. On the mainland tmp/llr-ferry/pier.py lists nearby references. Run tmp/llr-night/pier.py from its directory with the environment above. Its columns start at X -4020 in steps of 20. Values are estimated collision Z plus 1600. Point Lookout 0A002F73 has tilt on both axes. A railing crosses the first suggested western arrival near Y -6227. Investigate Y -6400 instead. This is a candidate only. Check rotation order, water Z -1700, adjacent debris, terrain, incoming and outgoing clearance and winning world/cell records. TTW also contains world 0A000802 and persistent cell 0A003E25. No boat link exists yet.

Last recording in Downloads is Last-Light-Radio-Island-Walk.mp4. The raw file is /home/aaron/2026-12-21 18-16-09.mp4. The night footage predates the lift. The station is a local systemd user service and needs +Radio Dominion 101.7 and CustomPipboyRadio.esm in the profile.

Verified SHA-256 at handoff

    7d24bec777472c963cda2835e9c08b49296eecf37e94d4a0ae36b0d8de8fef71  Last Light - Island Lift/LastLightIsland.esp
    da284300c7d01364ca35f4c5042a1ee2ef326913a65e27e75c844a47f159d9c7  fallout-mod/scripts/island_models.py
    4fa28306c791b97ed36dd38c16ee92c7abdf7b7fc42571931ec020ded57e1068  fallout-mod/art/night-sheet.png

## Completed isolated build (Stages 1-3, 2026-12-21)

The Night Pass and Point Lookout two-way skiff connector are built, audited, and staged **only** in `mods/Last Light - Island Night Pass` / `profiles/TTW-LLR-Island-Night`. `.next_profile` remains `TTW-LLR-Island-Lift`, `mods/Last Light - Island Lift` is untouched (`7d24bec7...`), `last-light-radio.service` is active, and all saves remain untouched.

### Root causes resolved
- **PyFFI shader flags (`island_models.py`):** Replaced direct assignment on `BSShaderPPLightingProperty` / `BSShaderNoLightingProperty` with `.populate_attribute_values(val, data)` (`PP`: `0x82000101, 0x1`; `glow`: `0x82000100, 0x1`; `ray`: `0x82080148, 0x0` + `NiAlphaProperty(flags=4109)`).
- **NIF endianness (`island_models.py`):** Set `data.header.endian_type = N.EndianType.ENDIANLITTLE` (PyFFI 2.2.3 defaulted to big-endian `0x00`, breaking readback with `string too long`).
- **Static boat owning cell (`build_ferry.py`):** Located `0x0E000994` dynamically inside `CELL 0x0E0008D5` (`LLRIslandExtX2Y3`, block `(-1,0)` / subblock `(-1,0)`) and flagged it `InitiallyDisabled` (`0x0800`) without modifying its payload.

### Build summary & verification
- **`island_models.py`:** `31` little-endian NIFs (`20.2.0.7 / 11 / 34`) + `3` DDS (`harbor.dds`, `harbor_n.dds`, `sweep.dds`), all UVs in `[0, 1]`, valid shader flags and referenced textures (`Sweep` 14s rot / `Beacon` 3s pulse controllers intact).
- **`island_night.py` (`0xC40+`, `home.NEXT = 0xD80`):** Rotating amber `Sweep` at `(2319, 2047, 4092)`, single pulsing red `Beacon` at `(3328, 3072, 2168)`, steady `LLRWindowSpill` (`0xC60`), outer coastal mist (`0x9AE91`/`0xA4C64`), inter-building string strands, studio covers/rack/ON AIR/RecLamp/acoustic panels/scriptless `TapeMachine01` (`0x1F534`)/cards/photos, home portrait/growth marks/medical bag/route map/postcard/3rd mug (Nell's `BOARD` intact), Len's rod in shed, north headland bench (`2112, 3685, 200.5`, `yaw=0`, `245.1u` clear of `TREE_B`) + binoculars + `Thermos` + readable `Watch log` (`0xC61`) + `HEADLAND_TRAIL`, yard life (laundry, chopping stump/hatchet/wood, rain barrels, bicycle, breakfast table), dock life (`Landing` sign facing west, `DryingNet`, fish station with `BucketSTATIC 0x127B45`, `LifeRing`, 3 `TireBumper`s, 2 `MooringRope`s, `CampGrill01`), and `8` quiet ambient `SOUN` loops (`0xC64..0xC6B`, `sound/fx/llr/night*.wav`).
- **`check_night.py`:** `673/674` Lift records byte-for-byte identical (only `LAND 0x8da` updated for headland spur), `123` added records (`0xc40..0xce4`), `TES4 HEDR` `928` entries / `next=0x0e000d80`, `12/12` strictly two-way doors, `31` NIFs + textures + `8` WAVs verified, dock boarding lane (`Y=1787..1987`) and evening chairs clear, single mast beacon.
- **`build_ferry.py` (`LLRIslandFerry.esp`, 15 masters):** Two-way persistent `DOOR` `XTEL` link `0F000802 <-> 0F000803` (`Boat03a.nif`, script-free). Point Lookout pier landing at `(-3855, -6410, -1582, yaw=90°)` (skiff at `(-3968, -6410, -1680)`, clear of railing/debris/Tobar; lantern + soft light at `(-3902, -6445, -1588.5)`). Island landing at `(72, 1850, 32, yaw=90°)` (skiff at `(-66, 1850, 20)`). `TaleOfTwoWastelands.esm` `0A000802`/`0A003E25` and Island `0E000810`/`0811`/`08D5` verified byte-for-byte identical; `0` vanilla `REFR` overrides.
- **Load order fixed in `TTW-LLR-Island-Night` only:** `CustomPipboyRadio.esm`, `LLRStudio.esp`, `LastLightIsland.esp`, `LLRKitVisit.esp`, `LLRIslandFerry.esp` (CRLF preserved).

### Pending in-game checks (when ready to test `TTW-LLR-Island-Night`)
- Boat crossing both ways (`LLRIslandFerry.esp`: waterline, lantern, plank step, zero double boat, Point Lookout quests/Tobar untouched).
- Night skyline from water and shore (beam angle/brightness, window spill, mist density, red mast beacon, string lights).
- Grounded custom props/collision/alpha/orientation (studio posters/rack/ON AIR/TapeMachine, home keepsakes, shed rod, headland bench/log, yard props, dock sign/net/bumpers/life ring).
- Ambient sound mix alongside live `last-light-radio.service` (confirm no competition with tuned station).

Verified SHA-256 (staged Night Pass)

    37243e1e792e5247aa79476352ca9452c86d847a1fe85f01b6030cea97fadc8f  mods/Last Light - Island Night Pass/LastLightIsland.esp
    267a9d7b5921baa244f3e4f314e087af5eab39ef59433c09086a2a02e2f063f5  mods/Last Light - Island Night Pass/LLRIslandFerry.esp
    cf8db5e0d3bfc6d71bc2e1ab9e6e6da0e22b56994f070f5912e425efd0626928  fallout-mod/scripts/island_models.py
    d9d47b9c0b9541a32afb0536e18dac0558163b3062187e135b82e4e3166b5fe4  fallout-mod/scripts/island_night.py
    feef32c75507695a61628eab5bf0a5a85879fd4c6929de990  fallout-mod/scripts/build_ferry.py
