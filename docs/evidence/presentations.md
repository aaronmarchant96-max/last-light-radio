# More room for the records

Songs can play without their usual introductions. [Frank's longer calls](../../fallout-mod/dialogue/frank-long-calls.md) give him a reason to ring. Kit and Ruby let the joke land without a canned laugh.

## How it works

The [director patch](../../fallout-mod/scripts/presentations.patch) adds music-only choices to 13 day and night slots covering eight titles. The Candle record can close with Kit alone. Atomic Sky uses the clean fiddle recording. The scheduler keeps song history across shifts, allows a bare play between hosted versions of the same title, and keeps existing artist callbacks, Frank eligibility and Ruby's special separate. Artist links wait at least 10 game days and 36 station selections. Music can follow directly after music. Ordinary presenter slots usually return after two or three daytime songs when tuned. Ads, Frank, available stories and scheduled features affect the mix.

A playing, tuned session must start within the first 0.8 seconds and reach 85 percent of a conversation or the music cue of a fixed intro for its listening record. Airings still have their own cooldowns. These are playback observations, not proof of human attention. Rotation history is station-wide.

The [studio edit script](../../fallout-mod/scripts/make_studio_edits.py) builds separate playback files. It removes the reused synthetic Ruby laugh from the Velvet Valentines daytime opening and Ruby's live-record outro. The Salisbury chuckle layer is disabled. Preserve audience audio. For future lines prefer a small pause to scripted laughter.

## Verification on December 17, 2026

Run from Games/TTW with REPO pointing to the last-light-radio repository.

```sh
export PYTHONPATH="$PWD/RadioDominion/LastLight"
python3 -B RadioDominion/LastLight/test_director.py
for test in check_presentations check_frank_radio check_artist_radio; do
    python3 -B "$REPO/fallout-mod/scripts/$test.py"
done
(cd RadioDominion/LastLight/Frank && sha256sum -c SHA256SUMS)
```

Staged tests passed catalogue, timing, silent playback through all new endings, clock jumps, resume, interrupted listening, year gates, five calls, Frank receipts and quest cutoff. Each simulation ran 8,000 selections without Frank. Of 5,134 music starts before the western year gate, 53.3 percent had no song introduction or couple lead, 24.9 followed a couple slot, 14.8 used a regular hosted version and 6.9 an artist link. Ads and station IDs can precede bare records. With western stories available the corresponding percentages were 53.8, 22.4, 14.7 and 9.0. Overnight 85.6 percent lacked a hosted version. These are simulations, not audience telemetry.

The Beelink rendered 28 new lines. Automatic transcription was checked for the dialogue. Classifier scores were low even for known synthetic laugh clips, so listening quality remains unverified. The edits matched all PCM samples outside the two cuts. Kit's laugh no longer starts a player. The radio service registered 173 blocks and resumed Velvet at 139.11 seconds from 140.07 after removing 0.96 seconds. The game stayed open.

Private material and rollback live in Games/tmp/llr-intro-mix. Frank-Doyle-five-calls.mp3 is the preview. pre-quest contains checksummed save copies from before the cutoff signal, with no in-game reload test. To revert the radio, stop last-light-radio.service and restore the four Python files from before into RadioDominion/LastLight, the five numbered MP3s and SHA256SUMS into its Frank folder and at-switch.json as rotation.json. This rolls back station history too. Restart the service. Leave game saves alone.

SHA-256 and decoded seconds follow.

~~~
d7c40028d2c41f83f898d555ba76d9f79cfac4c7d2e8d4c105cb27129558caf8  director.py
d00174498fb9a15b05534d042a2f031124257f38554c30c5b29d5de6524ce839  test_director.py
9fc0ed0a5dbf839fd33fb1120bb7f949095b479af7819ec136a06835680a7135  frank_radio.py
f3a7eac36fbf4975f41f480bb9e6cc9ee45d02767e8ea11e54f8ae310db712d3  artist_radio.py
71f94a6e4806e530573cb7682dbcf56a46e4322bfc0c36ed38030ec70b6f400f  StudioEdits/Ruby-Mercer-Live.wav
923330c4ab6b2fc98402fa4409cb4a36992c7d17ad49546c8879ad4d59610448  StudioEdits/day.wav
9827fc33f796c033158bce37fbd404a27815243ec91f51ee09dc2ff281e49b82  Frank/0.mp3
45b97f3b26388ed2947acfc400a3067a16ecc2f616b09220e43784eedae2586d  Frank/1.mp3
f5d968b4caca543da1df3d03234e01ac89f1b9d55cac880c04afc1237417fa23  Frank/2.mp3
c216541e05834c36a65b8bfabfb8c2737ef7b7b454b83df6095e74a6c9d5f065  Frank/3.mp3
07006394f95ff8b482291e8f03e5d8370f70167ae38ec151a3b363dd637f4f94  Frank/4.mp3
cb6deeea6ab5e3c09c390baac70a1cafc626ad846a993c92c9ec3eaec8425203  Frank-Doyle-five-calls.mp3
0 34.965 [7.325, 9.175] 25649 2482
1 30.06 [5.185, 9.105] 23489 2524
2 24.87 [2.335, 5.745] 23927 2506
3 29.76 [2.865, 8.065] 24877 2532
4 29.0 [3.425, 7.405] 21992 2519
d1d3cd390b8fa3eca9b32692ee1780e0b9e15546e48e58e1d02253c6da4659da  autosave.fos
171d1cdbc86edd149f8eb25338cd066862d8d3524a522f0a4aae091fb4e0c748  autosave.nvse
59a41943ce93d92fd962f8f89ba34abc6a53b2cf3187bd321cb4619303eb757e  quicksave.fos
060024835fe1e99d819328da25c3492566e136040108017d5cac356eb29f9aa5  quicksave.nvse
~~~
