# Last Light Radio

A radio station for *Fallout: Tale of Two Wastelands*, by Aaron Marchant.

Kit and Ruby Mercer turned on an old lighthouse transmitter to find their missing son, Len. Nobody called with news of Len. People called to ask if the Mercers could help find someone else. That's why the transmitter is still on.

## A record for Margaret

> **KIT:** There's something written on the back of this one.
>
> **RUBY:** What's it say?
>
> **KIT:** "For Margaret. Christmas, 1946."
>
> **RUBY:** Anything else?
>
> **KIT:** No. Just that.
>
> *Brief pause.*
>
> **RUBY:** Well... Merry Christmas, Margaret.

Two seconds of silence. The guitar comes in on *Somewhere the Sun Still Shines*. When the record ends, they let it end.

## Can I play it?

**The station runs on the development machine. There is no public installable build yet.** The Pip-Boy carries the live schedule. A few radios in the world play their own fixed recordings.

**Unedited walk across midnight: pending.** The next demonstration is one new player installing from written instructions, tuning in and walking for 30 minutes as the daytime hosts give way to *After Midnight*. New regions and catalogue additions are on hold until that [independent test](docs/evidence/first-walk.md) passes.

[Listen to three minutes of The Theta Signal](samples/theta.mp3) or [read the timed transcript](samples/README.md). This is an interview excerpt. The full walk will go here when it exists.

## What you'll hear

Ruby reads *Letters from the Wasteland*. One woman near Megaton has a message for her missing brother.

> Eddie, if you're listening, I got your letter too. You can quit putting money in the envelope. Just send the letter.

A couple of weeks later, Kit gets Eddie's travelling companion on the line for *Wasteland Curiosities*. The interview airs in three parts, with music between them. You can hear either programme without having heard the other.

The [December 19 preview](https://github.com/aaronmarchant96-max/last-light-radio/tree/review-2026-12-19) is still the public sample. The three-part schedule, the opening on every installment and Ruby's two letters are in the local build. The island and quests remain in development.

Aaron uses AI tools for writing, music, character voices and code. The sample features synthesized voices.

### Read the family story

Start with [The Mercers of Last Light Radio](fallout-mod/mercers.md). It includes story spoilers. The [broadcast guide](radio/PROGRAMMING.md) introduces the hosts and their shows. The [family decisions](RULINGS.md) distinguish established events from drafts.

| Explore | Reading |
|---|---|
| The family | [Kit](characters/kit-mercer.md), [Ruby](characters/ruby-mercer.md), [Len](characters/len-mercer.md) and [childhood scenes](characters/len-childhood.md) |
| Their home | [Last Light Island](fallout-mod/homestead/last-light-island.md) and [the search for Len](fallout-mod/quests/lens-last-sighting.md) |
| Frank on the radio | [A Good Time](fallout-mod/dialogue/frank-a-good-time.md), [Steve](fallout-mod/dialogue/frank-and-steve.md) and [the song titles](fallout-mod/dialogue/frank-song-titles.md) |
| Frank's story | [A Good Time (Not a Long Time)](fallout-mod/quests/frank-doyle.md), [his last recording](fallout-mod/dialogue/frank-the-last-request.md) and [his belongings](fallout-mod/quests/frank-keepsakes.md) |
| Music and news | [Track catalog](music/TRACK_MANIFEST.md) and [newsroom](radio/newsroom/README.md) |

## Behind the broadcast

The local build uses Mod Organizer 2 and game scripts to report the Pip-Boy station and game clock. A Python scheduler picks the next recording. FFplay plays it. [Receiver checks](docs/evidence/first-walk.md#which-radios-play-what) describe what happens away from the Pip-Boy.

The production notes cover [the timing of Margaret's record](docs/evidence/dec18-songs.md), [Kit and Walter's pauses](docs/evidence/theta-interview.md) and [Ruby's letters](docs/evidence/theta-interview.md#ruby-and-kit).

Aaron's interest in Douglas Engelbart's work on human augmentation shapes the production process. For example, after hearing Kit and Walter take turns too neatly, he used the timing of their recorded voices to try different cuts of the same exchange.

[Local playback inventory](docs/evidence/first-walk.md#local-playback-audit-december-20) | [Development handoff](HANDOFF.md) | [Repository guide](REPOSITORY.md) | [Graphic novel (backburnered)](graphic-novel/PITCH.md)

All original text, characters, lyrics, music concepts, and narrative designs are proprietary to Aaron Marchant. No open-source license is granted. Third-party trademarks and game frameworks remain the property of their respective owners.
