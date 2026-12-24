# The island Kit and Ruby chose to live on

Aaron approved the exterior direction on December 22, 2026. Aim for the care already visible downstairs. The waterfront is where the couple receive visitors and relax. The yard keeps the station on air. The garden and lighthouse are home. Leave the shore wild and give the eye somewhere to rest.

## Standing rule for every placement

Before placing anything, finish the sentence "Kit or Ruby put this here because..." Give a specific reason for the object AND the spot. Work, comfort, hospitality, memories and pleasure all count. They can hang lights simply because Ruby loves how they look from the boat. A beautiful detail earns its place through the quality of its design and the view it creates. Empty space alone is never a reason. If a piece is mediocre, ill-scaled, floating, repetitive or in someone's way, improve it, move it or cut it. This applies indoors too.

## Approved work in order

These are design intentions. Reuse suitable pieces, choose among alternatives and leave out anything that fails the rule. Survey the local game assets before making more props.

1. **Arrival at Mercer Landing.** Remove the lone suitcase. Move the green highway sign away from the lighthouse door to the lower landing. Make a faded, hand-lettered timber sign with a small lighthouse, uneven boards, visible fasteners, rusted brackets and a hooded amber lamp. Lead with Mercer Landing, then Last Light Radio, 101.7 FM. Consider a small painted request to tie up or a tide warning. Check readability on arrival and when looking back. Give the skiff a believable berth with cleats, coiled line, tire bumpers against the actual edge, steps if needed and room to unload. Consider a small hand winch and secured fuel away from ignition. Ruby's weatherproof listener mail drop belongs beside the route up. Future gameplay could deliver letters, records and travelling musicians' holotapes to Ruby. Do not claim working delivery or radio unlocks until implemented and tested.
2. **Waterfront.** Preserve the planks, sightline, warm strings and two clear chair approaches. Give the fishing side a stained cleaning surface, secured rods, nets with floats, tackle, bait and traps or a fish cooler. Keep the couple's chairs, spool, beers, lantern and First Star scorecard together. Consider a battered beer cooler, ashtray, guitar protected from rain, folded blanket and salvaged windbreak. Use selective mismatched repair boards, iron reinforcement, damp edges, rope rails, bollards and visible cable runs. Keep the central lane open. Preserve a low warm pool at the chairs.
3. **Transmission yard.** Audit industrial assets from the Mojave, Capital Wasteland and Point Lookout. Keep the big machine only if it fits a small station. Set it on a foundation under partial corrugated shelter with exhaust, fuel, service access, a connected control panel and maintenance bench. Consider transformer cabinets, fuse boxes, ceramic insulators, grounded cable runs to mast footings, spare antenna sections, reels, weather equipment, windsock, locked tools, a log and a warning sign. Possible handwritten addition from Ruby under the power disconnect warning is "That means you, Kit." Keep the red mast beacon, cooler work lighting and a worn access path. Remove disconnected equipment. Preserve the skyline and the route to the shed.
4. **Homestead.** Give the shed a gravel or timber threshold, worn path, sheltered split wood, chips at the block, connected rain collection, fence repairs, tools and a cart if useful. Replace rigid laundry panels with recognizable draped garments, pegs and a basket or tub. Check whether the chopping spot and outdoor table intersect the lighthouse. For Ruby's garden, clear the approach through tall grass, ground the bicycle against a visible fence, choose raised beds, potting bench, irrigation, compost, watering cans and tools where they make sense. Preserve wild margins. Keep warm entrance and shed light, subdued greenhouse glow, and the dark north lookout with Kit's watch log. Correct strand endpoints and remove unexplained light sources.

## Evidence and restart point

The source walkthrough is /home/aaron/2026-12-22 14-54-37.mp4. Review 00:04 for the sign, 00:07 to 00:23 and 01:16 for the main dock, 00:24 to 00:30 for the lower dock, 00:30 to 00:38 for laundry, 00:39 to 00:49 for the mast and machinery, 00:49 to 00:59 for the shed and 01:00 to 01:12 for garden visibility. Local contact sheets are in Games/TTW/tmp/shore. The recordings show daylight. Check night separately.

Start from [the Aisles candidate](breakfast-aisles.md), preserving breakfast, the two navigation meshes, reference identities, both skiff directions, radio, interiors and local saves. Work in a separate mod and profile. Check mesh footprints, transformed surface heights, back faces, sightlines, door markers, furniture entries and persistent IDs. Compare daytime and 22:00 from skiff, ramp, lighthouse door and seated height. Test an existing save and fresh arrival. Keep the public package on hold. Record installed hashes, unresolved defects and next action below before switching tasks.

## Mercer Landing test checkpoint

The first pass across all four areas is staged privately. Steam 22380, Mod Organizer 2 --profile TTW-LLR-Mercer-Landing run -e "New Vegas", mod Last Light - Mercer Landing. Launched via Steam 22380. Day Test was already closed. The profile includes the paired llrpreradio01 copy and the portable radio dependencies. Start with the sign from the skiff, then check from the ramp looking down. The texture proof is Games/TTW/tmp/shore/Mercer-Landing.png. It is not an in-game screenshot.

