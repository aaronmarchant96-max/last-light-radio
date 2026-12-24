# Ruby's finished appearance

The lighthouse now uses Aaron's red-haired Ruby. The original design and the previous island are both recoverable.

## Transfer

Studio v8.7.4 reads [Ruby's face](../../fallout-mod/scripts/ruby_face.json) separately from Kit. The saved face supplies FemaleD hair, EyeBlue eyes, EyebrowF, hair length, color and 130 face values. The existing CaucasianOld race is preserved. No extra aging or dialogue edits were made in this transfer.

## December 20 checks

Under Games/TTW, backups/llr-ruby-final holds the source pair, previous plugin, exporter and comparison script. The comparison matched all 520 face bytes from the save fields beginning at 447669. Only Ruby's appearance fields and enclosing sizes changed. All 13 installed files passed the manifest in backups/llr-island-v8.7.4-20261220. Steam 22380 started Mod Organizer with --profile TTW-LLR-Studio run -e "New Vegas" via .next_profile.

- llrrubyfinal.fos SHA256 f0b461a965b8f166705a26c3ba2ea33915a66beed8523243ef90ff1e13d669c3
- Previous LastLightIsland.esp SHA256 5e21445e086c0a21345e6c703c5b8a9693f954e7afd20284c8e05f7a29219b14
- Installed LastLightIsland.esp SHA256 59fa23915aec1f996408bcbbda023f2438811f6f0678f2cd14c99c88d5eeb24b

Run from Games/TTW.

```sh
export PYTHONPATH="$HOME/repos/last-light-radio/fallout-mod/scripts"
python3 -B backups/llr-ruby-final/check.py backups/llr-ruby-final 'mods/Last Light - Island Test'
(cd 'mods/Last Light - Island Test' && sha256sum -c ../../backups/llr-island-v8.7.4-20261220/SHA256SUMS)
```
