# Ruby's lighthouse portrait

Ruby is locked to the look in llrrubyspring83. Studio v8.8.4 changes only her default clothing to Dirty Pre-War Spring Outfit (000340D1). Her face remains identical to v8.8.3.

## Earlier fittings

Studio v8.8.2 uses the existing head shape controls to taper the jaw, lower the chin and lift the cheeks. The targets were chosen by eye. The fit uses the installed head geometry in memory. The outfit is Dirty Pre-War Casualwear (000340CF). Check the color, neckline, aging and any saved headwear in daylight.

## Verification

From Games/TTW use the following commands with the repository scripts directory on PYTHONPATH. Run the build check against the archived v8.8.2 sources. The comparison found changes only to Ruby's RNAM, CNTO, LNAM, ENAM, HCLR and FGGS. All bytes outside her record matched v8.8.1, including Kit.

    b=backups/llr-island-v8.8.2-20261221
    (cd "$b" && sha256sum -c SHA256SUMS)
    python3 -B "$b/fit.py"
    cmp "$b/candidate.json" "$PYTHONPATH/ruby_face.json"
    python3 -B "$b/build.py"
    cmp "$b/LastLightIsland.esp" "mods/Last Light - Island Test/LastLightIsland.esp"

Installed SHA-256 28530b6412a98d2d804d8b20e1b6384920ad2eb5ee1b09b7dfa14a70d535224b
Previous SHA-256 7877c9ba4623f6ed6d3f7f480375bfdddb020c1a361edaad0033aab2a7c4c01d
Portrait SHA-256 76c7193019746f37f41f402b65c354c6a05db2e08779ecdb1c2fe70821d4d3cf

## Studio v8.8.3

Ruby retains her fitted face with milder aging. Both older presets list EyeDarkBrown but omit EyeBrown. Verify eye rendering in game.

The comparison in Games/TTW/backups/llr-island-v8.8.3-20261221/build.py confirmed only RNAM and ENAM changed against before.esp. Run with the scripts directory on PYTHONPATH. Installed SHA-256 a31eca4453f802f0504629d764f86531a063b29502411b749739692d4ebde34c

Studio save llrrubyoutfit83 has Dirty Pre-War Casualwear equipped. The live inventory reported 000340CF worn after removing test hat 00073D57. The dress appears gray in the lighthouse. The portrait cardigan remains unmatched.

## Studio v8.8.4 lock

The live inventory showed 000340D1 worn before saving llrrubyspring83. The installed plugin matched the previous build byte for byte except for the clothing ID in Ruby's inventory. The new default has not been tested on a fresh save.

From Games/TTW with PYTHONPATH set to the project scripts directory, verify the archive and reproduce the comparison using the locked sources.

    n=backups/llr-island-v8.8.4-ruby-lock
    (cd "$n" && sha256sum -c SHA256SUMS)
    python3 -B "$n/build.py"
    cmp "$n/LastLightIsland.esp" "mods/Last Light - Island Test/LastLightIsland.esp"

Installed SHA-256 a296479f86f329e11e7d73a9d45060c988884b4d2cdf458fc7cee6aa38997e1a
