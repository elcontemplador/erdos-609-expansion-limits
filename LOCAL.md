# Small-dimensional check of the simultaneous-control step

Run `python -I -B bounded.py` with Python 3.10 or later. This standard-library check is independent of the asymptotic proof. It considers one transition through three layers. The three layers need not satisfy the endpoint condition of an entire expansion.

| Dimension | Smallest universal cost without a reservation | With a reservation |
| --- | ---: | ---: |
| 1 | 2 | 2 |
| 2 | 4 | 4 |
| 3 | 6 | 8 |

The cost is the maximum increase above each old score's positive part, under the alternatives in Lemma 4. We take the worst case over sets of active coordinates having strictly positive old scores. With a reservation that coordinate belongs to the active set. The test addresses the local cost, with no assertion about an optimal error for expansions.

## Why the search is finite

Given an old entry $y$ and a centre $z$, let $f$ be the first cut on the score list in the proof. If $y$ is even, map each entry $x$ to $x-f+1$ and cut $o$ to $o-f+1$. If $y$ is odd, map $x$ to $f+2-x$ and $o$ to $f+1-o$. Apply the same change to the centre as to the entry. This preserves adjacency, scores and acceptance, since the reflected case reverses parity and the direction of inequalities. All score lists now start at 1 and increase by 2. The old entry is even at most zero. If its score is positive the old entry is zero and the centre is negative. Otherwise the centre lies in $[0,2)$.

Fix a positive even cost bound $D$. Some cut among $1,3,\ldots,D+1$ accepts a new entry exactly when it is even at most $D$ or odd at least 3. Such entries obey the global cost bound. Every accepted odd entry in an active coordinate gives a negative score. Among accepted even entries in active coordinates the tests for cost at most 2 or 4 merely compare the transformed entry to 2 or 4.

Clip each entry by parity to $[0,D+2]$, where here the interval includes zero. Clipping preserves consecutive pairs. It also preserves the preceding sufficient tests, since even values above $D$ become $D+2$, and the only odd clipped obstruction is 1. Negative even entries may cause further resets which we do not need.

Every full clique has one row at each parity vector. For an upper bound it therefore suffices to rule out a full clique with all rows failing the tests. In the program, each parity vector gets a domain of all failing clipped rows. The recursive search chooses one remaining domain, tries every row, and discards incompatible rows in other domains. A surviving solution would be an entire clique, which the program rechecks. When no such clique exists, some row must pass. It shares cuts with the old point and so cannot lie in the intermediate layer.

Permuting coordinates reduces the active set to an initial segment and any reserved coordinate to the first position. All 15 possible types in dimensions 1 to 3 are tested. The program counts 1,841,476 calls to the recursive search across the tested bounds.

## Matching examples

The program gives six literal examples, with balanced layers, and checks their scores directly. Translate each entry by 10 and use the centre $19/2$ in each coordinate. The old point is the translated origin, with all scores $1/2$. For instance in dimension 3 with all coordinates active and the first reserved, the new layer in the untranslated notation is

$$
 \{(2,6,2),(3,3,8),(4,3,3),(4,5,4)\}.
$$

The first choice has no reset and exceeds the cost-four allowance in coordinate 2. The last two exceed the reserve allowance. The remaining choice resets but incurs cost 8 in coordinate 3. The preceding two layers in the script show that this transition is attainable as a local pair of full-clique unions.
