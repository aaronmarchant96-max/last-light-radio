# More time for breakfast

Kit leaves the booth at five so he can come downstairs before Ruby sits down. The new paths go around the table, with room on opposite sides for each host to sit. This is a separate test build. Keep the original session open until ready to switch.

## What changed

Steam 22380, Mod Organizer 2 --profile TTW-LLR-Day-Test-Aisles run -e "New Vegas". The mod is Last Light - Day Test Aisles. Use the copied llrpreradio01 for a comparison with [Day Test](day-test.md). This build has not been launched. No launch queued.

Kit's midnight booth package ends at 05:00. His breakfast chair package runs from 05:00 to 07:00. Ruby keeps her 06:00 start. Radio programming, both sleep windows and evening schedules are unchanged. The old log showed Kit seated at 06:55 after leaving at 06:00. At the same pace he could be seated around 05:55. Observe the actual overlap rather than assuming it.

Compared with Day Test only B48, D81, B1B, B34 and B36 changed. They cover Kit's two packages, the interior walking surface, his chores marker and his home marker. The lower floor replaces the old basement route and passes around the kitchen, dining furniture and repair desk. The stair approach pulls away from the console. The exterior route is unchanged. The five o'clock change is experimental. Watch the initial departure during continuous play, without waiting through it.

## Evidence and reproduction

In the original game log Kit was at 1630.0,1764.5 at 07:06 and 07:08, within 12 horizontal units of the prep cabinet pivot at 1637,1756. The player also saw furniture bumps. The evening log changed game time before a complete supper observation.

From Games/TTW use the following commands. The first command creates a missing test profile and refuses to overwrite one. Skip it on the installed setup.

    S=/home/aaron/repos/last-light-radio/fallout-mod/scripts
    python3 -B "$S/stage_day.py" --aisles
    python3 -B "$S/test_day.py"
    python3 -B "$S/audit_release.py" . --profile TTW-LLR-Day-Test-Aisles
    PYTHONPATH="$S" python3 -B - <<'PY'
    from pathlib import Path
    from build_island import build
    from check_aisles import check_aisles
    new=Path('mods/Last Light - Day Test Aisles/LastLightIsland.esp').read_bytes()
    assert build('aisles')==new
    check_aisles(Path('mods/Last Light - Day Test/LastLightIsland.esp').read_bytes(),new)
    PY

The candidate rebuilt identically. SHA-256 b41ae58a1c486581ddc3b114f3ffc62a01b0b1a1ed6e1ae56e30cdddfc31463c. Both baseline builds still match. All 247 interior triangles were reachable from the entrance with reciprocal links. Checks include triangle winding, edge crossings, grid lookup, markers, chair and bed approaches, table samples at five-unit intervals and selected other furniture points. These checks do not simulate full collision hulls, character width, animation or furniture choice. The audit still flags the older Studio dialogue lip files. Watch for bed selection after loading mid-shift. The earlier build sometimes reported Kit targeting 875 during the sleep package after a time change.
