# Frank's belongings, asset check

The installed game provides starting models for several props. No new playable items were installed or tested.

## Read-only audit

The TTW-Dialectic-QoL plugins.txt SHA-256 was 3a51d1d4a289f7e1fb73d2d494b43658f33ca4db464e38e5bd7972a2859c0d5d. All 74 listed plugins resolved in the enabled mod directories or base Data directory. In FNVEdit load this profile and inspect the named records. Match the six local form digits and editor IDs, not global load order prefixes. Check MODL paths against the Fallout and Fallout3 mesh archive indexes. These are candidates, not visual or physics verification.

| Use | Editor ID | Local digits | Mesh filename present | Remaining work |
|---|---|---|---|---|
| Bandana | OutfitWastelandHat05 | 073D57 | BandanaRed.NIF | Custom tie-dye appearance on both worn and dropped models |
| Glasses | GlassesThreeDog | 0ACDA4 | GlassesThreeDog.NIF | Check round shape and fit, tint lenses amber |
| Ticket | MetroTicket | 02920F | MetroTicket.NIF | New 1977 ticket face without destination or band name |
| Pendant | NCRDogtag | 123054 | Holodogtag01.NIF | Scale reference only. Use a custom neutral chain and peace sign. Never inherit faction or collection behavior. |
| Steve | WhetStone01 | 05B6CB | WhetStone.NIF | Inventory and pickup reference only. Needs a rounded stone model with working collision. |
| Holotape | NOTE record | New | Holodisk01.NIF | Record and implement Frank's message |
| Pick | MISC record | New | No exact match found | Original orange pick mesh and readable 403 mark |

Repeat the search across ARMO, MISC, KEYM, NOTE and CONT editor IDs and display names for pet rock, Steve, guitar pick, peace sign, peace pendant, concert ticket, tie dye, pebble and necklace. No exact finished versions were identified. A companion necklace token is unrelated. A name search cannot rule out differently named assets. Create independent forms. Do not modify existing items or reuse quest scripts.

The [Canadian regulator's area code decision](https://web.crtc.gc.ca/eng/archive/2007/dt2007-42.pdf#page=1) documents 403 in southern Alberta. The mark is a real-world reference and specifies no hometown.

## Pending in-game checks

- Test radio and clinic quest starts plus an existing save after the rescue. Check that the body and pack remain reachable on return after a cell reset.
- Verify Steve appears on Frank's body beside the tape under the single name Steve. Check that neither the call subtitles nor the quest text gives away the joke. The other five keepsakes belong in the pack.
- Take the tape alone, return later, and collect the six keepsakes individually. Repeat in reverse order. Verify there is exactly one of each and that taking Steve does not start the tape quest.
- Test dropping, displaying, retrieving and storing Steve, the pick, pendant and ticket. Inspect readability and collision. Equip both wearables together on both player body types.
- Save, reload and revisit after the tape is handed over. No duplicate items or missing uncollected items. Confirm the station's state remains unchanged by souvenir pickup.
