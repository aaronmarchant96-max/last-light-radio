# A bedside radio in Point Lookout

The Run-down Shack has a radio, a coffee mug and a loose note beside the bed. This scene plays a fixed minute of Kit and Ruby. The Pip-Boy carries the scheduled station.

## Build and test

From the TTW folder, run the repository script `python3 -B ~/repos/last-light-radio/fallout-mod/scripts/build_listener.py NEW_FOLDER --lookout` with a fresh output directory on Games. Only TTW-LastLight-Test enables Last Light - Lookout Listener and LastLightLookout.esp. Launch Mod Organizer with `--profile TTW-LastLight-Test run -e "New Vegas"`. In a disposable test save use `coc DLC04ShackGrower`. Check floor clearance, readable paper, sound distance and loop boundary in game. These remain unverified.

## File checks

The copied cell 0A00811D matches the installed winning cell CRC32 8d8104d2. Radio position (585,351,0.6), note (590,326,1.1), sound (585,351,15), mug (611,345,9.5). Readback verified master order and four references. Mono 22050 Hz playback file measures 60.15 seconds.

SHA256 for the plugin and Sound/fx/LastLight/Lookout.wav

    f5bf6400c5f8a5c5f2b3019fcb5e1a01308a36331fe844e84a57b8265dabd951
    c66d6695f477bb00d9e45375ee5142f20c831c4cfacfd8f033e50d97db624228

## Station

Run `python3 -B RadioDominion/LastLight/test_director.py` from TTW and `sha256sum -c SHA256SUMS` inside RadioDominion/LastLight/Latest. The shared director uses full WAV frame counts for Neon, TickTock, Tickets, Nail and BlamCo with 750 ms of trailing silence added per file. Tickets uses the [preview fade](two-tickets.md). [Buck live](buck-live.md) remains outside rotation pending delivery. Original director, test and rotation snapshot are under Games/tmp/llr-listeners/pre-radio.

## Island combat retest

Aaron reported two freezes when shooting a smuggler on an island. Only one stalled process was inspected. On 2026-12-17 the two station heartbeat files stopped updating at 02:20:34 local time. The last game error log line mentioned 2hareloadc.kf. The main thread was waiting on a futex. Neither observation establishes the cause. Logs are in Games/tmp/llr-listeners/freeze1.

For one launch only, Steam 22380 ran the same test profile with PROTON_NO_FSYNC=1. FalloutNV.exe PID 192272 opened both listener plugins. The normal Steam wrapper was restored. Repeat the same combat encounter before drawing conclusions.
