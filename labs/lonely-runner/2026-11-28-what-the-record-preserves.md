# What a race record preserves

**Laboratory One · November 28, 2026**

What can we learn by holding the race and the question fixed, then changing what we record? Three comparisons from the Lonely Runner work give different kinds of answers. In one, two physically different races become indistinguishable. In another, a relationship survives a change of scale while its rank changes. In the third, the record lets us skip a whole interval of time and justify the skip.

All runners start together on a unit circle at constant integer speeds. We watch runner zero. Its *clearance* is the distance to the nearest opponent. With $N$ total runners, a time qualifies when the clearance is **at least** $1/N$. Equality counts.

## What disappears when we summarize?

**Duration and existence.** For speeds 0 through 15, the total qualifying duration in one period is zero. The exact set of qualifying times is $1/16,3/16,5/16,7/16,9/16,11/16,13/16,15/16$. The scalar duration is correct. A record that also keeps singleton intervals can answer “does it happen?” and “when?” directly. Recovering those eight times from the speeds requires another calculation. This is a second example of the distinction already documented in [RR-LR-002](../../records/RR-LR-002-isolated-equality.md).

**Meeting times and clearance.** Consider two four-runner races. In both, every meeting with the observer occurs at a fifth or a sixth of the period, including all multiples of those fractions. The complete timestamp lists are identical. Even the speeds meeting the observer at the ends of the interval $(1/5,1/3)$ are the same in both races. The best clearances still differ.

| Moving speeds | Earliest time of maximum clearance | Maximum clearance | Runners meeting the observer at $t=1/2$ |
|---|---:|---:|---|
| 2, 5, 6 | $3/11$ | $4/11$ | 2 and 6 |
| 1, 5, 6 | $2/7$ | $2/7$ | 6 |

This pair rules out **every** method that takes only the timestamp list and promises the maximum for both inputs. Counting the runners at each meeting distinguishes them. More generally, the count at $1/d$ tells us how many integer speeds are multiples of $d$. Working down from the largest speed and subtracting contributions from already recovered multiples reconstructs the speed multiplicities. This is finite Möbius inversion. From those speeds the full clearance curve is recoverable. The extra information is a count at each clock. Its value here is that we can say precisely what it recovers. [Meeting-schedule derivation and exact checks](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/71dce107215d3bfe4ac7692795241ce2ee30fca2/experiments/2026-11-28/answer-transfer/Lonely_Runner_Meeting_Schedules.ipynb)

## What survives when the race gets larger?

In one family, the third-fastest speed of a consecutive lineup was doubled. At nine runners, speed 5 and the doubled runner bracket the observer at the largest gap. The researchers recorded the pair, its time and its gap, and made two separate predictions before scoring the reserved sizes.

| Prediction | Held-out result |
|---|---|
| The specified pair produces a local peak at the predicted time and height. | 21 of 21 eligible sizes |
| That peak wins in every eligible even-sized race. | 0 of 11 sizes |

At 1,000 runners the pair still produces the predicted peak. It ranks third. A winners-only archive would drop this instance of the relationship. Retaining the local peaks and their limiting runners lets us follow it across sizes and identify the competitors that overtook it. The price is recording more than one result per race. The experiment measured predictive success within this family. [Frozen predictions, rankings and counterexamples](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/71dce107215d3bfe4ac7692795241ce2ee30fca2/experiments/2026-11-28/answer-transfer/Lonely_Runner_Peak_Transfer_Test.md)

## What operation becomes possible?

Ask for the **earliest** qualifying time. Start when the slowest runner could first be far enough away. At that time, record which opponents are too close and when each one will next clear the threshold. Jump to the latest of those exits. The runner responsible excludes every intervening time. Check the endpoint against all speeds, since another runner may have become too close. A sequence of these exclusions followed by a passing endpoint explains both why that time works and why every earlier time fails.

In the nine-runner example the first possible time was $1/18$. Speeds 17, 18 and 19 were still too close. Speed 17 cleared last, at $10/153$, when all eight opponents met the threshold. The time spent waiting had a physical meaning and a named runner to account for it.

The three-jump limit was fixed before the fresh test. It found the **globally first** qualifying time in 4,800 of 5,120 sampled lineups. A separately designed test forced the older clock rules to abstain. Three jumps found the first time in 302 of its 320 lineups. Independent exact calculations found a qualifying time in every lineup in both samples. An abstention measures the limit of the search budget. Unlike the identical-timestamps example, it does not establish that information has been lost. [Protocols, misses and independent checks](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/71dce107215d3bfe4ac7692795241ce2ee30fca2/experiments/2026-11-28/answer-transfer/select-interval/large-clock/RESULT.md)

## How to use this in another investigation

1. Fix the domain and name the exact output someone needs. Existence, a first occurrence and a maximum impose different obligations.
2. Look for two inputs with the same retained record and different correct outputs. One such pair establishes insufficiency for that question, regardless of how clever the decoder is.
3. Identify a recoverable distinction and say where it comes from. In the meeting example, counts require richer source data. In the jump example, exit times are computed from speeds already available.
4. Specify the new operation, its cost and a prediction that can fail. Freeze the rule and its budget before opening the test cases. Preserve a failure that explains the boundary.

**Evidence status.** **REPRODUCED** for the eight singleton times and the two four-runner maxima using the exact checker. **OBSERVED** for the reported held-out scores, within their stated domains. The family and first-witness arguments are available for independent mathematical review. **OPEN** for the minimum storage needed, end-to-end computational savings, and usefulness in a second domain. This note extracts evidence from Laboratory One for the [Resolution Frontier research program](../../RESEARCH_PROGRAM.md).
