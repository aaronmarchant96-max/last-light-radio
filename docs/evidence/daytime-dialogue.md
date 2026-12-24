# Daytime conversations

Kit and Ruby usually return after one or two songs. An ad can add a third. Frank leaves one song before the next conversation is due. Availability and story rules still apply.

## Scheduling

The shared station counts music selections from 06:00 to midnight. The director starts with two songs, then draws from 1, 2, 2 after a conversation. The existing seven-day repeat limit for ordinary exchanges still applies. The [patch](../../fallout-mod/scripts/daytime-dialogue.patch) also corrects the Rubicon Ramblers path to RadioDominion/music-inbox.

## Evidence

The live history had six consecutive music selections at serials 159 through 164. From Games/TTW, python3 -B RadioDominion/LastLight/test_director.py exercised 100 distinct exchanges with intervals of one, two and three songs. A separate file check after the path correction found zero missing sources. The restarted service reported 164 blocks and resumed at 125.26 seconds. Live conversation spacing awaits listening. Backups are in Games/tmp/llr-dialogue-dec17.

Director SHA256 6571ed2850a71c081448a158984fc8e737c4ffe2aa8a24a89afd1e5cca286969
