# Kylar Kennedy on Last Light

Both shifts can play Bring Stanley Home and Raise One High, Alberta. Frank's call remains a draft.

## Playback copies

The player titles at 45 seconds identify the two December 19 captures in time order. For stanley and alberta respectively, ffmpeg trims 1.3 and 1.7 seconds of leading silence, keeps the complete tails and saves stereo 48000 Hz FLAC masters. For signed 16-bit PCM playback, reduce gain by 2.8 and 3.5 dB respectively. The [scheduler patch](../../fallout-mod/scripts/kylar19.patch) adds two songs per shift.

## Checks

From Games/TTW run python3 -B RadioDominion/LastLight/test_director.py. With PYTHONPATH=RadioDominion/LastLight run python3 -BP on each of check_artist_radio.py and check_presentations.py from fallout-mod/scripts. All passed. Both new playback paths passed silent ffplay checks. The user service last-light-radio logged 199 blocks after restart. In-game listening remains pending.

For rollback restore director.py and test_director.py from backups/kylar19 into RadioDominion/LastLight, return the artist check count to 193 and restart the user service. Logs and masters are in backups/kylar19.

## SHA256 from the game directory

    1fc371fffbbe312eff35b6487f1761b716f048ac179356ce9d002e28ef42c360  /home/aaron/2026-12-19 15-26-18.mp4
    71b0e123b0ff107f715040e6bb8ee70d587517b570b1fa2632a58150b52b963a  /home/aaron/2026-12-19 15-53-24.mp4
    69567e6cbad69c88bc53463f5453d1390704033a6d9bd16a99dd61d2ef09fd29  backups/kylar19/alberta.flac
    363cd670fb761c552f31b09eed9db817a7a2c581f4c1df613f19c9cdbc6656ff  backups/kylar19/stanley.flac
    54e308a44cea9986d84cfa1203f0d500a23325d47934fc027c7e13e6a2dbcffc  RadioDominion/LastLight/Kylar/alberta.wav
    eb0c283abdd553b0a4c0a6b3f18385dc3e07ac9cd3c3251768abf4d476bd08d7  RadioDominion/LastLight/Kylar/stanley.wav
