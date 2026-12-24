# The Road Runner

Ruby carries a double-barrel shotgun with a dozen shells, a coffee mug, a pencil and two bobby pins. Her appearance and Kit's equipment are unchanged.

Studio v8.8.5 adds LLRRubyRoadRunner at local ID 00080F. It uses the installed Point Lookout shotgun with Tale of Two Wastelands balance and existing models and sounds. Durability rises from 100 to 125. Damage remains 85 and capacity is two. Ruby's base inventory supplies the gun and shells. Runtime IDs depend on load order.

## Verification

From Games/TTW with PYTHONPATH pointing to fallout-mod/scripts, check the archived files and reproduce against the v8.8.5 sources.

    n=backups/llr-island-v8.8.5-road-runner
    (cd "$n" && sha256sum -c SHA256SUMS)
    python3 -B "$n/check.py"
    cmp "$n/LastLightIsland.esp" "mods/Last Light - Island Test/LastLightIsland.esp"

The build reproduced twice. All 518 record IDs were unique. Only the header and Ruby's inventory changed among existing records. The installed plugin SHA-256 was caef3ad0a95051a07a272fcb219db25bf2cf25d9bfb44b557877bcd9fcec0f11.

After the restart Ruby had one shotgun, twelve shells, a mug, a pencil and two bobby pins. Her inventory marked the gun and Spring Outfit worn before saving llrroadrunner85. Two spare dresses appeared in this save. The base inventory contains one dress. No combat test was performed.
