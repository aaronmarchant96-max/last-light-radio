# A day at Last Light

Walk in at supper and Ruby should already have her chair. Kit should put down his work, come over and sit across from her. Some evenings they talk. Some evenings they eat in peace. If you stand in the way, they should still get on with their evening once you move.

**First milestone.** Make that one supper work from approach to departure, in silence. It tests the same skills the rest of their day needs. Keep the existing faces, clothes, weapons, visits, radio and saves intact.

## What is getting in the way

The four chairs look right but are scenery. Both hosts have broad areas to wander, including during chores. Neither has a destination upstairs. Several destinations miss the walking surface, and the repair bench still sits far from Kit's work marker. [The inspection and its limits](../docs/evidence/lighthouse-routines.md) explain what we can establish before playtesting.

## Build in this order

### 1. Establish a safe test room

- Duplicate the Studio profile with isolated saves **and a separate copy of the island mod**. A profile alone still shares mod files. Keep the island filename, existing form IDs and dependents. Record the current load order and hashes. Test a fresh interior and a copy of llrroadrunner85. Leave the main playthrough alone.
- On the current build, watch 18:45 through 20:15 continuously. Record both actors' selected package, actual action, destination, blocked object, facing and outcome. Repeat with the player by the door and then beside the table. Observe a bed exit and the first stair turn. Use normal timescale. Waiting tests arrival state separately.
- Resolve the navmesh master flag risk in the test profile before editing. Inspect actual loaded fixes and masters in xEdit. Test a master-flagged copy with its existing filename and dependencies, check load order, overrides and navigation info, then exit, reload and revisit. Do not flip the live file or assume the extension settles this. Stop promotion if the island, Kit's visit or any dependent fails.

### 2. Give them places they can actually use

1. In GECK, expose furniture entry markers, collision and navigation together. Inspect the rug, table, bed sides, under-stair headroom, hanging clutter, light stands, stove and doorway. Look for space to turn after getting up. Test with the shotgun on Ruby's back.
2. Change the two downstairs chair bases to usable left/right variants. Preserve placed reference IDs. Compare Chair01TableL/R with SubDiningChairDirtyTableL/R. Match the usable side to each open aisle, reset the pivot height and rotate toward the plates. Check the seat, knees and exit animation. Reposition the table or lamp if needed. Make targeted references persistent and verify group placement. Start with Kit south and Ruby north.
3. In the test copy, adjust the ground-floor navmesh to the finished room. Keep solid furniture footprints clear while bringing walkable triangles to each real animation entry. Leave a passing route from the entrance to the stair independent of both chair exits. Check the bed approaches separately. Preserve the return door. Finalize, inspect door links, run normal pathing tests both ways, then walk them in game.
4. Keep the edited navigation in a reviewed local authoring source. Change the builder to consume the approved interior edits with stable IDs, including door links and navigation metadata, before rebuilding. Compare the rebuilt result with the edited file. A rebuild currently regenerates the old layout. Never promote a one-off editor save that the next build will undo.
5. Run one host at a time, then both. First use exact chair targets and a simple travel package as in Megaton. An occupied chair gets a separate nearby standing spot, then the normal next activity. No teleport, forced reset, repeated path refresh or pushing the player. Verify sitting before adding food. Test Eat with personal food, search disabled and a radius containing only the intended seat. Check food consumption over three days. If meal behavior proves unreliable, keep the seated break until replenishment is solved.

**Pass before adding speech.** Five consecutive normal-time suppers with both hosts seated, standing up and leaving without assistance. Log a failure for repeated collisions, a wrong bed, a blocked exit or more than ten real seconds pushing into an obstacle. If the player occupies a seat, accept a quiet fallback. Test blocking and clearing the only approach. Never leave a second actor waiting forever.

### 3. Fit the work around the broadcast

These are proposed local hours. The public schedule stays unchanged. Treat songs and prerecorded links as cover for breaks only where approved. Check the actual broadcast before claiming a host is live. Keep the station running independently. If continuity demands both in the booth for every daytime link, settle playback timing before coupling routines to it.

| Time | Ruby | Kit |
|---|---|---|
| 00-05 | Sleep in west bed | After Midnight at the upper mic |
| 05-06 | Coffee at the stove, then up | Finish the show, leave the log |
| 06-07 | Opening records upstairs | Downstairs coffee, then bed |
| 07-12 | Morning booth shift, mail break at 10 | Sleep in east bed |
| 12-14 | Lunch and outgoing letters | Sleep until 14 |
| 14-16 | Afternoon booth work | Eat, check the dial and repair bench |
| 16-18 | Shared show at her mic | Shared show at his mic |
| 18-19 | Down first for supper | Finish the record block, follow later |
| 19-20 | Supper, north seat | Supper, south seat |
| 20-22 | Evening letters upstairs | Evening records upstairs |
| 22-24 | Down to bed at 22 | Prepare After Midnight |

