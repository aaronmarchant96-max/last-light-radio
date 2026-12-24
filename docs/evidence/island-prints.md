# Studio wall prints

The upstairs booth now has a lighthouse print, Kit Mercer's After Midnight and Wasteland Curiosities posters and a quiet reminder over the rear panel.

## How the artwork loads

The builder uses [island_prints.py](../../fallout-mod/scripts/island_prints.py) to typeset the prints. It requires Pillow and Nimbus Sans Narrow bold and bold oblique fonts from urw-base35. Install the entire output directory, including textures/llr. The original game supplies the poster shapes. Alternate texture sets only affect the new wall decorations. The ON AIR print stays on the wall regardless of playback state.

## Reproduction

Use the Games partition. From Games/TTW build into an unused directory and compare with the snapshot.

```sh
python3 -B ~/repos/last-light-radio/fallout-mod/scripts/build_island.py tmp/check-island-prints-844
(cd tmp/check-island-prints-844 && sha256sum -c ../../backups/llr-island-v8.4.4-20261220/SHA256SUMS)
```

Launch Mod Organizer with `--profile TTW-LLR-Studio run -e "New Vegas"`. The pre-print save llrbeforeprints is downstairs. The upper booth is at the top of the spiral.

On December 20, 2026 the installed plugin and four textures matched a separate rebuild. The plugin SHA-256 was c414b0b879e170318312293d3e885c551b9f7f979242ae21f3d28d0e7a7f2a17. All existing non-header records matched v8.3.1. The additions were three texture sets, four static models, four placed prints and three lights. The live stair climb reached the booth and all four designs rendered. The sign blooms at oblique angles.

## Wall placement

In v8.4.1 the sign center rises from 8900 to 8994. Both show posters are centered at 8928 and the station print at 8852. The Wasteland Curiosities poster now follows the next panel at 150 degrees. Only DATA on local references 0A39 through 0A3F changed in the parsed plugin comparison. The four textures matched v8.4. The installed plugin SHA-256 is ffc2e823d6a099b3e6b5492383f050ab72492a4db4133437f4751aafd23346b3. Use Studio save llrprintview to check the shelf edge and doorway from across the room.

Live inspection showed a gap below After Midnight and above the shelving, clear wall between the Wasteland Curiosities poster and door surround, and ON AIR centered above the red panel.

## Host credit

