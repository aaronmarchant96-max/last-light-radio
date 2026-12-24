# Station canvas preview

The approved vertical lighthouse banner is installed across from the studio desks in the Night profile. In-game lighting and fit still need a visual check.

## Build

The texture encoder uses Pillow 11.3 or newer to pack the cloth area of the original 864 by 1152 image into a square texture. The mesh restores the portrait proportions. The preview in Pictures/Last-Light-Canvas.html uses the cloth vertices and decoded top texture with approximate lighting. It omits the room and metal pins. The installed elevator meshes also correct the texture coordinates for both signs.

## Verification

In /media/aaron/FA601A4A601A0E4F/Games/TTW/tmp/banner use verify.py and preview.py with the repository scripts and tmp/llr-night/lib on PYTHONPATH. See verified.log. All 11 DXT1 levels decoded from 1024 down to 1 pixel. The file is 699192 bytes. All prior records except the header matched before.esp. Cloth clearance from the measured wall profile ranges from 5.0 to 12.5 game units.

- Texture SHA256 56726d4aa943d93f1a477674f6d86da98b013fdb7fbbc7f6342ddf19e479ef67
- Mesh SHA256 8271568b43b2a7c89920138a63bd3a3c65a77f99adefbef4bd5714e906f65af9
- Installed plugin SHA256 9049941f2d6b03a3a25b42308b771fcdbc06deab432915d6f648979a379fc939

All five installed files passed sha256sum -c against tmp/banner/installed.sha256 from the Night Pass mod directory. The previous plugin is before.esp and the previous sign meshes are in original/signs under tmp/banner.

## Larger banner

The installed Night build scales the cloth by 1.25 and raises its center by 46 units. The bottom edge rises 8.75 units. Two softer lights cover the emblem and lettering separately. Visual confirmation is pending.

Run python3 -BWignore verify-size.py in the banner scratch folder with the same paths as above. See size.log. Compared with first-banner.esp, only D0E and D2C through D2E changed. The scaled cloth spans Z 8735.75 to 9097. The installed plugin matches larger.esp, SHA256 b37c8cb2a28d71e15311f7be6d33b6fb261fafee871840522940640eba251b66.
