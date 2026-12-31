# Research log

31 December 2026. A partial result on a method for constructing examples for [problem 609](https://erdosproblemaday.com/problem/609). The proofs are in [Sections 1–6](01-results.md). [Background](02-background.md) gives the comparisons and source links.

## Route to the proof

The first approach gave the tight coordinates a fixed priority. The desired rule would control all coordinates through the first one whose parity changes. It fails even with two coordinates. Starting at the origin, the three layers

$$
 \{(0,0),(2,1)\},\quad\{(1,2),(3,1)\},\quad\{(2,4),(4,3)\}
$$

have consecutive full-clique unions. Use centres $-1/2$ and both coordinates active. The first possible successor exceeds cost 2 on coordinate 2. The second resets coordinate 2 but exceeds cost 2 on coordinate 1. This is a local example. A common even translation moves it into the positive orthant.

The surviving observation was that an expensive step can instead erase the positive score of an active coordinate. An initial proof projected onto the whole active parity cube by avoiding all the forbidden cuts. This gave exponential dependence on the dimension. The first proof used thresholds increasing linearly in time, so successive charges to the same coordinate had to occur at geometrically separated times.

An intermediate route used smooth distributions on cuts and an almost orthogonal tensor basis. The simpler replacement in [Section 3](03-cuts.md) is exact. A failure to find one point gives a good box. Nested thirds then handle four simultaneous choices. An initial middle-third choice leaves room to reselect only one or two distinguished coordinates. Thus [Section 4](04-step.md) requires lists of length $O(H(m)+1)$.

Giving coordinates individual offsets in [Section 5](05-count.md) removes a logarithmic loss for multiplicative gains. A charge to the eventual boundary coordinate cannot itself increase that coordinate's excess. The resulting separation estimate is useful for [the tree potential](06-trees.md). An earlier version with the same offset for every coordinate did not make this saving explicit.

## Checks and limitations

Separate AI reviews examined the initial proof and the full version, including starts, parity, the reservation and the potential. The check of simultaneous lists uses at most four cliques and works also in dimension zero. The test scripts use explicit failures rather than Python assertions, and ran with and without optimization. During development a test asked for the converse of the clipping implication even when the target interval was just $[2]$. That converse fails there. The proof uses the forward implication and has $J\ge2$ in any case.

[Bounded local search](LOCAL.md) checks the local step by an independent enumeration. Its sharp small-dimensional constants do not estimate the accumulated cost in a long sequence. No attempt has been made to optimize absolute constants in the asymptotic statements.

## Next question

Can the logarithm in Theorem 1 be removed at fixed arity? Tomar's [question 5](https://hexagonmath.org/pdf/2612.04819v3#page=28) remains open in general. One concrete issue is that the argument only follows one surviving point. Different possible successors must also remain compatible with the same intervening layer. A bound on how often those compatibility constraints allow a previously reset coordinate to become decisive could improve the estimate. The unrestricted growth of the shortest forced odd cycle remains a separate question.
