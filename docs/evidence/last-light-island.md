# Lighthouse inspection, 2026-12-16

The existing tower provides a starting layout for the island. These measurements cover selected pieces only.

## Reproduce

Open the installed PointLookout.esm in FNVEdit. Find the named base records, follow Referenced By to each placed REFR and inspect DATA position and rotation. Match the low six hex digits because load order changes the prefix. Values below use degrees converted from stored radians. All listed placements have zero pitch and roll.

| Reference | Base after DLC04Lighthouse | X | Y | Z | Yaw |
|---|---|---:|---:|---:|---:|
| 00C1A2 | 01 | 19632 | -20624 | -80 | 345 |
| 00DD3D | LightMech01 | 19631.2676 | -20624.1855 | 3386.1584 | 350 |
| 00DD3F | Light01 | 19630.9668 | -20625.3164 | 3506.1584 | 175 |
| 010848 | Interior01 | 1920 | 1968 | 6120 | 270 |
| 010870 | SecretDoor01 | 1920 | 1968 | 6120 | 270 |
| 010849 | InteriorStairs | 1920 | 1968 | 6120 | 0 |
| 010855 | InteriorStairs | 1920 | 1968 | 6404 | 180 |

Keep interior and exterior coordinates separate. The exterior mechanism and tower belong to different cell groups. Search script source for DLC04LighthouseLightFXQuest, DLC04LighthouseLightFXTrigger01SCRIPT and DLC04LighthouseSecretDoorSCRIPT. Stage 10 and 20 calls exist. Rotation and door behavior in a new cell remain untested.

Compare ApplyEdition.txt WriteStringToFile calls with director.py read_clock() and its ValueError handler. Both tuned and off records contain four fields. A fifth fails tuple unpacking. Inspect the clip selection starting at kind = 'music' and the ffplay command before changing scheduling.

## SHA-256 from read-only inspection

- PointLookout.esm c27a7530cd80aa2adf1c1c7cd91bc45830b235ead569af0061cc41ec7fff4c7a
- director.py f6f433a19958bd05be1feb1bc9ded1319c40d066ee4b4e8a896336c3e93d959e
