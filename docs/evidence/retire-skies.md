# Under Forgiving Skies

Aaron retired this early Gemini track on December 17, 2026. Its overt setting references and tone no longer fit the station.

The [director patch](../../fallout-mod/scripts/retire-skies.patch) drops daytime block 0-30 including the introduction and overnight block 1-7 after assembly. Old playback positions for either block reset on restore. Source recordings, cue sheets and continuous masters are unchanged.

Run python3 -B RadioDominion/LastLight/test_director.py from Games/TTW. The suite passed with 23 daytime and 10 overnight music titles, including shared songs. Both retired positions passed restore tests. The installed artist checks passed. The restarted director reported 173 blocks. The original MP3 still matches the [manifest](../../music/TRACK_MANIFEST.md).

Installed SHA256

    9e039f7d961f1cf7771179c55165899c7244df2399bcab4b13b348cf5cc7fdaf  director.py
    2ac7b1132f052704fed887fbbad907dd7869f36caab4524ec10cc04e15f71b8e  test_director.py
