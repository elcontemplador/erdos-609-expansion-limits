## 5. Counting the resets

Fix $m\ge2$ and abbreviate $B=B_m$. Note that $D^2=162^2 B/m$. Choose arbitrary offsets $b_i\ge B$. For the second estimate set $b_1=0$ instead, as coordinate 1 will be treated separately. The total number of steps from the chosen start is $s\le n/2$.

For the first $\min(s,D+2)$ steps use the score lists with $P$ cuts. In the second estimate, use the projection on coordinate 1 and its two safe cuts, with score lists elsewhere. The scores being estimated start at most $D$ and increase from their positive parts by at most $D$ per step. Thus during these steps they are $O(D^2)$ from above.

With $t\ge D+2$ steps already taken and current point $y$, apply Lemma 4 to

$$
 A_t=\{i:e_i(y_i)>t+b_i\}.
$$

For the second estimate reserve coordinate 1 whenever it is in $A_t$. Its safety persists. Indeed, while active it costs at most 2, the growth of the safety bound per step. While inactive its next score is at most

$$
 t+D\le 2(t+1)-3/2\le n-3/2-2(s-t-1).
$$

For the first estimate let $v=2$, and for the second let $v=4$ and track only $j\ge2$. Call a step a reset if it uses the first alternative of Lemma 4. Charge such a step to one active index that becomes negative. Let $R_i$ count charges to $i$. At any tracked coordinate $j$ consider the positive part of $e_j(y_j)-vt-b_j$.

* An inactive coordinate has next score at most $t+b_j+D\le v(t+1)+b_j$.
* For an active coordinate this positive part cannot increase on an ordinary step, nor on a reset charged to that coordinate.
* At any other reset the increase is at most $D$.

It follows that the terminal point $x$ satisfies

$$
 e_j(x_j)\le vs+b_j+O(D^2)+D\sum_{i\ne j}R_i. \tag{1}
$$

If $i$ is charged at times $t<u$ with no intervening charge to $i$, its score at time $u$ exceeds $u+b_i$ but is at most $(u-t-1)D$. Thus $u+b_i>(1+1/D)(t+b_i)$. For $b_i>0$ this gives

$$
 R_i\le1+2D\log(1+n/b_i).
$$

In the second estimate $R_1\le 1+2D\log(1+n)$, since the first charged time is at least 1. This one contribution costs $O(B\,\ell(n/B))$ in (1). Indeed $1+n\le (1+B)(1+n/B)$, and $\log(1+B)=O(m)$ by the linear estimate in §2.

*Proof of Theorem 1.* Set all the positive offsets equal to $B$. Substituting these bounds into (1) gives $e_j(x_j)\le vs+O(B\,\ell(n/B))$. The endpoint is on the boundary. In the second estimate the safe coordinate 1 cannot be at either end of its interval. Thus some tracked $j$ has score $a_j-1/2$. This gives both general estimates.

Suppose $a_2\ge(1+\delta)n$. For bounded $n/B$ the first general estimate already suffices. For $n/B$ sufficiently large in terms of $\delta$, use the first argument with $b_1=B$ and $b_i=\delta n/2$ for all $i\ge2$. By (1) the terminal score at $j\ge2$ is at most $n+\delta n/2+O_\delta(B\,\ell(n/B))$, strictly less than $a_j-1/2$ for such $n/B$. So coordinate 1 is on the boundary. In (1) for $j=1$ the term $R_1$ is absent, and every remaining $R_i$ is $O_\delta(D)$. This gives $a_1\le n+O_\delta(B)$.

For either proportional gain, $n/B$ must be bounded in terms of $\delta$, as $\ell(w)/w\to0$. Use $B=O(m^3)$ to conclude. $\square$

For later use the one-output case satisfies $a_1\le n$. Indeed if $a_1>n$, the safe start in §4 still works with the empty tuple of other cuts and safety continues by the two safe cuts alone. This contradicts the boundary condition.
