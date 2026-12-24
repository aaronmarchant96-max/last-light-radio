# The walk home

The stair walls lead from the musicians upstairs to a portrait of Kit and Ruby near home. The couple sleep side by side. Len's old single stays beside them.

## Placement

The Night build uses eight framed prints from the station sheet with individual warm lights. Four game objects break up the sequence. Each sits on a measured wall face between windows. The frames have no collision. The clock, painting, poster and bulletin board use the original game models.

The joined singles share a new headboard. Their two original furniture references face outward for entry. Len's single has no assigned sleep package. Test all three in game. Check both sleep routines during their scheduled hours. Verify the right aisle under the stairs, the lamp and shadows on the walk down. This is a placement check, not an in-game result.

## Local checks

In /media/aaron/FA601A4A601A0E4F/Games/TTW/tmp/stairart run python3 -BWignore verify.py. For clearance.py set PYTHONPATH to /home/aaron/repos/last-light-radio/fallout-mod/scripts:../llr-night/lib. See verified.log, clearance.log and sha256.txt. The twelve wall pivot offsets matched the selected planes within 0.004 units. The stair underside measured 206 and 142 units over the two sampled outside entry points. These are point samples. Lighting, movement and save state need playtesting.

The comparison against before.esp shows only the header, beds 874 and 875, card A41 and bedside group A5A through A5C changed. New records occupy D00 through D09 and D10 through D25. All previous packages, lift links and office records match. The installed plugin and nine new meshes passed sha256sum -c. Plugin SHA256 36a4f8c4af7a86d5aff87d4d5a94b572dd7f72d15af3a17b6c1f76b5dc98a984.
