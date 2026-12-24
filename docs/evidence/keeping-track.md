# Keeping Track

Kit explains why he collects the music people are making today. [Listen to the local copy](../../../Downloads/Last-Light-Keeping-Track.mp3).

> You know, there's a whole lot of folks out there spending a whole lot of time trying to put the old world back together.
>
> And I suppose there's something to be said for that.
>
> But hell, somebody oughta be keeping track of this one.
>
> Last Light Radio.

## Rotation

The [scheduler patch](../../fallout-mod/scripts/keeping-track.patch) registers id-keeping-track as one station break eligible on either shift. It shares one 24-game-hour cooldown and uses the existing station break schedule. The current song finishes first. No forced play. The local service restarted with 207 blocks. In-game reception remains unconfirmed.

## Local checks

From Games/TTW run python3 -B RadioDominion/LastLight/test_director.py. The candidate passed selection at 02, 12 and 21, cooldown, return to music and the existing scheduler suite. The final mix increased voice gain before the limiter. Confirm startup with journalctl --user -u last-light-radio -n 4.

Beelink used Games/RadioDominion/Glasses/KeepingTrack/render.py with the existing Kit prompt. Local RadioDominion/LastLight/KeepingTrack contains the two sets of takes, mix.py, prior scheduler and tests.log. The 14.444 second mono 24 kHz master measured -21.5 dBFS mean and -4.4 dBFS peak via ffmpeg volumedetect.

    9e684ef569322aaaf260b1e4de4cf576d15d23084d24714becc38367be14fd14  KeepingTrack/keeping-track.wav
    7ce4c8c2d6a50790697df99de3a7c1855dfcbc5834b138f907015ade55b78395  director.py
    f18c3dcc8dbc76259e91b356326b1462b591203147890e79f211b3661441f704  test_director.py
