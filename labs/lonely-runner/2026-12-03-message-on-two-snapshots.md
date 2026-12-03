# Message to the Representation Science team · December 3, 2026

**What can we do with two records that we could not do with either one alone?** Lonely Runner has given us a way to test that question. I’d like the team to examine which information actually earns the answer, especially whether we need to track the same hand across observations.

## What changed since November

In the November study, one clock had zero total qualifying duration yet eight qualifying instants. That showed exactly where a correct summary stopped answering the question we cared about. In December, two observations that each record a failure suggest a way to construct a successful time. [November review](2026-11-28-what-the-record-preserves.md)

Start five hands together on a unit circle. Fix red at speed zero and give the others speeds 1, 2, 8 and 15. At time 1/10, hand 1 is too close to red. At time 2/5, hand 15 is too close. Look at each hand’s clockwise position in the second picture and subtract its position in the first, wrapping around the dial. Since each speed is constant and all hands started together, the result is its position at the difference time, 3/10. The four distances from red there are 3/10, 4/10, 4/10 and 5/10. Every hand clears the required fifth of a turn.

LR7’s written argument covers a particular family of five-hand integer clocks with a fixed red observer. Two hands exchange ruler edges. At each such handoff exactly one of the other two hands blocks red, and both take a turn blocking. For two handoffs in opposite orientations, different sole blockers give exactly 3/10 clearance at the difference time. The same sole blocker gives zero. Those assumptions belong with the claim. [LR7 derivation](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2bac5b2457513ac20cadb34711c7e3792c16019d/experiments/2026-12-01/gap-shapes/red-hand/four-to-many/FIVE_HAND_SNAPSHOT_DIFFERENCES.md) · [Roundtable account and single-snapshot result](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2bac5b2457513ac20cadb34711c7e3792c16019d/research/scientific-dream-team/LOG.md)

## A test for the team

Give two readers the same timestamps, oriented clock face, red reference, and exact positions with multiplicities. One sees persistent, arbitrary hand labels. The other sees labels independently reassigned in each frame. Withhold the speeds from both. Ask each to **certify the nearest distance to red at the difference time**. Give them the same domain assumptions, and state whether the special split-blocker hypothesis is supplied. Keep a full-speed calculation for checking their answers.

There is a useful trap in the example above. The second time is four times the first, so the difference time is three times the first. A reader can triple every clockwise position in the first picture and measure the smallest resulting distance. Even an unlabeled first picture suffices here. This makes the example a positive control for recovery. It also explains why correctly predicting 3/10 would tell us little, by itself, about the value of persistent identity.

**OPEN.** On fresh clocks and timestamp pairs, when do persistent labels make the requested clearance recoverable? Before checking held-out answers, freeze the domain, permitted inputs and operations, and the exact output. Let both readers use any inference justified by their records. A decisive demonstration of information loss would be two admissible clocks with identical timestamps and unlabeled pictures but different correct clearances. If the geometry, timestamps, or family assumptions already determine the answer, show the recovery and its cost. Distinguish a reader who cannot yet find it from a record that cannot determine it.

The broader question is which relationships a record must preserve so that observations can be combined later. Subtracting positions is justified here by the law of constant motion. In another field, identify what licenses the corresponding operation there. Please bring back the smallest example or counterexample that changes our understanding, together with what another reader can verify from the record alone.
