# Upstairs studio

The office has a clear lift entrance and separate displays for records and station paperwork.

## Scope

Reviewed 2026-12-21 23-49-01.mp4 at 18, 20, 26, 40, 51 and 66 seconds. In TTW-LLR-Island-Night the two inner wall faces now carry four sleeves each beside the schedule and photos. Moved the rack, raised lights and retired nine props. Test on a fresh launch from llrpreradio01. Check wall depth, desk exposure, rack contact and lift access in game. Visual results pending.

## Checks

Under /media/aaron/FA601A4A601A0E4F/Games/TTW/tmp/office run python3 -BWignore check.py and compare verified.log. The checker permits two turned desk intercoms and four moved lights against Lift and separately checks the complete changed ID set against original.esp. The earlier Lift preservation count in its output omits these six differences. All 12 door links passed. Only the header, 0886, 0887, 089D, 089E, A3D, A3E and C70 through C83 differ from Night. Original backup and source baseline matched 37243e1e792e5247aa79476352ca9452c86d847a1fe85f01b6030cea97fadc8f. First pass LastLightIsland.esp SHA256 2e5986d34dddc76a8ca1593a766caee42e503fe7314f9e65c3b2cf5a8c3178b4.

Second pass moves the rack 40 units along the wall away from the stair exit and turns both intercoms toward the chairs. Only 0886, 0887 and C78 differ from pass1.esp. Installed SHA256 117a6ecae94377e0f494a4cd8213eb8fea23b85fdc8580a5904a86a7c1706467. Check desk edges and stair approach in game.
