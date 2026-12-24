# Ruby sings live

Kit and Ruby introduce a recording from a little bar by the river. The station plays the complete second take, waits four seconds, then brings the older couple back. The first take stays archived.

## Scheduling

The shared director selects ruby-live at a song boundary while tuned from 19:00 inclusive to 22:00 exclusive. It gives due ads and couple segments priority, then follows the special with music. The 24-day minimum gap runs from selection in the shared rotation history. Loading, waiting or retuning can interrupt normal listening. Passing 22:00 alone does not cut the segment short.

The founding broadcast already follows Len's disappearance. This introduction makes no claims about his fate. A current verified editor entry with len_status set to resolved suppresses new starts. There is no automatic Len quest detection here.

## Reproduction and results

From Games/TTW use RadioDominion/LastLight as the station folder. Run these checks with the original local assets.

    cd RadioDominion/LastLight/Mama
    sha256sum -c SHA256SUMS
    mkdir -p stage/Mama
    python3 -B mix.py ../../music-inbox/Ruby-Mercer/Mama-Gave-Me-a-Name-Take-2-OBS.flac
    cmp stage/Mama/Ruby-Mercer-Live.wav Ruby-Mercer-Live.wav
    cd ../../..
    python3 -B RadioDominion/LastLight/test_director.py
    journalctl --user -u last-light-radio.service -n 3

The Beelink rendered 15 host lines. Ruby's short laugh reuses her synthetic Velvet Valentines take. Automatic transcription matched the spoken lines. The mix check compared the entire decoded 48 kHz stereo 16-bit song with the corresponding broadcast frames. It verified 192000 silent frames and subsequent audio. The song runs from 22.02 to 337.22 seconds. Ruby returns at 341.22. Total duration is 356.43 seconds.

The staged tests passed rotation, timing, restore, ad separation and silent ffplay. The restarted director logged 163 blocks. Rotation restored 0-Neon at 22.20 seconds. The [director patch](../../fallout-mod/scripts/ruby-live.patch) applies to the pre-install scripts in Games/tmp/ruby-mama/take2/before. No game restart or plugin edit was needed.

SHA256 in source, broadcast and director order

    d979478c451e71165c363062fe497871fb3ad01a079996551ede26fa04a00601
    fe5ca343b639a84873e029d69ba107274c330c8995d3646f46118831e19c9878
    96694658f9d03dea9b1b6e3b9d1a9ae7055c2825201d7de2d8fd72ddaf56d16d
