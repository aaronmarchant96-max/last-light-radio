# Island preview 1

The first private archive isolates the island so it can be tried without the dialogue lab or broadcast player. No public upload has been made.

## Build and installation

From Games/TTW on the Games partition, use fresh output names for each build. The [packager](../../fallout-mod/scripts/package_island.py) compares each allowlisted file with the Floor Test installation and checks the master sequence against its plugin list. The archive opens in exclusive creation mode.

    scripts=/home/aaron/repos/last-light-radio/fallout-mod/scripts
    python3 -B "$scripts/build_island.py" tmp/llr-alpha01-rebuild
    python3 -B "$scripts/package_island.py" tmp/llr-alpha01-rebuild releases/private/Last-Light-Island-0.1-preview1.zip

Install the ZIP at the game data root in a separate Mod Organizer mod. The local profile TTW-LLR-Preview1 copies the Floor Test settings with empty local saves, the editor extension disabled and only Last Light - Private Preview 1 enabled among the Last Light mods. It shares the same underlying game and utilities. It has not been launched or independently playtested.

## December 21 checks

The rebuild matched the installed island plugin, six textures and six generated ambient recordings. The ZIP was extracted into the preview mod and each file was checked against the adjacent SHA-256 manifest. Archive digest e0ca75fd273185428eacafcd7b4e173403c043a13b6e2c5299dd838f0fdae80c. Plugin digest 14ee0c884125f44a57bbf23e0bbe17156030eec5fa6cde970a228ea28adf28d5.

The island declares 14 masters ending in TaleOfTwoWastelands.esm and YUPTTW.esm. The Floor Test list places LLRKitVisit.esp before its master LastLightIsland.esp. That development profile remains unchanged. The preview excludes LLRStudio.esp, LLRKitVisit.esp and voice files. If restoring the optional conversation, load both masters before LLRKitVisit.esp and recheck the actual runtime order.

The package comparison does not prove asset redistribution rights, game stability or navigation. Follow the [first play session](../../fallout-mod/island-release.md) before advancing release status.
