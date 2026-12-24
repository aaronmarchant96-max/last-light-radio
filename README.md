# Last Light Radio - Mercer Landing (101.7 FM)

![Last Light Radio 101.7 FM Banner](assets/branding/last-light-radio-banner-v2.jpg)

A 24-hour wasteland radio station and explorable lighthouse island for *Fallout: Tale of Two Wastelands*, by **Aaron Marchant** (**PromptHound Labs** / Nexus `prompthound`). *(Private repository -- source, lore, runtime snapshots, branding, trailer, Short v8, and screenshots through **Beta 0.1 live release**, Dec 24, 2026.)*

*Len Mercer was supposed to be home in two days.* On the fourth night, Kit got the old lighthouse transmitter working. On the fifth morning, Ruby sat down at the microphone and asked if anyone had seen their son. The letters started coming in from people looking for somebody else -- that's why the transmitter is still on.

---

## Current Status (Beta 0.1 -- Published Live!)

- **Nexus Mods (LIVE):** [`Last Light Radio - Mercer Landing (101.7 FM)`](https://www.nexusmods.com/newvegas/mods/101272) -- all 3 verified **Main files** published (`Runtime` `9.8M`, `Bank` `777M`, `Island` `17M`; `sha256sum -c SHA256SUMS` all `OK` under [`fallout-mod/releases/light-beta-0.1/`](fallout-mod/releases/light-beta-0.1/)).
- **YouTube Short v8 (LIVE):** [`https://youtube.com/shorts/m_qsB1OGArI`](https://youtube.com/shorts/m_qsB1OGArI) under **`@Prompthound-labs`** -- local master at [`assets/media/Last-Light-Radio-Mercer-Landing-Short-v8.mp4`](assets/media/Last-Light-Radio-Mercer-Landing-Short-v8.mp4) (`55.80s`, `1080x1920 @ 30fps`).
- **Pip-Boy broadcast:** Plays everywhere (Capital Wasteland, Mojave, Point Lookout, DLCs) from minute one via `CustomPipboyRadio.esm` (`XRDO broadcast_type=1`). Live `station.json` includes Kylar Kennedy's replacement track *Wind Coming Off the Ridge* (`203` clips / `189` files, `3.84 hrs` custom / `4.35 hrs` w/ vanilla classics).
- **Trailer v6:** [`assets/media/Last-Light-Radio-Mercer-Landing-Trailer-v6.mp4`](assets/media/Last-Light-Radio-Mercer-Landing-Trailer-v6.mp4) (`55.79s`, `1280x720 @ 30fps`, `48 kHz / 24-bit` voices, burned-in captions, pixel-matched Pip-Boy crackle-out finale).
- **World Map v2 & island polish:** Bethesda-style `1024x1024 DXT5` orthographic Pip-Boy map ([preview](assets/branding/last-light-worldmap-pipboy-sim.png)), inward-facing lawn chairs moved natively into `LLRIslandFerry.esp`, and **`Mercer's Landing`** arrival caption verified live in game.
- **Platforms:** Built and verified on **Linux / Steam Deck Proton**; ships self-contained Windows binaries (`python.exe`, `python312.dll`, `audio.dll`, `LastLight.dll`) for native **Windows PC** and **macOS Wine bottles** (both ready, untested).
- **Standalone graphic novel:** *The Light Never Went Out* ([`graphic-novel/`](graphic-novel/PITCH.md)) is **backburnered** as of 2026-12-24 so focus stays strictly on the TTW mod.
- **Next major region (post-Beta 0.1, per Ruling 069):** Alberta / C-Town & West Ed ([`fallout-mod/alberta.md`](fallout-mod/alberta.md)).

## Media & Branding

| Asset | Path |
| --- | --- |
| Live Nexus Mods page | [nexusmods.com/newvegas/mods/101272](https://www.nexusmods.com/newvegas/mods/101272) |
| Live YouTube Short v8 (`@Prompthound-labs`) | [youtube.com/shorts/m_qsB1OGArI](https://youtube.com/shorts/m_qsB1OGArI) |
| Header banner (`101.7 FM`) | [`assets/branding/last-light-radio-banner-v2.jpg`](assets/branding/last-light-radio-banner-v2.jpg) |
| Pip-Boy CRT logo (trailer finale) | [`assets/branding/last-light-radio-logo-pb.png`](assets/branding/last-light-radio-logo-pb.png) |
| World Map v2 preview | [`assets/branding/last-light-worldmap-pipboy-sim.png`](assets/branding/last-light-worldmap-pipboy-sim.png) |
| Vertical YouTube Short v8 (`55.80s`, `1080x1920`) | [`assets/media/Last-Light-Radio-Mercer-Landing-Short-v8.mp4`](assets/media/Last-Light-Radio-Mercer-Landing-Short-v8.mp4) |
| Radio-first Trailer v6 (`55.79s`, `1280x720`) | [`assets/media/Last-Light-Radio-Mercer-Landing-Trailer-v6.mp4`](assets/media/Last-Light-Radio-Mercer-Landing-Trailer-v6.mp4) |
| Nexus Screenshot Pack (`30` JPGs) | [`assets/screenshots/`](assets/screenshots/) |
| Custom studio posters (`6` PNGs + `.dds`) | [`fallout-mod/art/`](fallout-mod/art/) |
| *The Theta Signal* interview excerpt | [`samples/theta.mp3`](samples/theta.mp3) / [`samples/README.md`](samples/README.md) |

### Featured Screenshots

| Mercer's Landing Hero (SW Golden) | East Compound & Radio Tower |
| --- | --- |
| ![Mercer's Landing golden hour](assets/screenshots/24_Island_Hero_SW_Golden.jpg) | ![East compound full view](assets/screenshots/25_Island_East_Compound_Full.jpg) |

| Ruby & Kit on the Pier | Pip-Boy Radio (101.7 FM) |
| --- | --- |
| ![Ruby and Kit on the pier](assets/screenshots/18_Ruby_And_Kit_Pier_Lighthouse.jpg) | ![Pip-Boy Radio tab](assets/screenshots/30_PipBoy_Radio_LastLight.jpg) |

| Ruby's Greenhouse Interior | Bird's-Eye Overview |
| --- | --- |
| ![Ruby's Greenhouse interior](assets/screenshots/29_Greenhouse_Interior.jpg) | ![Bird's-eye island overview](assets/screenshots/27_Island_BirdsEye_Overview.jpg) |

---

## Repository Map

| Area | Start here |
| --- | --- |
| Engineering & status log | [`HANDOFF.md`](HANDOFF.md) |
| Author rulings (`001`-`076`) | [`RULINGS.md`](RULINGS.md) |
| Continuity boundary | [`CANON.md`](CANON.md) |
| Nexus Beta 0.1 page copy | [`fallout-mod/nexus-beta.md`](fallout-mod/nexus-beta.md) |
| Mercer family & Frank Doyle lore | [`fallout-mod/mercers.md`](fallout-mod/mercers.md), [`characters/`](characters/) |
| Alberta / C-Town / West Ed lore | [`fallout-mod/alberta.md`](fallout-mod/alberta.md) |
| Radio shows & scripts | [`radio/PROGRAMMING.md`](radio/PROGRAMMING.md), [`music/TRACK_MANIFEST.md`](music/TRACK_MANIFEST.md) |
| Quests & dialogues | [`fallout-mod/quests/`](fallout-mod/quests/), [`fallout-mod/dialogue/`](fallout-mod/dialogue/) |
| Build & packaging scripts | [`fallout-mod/scripts/`](fallout-mod/scripts/), [`fallout-mod/scripts/trailer/`](fallout-mod/scripts/trailer/) |
| Live runtime snapshots | [`fallout-mod/runtime/`](fallout-mod/runtime/README.md) (`director/`, `portable/`, `island-nvse/`, `director-scripts/`) |
| Beta 0.1 release docs & SHA-256 | [`fallout-mod/releases/light-beta-0.1/`](fallout-mod/releases/light-beta-0.1/) |
| Evidence logs | [`docs/evidence/`](docs/evidence/) |

## Behind the Broadcast

- **Runtime:** `LastLight.dll` + embedded Python 3.12 + `miniaudio` (`audio.dll`) reads the game's clock/radio state via NVSE hooks (`PortableTick.txt`, `FerryCross.txt`, `FerryArrive.txt`, `InteriorFix.txt`) and rotates hashed tracks from `station.json` (`203` clips / `189` files live, including Kylar Kennedy's *Wind Coming Off the Ridge*).
- **Dev scheduler:** `RadioDominion/LastLight/director.py` runs via systemd user service `last-light-radio.service` (`test_director.py`, `check_artist_radio.py`, `check_presentations.py`).
- **External binaries kept out of git:** `~822 MB` staged zips (`Games/TTW/releases/private/light-beta-0.1/`), audio masters & `bank/`, compiled `.esp`/`.esm`/`.nif`/`.dds` (incl. frozen pre-NAVI `LastLightIsland.esp` `f5c8b766...`), archived Trailer v5 (`~/Videos/`), raw OBS captures (`~/`), and trailer-only BSA-extracted Pip-Boy SFX (`pb_sfx/`).

Aaron uses Suno Pro for music, synthesized voices, and AI-assisted build/code tools.

All original text, characters, lyrics, music concepts, and narrative designs are proprietary to Aaron Marchant. No open-source license is granted. Third-party trademarks and game frameworks remain the property of their respective owners.
