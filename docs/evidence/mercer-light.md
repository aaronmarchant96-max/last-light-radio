# Finding the mail slot from the skiff

The lamp now casts a warmer pool lower on the sign. Pale raised-looking letters, dark lower edges and worn paint pick out the red mailbox. The slot remains decorative.

## Installation and review

Use Steam 22380 with TTW-LLR-Mercer-Landing. The running session was left open. After restart, approach from the skiff at 22 and again by day. Compare from position 90, 1890, 34 facing 177 degrees, then walk up to the slot. Check that the logo stays legible and that the lettering catches the eye without looking luminous. In-game review is pending.

The generator places reference DA0 at 100, 1711, deck plus 92, down 24 units and forward 5. It reuses C60, the steady amber window light with RGB 255, 190, 112 at scale 0.38. This is a lower point light, without a directional cone. Letter relief is painted. No new mesh, collision or scripts.

## Verification and rollback

From Games/TTW set S to the repository fallout-mod/scripts directory. Run the checks below. Compare the installed plugin to tmp/shore/amber/before/LastLightIsland.esp with check_day.read. The same backup folder holds textures/llr/mercer.dds. Restore those two relative paths under mods/Last Light - Mercer Landing to roll back. The plugin hash in mercer-radio.md predates this change. Its four radio overrides remain in place.

    python3 -B "$S/stage_shore.py" --check
    PYTHONPATH="$S:$PWD/tmp/llr-night/lib" python3 -BWignore "$S/check_shore_meshes.py"

Both passed. Only DA0 changed among 857 records compared with the prior landing. Two mercer_landing.paint calls matched byte for byte. Compare the old and new RGB textures with ImageChops.difference and getbbox. The first pass reached x=845 because grain strokes sampled the rim. Isolating the plate reduced the final bounding box to (0, 730, 751, 1019), exclusive upper bounds. The mesh is unchanged.

    94d23a52d8d24c68adfd8922e1014abc9195646495e9def6d2955eb7196e3626  LastLightIsland.esp
    5ad02a3dd35e95c2b6d489ceee1f741f46d2aec50603645164d113fe95efb14c  textures/llr/mercer.dds
    29ee6ae943830cef86769e08a2b337b0a16463f87466bae8f0ea9ec3e54aaf87  meshes/llr/Landing.nif
