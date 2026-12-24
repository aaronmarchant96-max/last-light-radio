# December 18 radio recordings

Both shifts can play Blackwater Ferry, Don't Answer the Wind and Somewhere the Sun Still Shines. The daytime Margaret exchange is an occasional introduction. The interview with Walter remains a separate listening copy.

## Mixes

The [existing steel guitar recording](lindon.md#steel-guitar-replacement) stays in place. The [Wind master](lindon.md#wind-ending) and [Velvet Valentines master](velvet-sun.md) stay unchanged. For the playback copies decode with ffmpeg at 48000 Hz, stereo, signed 16-bit PCM. Apply volume=-3.3dB to Wind and volume=-2.5dB to Sun. Wind plays without the planned Debbie exchange. The singer credit is Lindon Kelly with Debbie Miller.

Games/TTW/backups/llr-songs-dec18 contains the build inputs, mix.py, checks, logs and before copies. The Beelink voice sessions are under Games/RadioDominion/Glasses/margaret18 and margaret18b. The mix measures two seconds to the first guitar transient from the end of Ruby's trimmed line. The complete music samples follow the introduction unchanged. No closing speech is appended.

## Checks

From Games/TTW run python3 -B RadioDominion/LastLight/test_director.py. Set PYTHONPATH=RadioDominion/LastLight and run python3 -BP on fallout-mod/scripts/check_artist_radio.py, fallout-mod/scripts/check_presentations.py and backups/llr-songs-dec18/check.py. The [scheduler patch](../../fallout-mod/scripts/dec18-songs.patch) records the changes. The local service is last-light-radio. Gameplay listening remains pending.

The first render was transcribed as "From Margaret". The installed edit uses kit6.wav from the second session. Two automated passes rendered "For" as the homophone "Four". Check the delivery by ear. Take 1 of The Theta Signal played separately through desktop audio. Neither interview take entered the station.

Installed SHA256 values

    f24440a09bc52405631e4d7807d9be008b82726030f43ca02427cbe151b8d3b8  December18/margaret.wav
    838a38336edd3007495889dfb28f823f88ddb612cb8c788919422744ae2aa450  December18/sun.wav
    bfbc63ffe30c44901a32774bda217ec19530f396c1e5ac2de5eefef9567be9cc  December18/wind.wav
    209658763588b885a759005debd7a0643f6332aa290cc2130281d98873cdfd05  director.py
    c732979c26aea78c9bb7486d6fac9f45d26a107ffa35e4eaa7a70c7524c39e3c  test_director.py

The service restarted with 195 blocks. The installed check passed for both shifts, including silent ffplay starts and endings. Local results are in installed.log, test.log, artist.log and pres.log under the backup folder.
