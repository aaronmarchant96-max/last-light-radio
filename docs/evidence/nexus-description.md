# Last Light listing sources

The [private listing draft](../../fallout-mod/nexus-description.md) covers the whole project. Keep the build table with the description so readers can distinguish the island from the radio and quest plans.

## Release boundaries

Use the [preview inventory](island-preview.md), [workshop yard](workshop-yard.md), [daylight dock and evening seats](island-boarding.md), [greenhouse](island-greenhouse.md), [shed](island-shed.md), [terrain comparison](island-expanded.md), [routines](island-sleep-studio.md) and [Kit's dialogue test](kit-visit.md). The [release plan](../../fallout-mod/island-release.md) and [rights policy](../../music/RIGHTS.md) still apply. Check the final archive before publishing.

## Story references

[Family history](../../fallout-mod/mercers.md), [Len](../../fallout-mod/quests/lens-last-sighting.md), [Frank](../../fallout-mod/quests/frank-doyle.md), [keepsakes](../../fallout-mod/quests/frank-keepsakes.md), [Buck](../../fallout-mod/quests/yesterdays-news.md), [Traveller](../../fallout-mod/quests/lindon-kelly.md) and [listeners](../../fallout-mod/the-people-listening.md). See [author decisions](../../RULINGS.md) 070 through 076 for Alberta, regional plans, record credits, travel and the first broadcast.

## Radio inventory on December 21

From Games/TTW run the inventory portion of [check_midnight_walk.py](../../fallout-mod/scripts/check_midnight_walk.py) through the song count with RadioDominion/LastLight on PYTHONPATH. Print sorted(set(c['title'] for c in songs.values())). The current local catalog returned 206 entries including 69 music entries, 27 daytime and 19 overnight song slots after filtering, 34 distinct titles and Ruby's separate special. The five Frank calls are included in the broader conversation category. This supersedes the earlier snapshot for listing purposes. Registration does not establish playback or permission to distribute.

See [programming](../../radio/PROGRAMMING.md), [recording room](../../radio/recording-room.md), [Debbie](../../radio/debbie-miller.md), [Frank calls](frank-radio.md), [Bruce](bruce.md), [water reports](purity.md), [Theta](theta-interview.md) and [independent playback status](first-walk.md). The public review tag contains samples/theta.mp3 and samples/README.md.

## Private beta edit

Aaron confirmed on December 21 that he holds publishing rights for his original Suno Pro music. Record this as the author's confirmation. It applies to his Suno Pro work. The [short listing](../../fallout-mod/nexus-beta.md) leads with the [Margaret exchange](dec18-songs.md). The full description and Theta excerpt remain available separately.

Local source under Games/TTW/RadioDominion/LastLight/December18. The sun.wav song digest is 838a38336edd3007495889dfb28f823f88ddb612cb8c788919422744ae2aa450. The margaret.wav mix matched f24440a09bc52405631e4d7807d9be008b82726030f43ca02427cbe151b8d3b8. FFmpeg silence detection at -46 dB measured 13.5681 to 15.6065 seconds. The preview uses the first 30 seconds with a three-second fade, encoded with libmp3lame at 192k. Last-Light-Margaret.mp3 in Downloads has digest e547d6f1b4b624940e0b330e8547721e9bede3dc469ae60b927b22024eead88f. The browser preview embeds the clip. The Markdown copy in Downloads links to its sibling audio file. Replace the local link when a public sample location is chosen.
