# Nexus Beta 0.1 Upload Checklist

Status: **Staged & checksum-verified. Upload only when you are ready to publish.**

## 1. Main Files to Upload (in this folder)

All three pass `sha256sum -c SHA256SUMS` and `testzip()`. Zero dev logger scripts (`ln_LastLightDay`, `DayActor`, `DayTick`), zero `.fuse_hidden` temp files, and zero bundled vanilla music tracks.

| Nexus File Name | Archive | Size | Files | SHA-256 |
| --- | --- | --- | --- | --- |
| 1. Last Light Portable Bank (Required) | `Last-Light-Portable-0.1-bank.zip` | `795 MB` (`833,417,157` B) | 190 entries | `827739f5fc467ab150a3d15a324d05053ea02513e5ba7f078dfec24376c82ced` |
| 2. Last Light Portable Runtime (Required) | `Last-Light-Portable-0.1-runtime.zip` | `9.8 MB` (`10,237,242` B) | 47 files | `2e018f8267d010fc25e167796b4970f4e56dd1ab4b66722fecc066b01b7fbe4a` |
| 3. Last Light Mercer Landing (Required) | `Last-Light-Mercer-0.1-island.zip` | `17.4 MB` (`17,368,517` B) | 195 files | `13481f90806ff6feb3747d8192e8497dc3dec323b68a0a0eef072eb2af7093b3` |

*(Verify anytime: `sha256sum -c SHA256SUMS`)*

## 2. Page Copy & Suggested Nexus Fields

- **Title:** `Last Light Radio - Mercer Landing (101.7 FM)`
- **Category:** Radio Stations *(or Locations / New Lands - pick primary Radio Stations)*
- **Version:** `0.1-beta`
- **Short Summary:** `A late-night wasteland radio station (26 original songs, 108 banters, 3-part mystery serial) with an explorable lighthouse island and hosts off Point Lookout for Tale of Two Wastelands.`
- **Description:** Copy-paste `/home/aaron/repos/last-light-radio/fallout-mod/nexus-beta.md`.
- **Install Doc:** `INSTALL.md` in this folder.
- **Required Mods on Nexus:** Tale of Two Wastelands, YUPTTW, xNVSE, JIP LN NVSE, JohnnyGuitar NVSE.
- **AI Content Disclosure:** Check Nexus's AI-assisted disclosure box (matches the Credits & Disclosure section: Suno Pro original music owned by Aaron Marchant; synthesized voices; AI tools used for writing, voice production, and code).

## 3. Media to Upload

- **Trailer v6 (upload to YouTube as Unlisted or Public, paste URL into Nexus Videos tab):**
  - File: `/home/aaron/Videos/Last-Light-Radio-Mercer-Landing-Trailer-v6.mp4` (`55.79s`, `24.02 MB`, `1280x720 @ 30fps`)
  - SHA-256: `2a3454143385404972c3b1ae6377497e141a5eaaf4ca3dcadee5087bbef8eead`
  - **Suggested YouTube description:**
    ```
    101.7 FM out of Point Lookout: Ruby by day, Kit after midnight.
    Plays anywhere on your Pip-Boy (Capital Wasteland, Mojave, Point Lookout, DLCs) from minute one.

    Last Light Radio pairs 26 original songs (plus 10 vanilla classics), 108 Kit & Ruby banters,
    4 in-world ads, and the 3-part mystery serial The Theta Signal with Mercer Landing --
    an explorable lighthouse island for Fallout: Tale of Two Wastelands.

    00:00 Capital Wasteland Radio (101.7 FM)
    00:06 Point Lookout: BlamCo Ad & Night Rotation
    00:12 Mercer Landing & Studio Posters
    00:25 Kit & Ruby Mercer
    00:38 Wasteland Curiosities: The Theta Signal
    00:48 Tune In
    ```
- **Screenshot Gallery (`22` clean `1280x720` JPGs, `2.2 MB`):**
  - Folder: `/home/aaron/Pictures/Last-Light-Mercer-Nexus-Pack/`
  - **Recommended Header / Cover image:** `18_Ruby_And_Kit_Pier_Lighthouse.jpg`
  - **Runner-up hero shots:** `20_Lighthouse_Storm_Beam.jpg`, `21_Kit_Mercer_EyeLevel.jpg`, `22_Ruby_Mercer_EyeLevel.jpg`, `19_Pier_Sea_Overlook.jpg`, `01_PointLookout_Berth_Sign.jpg`.

## 4. Three Quick Checks Before Clicking Publish

1. **One game restart test (~2 min):** Restart `TTW-Dialectic-QoL` so the new `LLRIslandFerry.esp` (`abb57417...`) and `lastlightworldmap.dds` load live:
   - Open the Pip-Boy World Map on Mercer Landing and snap **1 screenshot** (`23_PipBoy_WorldMap.jpg`) for the Nexus gallery.
   - Take the skiff Mercer Landing -> Point Lookout, look up to confirm zero floating grass clumps, then ride back and confirm island grass restores.
2. **Permissions check on `CustomPipboyRadio.esm`:** Confirm whether it was built fresh as a minimal stub or derived from another Nexus mod; credit accordingly on the Nexus Permissions & Credits tab.
3. **Optional native Windows smoke test:** Mark in the description that Beta 0.1 was tested on Linux Proton and invite Windows testers to report SmartScreen/AV or runtime issues.