- Arrival. Kit marked the safe boarding point with cleats and tire returns. The suitcase is initially disabled, preserving its reference. Verify the old save does not restore it. The three-board sign with lighthouse, lamp and red listener mail slot faces the arriving player from the south edge. Mail is scenery only. Check lamp intensity, sign angle during the first step and clearance from the boat.
- Dock. Kit's cleaning board and bucket moved away from the radio table. The net has cork floats. An insulated drinks chest sits beyond the scorecard and chair approaches. The chairs, spool and beer placements were preserved. Check the knives and tabletop after physics settle. No extra obstacles in the central lane were intended.
- Yard. Kit's turbine moved onto a pad under a corrugated shelter with service lamps. The two controls, tools, fuel, transformer and cable run are grouped toward the mast. Check actual facing, turbine clearance, open access, mast feet and cable termination. The added cable and canopy posts are visual. The pad has collision. Corrected string sockets and added a span on the shed side. Confirm the wires and light sources visually at 22:00.
- Home. Breakfast furniture and mugs moved out of the tower footprint to the garden. Ruby has two seed beds, a bicycle next to the line, and draped garments in place of rectangles. Kit's chopping spot and split wood moved into the shed yard. Barrel pipes now face the shed. Confirm contact with the actual siding, stump and axe placement, grass, and both chair orientations. Adjust the gravel trail if it is too broad. Outdoor props add no AI packages.

The remaining ideas above are options to evaluate after seeing this build. Avoid adding a winch, extra steps, windbreak, guitar, fence, more lights or decorative clutter unless the view or function warrants it. No automatic mail delivery, extra outdoor routines, or release packaging in this pass.

## Reproduction and limits

From Games/TTW, use the installed checks below. Running stage_shore.py without --check stages a missing profile only, from an unchanged Aisles candidate. Do not rebuild the regular island generator over this variant. Preserve the test before making another copy.

    S=/home/aaron/repos/last-light-radio/fallout-mod/scripts
    python3 -B "$S/stage_shore.py" --check
    PYTHONPATH="$S:$PWD/tmp/llr-night/lib" python3 -BWignore "$S/check_shore_meshes.py"
    python3 -B "$S/audit_release.py" . --profile TTW-LLR-Mercer-Landing

December 22, 2026. The plugin rebuilt byte for byte. All 840 existing records remain, 796 unchanged and 17 added. Both navmeshes, all actor packages, the original skiff reference, terrain heights and door pairs were preserved. Nine changed or new meshes passed vertex bounds and diffuse texture lookup. The original sign bounds were adjusted by one unit after inspection. Six new static models and eleven new references. The audit still reports four older Studio voice files with no matching lip files. See the limited first launch check below.

    SHA256
    14c6183ad910bea97ac1c93d59ec1b43ea4469d066b30ce4db82e3c1460ac168  LastLightIsland.esp
    42fa4be06d670539ddc55e801408a7916f2a6ff0d9b8d7d676cb4a33e406c270  textures/llr/mercer.dds
    1ea967ded11e5d892ffccfe182235a97d6d44f7c13fc1e08d55fb4e4705690df  meshes/llr/Landing.nif

## First live launch

The copied llrpreradio01 loaded with island index 19 and 203 blocks ready. Console travel using coc LLRIslandDock put the player below the pier. Setting the test position to 90, 1890, 34 facing 177 degrees showed the sign, mailbox and planks at night. Test the normal skiff arrival separately before drawing conclusions about the ferry landing. No save was manually written.

## Studio logo on the landing sign

The sign now draws the lighthouse and broadcast rings directly from the installed studioflag.dds. Only the three front board surfaces and the base paint atlas changed. The mail slot, text, framing, lamp, mounting, location and collision stay put. The plugin is unchanged. Inspect it after restarting TTW-LLR-Mercer-Landing. The earlier live launch predates this art revision.

Games/TTW/tmp/shore/brand/preview.png is a front-face render from the mesh UVs. The previous sign files are in before under that directory. Two builds with PYTHONHASHSEED=0 matched, including the mesh. Without a fixed seed PyFFI can reorder the string table. From Games/TTW use PYTHONPATH="$PWD/tmp/llr-night/lib" python3 -BWignore ~/repos/last-light-radio/fallout-mod/scripts/check_shore_meshes.py to verify the installed meshes.

    29ee6ae943830cef86769e08a2b337b0a16463f87466bae8f0ea9ec3e54aaf87  meshes/llr/Landing.nif
    668fbd938bc08c7524e743f878138064d90bb89ec9d647d7b124f1555a469eea  textures/llr/mercer.dds
    56726d4aa943d93f1a477674f6d86da98b013fdb7fbbc7f6342ddf19e479ef67  textures/llr/studioflag.dds
