# December 16 checks

The saved performance and installed calls passed separate checks. No game session was launched for these checks.

## Reproduce locally

Run from Aaron's machine. Check disk space again before writing assets. At the checkpoint, the Games volume had 1121 MiB available and the root volume had 3090 MiB.

```bash
repo=/home/aaron/repos/last-light-radio
cd "$repo/fallout-mod/scripts"
python3 -B -m unittest test_frank_schedule
cd /media/aaron/FA601A4A601A0E4F/Games/TTW
python3 -B "$repo/fallout-mod/scripts/check_frank_radio.py"
python3 -B RadioDominion/LastLight/test_director.py
cd RadioDominion/LastLight/Frank
sha256sum -c SHA256SUMS
cd approved
sha256sum -c good-time-take-j.sha256
```

## Results

- Five scheduling tests passed.
- Installed director check passed for all five calls, daytime, spacing, heard receipt, stale state, quest cutoff and reload.
- Director suite passed for catalogue, rotation, conditions, restore, tuning, travel, wait, stale state and silent playback.
- All five installed files, 0.mp3 through 4.mp3, and the separate approved master passed. See [hashes and rollback](frank-radio.md).
- [In-game checks](frank-ms18.md) still require a loaded save. Offline tests do not establish in-game behavior.
