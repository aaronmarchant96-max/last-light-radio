# Last Light Radio - Mercer Landing (Beta 0.1)

This release packages **Mercer Landing** (lighthouse island, Kit & Ruby Mercer, skiff crossing, Pip-Boy World Map) together with the full portable **Last Light Radio (101.7 FM)** station for *Fallout: Tale of Two Wastelands*.

## Requirements

- *Fallout: New Vegas* with **Tale of Two Wastelands** and **YUPTTW**
- **Mod Organizer 2**
- **xNVSE**, **JIP LN NVSE**, and **JohnnyGuitar NVSE**
- ~**1 GB** free disk space for the station audio bank after install

Disable **Radio Dominion 101.7** if installed. `Last-Light-Mercer-0.1-island.zip` already includes `CustomPipboyRadio.esm`, and `Last-Light-Portable-0.1-runtime.zip` replaces the older station scripts.

## Install

1. *(Optional)* Verify the three archives against `SHA256SUMS`.
2. Install all three archives as separate Mod Organizer 2 mods, in this **left-pane priority order (lowest -> highest)**:
   - **Last Light Portable Bank** (`Last-Light-Portable-0.1-bank.zip`)
   - **Last Light Portable Runtime** (`Last-Light-Portable-0.1-runtime.zip`)
   - **Last Light Mercer Landing** (`Last-Light-Mercer-0.1-island.zip`)
3. Enable all three mods. Leave **Radio Dominion 101.7** disabled.
4. Set plugin order after `YUPTTW`:
   - `CustomPipboyRadio.esm`
   - `LastLightIsland.esp`
   - `LLRStudio.esp`
   - `LLRKitVisit.esp`
   - `LLRIslandFerry.esp`
   - `LLRRubyVisit.esp`
5. Start a new game or load a save made before Last Light. Travel to **Point Lookout**, walk to the pier skiff under the `MERCER LANDING / 101.7 FM` sign, and take the skiff across.
6. Open your Pip-Boy radio and tune **Last Light Radio (101.7 FM)** — and open the World Map on the island to view the custom Mercer Landing topo map.

**Priority note:** `Last Light Mercer Landing` must win file conflicts against `Last Light Portable Runtime` (dock-radio overrides).

**ESM-flag note:** `LastLightIsland.esp` carries the ESM master flag (`0x01`), so the game engine always loads it at the bottom of the ESM block ahead of regular ESPs. Keep `LLRStudio.esp`, `LLRKitVisit.esp`, `LLRIslandFerry.esp`, and `LLRRubyVisit.esp` in that exact order after it.

## First Checks

- Cross from Point Lookout to Mercer Landing by skiff and return to Point Lookout.
- Confirm the Point Lookout sky is clear of stale grass on return (`ToggleGrass` runs automatically via `FerryArrive.txt` / `InteriorFix.txt`).
- Open the Pip-Boy World Map on Mercer Landing and confirm the island map renders clearly (no black screen).
- Talk to Kit and Ruby.
- Tune Last Light, switch to another station, and tune back to Last Light.
- Save, quit completely, reload, and confirm the island and station remain active.

## Known Beta 0.1 Limits

- Len Mercer's questline and later story arcs stay outside Beta 0.1.
- The skiff uses Point Lookout's fade-to-black / fade-in transitions with a 60-minute game-clock advance via `NVSE/Plugins/scripts/ln_LastLightFerry.txt` (underlying two-way `DOOR`/`XTEL` links still work without the script). No ticket gate yet.
- Hosts path the dock, lighthouse, greenhouse, and shed, but there is no exterior yard navmesh yet between buildings.
- The greenhouse and generator shed interiors are missing light templates.
- Developed and verified on Linux / Steam Deck (Proton). The archives ship a self-contained Windows runtime (`python.exe` + `audio.dll` + `LastLight.dll`) for **native Windows PC** and **macOS Wine bottles** (CrossOver / Whisky / Porting Kit). Both native Windows and macOS Wine testing remain pending -- please report any SmartScreen/AV prompts or audio issues.
- The independent 30-minute midnight walk check remains pending.
