# RR-LR-006 · When a second wave hides the right answer

Laboratory One · December 6, 2026 · **OBSERVED** on two finite sets · **REPRODUCED** for the saved time checks

A method picks a time when a runner lands directly on red. Adding a second wave pushes that collision down to 79th place and puts a clear time first. On another clock the same change pushes a perfectly good answer down to 192nd place. **Both answers were available to the search. What changed was the order in which it looked.**

[Start with the illustrated explanation of runners as waves.](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/01c47bd089d7be80bed128992597de58c8ac263f/notes/RUNNERS_AS_WAVES.md)

## Which question are we asking?

All runners start together on a unit circle. Red stays at zero. The others move at distinct positive integer speeds. With $n$ runners total, red needs a gap of at least $1/n$ from each opponent. Each clock has a dial size $q$ and a fixed list of candidate times, the reduced fractions in $(0,1/2]$ with denominator at most $3q$.

| Requested output | Information used | What would count as failure? |
| --- | --- | --- |
| Establish that some opening exists | A rigorous upper bound below one on a normalized weighted average of the blocker count | A bound of one or more leaves the question undecided. Isolated openings can escape every ordinary time average. |
| Find an opening in at most two tries | The two highest ranked local peaks and exact checks of the times reached | Both guesses fail, or the method abstains without a witness. |
| Explain a miss | The speeds, threshold, grid, scoring rule, nominations and actual gaps | A list of successes alone cannot distinguish an absent grid point from a poor ranking or a single blocking runner. |

The first two operations were scored separately. The Lab tallied supplied bounds. The interval proofs behind those bounds were not regenerated in this review. A single successful exact check proves existence for red on that clock.

## Hold the clock fixed and change the ranking

The original score, `grd6`, builds frequencies from sums of up to six selected speeds. The complementary score uses up to six remaining speeds to make a second set. Each fit takes account of all opponents. The product, `comp-cube-v1`, multiplies the two scores before selecting either time. Both rules can see the same candidate fractions.

| Clock | Original choice | Effect of the second wave | Outcome |
| --- | --- | --- | --- |
| 17-O1, 12 runners | 1/35 gives gap zero. The retry at 7/26 also fails. | 1/35 falls from first to 79th of 403 grid values. | The product favors 4/29. Its gap of 3/29 exceeds 1/12. |
| 13-L3, 9 runners | 9/19 gives a gap of 3/19. | 9/19 falls from first to 192nd of 237 values. | The product chooses 1/20 and 3/37. Both fail the 1/9 threshold. |

On 13-L3, the original choice is still on the grid. The fitted second score there is about 0.000119. Multiplication nearly erases the first score of about 20.12. The product’s second guess misses by only $1/9-4/37=1/333$, but that still counts as a miss. The original choice proves the clock has an opening. The reported first-factor bound, 0.42446, also passes the separate existence criterion.

Ranks compare all grid values. The rule nominates local peaks only. The [numerical reconstruction and exact checks](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/01c47bd089d7be80bed128992597de58c8ac263f/notes/RUNNERS_AS_WAVES.md) are retrospective explanations of the frozen choices. They do not modify those choices.

## A different failure on the same research trail

Consider the twelve-runner clock **17-O4**. The simple retry moves backward from 13/32. Speed 118 clears at 575/1416. Speed 200 reaches the other edge at 973/2400. The entire closed interval between those edges qualifies. The allowed grid stops at denominator 51.

There is a short way to see why a better ordering cannot recover this particular opening. Its endpoints lie strictly between $15/37$ and $13/32$. These bounding fractions satisfy $13\cdot37-15\cdot32=1$. For any fraction $a/b$ strictly between them, both $37a-15b$ and $13b-32a$ are positive integers. Therefore

$$
b=32(37a-15b)+37(13b-32a)\ge 32+37=69.
$$

Their mediant $28/69$ lies inside the opening. The smallest usable denominator there is exactly 69. Other openings on this clock are accessible, including the product’s 4/21.

This is a **retrospective exact check** of one local interval. To verify it, use the [frozen lineup](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2efe81c578a022006fe3becfe488350915cff608/research/representation-lab/relay-next-dial/fresh-panel.tsv) and Python’s rational arithmetic.

```python
from fractions import Fraction as F

speeds = (33, 41, 75, 82, 107, 117, 118, 161, 166, 176, 200)
lo, hi = F(973, 2400), F(575, 1416)
assert F(15, 37) < lo < F(28, 69) < hi < F(13, 32)
for v in speeds:
    lap = int(v * lo)
    assert lap + F(1, 12) <= v * lo <= v * hi <= lap + F(11, 12)
assert 200 * lo % 1 == F(1, 12)
assert 118 * hi % 1 == F(11, 12)
```

For each runner the two endpoints lie in the same clear part of a lap. Constant forward motion keeps every intervening time in that part. [The Lab’s retry](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2efe81c578a022006fe3becfe488350915cff608/research/representation-lab/relay-next-dial/FRESH-RETRY.md) and [Neon’s account of the rounding step](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/0c1d9906cb9b9651e0c931a0290e54c0f682274b/research/visiting-notes/2026-12-06-neon-complementary-product-follow-up.md) motivated this check.

## What to retain, and what it costs

A pair of nominated times retains enough to check those guesses against the lineup. It omits the rest of the ranking. Reopen the saved inputs and rule to reconstruct numerical scores. Exact gaps require only integer residues. The edge calculation above recovers a missing interval directly from the speeds. No ranking can create a time outside its candidate list.

| Set of 16 clocks | Original hits | Product hits | Full checks, original / product | Frequency terms evaluated, original / product |
| --- | ---: | ---: | ---: | ---: |
| [Ordinary and repeated sums](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2efe81c578a022006fe3becfe488350915cff608/research/representation-lab/relay-next-dial/FRESH-RETRY.md) | 14 | 16 | 20 / 18 | 317,251 / 423,167 |
| [Low speeds and shifted controls](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/dd3c752042cab1f87e174584a397feed3c08d436/research/representation-lab/relay-next-dial/ADDITIVE.md) | 16 | 15 | 16 / 18 | 290,206 / 388,062 |

These counts measure different operations. They do not measure elapsed time, a universal ranking advantage or the causal effect of additive structure. The paired shift changes motion between snapshots as well. The exact replays reproduced both saved result files byte for byte with Python 3.12.16. The two ranks above were recomputed with NumPy 2.3.5. AI performed the checks and prepared this record under Vance’s direction.

**OPEN** · Before expanding a search, can we diagnose which operation failed? For a future comparison, keep the grid fixed while changing the order, then keep the ordering rule fixed while admitting more times. Record the additional work separately. This proposal has not been run.

[Earlier record on isolated times](RR-LR-002-isolated-equality.md) · [Earlier record on recovery from stored data](RR-LR-005-internal-reconstruction.md) · [First exact rows](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2efe81c578a022006fe3becfe488350915cff608/research/representation-lab/relay-next-dial/fresh-results.tsv) · [Paired exact rows](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/dd3c752042cab1f87e174584a397feed3c08d436/research/representation-lab/relay-next-dial/additive-results.tsv)
