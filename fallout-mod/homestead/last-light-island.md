# Last Light Island

Ruby and Kit keep a lighthouse burning for anyone trying to find their way home. The player can follow the light, take a boat across the water, visit the studio and discover the hidden door downstairs.

This is a working draft for the game. The book keeps its ruined farmhouse.

## Before the station

Kit and Ruby first saw the lighthouse on a caravan run through Point Lookout. A few swamplurks had settled there. [Kit's plans for the tower](../../characters/kit-mercer.md#the-lighthouse) predate Len joining the family. The studio can show those years on the road through a mix of equipment Kit traded for and salvaged.

## First playable visit

Build a separate worldspace with a dock, tower and one walkable interior. Start with a temporary test entrance. Before placing a mainland boat, check that landing against the active load order. Keep the original lighthouse and its quest untouched. Reuse the models with new references and independent controls. A beam in a separate worldspace will need a separate visual effect if it must be seen from the mainland.

Test both directions of travel, saving and reloading on the island, stairs, door clearance, companion navigation and the horizon in clear weather. Check the beam from the dock at night. Measure disk use before adding distant scenery. Leave the basement locked for this test.

## When the hosts move in

Keep the existing clock file unchanged. Prototype a separate visitor signal with a timeout. When someone enters mid-sentence, let the line finish before opening conversation. At the next clip boundary choose music while visitors remain. Resume normal scheduling without clearing history when they leave. Test entry mid-line, leaving during a song, stale signals and a stopped director. A failed signal must never permanently block dialogue.

Use one playback stream for the studio and the portable radio. Test handoffs with the radio both on and off. Defer desk choreography until the player can visit without hearing a host speak twice.

## Evidence

[Placement measurements, script references and radio compatibility](../../docs/evidence/last-light-island.md)