- This gives each seven hours of sleep and keeps Kit upstairs until 06. First prove the bottom, middle landings and both top approaches independently. Replace the two studio props with usable seats. Send the hosts up separately in the 20:00 block, releasing the second once the first clears the stairs. Give a missed crossing a downstairs fallback. If the spiral fails, ship only the downstairs improvements until it passes.
- Replace the shared four-slot layout with explicit ordered package IDs per host. Preserve B40-B47 semantics for existing saves. Allocate additions after checking all occupied IDs, update NEXT, and generate both PACK and NPC PKID from one manifest. Check priority, every hour, midnight wrap, overlap, unreachable tasks, valid persistent targets and missing references automatically. Keep visit and quest exceptions first, timed tasks next, a small clear home area last. Reserve sandboxing for free time.
- A scheduled action needs an actual object. Use a bed with a verified approach, a usable stove or fitted cooking idle, a seated reading idle for Nell's mail, and a facing repair idle at the bench. The desk is a container. Test idle compatibility and interruptibility before promising visible hands or moving props. Do not consume quest letters. Leave equipment intact. Test holstered weapons during sitting and sleep.
- Validate routine selection separately from path movement. Check current package, procedure, furniture use and position at each transition. A correct package with stalled movement points to routing or furniture. A wrong package points to priority, conditions or timing. Use forced evaluation only for a specific state change or diagnosis.

### 4. Add one private conversation

Start with one brief exchange about the spare copper wire on Ruby's shopping list. Keep the actual words with Agy for Ruby. Use Kit's dry delivery and Ruby's practical humor. No player greeting, choice menu, private history reveal or automatic quest update. Later candidates include Nell's window count, Kit's crossword and the kettle at shift change.

- Use a small island conversation quest with unique topics and explicit speaker and partner checks on every line. Test one initiator and a native Dialogue package with a custom opening topic. Follow with linked responses and a terminal Goodbye flag. Keep this separate from the existing player visits. If a dialogue package makes them leave their seats, move the exchange to two adjacent standing spots after supper. Do not have them chase each other.
- Eligibility requires the same loaded interior, both present at the intended places on the same floor, awake, close, unobstructed, out of combat and free of player or quest dialogue. Require the player within earshot. Suppress competing station audio where a reliable signal exists. Otherwise pick a verified quiet window or skip it. Being nearby is never sufficient by itself.
- The proposed states are eligible, reserved, speaking, finished or abandoned. Reserve once for the pair and date before initiating. Start only after arrival. If no first line within ten seconds, abandon for that window. Release on last line, interruption, combat, departure, unloading or stale state after load. Let a spoken line finish where the engine requires it. Never restart midway, seize the camera or play missed conversations on entry.
- Pilot at most one exchange per day. After at least four variants, exclude the last two, hold each for three game days and allow quiet evenings. Persist the date and recent choices. A silent evening must never stall a package. Avoid continuous per-frame scripts. Use a low-frequency check limited to the active window and cell if native conditions need help.
- Test mechanics with temporary local takes before production. Then use dry room voices, matching subtitles, correct voice paths and fresh lip files for the final audio. Check from the doorway, table and upstairs with the radio both on and off. No broadcast filter or overlapping duplicate voices.

### 5. Decide what can ship

| Test | Required outcome |
|---|---|
| Three continuous days, including midnight | Sleep, work and meals happen in order. Neither host walks into furniture repeatedly. |
| Ten stair trips each way per host, including a blocked landing | Reach the intended end or recover after the obstruction clears, no fall or endless loop. |
| Arrive at 05:30, 10:30, 19:15 and 23:30 after waiting outside | Correct current activity or safe transition. No backlog of missed scenes. |
| Player takes a chair, opens dialogue, leaves during a line, returns and reloads | No forced greeting, stuck scene, duplicated line or persistent lock. |
| Combat during supper, then all clear | Both defend themselves, retain named weapons and return to the current schedule when safe. |
| Fresh start and copied existing save, three round trips through the door | Door travel, furniture, routes, identities, inventory, player dialogue and radio still work. |

For every run log build, save, clock, actor, desired action, selected package, procedure, actual position, outcome and short clip of any failure. Promote only passing changes. Keep the previous plugin and paired saves for rollback. Defer outdoor shifts, weather reactions and wildlife until indoor movement is reliable.

[Record audit, editor references and reproduction steps](../docs/evidence/lighthouse-routines.md)
