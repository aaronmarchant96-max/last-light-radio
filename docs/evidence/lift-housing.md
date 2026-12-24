# Ground floor lift

The lift lines up with the studio. The entrance now faces a vented steel service panel. Walk around the side to reach the gate.

## Placement

Both gates face into the room at (1921, 1580). The buttons sit at (1971, 1578). The landings use (1920, 1640). The case spans X 1851 to 1991 and Y 1507 to 1580. Its rear is 114 units ahead of the entry arrival point. The center path is occupied. Navigation data is unchanged. Check both side routes, collision, overhead fit, resident movement and both stops in game before signing off.

## Local verification

Run python3 -BWignore verify.py under /media/aaron/FA601A4A601A0E4F/Games/TTW/tmp/liftcase. See verified.log. Compared with before.esp only the header, four lift references and new C5F and C8C records differ. All 12 links are reciprocal. The upper gate and control poses match the backup. The static collision box reads back with half extents of 69, 28 and 128 scene units. Installed files compared byte for byte against the staged output.

- LastLightIsland.esp SHA256 df93376fa5c97d9e91e5075b580055496f2766ac72531a98d029c31192365d22
- LiftHousing.nif SHA256 a0ee63daa3eabb01644a68eebc606097a8953e559667ad1bfd7f84e52364c328
