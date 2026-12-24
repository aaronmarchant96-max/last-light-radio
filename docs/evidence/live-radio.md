# Checking quest news while playing

The station can play music even when quest news is unavailable. The new check reads the game's reports without touching the save or changing the broadcast.

Run while a save is open and unpaused. A zero flag is a reported value. A missing report leaves the quest unknown. Exit code 0 requires a fresh clock and all three reports from the same load. The check uses the installed reader's three-second freshness and game-time limits.

## December 18, 2026

Two live samples showed Frank lost=0 heard=1. Both lacked LastLightPurity.txt and LastLightBruce.txt. The stored water fallback token differed from Frank's current token. Neither news path had a matching report. The director logged The Marsh Takes, After Midnight introduction, then Maybe. This confirms scheduling only.

The game log showed successful precompilation of both quest readers. That does not establish execution. Next trace the two load handlers, then their scheduled callbacks and write conditions. Do not force quest stages or copy a load token. Repeat after reload.

From Games/TTW with the test profile TTW-LastLight-Test, using the existing last-light-radio user service and Steam app 22380:

    export PYTHONPATH="$PWD/RadioDominion/LastLight" TMPDIR="$PWD/../tmp"
    scripts="$HOME/repos/last-light-radio/fallout-mod/scripts"
    for name in purity bruce frank_radio artist_radio presentations live_radio; do
        python3 -BP "$scripts/check_$name.py"
    done

The first five checks passed. The live check returned 1. Temporary fixtures accepted matching reports with zero flags and rejected a mismatched or absent Bruce report.

SHA-256

    7183b8fd26f3540c75bcfd672264d2d256207f0c5628aaebe2ac40c0e6868317  check_live_radio.py
    ef6d292aa08060405aa6810d24a0c34b4c85dda754fc37145df7ab46890aabe0  director.py
    9012dff6bd23e8f1a545d3aa76edd565aac185993732ea60094e7459c32065b9  purity_radio.py

## Shared timer installed December 18

The game now has one scheduled reader for all three reports. Restart the game through Steam using TTW-LastLight-Test, load a save and leave gameplay unpaused for five seconds. Run the live check above. Repeat on another load. Both quest reports should be present even when their flags are zero. A positive flag is only expected if the underlying quest qualifies.

FrankTick schedules its next run before calling BruceTick and, with BrokenSteel.esm loaded, PurityTick. Both are now single calls. The two independent load scripts were retired. Deploy all three readers together. Original quest checks, receipts, saves and station settings are unchanged.

The four water forms resolved to MQ11, MQA, DLC03BS1 and DLC03WQ01 in the installed masters. Installed readers matched repository copies byte for byte. The Frank, Bruce and Purity simulations passed. The already running game still reported only Frank. New native compilation and live delivery remain unverified. If missing after restart, check nvse.log and logs/jip_ln_nvse.log, then instrument reader entry and form resolution.

Rollback with the game closed by copying the Plugins and user_defined_functions directories from Games/TTW/backups/quest-reports-Q49W49l4 into Games/TTW/mods/Radio Dominion 101.7/NVSE, merging and replacing those six files only.

    e674446b72c01d6130652b99cbb902b2675c185ad96d36e7e84a57b6320e74b3  BruceTick.txt
    4934da0f942bcd20dd6d1392b3ed53e609fc1c8a8870019548ce250f2e1c4eec  PurityTick.txt
    223f2d7da80940d727fffc7196d85248e79e6df8df016f23c5cd7a527b8c4b38  FrankTick.txt
