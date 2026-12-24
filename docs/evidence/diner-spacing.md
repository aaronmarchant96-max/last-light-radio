# A longer break between diner ads

Happy Jack's can return after at least 72 song selections. Kit and Ruby keep their normal breaks. The change applies to the station even when the listener tunes out.

## How it works

The [patch](../../fallout-mod/scripts/diner-spacing.patch) removes 0-16 from the eligible pool until the station song counter reaches diner_after. The first selection after upgrade starts a fresh cooldown. A diner airing sets a new threshold, saved with the rotation. Resuming an interrupted spot can still replay part of it. Skipping time cannot fill the gap. There is no change to the four to eight song interval between daytime ad slots.

## Verification on 2026-12-17

From Games/TTW run the following with the local comparison fixture. The before copy needs the live dependency directory, so use the recorded baseline below for the earlier code.

```sh
export PYTHONPATH="$PWD/RadioDominion/LastLight"
export TMPDIR="$PWD/../tmp/llr-rare-jack"
python3 -B "$TMPDIR/compare.py"
python3 -B "$PYTHONPATH/test_director.py"
```

With seed long-road and 2,500 daytime selections, the previous director scheduled 60 diner spots in 1,412 songs. The installed version scheduled 16 in 1,417 songs, minimum gap 72. Average simulated broadcast hours per spot rose from 1.46 to 5.47. No wall-clock guarantee. The director suite passed including restore, clock jumps and the exact eligibility boundary. The user service restarted with 175 blocks. No recording was removed.

The current rotation had 11 of 100 couple exchanges in aired. They are recorded when selected. A large unmarked time jump clears the current block. Marked fast travel has separate handling. The director does not schedule a full sequence for the missing hours. A later change could track completed listening separately from scheduling.

SHA256

    211423ade4f23d17692d4b87b3d6b4b916723c3a43bf9dbf618b5174249bd1f3  director.py
    2eab89fdcc5031e27f9758dea6a631c6281bca884a75d22d340c5662282c2558  test_director.py
