# Bruce Isaac at the Aces Theater

I've Got One More Number enters the evening and overnight selection after Bruce takes the job. The full performance runs 4 minutes 2 seconds.

The game reader checks VMSTopsTalentPool.BruceRecruited in FalloutNV.esm quest 116504, script 116A3C. The director requires fresh matching load tokens and clocks. New starts run from 18:00 until 06:00. The local recording from 18-26-22 has 1.8 seconds of initial silence removed and 0.3 seconds of trailing silence added. Both spoken ends were checked by transcription.

Run from Games/TTW with the director on PYTHONPATH. check_bruce.py in fallout-mod/scripts passed with simulated state and the director suite passed. The last-light-radio service uses python3 -B RadioDominion/LastLight/director.py. Verify LastLightBruce.txt against LastLightFrank.txt after the next game launch. In-game compilation and playback remain unverified. Original scripts are in Games/tmp/llr-bruce/before.

## Installed SHA256

    f3c2c33e54338f77e95ead9e1cd1b0c33b67f35d0eb94940f5f5f62ba1ede1a5  director.py
    8d387e4c061b97c7fe5a00afc87617d2c11d5c25b31f5f30d3272194ed83e8f8  test_director.py
    bb5be514e425c0e2299c5a3849780eddc1d865e784473bf15ac028afc3135e9a  Bruce/one-more-number.wav
    76711480ad7576367b7d332f3284c814a7dad972b95242e5f6371ce3eff0eae6  bruce/NVSE/Plugins/scripts/ln_LastLightBruce.txt
    ae0b030f37c688fd7eb81dca8cc20e2bbc85188668fc94d9a4881a52312734e7  bruce/NVSE/user_defined_functions/LastLight/BruceTick.txt
