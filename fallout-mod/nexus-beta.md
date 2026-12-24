# Last Light Radio - Mercer Landing (101.7 FM)

*101.7 FM out of Point Lookout: Ruby by day, Kit after midnight, 26 original songs, a 3-part mystery serial, and the lighthouse island they broadcast from. For TTW.*

By **Aaron Marchant** | Beta 0.1

Len Mercer was supposed to be home in two days.

On the fourth night, Kit got the old lighthouse transmitter working. On the fifth morning, Ruby sat down at the microphone and asked if anyone had seen their son.

The letters started coming in. People wanted to know if the Mercers could help find somebody else. That's why the transmitter is still on.

**Tune in from the start.** Last Light Radio plays on your Pip-Boy **everywhere** -- the Capital Wasteland, the Mojave, Point Lookout, and DLCs -- from minute one. You do not need to reach the island first. *(The "SIGNAL: WEAK" label on the logo is just flavor.)*

> **Beta 0.1 -- known issues before installing:** Len Mercer's questline is not included yet, the greenhouse and generator shed interiors are dark, hosts may not path cleanly across the open yard, there is no skiff ticket gate yet, and the mod was **built/tested on Linux Proton** (native Windows and macOS Wine bottles are untested; ships self-contained Windows binaries). See [Known Beta 0.1 Limits & Platform Notes](#known-beta-01-limits--platform-notes) below.

## What You're Listening To

- **Ruby by day, Kit after midnight:** A 24-hour station with a late-night core, hosted by two people with a reason to keep the light on.
- **108 Kit and Ruby banters:** The hosts do not loop every ten minutes.
- **26 original songs:** 25 tracks in regular rotation plus Ruby's live special *Mama Gave Me a Name*, alongside 10 vanilla FO3/FNV classics *(from your own game files)*, with host-introduced and clean cuts.
- ***Wasteland Curiosities: The Theta Signal*:** A 3-part late-night mystery serial hosted by Kit Mercer.
- **Nearly 4 hours before the station repeats:** Plus in-world ads, station IDs, listener letters, features, and wasteland news.

## Come by Around Supper

When you do make it to **Point Lookout**, look for the skiff tied under the `MERCER LANDING / 101.7 FM` sign on the pier.

Kit and Ruby sit down to eat at seven. If you get there early, take the spiral stairs up to the booth. Look through the listener mail, find Len's growth chart by the sink, check Nell's coverage map, and see how far the signal has travelled.

Then head out onto the pier under the string lights.

> First one to spot a star gets the last cold beer.
>
> Ruby   14  
> Kit    11

Kit disputes the score.

## Living at the Lighthouse

- **Safe storage:** Every container on the island is non-respawning (refrigerator, dressers, desks, toolboxes, and crates across the lighthouse, greenhouse, and generator shed).
- **Beds & clean water:** Two unowned beds in the living quarters *(shared with Kit and Ruby on their schedules)* and a purified drinking-water sink in the kitchen.
- **Crafting:** A workbench inside the generator shed.
- **Harvestable crops:** 32 pickable plants inside Ruby's greenhouse (8 maize, 8 pinto beans, 8 jalapeno, and 8 Xander root).
- **World map & travel:** Includes a custom Pip-Boy world map for Mercer Landing and a fade-to-black skiff crossing back and forth to Point Lookout.

## Install (3 Steps)

Requires *Fallout: New Vegas* with **Tale of Two Wastelands**, **YUPTTW**, **Mod Organizer 2**, **xNVSE**, **JIP LN NVSE**, and **JohnnyGuitar NVSE** (~1 GB free). Disable **Radio Dominion 101.7** if installed.

1. **Install all three archives** as separate MO2 mods in this top-to-bottom left-pane order:
   1. `Last Light Portable Bank` *(top / lower priority)*
   2. `Last Light Portable Runtime`
   3. `Last Light Mercer Landing` *(bottom / higher priority)*
   *Place Mercer Landing below Runtime in MO2's left pane so its files win conflicts.*
2. **Load plugins after `YUPTTW` in this order:**
   `CustomPipboyRadio.esm` -> `LastLightIsland.esp` -> `LLRStudio.esp` -> `LLRKitVisit.esp` -> `LLRIslandFerry.esp` -> `LLRRubyVisit.esp`
