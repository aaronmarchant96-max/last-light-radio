# Inside the lighthouse and down to the water

Kit's workbench sits beside the power equipment. A visitor can read who sent Ruby the drawing. A sloping gangway connects the high boardwalk to a small landing and a stationary rowboat.

## December 21 Studio build

The v8.8 interior checkpoint moves the workbench as a set, including its light and the radio repair supplies. The sink backs onto the straight west wall of the entry. The plumbing sound follows it. The wall map keeps Nell as the listener who draws the lighthouse. Ruby's outgoing letter and Kit's reception log already identify Nell and her dad.

The landing uses separate local reference numbers starting at 0980. New references are assigned to cells by their origins. The existing island terrain, doors, actor records and travel marker stay the same. Boat03a is scenery. Ruling 075 travel, actor routes down the ramp and wildlife are separate work.

## Reproduction

Use Games/TTW as the working directory. Steam 22380 launched Mod Organizer with --profile TTW-LLR-Studio run -e "New Vegas" using the one-launch .next_profile file. The Studio plugin and load-order lists were backed up before placing LastLightIsland.esp before its dependent LLRKitVisit.esp. The original upstairs save is llrbeforeisland.

The interior checkpoint keeps the previous record IDs and changes 15 placed references. Its LastLightIsland.esp SHA256 is 7293a90c388bd0e3c3aeea3a5819d4647ab9b6a4ca98cbcbda621c578a0e379b. The previous island plugin, mail texture, profile lists, save pair and comparison script are in backups/llr-interior-review-20261221.

```sh
export PYTHONPATH="$HOME/repos/last-light-radio/fallout-mod/scripts"
b=backups/llr-interior-review-20261221
o=backups/llr-island-v8.8-20261221
python3 -B "$b/verify.py" "$o"
python3 -B tmp/llrhome/check.py "$o"
(cd 'mods/Last Light - Island Test' && sha256sum -c "../../$o/SHA256SUMS")
```
