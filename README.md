# Last Light Radio - Mercer Landing (101.7 FM)

![Last Light Radio 101.7 FM Banner](assets/branding/last-light-radio-banner-v2.jpg)

A 24-hour wasteland radio station and explorable lighthouse island for *Fallout: Tale of Two Wastelands*, by **Aaron Marchant**. *(Private repository -- source, lore, runtime snapshots, branding, trailer, and screenshots through **Beta 0.1 staging**, Dec 24, 2026.)*

*Len Mercer was supposed to be home in two days.* On the fourth night, Kit got the old lighthouse transmitter working. On the fifth morning, Ruby sat down at the microphone and asked if anyone had seen their son. The letters started coming in from people looking for somebody else -- that's why the transmitter is still on.

---

## Current Status (Beta 0.1 -- Staged, Publication on Hold)

- **Pip-Boy broadcast:** Plays everywhere (Capital Wasteland, Mojave, Point Lookout, DLCs) from minute one via `CustomPipboyRadio.esm` (`XRDO broadcast_type=1`).
- **Staged Nexus Beta 0.1:** 3 verified archives audited under [`fallout-mod/releases/light-beta-0.1/`](fallout-mod/releases/light-beta-0.1/) (`INSTALL.md`, `NEXUS-UPLOAD-CHECKLIST.md`, `SHA256SUMS`, `ISLAND-SHA256SUMS`). Note: live `director.py` and `Portable Alpha` have `Raise One High, Alberta` removed pending Kylar Kennedy's replacement track; `bank.zip` waits to be repacked once that replacement lands.
- **Trailer v6:** [`assets/media/Last-Light-Radio-Mercer-Landing-Trailer-v6.mp4`](assets/media/Last-Light-Radio-Mercer-Landing-Trailer-v6.mp4) (`55.79s`, `1280x720 @ 30fps`, `48 kHz / 24-bit` voices, burned-in captions, pixel-matched Pip-Boy crackle-out finale).
- **World Map v2:** Bethesda-style `1024x1024 DXT5` orthographic Pip-Boy map ([preview](assets/branding/last-light-worldmap-pipboy-sim.png)), awaiting one quick live restart verification + `23_PipBoy_WorldMap.jpg`.
- **Standalone graphic novel:** *The Light Never Went Out* ([`graphic-novel/`](graphic-novel/PITCH.md)) is **backburnered** as of 2026-12-24 so focus stays strictly on the TTW mod.
- **Next major region (post-Beta 0.1, per Ruling 069):** Alberta / C-Town & West Ed ([`fallout-mod/alberta.md`](fallout-mod/alberta.md)).

## Media & Branding

| Asset | Path |
| --- | --- |
| Header banner (`101.7 FM`) | [`assets/branding/last-light-radio-banner-v2.jpg`](assets/branding/last-light-radio-banner-v2.jpg) |
| Pip-Boy CRT logo (trailer finale) | [`assets/branding/last-light-radio-logo-pb.png`](assets/branding/last-light-radio-logo-pb.png) |
| World Map v2 preview | [`assets/branding/last-light-worldmap-pipboy-sim.png`](assets/branding/last-light-worldmap-pipboy-sim.png) |
| Radio-first Trailer v6 (`55.79s`) | [`assets/media/Last-Light-Radio-Mercer-Landing-Trailer-v6.mp4`](assets/media/Last-Light-Radio-Mercer-Landing-Trailer-v6.mp4) |
| Nexus Screenshot Pack (`22` JPGs) | [`assets/screenshots/`](assets/screenshots/) |
| Custom studio posters (`6` PNGs + `.dds`) | [`fallout-mod/art/`](fallout-mod/art/) |
| *The Theta Signal* interview excerpt | [`samples/theta.mp3`](samples/theta.mp3) / [`samples/README.md`](samples/README.md) |

### Featured Screenshots

| Ruby & Kit on the Pier | Stormy Lighthouse Beam |
| --- | --- |
| ![Ruby and Kit on the pier](assets/screenshots/18_Ruby_And_Kit_Pier_Lighthouse.jpg) | ![Stormy lighthouse beam](assets/screenshots/20_Lighthouse_Storm_Beam.jpg) |

| Kit Mercer (Eye-Level) | Ruby Mercer (Eye-Level) |
| --- | --- |
| ![Kit Mercer](assets/screenshots/21_Kit_Mercer_EyeLevel.jpg) | ![Ruby Mercer](assets/screenshots/22_Ruby_Mercer_EyeLevel.jpg) |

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

- **Runtime:** `LastLight.dll` + embedded Python 3.12 + `miniaudio` (`audio.dll`) reads the game's clock/radio state via NVSE hooks (`PortableTick.txt`, `FerryCross.txt`, `FerryArrive.txt`, `InteriorFix.txt`) and rotates hashed tracks from `station.json` (`201` clips / `188` files live after removing `Raise One High, Alberta` pending Kylar's replacement).
- **Dev scheduler:** `RadioDominion/LastLight/director.py` runs via systemd user service `last-light-radio.service` (`test_director.py`, `check_artist_radio.py`, `check_presentations.py`).
- **External binaries kept out of git:** `~822 MB` staged zips (`Games/TTW/releases/private/light-beta-0.1/`), audio masters & `bank/`, compiled `.esp`/`.esm`/`.nif`/`.dds` (incl. frozen pre-NAVI `LastLightIsland.esp` `f5c8b766...`), archived Trailer v5 (`~/Videos/`), raw OBS captures (`~/`), and trailer-only BSA-extracted Pip-Boy SFX (`pb_sfx/`).

Aaron uses AI tools for writing, music (Suno Pro), character voices, and code.

All original text, characters, lyrics, music concepts, and narrative designs are proprietary to Aaron Marchant. No open-source license is granted. Third-party trademarks and game frameworks remain the property of their respective owners.
