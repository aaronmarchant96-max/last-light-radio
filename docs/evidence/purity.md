# Water news

Kit and Ruby talk about a mother filling a bottle and a driver who deserves a drink. Neither report names the player. The first report lasts 28.15 seconds and the second lasts 21.09 seconds.

## When the reports play

The director starts each report at a tuned music boundary from 06:00 to midnight. It counts a report near its end after continuous playback. Three more song selections separate the reports. Receipts belong to the station rotation across saves. Each report requires current eligibility even if the other one has already aired.

The load script reads Fallout3.esm MQ11 014E91 completed, excludes MQA 014E93 stage 100, and checks BrokenSteel.esm DLC03BS1 000802 for progress. DLC03WQ01 003B42 progress also gates the caravan report. Both files must agree on load token and clock. Frank's story outcome has no bearing on eligibility. These are public developments, with no private sightings reported.

## December 17 checks

The installed masters provided the quest identifiers and objective numbers. Read-only event history rows 51004 and 51976 showed Death From Above. Rows 52166 and 52873 showed Protecting the Water Way. Aaron confirmed clean water. Only the already running load 9601416 after day 55.17 can use the temporary current-load.txt when no native file exists. Remove that file after the first native test.

Ten offline voice lines were checked by automated transcription. See [lines](../../fallout-mod/scripts/purity/lines.json). Audio remains on the Games partition. The director suite passed including travel and silent playback. The focused test passed in staging and live. The radio service resumed at 77.32 seconds with 175 blocks. Native game script compilation and actual listening remain unverified.

From Games/TTW run the following with the repository in the usual location.

    PYTHONPATH=RadioDominion/LastLight python3 -B ~/repos/last-light-radio/fallout-mod/scripts/check_purity.py
    journalctl --user -u last-light-radio -n 10 -o cat

Launch the TTW-LastLight-Test profile through MO2. Compare LastLightPurity.txt with LastLightFrank.txt beside FalloutNV.exe. Expect matching tokens and days, both water flags set on the current save, and both clear before the purifier. Confirm no script errors. The user service runs python3 -B RadioDominion/LastLight/director.py from TTW. Original director and switch history are in Games/tmp/llr-aqua-pura/before. Restore the original director with the service stopped and remove the two added NVSE scripts from Radio Dominion 101.7 to roll back. Retain the current rotation unless restoring the exact switch point.

## Installed SHA256

    30807f51051ad981b31b89907a1b5e23e27213575650ceb7ed05e10625fd462f  director.py
    9012dff6bd23e8f1a545d3aa76edd565aac185993732ea60094e7459c32065b9  purity_radio.py
    6eda851bd6134e82008b73b09f1dd718feb19f5bbc22a937940439dd888f5211  Purity/0.wav
    bba74a2ba1cfbb573fa3d519a7206ba3badfc03fb6e51304914b4b3ea79e2028  Purity/1.wav
    1af439807a07427a156b9f24fa8e1a939b9e7520867d95d9ab3275ffd533dc26  purity/NVSE/Plugins/scripts/ln_LastLightPurity.txt
    473f300525168633c1e5f5130cb3d958e12655123595e4422c9b91f24394c73c  purity/NVSE/user_defined_functions/LastLight/PurityTick.txt
