# Getting Last Light ready for someone else's computer

A player should be able to take the boat, meet Kit and Ruby, listen to the station, go home and pick up where they left off tomorrow. If the music fails, they should still be able to get home.

Start with one evening. Watch Ruby leave the booth, sit down with Kit at seven and get up again. Walk outside, return, save, quit completely and come back. Then try the same evening from a save made before installing the island. Keep both original saves safe.

The biggest gaps today are the walk outside, the order in which the game loads the island and its add-ons, and the files that exist only on the development machine. Keep this build private. [Installed evidence and reproduction](../docs/evidence/release-audit.md)

## 1. Learn the three places something can go wrong

| Layer | Example | How to see it |
|---|---|---|
| Files | Two mods provide ln_LastLight.txt. Only one script should run. | Mod Organizer 2 (MO2) left pane, Conflicts and Data views. Check Overwrite as well. |
| Records | The ferry references an island cell. A later edit could change the landing. | Right pane for plugin order, FNVEdit for master lists and the winning fields of each record. |
| Saved state | An old save remembers an actor, the station keeps listening history separately. | Repeat the same route on a fresh start and copied saves. Compare with and without the old listening history. |

[The Best of Times](https://thebestoftimes.moddinglinked.com/mo2.html) explains the virtual filesystem. A separate profile still shares installed mod directories. Make new copies of anything you edit. Use profile-local saves and settings, a dedicated output mod for editor writes, and inspect Overwrite before and after. Record files in the game root too. They can survive a profile switch.

## 2. Fix the dependency question first

1. With the game closed, copy the profile and affected mods. Record both pane orders and file hashes. Include the exact TTW, YUPTTW, xNVSE, JIP LN, JohnnyGuitar and engine-fix versions. Record Windows or Proton version and store. Start from a [known working TTW base](https://thebestoftimes.moddinglinked.com/intro.html).
2. Open FNVEdit through that profile with the full list. Expand each File Header and inspect Master Files. LastLightIsland.esp must precede LLRIslandFerry.esp and LLRKitVisit.esp. LLRStudio.esp must also precede LLRKitVisit.esp. The studio dependency means omitting the lab breaks the current visit plugin. Do not simply remove the master entry.
3. Compare the intended order, both text lists after MO2 restarts, FNVEdit indices and in-game GetModIndex results. Repeat after quitting and relaunching. If they disagree, isolate the writer or sorting rule. Capture the actual loaded order before changing a header. Do not keep rewriting text files while MO2 runs.
4. Run Check for Errors on our plugins. Inspect unresolved references, deleted references, navmeshes, world and cell overrides and unexpected changes to Point Lookout. Trace Referenced By before removing anything. Review identical-to-master records individually. Some intentionally restore earlier values. Check errors separately from cleaning. [xEdit author guide](https://tes5edit.github.io/docs/7-mod-cleaning-and-error-checking.html)
5. The island contains navigation data with its master bit clear. [GECK's navmesh tutorial](https://geckwiki.com/index.php?title=Bethsoft_Tutorial_Navmesh) warns about this. Compare an unchanged copy with a master-flagged copy using the same filename, local IDs and dependencies. Check the actual engine fixes installed. Repeat all order checks, overrides, cell unload and return, and old-save tests. A flag can change ordering. Neither the warning nor a passing first visit settles whether this caused a crash.

## 3. Build a walk before scheduling a walk

The installed schedule gives Ruby a 14:00 to 19:00 booth shift. Supper starts at 19:00 for both. Kit goes back on air at 20:00. This is a useful test because Ruby has to exit furniture, navigate a level change, approach another chair and leave space for Kit. There is no dedicated dock package in this snapshot.

- In GECK display collision, furniture activation markers and navigation triangles together. Check the side from which each animation starts and ends. A chair center is a poor path target. Keep a passing lane independent of chair exits. Check the bottom turn of the stairs, lift gate and both sides of the front door.
- Follow the [navmesh workflow](https://geckwiki.com/index.php/Navmesh_Creation_Workflow). For outdoor work start with the front step, a nearby marker and the route back. Connect cell boundaries along the route. Extend to the ramp and dock only after the short trip succeeds. Check for water shortcuts and disconnected triangles. Preserve existing base-game meshes.
- [Finalize affected cells](https://geckwiki.com/index.php/Finalize_Cell_NavMeshes) and inspect door connections and arrival markers on both sides. Save, reopen, compare the generated records and run [Pathing Tests](https://geckwiki.com/index.php?title=Pathing_Tests) in both directions. The lift uses two same-cell door pairs. Test gates and buttons separately for the player. Keep stairs viable for actors until autonomous lift use is observed.
- Watch 18:45 through 20:15 without waiting or forcing packages. At timescale 30 that is three real minutes outside menus. Repeat while standing in the aisle briefly, during conversation, after leaving and returning, and with both actors approaching at once. Test sleep entry and exit separately. A seven-day accelerated run is useful for schedule coverage. It cannot establish every footstep worked.
- In a debug-only script sample game time, actor ID, parent cell, XYZ, [GetCurrentPackage](https://geckwiki.com/index.php/GetCurrentPackage), [GetCurrentAIProcedure](https://geckwiki.com/index.php/GetCurrentAIProcedure), intended target and actual furniture use. Flag travel with no progress for 15 real seconds as a review cue. Exclude menus, unloaded actors, conversations and intentional idles. Save a short clip. Do not teleport an actor automatically during diagnosis.

If Ruby never selects supper, inspect package conditions, order and interruptions. If she selects it and stops on the stair, inspect connectivity and collision. If she reaches the table and stands there, inspect seat occupancy, ownership, approach direction and animation clearance. These are three different fixes.

## 4. Protect existing players

Before the first public build, export a ledger of plugin filename, local ID, record type, editor ID if present, base object and parent cell. Resolve references against the plugin's own master list. A load index can change between installations. Pin identities across generator runs. Inserting a prop near the top of a list must never silently turn an old bed reference into a barrel. Compare two builds with one inserted object to catch this early.

For an update, retain the previous release and a matching save pair. Test fresh installation, adding to an established TTW save, and upgrading from the previous release with the player inside, outside and away. Carry both .fos and .nvse files. Travel away long enough for eligible cells to reset under the tested settings, revisit and verify doors, unique items, quest stages and both actors. Check save sizes and load times at the same location over repeated loops. Growth alone cannot diagnose corruption. Investigate repeatable trends alongside duplicated actors, runaway spawns and script errors.

Rollback means restoring the matching mod set, settings, listening history and a save from before the change. Avoid promising safe mid-playthrough removal. If an update breaks identity, ship a tested migration or mark the incompatible saves explicitly.

## 5. Make the station fail quietly

[Radio Free Wastelands](https://www.nexusmods.com/newvegas/mods/76590?tab=description) offers a TTW-only version and a separate option using locally converted music. Its changelog also describes fixing a station that repeated only a few songs. Adopt both lessons. Keep optional recordings local and measure variety in a real session.

The portable script compares [GetPipboyRadio](https://geckwiki.com/index.php?title=GetPipboyRadio) with the station reference in CustomPipboyRadio.esm. Inspect actual overrides, station identity, script paths and audio ownership before blaming a generic slot limit. Test another station and a UI overhaul separately, then together. Tune Last Light, another station, off, then Last Light. Repeat across midnight, 06:00, fast travel, a reload and game exit. Check sound and logs together. Listen for two simultaneous streams and stale audio after quitting.

- Keep the Python companion for the first controlled tests. Decoding runs outside the game. The loader still runs inside it. Test a missing bank, absent companion, unavailable audio device and unwritable clock directory in disposable copies. A failed radio must leave the island playable. Add a visible diagnostic if startup fails before radio.log exists.
- Follow a Frank call across a save reload. The receipt is under Data/NVSE/Plugins. Check where MO2 routes the write, whether the game reads it and whether switching profiles carries it over. The station history currently belongs to the user and game directory. Decide explicitly which song history may be shared and which quest facts must follow a save. Test with two characters at different quest stages.
- Keep a release inventory of dialogue record, response number, voice type, final audio hash, duration, transcript revision and lip hash. Regenerate lips after timing or speech edits, then check beginning, middle and final consonants in game. [GECK facial animation](https://geckwiki.com/index.php/Facial_Animation) covers filename and generation requirements. Audit the four older Studio lines before deciding whether they are player-facing. Radio-only music needs no facial animation.

## 6. Package the thing you tested

Use a clean staging directory and an explicit file list. Never zip the whole development installation. The old island preview packer targets a different build. The private portable pair only supplies the player and its bank. Neither is a complete release.

| Proposed install unit | Contents and boundary |
|---|---|
| Island and return trip | Island, ferry and referenced original meshes, textures and effects. Prove the player can return with the radio disabled. |
| Conversation | Include only after resolving the Studio dependency, reachability and permissions. Preserve Sound/Voice/plugin/voice type paths. |
| Station integration | Resolve the predecessor station and quest scripts by permission, documented dependency or independent implementation. Test with no development service. |
| Runtime and music | Keep the small runtime and large bank separately versioned. Pin a compatible pair in a release manifest. |

In the installed data view, plugin files, NVSE, LastLight, meshes, textures and sound belong directly under Data. Check an actual archive install for double Data folders, missed upper/lowercase paths, unwanted development scripts, personal paths, saves, logs and editor backups. Inventory embedded texture paths in meshes as well as plugin filenames. Keep the companion's directly opened files loose. Test any later game archive conversion separately. Start with a simple install before adding an installer menu.

Reinstall only from the candidate archives on a second machine or clean installation. A fresh profile on the development PC can still see leftovers. Start without the author's saves, visit by boat through normal play, talk, tune, save, quit, reload and return. Test a clean update too. Extracting over an old folder can leave removed files behind. Record hashes of the exact archives the tester used.

## 7. Budget performance and trust separately

Compare the same save, camera route, weather and settings with the station off, on and switching, at noon and at night. Repeat three times and separate cold starts from warm runs. Track frame times including the 99th percentile, load duration, Fallout private bytes and virtual address use, companion memory and open handles. Repeat ten trips. Look for growth that continues after warmup. An archive's compressed size cannot tell you the game's working set. [FNV Performance Guide](https://performance.moddinglinked.com/) and [Crash Logger releases](https://github.com/yvileapsis/yUI-NVSE/releases) are useful starting points. Keep the first crash log and matching build, then reproduce one change at a time.

Test native Windows 11 with ordinary user privileges, real-time protection enabled and no development Python. Add other Windows and Proton versions as tested. Record the exact warning, file hash, protection product and detection name. [SmartScreen reputation](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation) and [Nexus scanning](https://help.nexusmods.com/article/128-anti-virus-false-positives) are different checks. Neither an inevitable detection nor a guaranteed pass follows from shipping an executable. Keep source, licenses, build instructions and checksums together. Investigate detections before distribution. Never ask players to disable protection. Review [Nexus submission rules](https://help.nexusmods.com/article/28-file-submission-guidelines) for permissions and disclosures.

## 8. Decide when to invite testers

My suggested first milestone is one independent install completing the full round trip twice, including a full restart, without console help. Hold the affected feature for unresolved dependencies, reproducible crashes, lost progress, a stranded player, or a required actor consistently unable to reach a destination. Keep optional music private if its clearance or runtime remains unresolved.

Ask testers for the archive names and hashes, game and mod versions, both pane orders, where they were, what they did, expected and actual results, reproducibility and a redacted log excerpt. Request a save privately only when required. Remove usernames and personal paths before sharing reports.

[Installed evidence](../docs/evidence/release-audit.md) and [portable test evidence](../docs/evidence/portable-radio.md) distinguish current results from the proposed tests above.
