# A Good Time (Not a Long Time)

Frank dies during the Statesman Hotel crisis. His calls stop when the player first starts Reilly's Rangers, even if the player has never tuned in. The Mercers may learn of his death later.

## The record

Frank wants Trooper's *We're Here for a Good Time (Not a Long Time)*. The Mercers have no music from the 1970s when he asks. They find his record only after his death. The quest title echoes both the request and [his answer to Ruby](../dialogue/frank-a-good-time.md).

## Quest behavior

Ruling 035 sets the story outcome. The following implementation is a draft.

- Watch the first player-facing start of MS18, including the emergency signal and Reilly's briefing in Underworld. Cover a player going directly to the stranded Rangers. Entering the clinic alone does not count.
- Record Frank's death once per save. No relationship, radio, song request or location requirement beyond starting the quest. Leave the base quest and its rescue outcomes alone.
- Exclude all future live Frank calls, including queued clips. Do not force a last call or immediate on-air announcement. Keep the news reaching Kit and Ruby separate from the event.
- On an existing save with the quest already underway or finished, suppress live calls without replaying the event. Loading an earlier save must restore that save's state.

## Frank's belongings

[Steve and the other keepsakes](frank-keepsakes.md) remain available independently of the tape and its delivery.

## The Last Request

Place one optional copy of [Frank's recording](../dialogue/frank-the-last-request.md) on his body inside the Statesman Hotel. Leave the exact room open until the hotel is inspected. Finding it is never required for the rescue, and missing it must not block the story.

- The player can leave it, carry it or listen privately. None of these tells the Mercers or counts as hearing a live call.
- At the lighthouse, offer to hand it over. Let Kit and Ruby listen together in private. Keep their microphones off. Give Frank the full pause before "Love you both." No Ranger interrupts.
- After "Frank out," Kit and Ruby sit together in silence. Hold back ambient dialogue, music and radio cues through the end of the scene. Any tribute belongs to a later broadcast (Ruling 038).
- Proposed early delivery rule: the usual three unaware segments can run until the Mercers actually hear the tape. If they hear it sooner, cancel any remaining unaware segments immediately. Never make them forget what they heard.
- If the news has already reached them another way, the tape still gives them his goodbye. Do not repeat the death notification or tribute. A private listening scene can happen even if the station has shut down, provided both hosts are alive. It cannot restart the station.
- The public tribute remains undecided. No live farewell call from Frank.

## Chinook

After the player delivers the tape and both Mercers finish listening, let the silence close that scene. In a separate [conversation at the lighthouse](../dialogue/frank-the-last-request.md#the-gift), Kit and Ruby offer the player the welcome gift they saved for Frank. Keep the reason personal. Neither host mentions payment.

Give Chinook once, even if the station is silent or the tribute already aired. Private playback by the player alone never unlocks the gift. Returning to the lighthouse or replaying the recording cannot grant another copy.

## While they still expect him to call

Keep normal music and programming between these moments. Three separate presenter segments are a proposed minimum. The first exchange is Aaron's. The other two are drafts.

### A new lead

> **Ruby:** I managed to find another record dealer, dear. I'll ask him about Frank's record.
>
> **Kit:** Good idea. Haven't heard from that boy in a while.

### Sorting requests

> **Kit:** You want me to put these in alphabetical order?
>
> **Ruby:** Long as you leave Frank's on top.
>
> **Kit:** Reckon I can manage that. His is the only one in your handwriting.

### The quiet line

> **Ruby:** We got through a whole show without anybody hollering at Frank.
>
> **Kit:** I kinda miss hearing 'em holler.

## Scheduling proposal

The [offline prototype](../scripts/frank_schedule.py) keeps the following facts in the loaded save. Restore the matching state before selecting any Frank audio. With no trusted save context, defer Frank clips.

- Only set the listener memory when playback succeeded while tuned in during Frank's own lines. A scheduled call, a host mentioning Frank or fast travel alone cannot establish that. Actual human attention cannot be measured.
- Recheck eligibility when a clip starts. Drop a pending live call when the quest starts. A repeated quest event must never reset the count.
- Count finished presenter segments, including broadcasts the player missed. Do not advance on failed or skipped clips. After three segments, continue ordinary programming until a separate event brings the news. The count alone cannot inform the hosts.
- When a tribute is ready, use a familiar version if the player heard Frank, otherwise introduce him as a Ranger who often called in. Neither version assumes the player heard his specific request. Do not replay a completed tribute or override a permanent station shutdown.

## Verification

[Quest records and proposed playtests](../../docs/evidence/frank-ms18.md)
