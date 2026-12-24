# Alberta story references

The places and crops give the story familiar landmarks and names. Their postwar roles in Alberta belong to Last Light.

## Decisions

Aaron established Frank's history and Edmonton's work rules, tunnels and consumer culture in [Rulings 049 through 052](../../RULINGS.md#ruling-049---edmonton-and-the-caravan). [Ruling 053](../../RULINGS.md#ruling-053---calgary-and-west-ed) records the names, location, trade and cultural direction. The earlier proposal to centre the settlement at the Stampede Grounds is superseded.

[Ruling 054](../../RULINGS.md#ruling-054---the-stanley-cup) records Aaron's December 19 decision that the Cup is genuine. The earlier suggestion that its authenticity might be a running joke is retired.

[Ruling 055](../../RULINGS.md#ruling-055---hockey-fame-in-alberta) records Aaron's decision about the players' standing in Alberta and American unfamiliarity with the sport. The goaltender joke illustrates the difference and remains a draft.

[Ruling 056](../../RULINGS.md#ruling-056---the-one-great-game) records the small cult's belief in Gretzky's return. The comparison to the Children of Atom describes the idea behind the cult. No affiliation has been established.

[Ruling 057](../../RULINGS.md#ruling-057---the-sacred-rink-in-red-deer) records Aaron's choice of the Rebels' old arena, the care of the ice and the pilgrimage to Red Deer. The means of maintaining the ice remain open.

[Ruling 058](../../RULINGS.md#ruling-058---c-town) records Aaron's choice of C-Town, a nickname he knows locally, for postwar Calgary.

[Ruling 059](../../RULINGS.md#ruling-059---winter-in-west-ed-and-c-town) records Aaron's December 19 description of winter hazards. The influence of radiation on Chinooks is fictional. It establishes no particular nuclear strike location.

[Ruling 066](../../RULINGS.md#ruling-066---kylar-kennedy) follows Aaron's December 19 artist credit for "Bring Stanley Home" and his confirmation that Kennedy is C-Town's most famous musician. Aaron specified travel to other provinces and no visits to the United States. The provinces and the route a recording might take south remain open.

[Ruling 067](../../RULINGS.md#ruling-067---frank-and-ellie) follows Aaron's December 19 revision after "Raise One High, Alberta". Frank met Ellie in West Ed. This replaces the sibling account. The deadline was Ellie's and they boarded the caravan together before it expired. The proposed encounter with survivors remains open.

[Ruling 068](../../RULINGS.md#ruling-068---frank-asks-for-kylar-kennedy) records Aaron's December 19 decision after discussing Frank's childhood in C-Town and the song "Raise One High, Alberta". Aaron confirmed Frank requests the song. Ruby taking the call and playing it immediately are draft choices.

## The 2013 Stampede

The [Calgary Stampede's Sam Centre](https://samcentre.calgarystampede.com/explore-and-learn/stampede-through-the-years/chapter-4) records "come hell or high water" as the city's rallying cry after the floods. [Ruling 060](../../RULINGS.md#ruling-060---c-towns-slogan) preserves Aaron's wording for postwar C-Town, "Through hell or high water."

[Ruling 061](../../RULINGS.md#ruling-061---who-holds-power-in-alberta) records Aaron's political descriptions of both cities and how each motto reflects who makes decisions. The ruling families have yet to be named.

[Ruling 062](../../RULINGS.md#ruling-062---making-a-living-in-alberta) distinguishes C-Town's success as a trading centre from its residents' limited opportunities to build personal wealth. West Ed offers the greater chance of making a fortune.

[Ruling 063](../../RULINGS.md#ruling-063---meetings-at-southland) records who brings people together at Southland and how little comes of long-term planning. [Ruling 064](../../RULINGS.md#ruling-064---clayton-jennings) identifies Clayton Jennings. Aaron supplied the visitor and local exchange. [Ruling 065](../../RULINGS.md#ruling-065---claytons-complaint) establishes the irony of Clayton's complaints. His reasons for holding back remain open.

## Reference checks

The [City of Calgary site map](https://www.calgary.ca/content/dam/www/programs-services/parks-recreation/recreation-facilities/athletic-parks/tom-brook-athletic-park-map.pdf) places Southland Leisure Centre at 2000 Southland Drive S.W. The map does not define a future wall.

The [Fallout 4 item listing](https://www.gamerguides.com/fallout-4/database/consumable-items/food/razorgrain) spells razorgrain as one word. This checks the name only. No in-game crop records or assets were added.

## Canadian strike records

December 19, 2026. No reviewed record identified a Great War detonation in Edmonton, Calgary or Red Deer. Their physical damage, losses and rebuilding dates remain open. This is a limited search, not evidence that the cities escaped the war.

- ThePitt.esm INFO 080045B0 lists Ronto as a possible home. INFO 080073D7 compares the Pitt's strength to Ronto's. Neither identifies a blast or describes the remaining buildings. The identification with Toronto is an inference.
- FalloutNV.esm 00024E9F describes the annexation and resources. 000CB4FF advertises Vault-Tec accommodation in annexed Canada without naming a city. HonestHearts.esm 0100D92D recalls the occupation. None supplies a strike list.
- The [television episode recap](https://www.avclub.com/fallout-recap-season-2-episode-7) places the Uranium City camp scene before the war. [Historical background](https://nerdist.com/article/united-states-annexation-of-canada-in-fallout-games-series-explained/) places the town in Saskatchewan.
- [Mothership Zeta](https://www.gamerguides.com/fallout-3/guide/fallout-3-walkthrough/mothership-zeta/this-galaxy-aint-big-enough/1-decompression-ch/9-xenotech-expert) features a postwar alien weapon. Do not use an inferred location from that scene to assign damage in 2077.

From Games/TTW run the following with PYTHONPATH pointing to the repository's fallout-mod/scripts directory. This checks English text embedded in selected records, excluding images, audio, other games and other record types. IDs use local file prefixes.

    python3 -B - <<'PYTHON'
    from llr_records import nv, records, Path
    import re
    pattern = rb'(?i)\b(Canada|Canadian|Ronto|Alberta|Edmonton|Calgary|Red Deer|Toronto|Vancouver|Ottawa|Manitoba|Saskatchewan|Montreal|Quebec|Winnipeg|Yukon|Halifax|Ontario)\b'
    for root in (Path('mods/Tale of Two Wastelands'), nv.parent):
        for file in root.glob('*.esm'):
            for tag, form, _, _, data in records(file, 'DIAL INFO TERM NOTE BOOK MISC QUST MESG'):
                for hit in re.finditer(pattern, data):
                    print(file.name, tag, hex(form), data[max(0, hit.start()-60):hit.end()+80])
    PYTHON
