# Lighthouse sleep and studio shifts

Kit works overnight while Ruby sleeps. They share the studio in the afternoon and eat downstairs at seven. The new build still needs a walk through the lighthouse.

## December 21 build

From Games/TTW, use the one-launch .next_profile value TTW-LLR-Sleep-Studio with Steam 22380 and load llrroadrunner85. This profile copies TTW-LLR-Routines-Test and its local save pair. It enables Last Light - Island Sleep Studio and disables both earlier island variants.

Kit sleeps in east bed 875 from 07 to 14 and targets chair 884 from 00 to 06, 16 to 18 and 20 to midnight. Ruby sleeps in west bed 874 from 22 to 05 and targets chair 885 from 06 to 10, 11 to 12, 14 to 19 and 21 to 22. The evening starts are offset by one hour. There is no check that the stairs have cleared.

## Evidence and pending observations

Run from Games/TTW with PYTHONPATH set to /home/aaron/repos/last-light-radio/fallout-mod/scripts.

    sha256sum 'mods/Last Light - Island Sleep Studio/LastLightIsland.esp'
    python3 -B -c 'import audit_lighthouse_routines as a; a.ISLAND=a.Path("mods/Last Light - Island Sleep Studio/LastLightIsland.esp"); a.island()'

Before the dock change, SHA256 ebc27a49a08356b593e399a0122f6754ebce157baf0d9b52702abe48fcf2e05b. The staged plugin inspector showed sleep type 4 and chair type 6 before Home. Bed centers project onto connected triangles 1/89 and 2/35. Studio seats project onto 139 and 138. This checks centers only.

Watch 16 through 18 for both seated, 20 through 22 for the climb and Ruby going to bed, and 06 through 07 for Kit coming down. Check midnight continuity and bed exits. In the previous session an actor appeared elevated at the beds. Cause unknown. The earlier console rejected 13000824. Check the live reference by clicking the actor before using package queries.

## Dock update

The ramp was tilted sideways above the water. The next launch uses TTW-LLR-Sleep-Studio with installed SHA256 5313c6d075ef42659e36604e592bf1a234c16cfb8b608eeda523ff9dc410f22b. Walk both ways and inspect both edges in game.

In Games/TTW compare tmp/llr-sleep-studio/LastLightIsland.esp with tmp/llr-sleep-studio/dock.esp using llr_records.records with tags WRLD REFR. Replacing only the body of reference 0993 in the earlier file reproduced the new bytes. For MetalPlank01 local Y from -173 to 169 and top Z of 2, scale 1.34 and slope 225/360 predict X 172 to 560.62. The projected surface at X 190 and 550 is Z 27 and 252. Runtime rotation and collision remain unconfirmed.
