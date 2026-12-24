// Last Light Radio. Standalone writing sample. No radio knowledge required.
VAR named = false
VAR paid = false
VAR caps = 0
-> gate

=== gate ===
North gate. A woman in a Regulator coat has a pencil tucked through the hole in her hat.
DEBBIE: Blue coat. Brass buttons. Left sleeve sewn up with fishing line. Which way'd he go?
You patched that sleeve yourself after taking the coat in trade at dawn. This morning you sold the coat to a kid going east with the water wagon.
* [What's he done?]
    DEBBIE: Man wearing it shot a pump tender last night. Left him sitting in six inches of water trying to hold his neck shut.
    * * [Did the tender get a look at his face?]
        DEBBIE: He got a look at the sleeve. I sat with him till daylight trying to get the rest.
        -> truth
    * * [The coat changed hands this morning.]
        -> receipt
* [East. Water wagon.]
    DEBBIE: Much obliged.
    She puts two fingers to her lips to whistle the gate shut.
    * * [Wait. I sold him the coat. He's just a kid.]
        DEBBIE: Could've led with that.
        -> receipt
    * * [Let her stop the wagon.]
        -> stop
* [How much is a direction worth?]
    DEBBIE: Five caps. Ten if you walk it with me.
    * * [Five's fine. East gate.]
        ~ paid = true
        ~ caps += 5
        DEBBIE: Count 'em while we walk.
        -> stop
    * * [Keep it. I know who owned the coat last night.]
        -> truth

=== truth ===
The last owner was Orrin Bell. When you broke your ankle last winter, he carried you three miles.
DEBBIE: You keep looking over at that feed store.
* [Orrin Bell. He's in the back, mending harness.]
    ~ named = true
    -> receipt
* [I can give you the coat's history. Leave my name out of it.]
    DEBBIE: I can leave it off the paper. Folks saw us talking.
    -> receipt
* [I'm done talking.]
    -> stop

=== receipt ===
DEBBIE: What'd the old owner get for it?
* [Two boxes of shells. I wrote it in the daybook.]
    DEBBIE: Fetch it. I'll wait.
    {named:
        She reads the entry, then folds the warrant back along its creases.
        DEBBIE: Bell's got a daughter works the counter. Go ask her to get us both a coffee. Take your time coming back.
        -> bell
    - else:
        DEBBIE: Orrin Bell. Well, that saves me asking you twice.
        She sends the wagon through and walks across to the feed store.
        -> book
    }
* [I can show you where he traded it. The book stays shut.]
    DEBBIE: Fair enough. You go in first.
    -> walk

=== stop ===
The driver has to cut the wagon loose to get the team turned. A glass jug goes over the side.
DEBBIE: Son, how long you had that coat?
KID: Since breakfast. Bought it off that one there.
Debbie looks at you. Water runs out between the planks.
{paid:
    DEBBIE: Those five caps'll buy him another jug.
- else:
    DEBBIE: Driver's gonna want paying for that.
}
* [Pay for the jug.]
    ~ caps -= 5
    DEBBIE: Get the pieces up, too. They run the kids through here barefoot.
    -> glass
* [Walk away.]
    DEBBIE: Easy there, son. Hold the sack open. I'll pick it up.
    -> leave

=== bell ===
From inside the shop, you hear Debbie ask Orrin to put the awl down.
-> END
=== book ===
At the bottom of the page, under your thumb, is the price of the coat. You made three caps on it.
-> END
=== walk ===
The bell over the feed store door catches in your hair. Debbie reaches up and holds it still.
-> END
=== glass ===
By the time you find the last sliver, the wagon is a speck on the east road.
-> END
=== leave ===
Behind you, glass clinks against glass.
-> END