Kit Mercer hosts After Midnight alone under [Ruling 022](../../RULINGS.md#ruling-022---first-words-lens-clicker-and-the-two-radio-endings). The v8.4.2 texture correction changed only textures/llr/print1.dds. Its SHA-256 is 57239675cf7dae9b80a25eccc6335a61f041f9a058ccaf7d0d18a4aef6db9b8e. The plugin, normal map and other two atlases matched v8.4.1 byte for byte.

## Flying saucer artwork

The [After Midnight print](../../fallout-mod/art/after-midnight-ufo.png) includes the host and title. The builder fits the full image into the 470 by 608 poster region. The installed v8.4.3 print1.dds SHA-256 is 470e390d90b7ba6c8ba21db57360784efca5e46cd4968adba9e71b8bd95b3822. The other textures and plugin matched the previous installation. The new texture was verified on disk only.

## Show posters

Version 8.4.4 uses the [coffee artwork](../../fallout-mod/art/after-midnight-coffee.png) and [retitled cow artwork](../../fallout-mod/art/wasteland-curiosities-cow.png). All installed files matched the backup manifest on disk. The plugin and station artwork were unchanged. In-game inspection is pending.

## Ground floor and Hazel

The downstairs desk now carries Hazel's first signed biography. The upstairs booth has her green gown poster. The collectible uses the standard paper note model and a written signature.

The v8.5 build moves the console and crate away from the bottom step and adds four lights. Comparing records against v8.4.4 showed changes only to the header and references 086E and 0870, with nine new records. The backup at Games/TTW/backups/llr-island-v8.5-20261220 includes local artwork, scripts and SHA256SUMS. The artwork is ignored by Git. The installed plugin SHA256 is 69a21e1a7ce032adf72e2e8e2ad96988215d48fba190fd1fd9dd98c12b5c3113. The five installed textures and plugin passed sha256sum -c.

Use Steam 22380 with the one-launch .next_profile override TTW-LLR-Studio. Load llrgroundbefore for the stair approach or llrkitview for the booth.

## Living quarters

Kit and Ruby eat and sleep downstairs. The studio remains upstairs. Find Ruby's handwritten reminder on the place setting and Hazel's signed biography on the table between the beds.

The v8.6 build uses a dining table and two chairs, a kitchen along the west curve, reading lamps and separate repair and power equipment. The hosts start downstairs. There is no automatic shift or path to the studio. Readable notes use the standard game model. This replaces the v8.5 card location.

From Games/TTW run the following with the local artwork present.

```sh
python3 -B ~/repos/last-light-radio/fallout-mod/scripts/build_island.py tmp/check-quarters-86
(cd tmp/check-quarters-86 && sha256sum -c ../../backups/llr-island-v8.6-20261220/SHA256SUMS)
```

The installed plugin SHA256 is ca77d43ee1cb8543bd84adf99c71b33f5612e185f34b326f1647c8337512da1e. All six output files matched the local snapshot. A record comparison against v8.5 counted 29 additions and 10 retirements. Retained references kept their base forms. All placements above elevation 6500 kept their positions. The remaining ground-floor desk is the repair bench. New base objects checked against FalloutNV.esm have no attached scripts.

## Entrance repair

The main entrance should fill the red frame. The pantry now faces into the room and the lighting around the fridge and supper table has been reduced.

Studio v8.6.1 uses the unscripted FalloutNV.esm door 00014D51, matching PointLookout.esm reference 0A00F080 at scale 0.97. Its local vertical bounds are -87 to 87. The outside door has bounds 0 to 176 and a perpendicular axis. Reusing it indoors caused the floating edge. Both teleport records remained byte-identical to v8.6. The changes were limited to local references 0821, 0862, 0863, 0A42 and 0A61.

An independent rebuild and the installed files matched Games/TTW/backups/llr-island-v8.6.1-20261220/SHA256SUMS. The plugin SHA256 is 3f9f9e2b9b704eef8c4d53ed36586cda000d7387fbbc88dd77603eae057bed04. Use the living quarters reproduction command with the v8.6.1 backup and a fresh output directory. Save llrbeforedoor is a v8.6 fallback.

Live verification in Studio showed the closed door filling the red frame, the Open prompt at the entrance, travel to the pier and return facing the dining table. The pantry shelving faced inward. Individual note pickup and companion navigation were not tested.

## Kitchen alignment

The fridge and range face the open floor between the kitchen and dining area. The range needs clearance behind its controls because its origin is near the oven door. Its local Y bounds run from -8 to 95. The fridge has a central pivot.

Studio v8.6.2 changes only local references 0A50 and 0A51 from v8.6.1. The fridge yaw is 240 degrees. The stove is at (1722, 1756, 6122) with yaw 230 degrees. Both the installation and an independent rebuild matched Games/TTW/backups/llr-island-v8.6.2-20261220/SHA256SUMS. Plugin SHA256 is 30292dd848ffd4b7f2e966509df212088db8b990bdcdbef7cf9743add07402f5. Use the same build command above with the v8.6.2 manifest. The Studio save llrkitchenbefore includes the trial fridge rotation.

## Power equipment

The electrical panel follows the east wall with space in front of its switches. Studio v8.6.3 moves 086E to (2270, 1870, 6122) at 200 degrees. The control face uses the local X axis. Only the stove, fridge and panel differ from v8.6.1. The Studio save llrstaircheck looks down from the stairs.

An independent rebuild and the installation matched Games/TTW/backups/llr-island-v8.6.3-20261220/SHA256SUMS. Plugin SHA256 is 86071c4c2cdf6f87eeb6b409a038cc7006ef5810dc49fc39a92f43d4eb63e948. Launch Steam 22380 with TTW-LLR-Studio in Games/TTW/.next_profile for one launch.

Live check from llrstaircheck showed both oven doors, fridge handle and the switch panel facing the open floor. Local captures are Downloads/LLR-Kitchen.png and Downloads/LLR-Power.png.

## Listener mail and design saves

Studio v8.7 adds Nell's drawing and reception map, a pantry, personal belongings and ambient sounds. NPC authoring starts from separate saves in TTW-LLR-Studio. Use llrprecreator to return, llrkitdesign for Kit and llrrubydesign for Ruby. These are player appearance copies created with player.CopyFaceGenFrom 13000803 and 13000804 in this load order. Use ShowRaceMenu, accept, then make a separate new save. The island NPC records are unchanged by the editor. Permanent face transfer has not been tested.

The installed plugin SHA256 is ed97ab98ac9758f544fe44b98f370db197cefaf22da922d8b944c0e5b3ddfb86. Games/TTW/backups/llr-island-v8.7-20261220/SHA256SUMS matched all 13 installed and independently rebuilt files. Steam 22380 consumed the TTW-LLR-Studio .next_profile override. The local check in Games/TTW/tmp/llrhome/check.py validated the package and sound links, original door destinations and six mono PCM files. The board and furnished shelves appeared in game. The sink needs realignment beside the entrance. Full daily pathing, in-game sound levels and all note pickups remain unverified. The navigation geometry was adapted from Point Lookout with only the lower door link. The global navigation index was not replaced.

## Kit's finished appearance

Studio v8.7.1 uses Aaron's final Kit design on the lighthouse character. The island builder loads [the face settings](../../fallout-mod/scripts/kit_face.json) independently of the player. Ruby and the separate studio lab are unchanged.

The player record from llrkitfinal supplies the race, hair, length, hair color, eyes, beard and all 130 face values. Two head parts appear before HNAM, Eyepatch 00073D56 and Doom Rider 000BCBF2. The hairstyle is Blast Back 000AAE63 and the eyes are Green 00004252. Forms are from FalloutNV.esm. The local exporter in Games/TTW/backups/llr-kit-final/export.py checks the source hash before reading that specific save. The folder also preserves the matching NVSE companion. No save was edited.

The llrkitfinal.fos SHA256 is 1c26699bd2f5b4a7f9bd774fde8d42066ee8c7435be751e0b16d023f039c98bb. The installed plugin SHA256 is 921dd23abdd9a41db759d5e712e484e42444efac290eb8c83b4c9181e123ad2c. All 13 installed files matched Games/TTW/backups/llr-island-v8.7.1-20261220/SHA256SUMS. Comparing parsed records with v8.7 showed only local NPC 0803 changed. Concatenating FGGS, FGGA and FGTS reproduced all 520 bytes from offset 447399 in the save, taking four bytes per five-byte field. The one-launch Steam 22380 profile is TTW-LLR-Studio. Use llrprecreator to view the host with the original player.

The rebuilt files also matched the manifest. In game, the Talk prompt identified Kit Mercer with both beard and eyepatch visible. The HUD was restored after capturing Downloads/LLR-Kit-Mercer.png. Load llrkitmercer to stand facing him with the original player.

## Kit's work clothes

Kit wears a leather vest over a faded long-sleeved shirt and carries supplies for the repair bench. The older llrkitjacket save records the Merc Adventurer preview and contains extra test clothing.

Studio v8.7.2 changes only the inventory fields of Kit's island character, local form 0803. The five entries are Ranger Vest Outfit 0011F87C, wrench 0005B6D0, duct tape 0013B2B2, sensor module 00022109 and pencil 0005B63C. Tools are inventory items. The vest supplies the visible satchel strap. Neither the host's face data nor Ruby's record changed.

The installed plugin SHA256 is 7f42b47a0af94dc9518847c21fb55aae9ff6a25efbfa9969851ac0d787bc07c7. All 13 installed files and an independent rebuild matched Games/TTW/backups/llr-island-v8.7.2-20261220/SHA256SUMS. Steam 22380 uses the one-launch TTW-LLR-Studio profile.

## Last Call

Kit keeps his hair uncovered and carries Last Call, a scoped .44 Magnum, with 24 standard rounds. The sheriff's hat was removed after the live preview. His vest and four repair and writing items remain.

Studio v8.7.3 adds a local weapon at 080E. All subrecords apart from EDID and FULL match the TTW scoped revolver 0600434D, including its model, ammo list, first-person reference and repeated sound fields. Only the header and Kit's inventory changed among existing records. His face and Ruby remain untouched. The live form number depends on load order.

The installed plugin SHA256 is 5e21445e086c0a21345e6c703c5b8a9693f954e7afd20284c8e05f7a29219b14. All 13 files in the installation and an independent rebuild matched Games/TTW/backups/llr-island-v8.7.3-20261220/SHA256SUMS. Use Steam 22380 with the TTW-LLR-Studio one-launch profile. The fallback save llrkitvest predates Last Call.

Kit was wearing the vest with no hat. ShowInventory on 13000824 reported one LLRKitLastCall and 24 Ammo44magnum. The gun was initially carried. After equipitem 1300080e, ShowInventory reported it worn. The Studio save llrlastcall preserves that equipped state. Other saves may leave the gun in inventory.
