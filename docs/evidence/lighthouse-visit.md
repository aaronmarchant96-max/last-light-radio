# Testing the lighthouse conversation

The current menu gives players few ways to answer Kit directly. The draft tries a small change first. When Kit makes a joke, the player can make one back.

## Existing behavior and design references

In [the installed dialogue builder](../../fallout-mod/scripts/build_kit_visit.py), MAIN names seven topics. Both greetings inherit those seven. Home adds Len and returns six other topics. Len adds First and all seven main topics. The [lines](../../fallout-mod/scripts/studio/kit_visit.json) give no direct answer to the offer of coffee. No player skill or prior listener check exists in this conversation.

The [GECK tutorial](https://geckwiki.com/index.php?title=Quest_and_Dialogue_Tutorial) describes linked Choices, Prompt overrides and Goodbye. Use local links for a direct exchange. Reserve the general topic list for asking something else. The [dialogue reference](https://geckwiki.com/index.php?title=Category%3ADialogue) distinguishes challenge display from eligibility. In New Vegas, the displayed value alone does not enforce the skill. Pair the success and low-skill variants with complementary conditions evaluated on the player. Test Repair 39 and 40, Guns 44 and 45 in game before shipping. The draft simulates those checks using selectors.

The [New Vegas developer interview](https://www.gamebanshee.com/news/99838-fallout-new-vegas-interview-v15-99838.html) describes changed wording below thresholds. [Sawyer on Goodsprings](https://www.gamesradar.com/games/fallout/fallout-new-vegas-director-josh-sawyer-explains-why-the-rpgs-opening-is-a-perfect-example-of-respecting-the-players-skill-choices/) discusses giving different builds ways to contribute. The repair scene borrows that principle. Knowing where water enters, deciding to fix it, and hearing Ruby notice are three distinct beats.

Respect [the family history](../../fallout-mod/mercers.md) and [listener history](../../RULINGS.md#ruling-036---what-the-listeners-know). The player volunteers recognition in the draft. A future recorded listening event can open a specific callback. A character who has never heard Frank should never be forced to claim they have.

## Reproduction

Run node fallout-mod/dialogue/check-lighthouse.cjs from the project root. The static walk includes both skill variants, and seeds the two Ruby memory destinations separately. It found 63 scenes and 199 outgoing choice entries across skill combinations, including repeated exits and shared options. These are not counts of unique lines. Seven simulated interaction paths passed, including a selection change and a return visit. Firefox rendered the standalone version at 1280 by 900. This is a browser test only.

The standalone file embeds the existing LLR-Kit-Conversation.png screenshot in the CSS URL. The repository version uses the same filename relative to the page and falls back to a gradient. No bundled game assets are needed to test the text.

- Source HTML SHA256 78c86842c8d88a7ef31594cd5fabf85ba7d68bc3ecf569aafa8bc38235f42066
- Downloads/LLR-Lighthouse-Visit.html SHA256 692c9da66b1d0a673a9422bd554d77e2d6d3968a428f35e7347cc4340362959f
