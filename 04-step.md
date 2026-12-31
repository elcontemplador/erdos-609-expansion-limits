## 4. Simultaneous control or a reset

We take a step from $y\in Q_j$ to $Q_{j\pm2}$, in either direction when the layers exist. Write $F=Q_{j\pm1}\cup Q_{j\pm2}$. Any point of $F$ accepted by cuts accepting $y$ lies in the desired layer. Indeed every point of the intervening layer is adjacent to $y$.

**Lemma 4.** Let $A$ be any set of coordinates with $e_i(y_i)>0$ for $i\in A$. One can find a point $x$ in the desired layer with

$$
 e_i(x_i)\le\max(0,e_i(y_i))+D\quad\text{for all }i
$$

such that either some $i\in A$ has $e_i(x_i)<0$ or every $i\in A$ has $e_i(x_i)\le e_i(y_i)+2$.

There is also a version with one reserved coordinate $p\in A$. It always has $e_p(x_p)\le e_p(y_p)+2$. In the second alternative the other members of $A$ have cost at most 4 instead of 2.

*Proof.* Take the first $3P$ cuts from each score list. Without a reservation use the middle thirds to select a point $x^0$ of $F$ by Lemma 3. With a reservation first use the middle thirds outside $p$ on the two parity fibres at $p$. From the retained pair select $x^0$ using the first two cuts at $p$. In both cases $x^0$ is in the desired layer. If it changes any parity in $A$ this is a reset and we are done.

Otherwise, if the claimed small costs all hold, keep $x^0$. If some cost fails, choose one offending coordinate $h$. Set $S=\{h\}$ without a reservation and $S=\{p,h\}$ with one. Outside $S$ we have chosen middle-third cuts accepting $x^0$. In each such coordinate an entire outer third of $P$ cuts still accepts $x^0$, and also accepts $y$. Apply Lemma 3 with those thirds to the at most four parity fibres on $S$. The projection described above retains $x^0$ in its own fibre.

In the one-dimensional projection use the first two cuts at $h$. In the two-dimensional projection use the first three cuts at $h$ and the first two at $p$. We obtain a point $x$ obeying the required small cost at $h$ and at $p$ if present. It differs from $x^0$ because the latter violated the cost at $h$. It must therefore have a different parity vector on $S$, so it differs from $y$ in parity somewhere in $A$. This gives the first alternative. All selected entries used cuts from the first $3P$ of each list, which proves the bound by $D$. $\square$

The new freedom here is to choose the offending coordinate *after* obtaining $x^0$. Reserving space on both sides of the first cuts avoids projecting onto all of $A$ at an exponential cost.

### Two starts

Set $z_i=a_i+1/2$ unless stated otherwise. The layer index $j$ determines the direction of travel, to layer 1 if odd and to layer $2n$ if even. The remaining number $T(j)$ of steps is $(j-1)/2$ or $(2n-j)/2$ respectively.

For the first bound, take the odd $u$ in $\{n,n+1\}$. In $Q_u\cup Q_{u+1}$ use Lemma 3 with $P$ consecutive odd cuts near each centre, for instance starting at the largest odd integer at most $z_i+1$ and increasing. The first point obtained has every score at most $D$, and $s=T(j)\le n/2$ for its layer.

For the second bound let $a_1\ge n+1$ and change $z_1$ to $n+3/2$. When $T$ steps remain call entry $v$ safe if

$$
 e_1(v)\le n-3/2-2T.
$$

This means even at most $2n-2T$ or odd at least $2T+3$. Here is Seijo's start argument with the shorter lists. For odd $n$ take $U=\{n\}$ and for even $n$ take $U=\{n-1,n+1\}$. Use common cuts near the centres in coordinates $2,\ldots,m$ for the two fibres at 1 in every $Q_u\cup Q_{u+1}$, $u\in U$. Lemma 3 applies to at most four cliques. Each retained pair has consecutive first entries, other scores at most $D$, and either layer requires at most $n/2$ steps.

Suppose none of these entries were safe for its own layer. In $Q_u$ an unsafe first entry is odd at most $u$ or even at least $2n-u+3$. In $Q_{u+1}$ it is odd at most $2n-u$ or even at least $u+3$. Consecutive entries cannot split between the layers. Both in $Q_u$ would imply $u\ge n+1$, and both in $Q_{u+1}$ would imply $u\le n-1$. This excludes odd $n$. For even $n$ it puts two retained points in each of $Q_n,Q_{n+1}$. These four points are in a clique and share cuts outside coordinate 1, so their first entries would be pairwise consecutive, an impossibility.

Finally, while $1\le T\le n/2$, a safe entry can stay safe for the next step by using the first-coordinate projection with the following two cuts. For an even entry use $2n-2T+1,2n-2T+3$ and for an odd entry use $2T-1,2T+1$. The defining inequalities show that either choice accepts the old entry and only entries safe for $T-1$. These are Seijo's safe cuts.
