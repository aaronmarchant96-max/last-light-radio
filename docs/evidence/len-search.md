# Len's last sighting in the game

The family is still waiting for news when the player takes up the search. The book keeps its separate ending.

## Scope

[Ruling 047](../../RULINGS.md#ruling-047---lens-last-sighting) replaces the captive ghoul and its outcomes. [Len's profile](../../characters/len-mercer.md#communication) establishes the pitch counter, Morse, ferry schedules and dogs. The [family account](../../fallout-mod/mercers.md#the-first-broadcast) establishes the appeal.

## Review on 2026-12-17

The player finds a skeleton with personal items and sees a ghoul nearby with an object resembling a clicker. The object, ownership and cause of death remain open. The earlier investigation in the archive has separate mechanics. The new [scene draft](../../fallout-mod/quests/lens-last-sighting.md) adds no playable stages or assets. The kitchen floor exchange in [Pass Me Another Nail](../../radio/daytime/pass-me-another-nail.md) refers only to stairs and a basement. Text searches cannot verify every recorded line.

## Return to the lighthouse

[Ruling 048](../../RULINGS.md#ruling-048---what-the-player-tells-the-mercers) confirms Len died. The circumstances remain unknown. The [three scenes](../../fallout-mod/dialogue/lens-last-sighting.md) are written. No quest plugin, new song or change to live playback ships with this writing pass.

### Proposed implementation and acceptance checks

Store the player's final response in the game save. Keep the discovery of the remains separate from the decision. A cancelled conversation, incomplete evidence, a missing signal or combat with the ghoul must never count as a final choice.

- Truth. Verify both parents offer new memories on the next visit. Retire all missing-person appeals for Len, including the current clip if still queued. Keep the station available. Leave the proposed song out of rotation until recorded and approved.
- Lie. The parents take the report seriously. Keep the station available. Test that no closure conversations, memorial song or dialogue asserting that either parent knows Len died can play.
- Ridicule. Let the player back down before committing. Once committed, silence both shifts, pending clips, the studio, portable receiver and all placed Last Light sound sources. Verify this after waiting, crossing midnight, travel, reload and a full relaunch. Leave other stations alone. Loading a save from before the choice must restore that save's state.

### Playback gaps found on 2026-12-17

From the TTW folder inspect RadioDominion/LastLight/director.py for len_status, family and ruby-live. The existing missing and resolved checks do not implement the three endings. Review the resolved exclusion for Mama Gave Me a Name separately before choosing a memorial recording. [Capital radios](capital-receivers.md), [Lookout](lookout-listener.md) and [Silver Peak](silver-peak-listener.md) use local sounds. They need save-aware control of their emitters. Stopping the external player alone would leave these audible. Do not delete audio files or disable the service globally.
