# Lindon Kelly recordings

Blackwater Ferry keeps its title, its full recording and the story about the kitchen bell. The Marsh Takes is an archived alternate take of that song from the 21-51-07 capture. Neither the Far Harbor jig nor Bruce Isaac's performance is part of this credit.

The [director change](../../fallout-mod/scripts/lindon.patch) adds the performer field to both shifts and their plain versions. Keep the existing cue identifiers and playback history. That earlier change kept the original audio master. The four radio scenes and the silent Traveller at the Mojave Outpost are written designs only. The duel is a rumour. The voice host was unreachable during editing.

From Games/TTW run python3 -B RadioDominion/LastLight/test_director.py and run fallout-mod/scripts/check_presentations.py with PYTHONPATH=RadioDominion/LastLight. The latter checks twelve plain cuts after My Atomic Sweetheart retired. The user service last-light-radio runs python3 -B RadioDominion/LastLight/director.py. Backup in Games/tmp/llr-lindon/before.

## Active cuts and actor test

The [new cut](../../fallout-mod/scripts/marsh.patch) drops 2.45 seconds of leading silence and keeps all remaining samples plus 1.2 seconds of silence. Both suites passed before the radio service restart. Automated transcription matched the first and last lines. In-game listening is unverified.

Run fallout-mod/scripts/build_traveller.py from Games/TTW. It writes Games/tmp/llr-lindon/LLRTraveller.esp and checks the unplaced NPC record against FalloutNV.esm. Inventory contains one stack of 21 NVStarBottleCap (00103B1C), a placeholder duster and sheriff hat. No live placement, custom mesh or interaction yet.

## Earlier build SHA256

    1ce66c35bb26c7db02dd0e0efb80cb246a7d3fca054326439165ebd1898eca8f  director.py
    f71aae9078325bb01a6c3ffa6b2cf10ac66d297bd0f6455a857322acabbf4949  test_director.py
    c83272ca49fd86b8734fe6e6ce49744c0757917f7fc8ab0038a01f6e965aea6e  Artists/blackwater.wav
    e31f672c411e07d5899a3749aa81f16d68051ac07e61ff91cfc3b09a76785fbc  Lindon/marsh.wav
    d7050e71773064961a02623fd3b82f05af82101540edd181e3c05d9cde7d64b8  LLRTraveller.esp
    507683928552f04627732bdb1477e77deb70b5ef1029bb18f2e38dc57c15c0ea  /home/aaron/2026-12-17 21-51-07.mp4

## Steel guitar replacement

On December 18 the 14-05-50 capture replaced Blackwater Ferry on both shifts. Same Lindon Kelly credit, Point Lookout setting and mysterious outlaw country direction. The Marsh Takes stayed separate.

Games/TTW/backups/blackwater-ferry-20261218 holds source.mp4, build.py and the previous files. From that directory create after/Artists and after/RecordRoom and run python3 build.py to reproduce. The edit trims 2.05 seconds of silence before the first sound at 2.27, reduces gain by 2.5 dB, retains the entire fade and pads half a second. The 44.1 kHz stereo master preserves Kit's introduction and kitchen bell ending. The 48 kHz coffee introduction uses the same song with its own lead and tail.

The build compared decoded audio with the assembled samples. Both plain cuts run 322.973 seconds. Both hosted cuts run 350.603 seconds. The coffee cut runs 331.633 seconds. Checks of the director, artist radio and presentations passed. The user service restarted with 190 blocks. In-game listening remains unverified.

To roll back, stop the last-light-radio user service. Restore just Artists/blackwater.wav, the blackwater.wav line in Artists/SHA256SUMS, RecordRoom/coffeef.flac and the coffeef duration in RecordRoom/index.json from before/ under the backup to Games/TTW/RadioDominion/LastLight. Keep current rotation history. Start the service again.

    0f79ddeaa60bde22b33ace79c3f6270a1aae034a169b2345476eb85cefbfe4c9  source.mp4
    4cb7f7fb0b9792bdfac870533d2f9e03c31e80996858611da27d33c668769cf7  Artists/blackwater.wav
    cb10b9c776c2a0fe03c180b650369e1bb535c0831579912844e8a375159162db  RecordRoom/coffeef.flac

## One song in rotation

The author identified the two recordings as versions of the same song. Automated transcription also found the Chesapeake opening and the engine in both. The [rotation change](../../fallout-mod/scripts/lindon-one-song.patch) excludes 0-marsh and 1-marsh before artist introductions are chosen. Both masters remain intact.

From Games/TTW run python3 -B RadioDominion/LastLight/test_director.py. With PYTHONPATH set to the absolute LastLight directory, run the repository's fallout-mod/scripts/check_artist_radio.py and check_presentations.py with python3 -BP. The director test found 22 daytime and 13 overnight titles without conditional tracks, including Blackwater Ferry on both shifts. Artist rotation passed without the alternate coffee introduction.

The previous director and test are in Games/TTW/backups/lindon-one-song-20261218. Restore both and restart the user service last-light-radio to undo. Director SHA256 before and after, respectively.

    ef6d292aa08060405aa6810d24a0c34b4c85dda754fc37145df7ab46890aabe0
    18a4985ec1a052c13a84c9a96fe8f33a2bdc2a79affbab9ac9c8352c60543d1f

## Wind ending

The full recording retains the whispered ending and fade. Listening review is pending. The Downloads link points to Games/TTW/backups/lindon-wind on the Games drive.

Run the archived repair.py from a fresh directory with ding.wav alongside it and the original 2026-12-18 14-47-47.mp4 path as its argument. The script aligned the Mint notification at sample 17423667, subtracted the reference at channel gains 0.683238 and 0.684045 and verified all 17601536 stereo frames at 48000 Hz. Residual reference gain was below 0.000001. This measures the matched sound only.

Original and cleaned SHA256 respectively

    b38a10336ad881d552158e889141b114422491b3fa3420f7bb4e83489ef5e613
    6fd94779e75dfceaab484ccf5cab49919060a0e9ae622ebf0eb8e6718f2e5d21
