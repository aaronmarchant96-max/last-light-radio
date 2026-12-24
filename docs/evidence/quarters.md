# Home at the lighthouse

The front doorway is open again. Kit and Ruby share a queen bed, Len's single sits along the northwest wall, and the desk by the door is set up for repairs.

## Placement and use

The Night profile uses the original side-wall lift placement. The two landings are offset. Each header has an elevator sign naming the destination. The middle enclosure and extra headboard are retired. The shared queen uses one west-side entry. Ruby sleeps from 22 to 05 and Kit from 07 to 14. Neither rest package targets Len's bed.

The desk has a destroyed radio, a pickup 10mm pistol, scrap, tools, electronics and a separate repair list on the clipboard. Kit's dial readings remain. The stove moved along the wall. The cabinet and fridge stayed fixed. The tin, pot and shopping list have new positions.

## Checks and reproduction

From /media/aaron/FA601A4A601A0E4F/Games/TTW/tmp/quarters see results.log, bed-fit.log, before.esp and sha256.txt. Set PYTHONPATH to /home/aaron/repos/last-light-radio/fallout-mod/scripts and the absolute TTW/tmp/llr-night/lib directory. Run python3 -BWignore verify.py and python3 fit.py. The installed files matched the manifest. The plugin SHA256 is ab0a343d93113953bbb6156ea0ed52cbe879f762e4cae7fc9226dd0255171728.

The check compares all changed records with the stair build, checks both sleep targets and times, the four lift links against the earlier side-wall build, all twelve door links, the desktop footprints, and counter heights. Projected stove clearance changed from -14.7 to 10.7 units. Both furniture entry samples reached the door triangle in the navigation graph. These checks cannot establish actual sleep animations, sign visibility, object settling or clearance in an existing save. Verify after a full restart. No relaunch performed.
