## 3. Short lists of cuts

An odd integer $o$, called a cut, accepts an even integer $s$ if $s\le o-1$ and an odd integer $s$ if $s\ge o+2$. A cut accepts at most one of two consecutive integers. The only consecutive pair it misses entirely is $\{o,o+1\}$. In particular two distinct points of a clique cannot be accepted by the same cuts in all coordinates.

Put $J=H(m)+1$, $P=27J$, $D=6P$. We use contiguous lists in the order of odd integers, which means that consecutive terms in increasing order differ by two.

**Lemma 3.** In dimension $0\le d\le m$ let each coordinate have a list of $J$ cuts. For any full clique in $\mathbb Z^d$, some choice from these lists accepts a point. Lists of $P$ cuts suffice to accept a point in each of up to four given full cliques with the same choice of cuts.

*Proof.* The empty product is immediate. Otherwise translate by even integers in the individual coordinates to put all lists in the form $1,3,\ldots,2J-1$. An entry accepted by no cut is odd at most 1 or even at least $2J$. Clamp each entry to the nearest member of $[2J]$ of the same parity. Consecutive integers remain consecutive, including at the two ends. Parity vectors distinguish the images. If no point could be accepted, each image would be on the boundary. This would give a good box with parameter $J$ in $d\le m$ dimensions, a contradiction.

For multiple cliques, start with lists of length $3^{r-1}J$ for $r$ cliques. If $r>1$, choose cuts in the middle thirds accepting a point of the first clique. For each of its even entries the upper third still accepts it and for each odd entry the lower third does. Continue with those thirds and $r-1$ cliques. This proves the claim. $\square$

The single-clique bound is exact. A good box with parameter $H(m)$ obstructs the lists $1,3,\ldots,2H(m)-1$. This observation is why $H(m)$ itself occurs in the estimates.

**Projection.** Fix the parity bits in one or two distinguished coordinates of a full clique. Projecting the resulting fibre off these coordinates leaves a full clique, since the deleted coordinates cannot have witnessed any adjacency within it. Lemma 3 therefore selects common cuts in the other coordinates, retaining exactly one point per fibre. The retained points project to a full clique on the distinguished coordinates, with unique lifts. In one dimension such a pair can be reduced to a point by a choice of two distinct cuts. In two dimensions the two pairs in one coordinate, formed by fixing the other bit, miss at most two cuts altogether. Hence three cuts there followed by two in the last coordinate suffice. Here “suffice” means that a choice from each list exists.

### Scores

Choose real centres $z_i$ and put $e_i(s)=s-z_i$ for even $s$ and $e_i(s)=z_i-s$ for odd $s$. For an entry $s=y_i$ at a current point $y$, use these lists, in the indicated order.

* For even $s$ start at the largest odd integer at most $\max(s,z_i)+1$ and increase by two.
* For odd $s$ start at the least odd integer at least $\min(s,z_i)-2$ and decrease by two.

Every cut accepts $s$. An entry $v$ accepted by one of the first $b$ cuts satisfies

$$
 e_i(v)\le\max(0,e_i(s))+2(b-1).
$$

Indeed the two score upper bounds for a cut $o$ are $o-1-z_i$ and $z_i-o-2$. In the first list the starting cut exceeds $\max(s,z_i)-1$, and in the second it is less than $\min(s,z_i)$. Furthermore, if $e_i(s)>0$ and $v$ has opposite parity, then $e_i(v)\le-e_i(s)-3<0$. Such a change erases any accumulated positive score here.
