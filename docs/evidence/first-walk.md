# First independent walk

**Pending. New regions and catalogue additions are frozen.** The next milestone is a stranger getting the station running from the supplied files, then walking through midnight without hearing the machinery behind it.

## What the player needs

There is no public installable build or qualifying recording yet. The December 19 review tag contains a [three-minute interview](../../samples/theta.mp3) and [transcript](../../samples/README.md). The local installation also relies on audio banks, a game plugin, game scripts and a separate playback service. The source archive does not supply those as a working set.

Before inviting a tester, provide a versioned package, a list of prerequisites, install and removal instructions, the station name as shown in the Pip-Boy, and a way to check whether the player is receiving the broadcast. Check distribution rights for the recordings and dependencies. Test paths outside the author's own account.

## The walk

1. Give someone unfamiliar with the project the package and its written instructions. They must install it on their own setup and tune in without the author configuring it or talking them through it. Record the package version, setup, installation problems and any help requested.
2. Start in daytime. At the development save's time scale of 30, starting at 14:30 reaches midnight after 19 real minutes and ends at 05:30. Adjust the start for another time scale. Show the game clock and Pip-Boy selection. Keep normal game sound audible.
3. Record at least 30 continuous real minutes of walking, with daytime and After Midnight both audible. Keep the clock running normally. No waiting, fast travel, cuts, replacement soundtrack or restarting the station. Let the current record finish across midnight. A shift change may occur at the next programme boundary.
4. Ask the tester where the station drew attention to itself. Log timestamps for recognizable repeated songs, intros, jokes or ads, clipped lines, dead air, double playback, abrupt level changes, freezes and manual repairs. Review the raw take and station log together. An obvious repeat or technical seam fails the walk. Fix the cause and rerun the full test.
5. Record the independent result below. Keep expansion paused until installation, tune-in and the full walk pass. Link the unedited recording near the top of the [player page](../../README.md) and retain the review notes here.

| Evidence | Current result |
|---|---|
| Package and independent installation | Pending |
| Unassisted tune-in | Pending |
| Unedited walk and midnight timestamp | Pending |
| Listener observations and playback log | Pending |
| Overall | Open |

## Which radios play what

The local TTW-LastLight-Test profile selects CustomPipboyRadio.esm. Its ApplyEdition.txt checks GetPipboyRadio against station 000010A1 and writes the tuning state, hour, day and time scale. The director reads that file and plays the scheduled station through FFplay.

On December 20, LastLightLookout.esp and LastLightListeners.esp appeared in the active plugin list. [Point Lookout](lookout-listener.md) and [Silver Peak](silver-peak-listener.md) have fixed local recordings. Placement and audibility still need in-game checks. [Three Capital sets](capital-receivers.md) are installed. LastLightCapital.esp appears in loadorder.txt but is absent from plugins.txt. None of these sets follows the live Pip-Boy schedule.

## Local playback audit, December 20

These checks describe one development machine. The game window was open during the audit but the last state report was stale. No save was loaded for this check.

- Steam profile and [freeze report](ttw-profile.md#december-20-freeze). The last session logged Leave a Candle in the Window, Kiss Me Before the Bomb Drops, The repair bill, Duck, Cover & Fight!, a station ID, Mile Marker Zero, Salisbury Steak, Happy Times and the start of Part 3. Starts do not establish completion.
- [Ruby's two letters](theta-interview.md#ruby-and-kit) and [three interview installments](theta-interview.md#serialized-broadcast) are wired into the scheduler. Part 3 stopped during the freeze. The [corrected openings](theta-interview.md#december-20-opening-correction) still need an in-game listen. [Take 2](theta-interview.md#closing-revision) remains a separate audition.
- [Frank](frank-radio.md), [water news](purity.md) and Bruce's performance depend on game events. The three editorial news slots require current reports. The local editor.json was absent during inspection.
- [The Windowsill](windowsill.md), [Buck's live recording](buck-live.md) and [Frank's Alberta request](kylar19.md) have no active slots. The [Len investigation](../../fallout-mod/quests/lens-last-sighting.md) is a design.

### Reproduce the inventory

From the local Games/TTW folder, set REPO to the project checkout and run

    PYTHONPATH="$PWD/RadioDominion/LastLight" python3 -BP "$REPO/fallout-mod/scripts/check_midnight_walk.py"
    grep -iE 'LastLight|CustomPipboyRadio' profiles/TTW-LastLight-Test/{plugins,loadorder}.txt
    journalctl --user -u last-light-radio -o cat --grep='^On air ' -n 20
    git -C "$REPO" ls-tree -r --name-only review-2026-12-19
    curl -fsSL https://api.github.com/repos/aaronmarchant96-max/last-light-radio/releases

The releases endpoint returned an empty list. The [inventory and simulation](../../fallout-mod/scripts/check_midnight_walk.py) found all top-level audio paths present. The 203 entries include 68 music entries, 100 presenter conversations, five Frank calls, four commercial blocks, ten features, six station IDs, three editorial news slots, two water reports, three interview installments, one special and one separate appeal. Music entries include both shifts, introductions and archived alternates. Excluding the alternate Marsh takes and artist wrappers leaves 33 distinct song titles across 27 daytime and 18 overnight slots, including conditional Bruce. Ruby's solo special is counted separately.

In 100 fresh, tuned, 30-minute simulations starting at 14:30, no displayed title repeated within a run. Part 1 started in all 100 runs and Part 2 in 49. That predictable first night deserves listening review. The test selects by duration in memory with no quest signals. It cannot hear repeated phrases inside clips, prove successful decoding, measure the audio joins or test installation, freezes or returning listeners. It does not pass the walk.
