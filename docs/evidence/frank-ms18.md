# Reilly's Rangers and Frank Doyle

The emergency radio route matters because the player can start the rescue before talking to Reilly.

## Read-only check

On 2026-12-16 the installed TaleOfTwoWastelands.esm had SHA-256 36d1504a33617d12acf0f423b9bda92b627c4e3fd0bcb193c8866dbea55ee9d4. In FNVEdit inspect QUST MS18, local ID 014EA5, in Fallout3.esm and the TTW override. Avoid VMS18, which is Beyond the Beef.

The TTW script source for the radio message displays MS18 objective 5. Another block completes 5 if displayed and displays 10 and 15. Search the master with strings and grep for SetObjectiveDisplayed MS18. Do not depend on a single stage number or the quest script merely running. The [quest walkthrough](https://fallout.fandom.com/wiki/Reilly%27s_Rangers_%28quest%29) describes the distress signal and Underworld paths. Frank's involvement is original to Last Light.

## Pending tests

Check the final load order, then test each entry route with zero and many previous calls. Confirm no death on clinic entry alone, one death on quest start, no repeated event on quest progress or reload, and no live calls after completion. Test the radio off, a queued call and a return to a pre-quest save. No runtime tests performed.

## Listener history check

The installed director.py records aired IDs in choose() before run() checks tuning. Its rotation.json is shared, and read_clock() accepts only the station key, hour, game days and time scale. No field identifies the loaded save or MS18. Do not infer heard calls from those aired IDs.

From the repository root run `python3 -B -m unittest discover -s fallout-mod/scripts -p test_frank_schedule.py`. Three tests passed on 2026-12-16. They exercise unheard, heard and missed calls, stale cues, duplicate events, state serialization, restoring an older save, the three-segment delay and one-time tribute selection. Inputs are simulated. Live playback, quest detection, notification source and per-save persistence have not been wired up.

## Optional tape checks

The same unittest command now runs five tests. The two additional cases cover acquisition after death, delivery across a simulated save, early private playback invalidating a queued unaware clip and late delivery without repeating a tribute. All five passed. The prototype returns tribute eligibility only. No song, recording, in-game item or encounter has been produced.
