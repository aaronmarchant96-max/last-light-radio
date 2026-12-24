# Artist story continuity

The two travelling singers give listeners a reason to recognise someone they meet later. Their histories belong to New Vegas. The radio letters and new dialogue are original drafts for Last Light.

## Broadcast limits

The first letter can stand alone. The firewood callback requires a listening receipt. Bruce's request credits the recording to Moretti. It gives away neither Bruce's whereabouts nor a quest outcome. Check any claimed instrumental detail against the recording before rendering. Keep the Point Lookout artist and label unknown.

## References

- [The Lonesome Drifter](https://fallout.fandom.com/wiki/The_Lonesome_Drifter) covers the guitarist's background.
- [GameBanshee's Novac guide](https://www.gamebanshee.com/falloutnewvegas/locations/novac.php/1000) identifies Bruce Isaac and his New Reno connection.
- [Yesterday's News](../../fallout-mod/quests/yesterdays-news.md) governs Buck's delivery.
- [Record chronology](record-chronology.md) separates confirmed dates from proposals.

## Station check, 2026-12-17

Kit tells the ferry bell story in his current voice on both shifts. Ruby and Kit can tell seven stories by day, with four more available from 2281. The year signal cannot establish where the listener is.

The director selects an alternate introduction during a tuned daytime break after giving Frank priority. It shares the record's recent history and waits seven game days before repeating an introduction. A follow-up needs continuous tuned playback from the opening through the music cue. History belongs to the station across saves. No encounter or quest completion is inferred.

Run from Games/TTW with the repository scripts on disk.

```sh
export PYTHONPATH="$PWD/RadioDominion/LastLight"
python3 -B ~/repos/last-light-radio/fallout-mod/scripts/check_artist_radio.py
python3 -B "$PYTHONPATH/test_director.py"
(cd "$PYTHONPATH/Artists" && sha256sum -c SHA256SUMS)
journalctl --user -u last-light-radio.service -n 5
```

Both 4,500-choice simulations passed, including the interrupted callback check and separate stale year tests. The director suite passed after linking the staging music directory. The builder compared decoded samples to each introduction plus record and trailing silence. Private inputs, build scripts, preview and prior files remain in Games/tmp/llr-artists. The service runs python3 -B RadioDominion/LastLight/director.py and resumed My Heart's Got No Discretion at 132.37 seconds with 175 blocks. LastLightState.txt was current but LastLightYear.txt was absent after restart. Check again after the next game launch. Live listening remains unverified.

SHA256 values in installation order
    0d01040d634958ce8122e5f3aceb54bfa411b3523162a52f3579a9757190131a  director.py
    2afb7d4c41deae3ba9b4b1cb60a48057be76f5b93e07a48e2b4fd646fafc254c  artist_radio.py
    ac1ab18ce624bcf3ce51b7877e9c906bd4698a01547b3c83100a8b7d545f0ddc  Artists/SHA256SUMS
    e9fe06520c55fa27e6d6dc2c53fc607ed1eebcde3101b31bae7f308c56ffda17  ../../mods/Radio Dominion 101.7/NVSE/user_defined_functions/LastLight/ApplyEdition.txt