3. **Play:** Start a new game or load a pre-Last-Light save. Tune **Last Light Radio** on your Pip-Boy right away, or head to Point Lookout's pier when you want to meet the Mercers.

## Known Beta 0.1 Limits & Platform Notes

- Len Mercer's questline and later story arcs are **not** in Beta 0.1.
- The greenhouse and generator shed interiors are dark inside.
- Kit and Ruby may not path cleanly across the open yard between buildings yet (they walk the dock, lighthouse, greenhouse, and shed).
- There is no ticket gate on the skiff yet.
- **Platform compatibility:** All archives ship a self-contained Windows runtime (`python.exe` + `audio.dll` + `LastLight.dll`).
  - **Linux / Steam Deck (Proton):** Built and verified live.
  - **Windows PC (native):** Ready to run out of the box, **not yet tested** on native Windows (please report any SmartScreen/antivirus flags or audio issues in the comments).
  - **macOS (CrossOver / Whisky / Porting Kit / Wine):** *Fallout: New Vegas* has no native macOS port, so Mac players run TTW inside a Windows Wine bottle -- the same Windows runtime applies, though **macOS Wine audio/bottle testing is untested**.

## Technical Details & Exact Beta 0.1 Inventory

*(If pasting into Nexus Mods' BBCode editor, wrap this section in `[spoiler]...[/spoiler]` if you want it collapsed -- raw HTML `<details>` is not rendered by Nexus.)*

- **Station bank (`station.json`):** **203 registered broadcast blocks** across **194 unique top-level entries** (**184** unique top-level custom audio files = **3.84 hours**, plus **10** vanilla classic references = **4.35 hours** total; `189` hashed files total in `bank/` including alternate plain/closing cuts).
- **Exact block breakdown (`65 + 1 + 108 + 3 + 4 + 10 + 7 + 3 + 2 = 203`):**
  - `music`: **65 blocks** across **35 distinct titles** (**25** original songs + **10** vanilla FO3/FNV classics via `file: None`; the remaining `30` blocks are shift pairs and artist-introduced cuts of those same songs)
  - `special`: **1 block** (Ruby Mercer's live *Mama Gave Me a Name*, `5.9 min`) -- brings the total to **26 original songs** (**36 distinct songs** including vanilla classics)
  - `couple`: **108 blocks** (`18.5 min` -- unique Kit & Ruby banters)
  - `serial`: **3 blocks** (`11.6 min` -- *The Theta Signal*, Parts 1-3)
  - `ad`: **4 blocks** (`4.7 min` -- original in-world ads)
  - `feature`: **10 blocks** (`3.4 min`)
  - `ident`: **7 blocks** (`1.2 min` -- station IDs)
  - `news`: **3 blocks** (`1.0 min`)
  - `purity`: **2 blocks** (`0.8 min` -- Project Purity bulletins)
- **Alternate cuts:** `12` no-intro `plain` cuts and `2` closing-only `after` cuts.
- **In-person island dialogue:** `49` voiced lines (`32` Kit, `17` Ruby).
- **Load-order note:** `LastLightIsland.esp` carries the ESM master flag (`0x01`), so the engine always loads it at the bottom of the ESM block ahead of regular ESPs. Keep the four `LLR*.esp` files in the listed order after it.
- **Changelog / engine notes:** Scoped `ToggleGrass` fix (`FerryArrive.txt` / `InteriorFix.txt`) prevents stale island grass from lingering above Point Lookout after skiff travel. Greenhouse and generator shed interiors currently lack light templates. Independent 30-minute midnight walk check pending.
- **Pip-Boy map:** `1024x1024 DXT5` greyscale map generated from the island's 49 `LAND` heightfields (`MNAM=(1024,1024,-1,1,1,-1)`, `ONAM=(1,0,0)`).

## Feedback & Song Requests

This is Beta 0.1 and the station is still growing. **Song style requests and suggestions are always welcome** -- tell me in the comments what eras, moods, or genres you want to hear more of on 101.7 FM (along with bug reports, load-order notes, and native Windows testing feedback).

## Credits & Disclosure

Created by **Aaron Marchant**, who holds publishing rights to his original Suno Pro music featured on the station. This project uses Suno Pro music, synthesized voices, and AI-assisted build/code tools. No vanilla Bethesda audio or textures are redistributed inside the archives.
