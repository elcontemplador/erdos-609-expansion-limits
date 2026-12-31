# How many coordinates does a good-box expansion need?

## 1. Statement

Let $L(k)$ be the least length up to which every $k$-edge-colouring of $K_{2^k+1}$ contains a monochromatic odd cycle. [Erdős and Graham](https://users.renyi.hu/~p_erdos/1975-23.pdf#page=12) ask for its growth. We study the good boxes behind the lower constructions. **The growth of $L(k)$ remains open.**

Write $[b]=\{1,\ldots,b\}$. Points are adjacent when some pair of corresponding entries differ by exactly one. A full clique in $d$ dimensions consists of $2^d$ pairwise adjacent points. The parity vectors are necessarily all distinct. A point on the boundary of $B(a_1,\ldots,a_m)=\prod_i[2a_i]$ has an entry $1$ or $2a_i$. A box is good when its boundary contains a full clique. Put

$$
 H(m)=\max\{u:B(u,\ldots,u)\text{ in }m\text{ dimensions is good}\}.
$$

We recall below why $2H(m)+1\le L(m)$ and $H(m)=O(m)$. Both estimates are from prior work. Appending a binary coordinate preserves a good clique in a box of equal sides, so $H$ is nondecreasing. To append it, make two copies at entries 1 and 2, using the old coordinates to witness the boundary.

An expansion of $n$ into $a_1\le\cdots\le a_m$ consists of layers $Q_1,\ldots,Q_{2n}$ in this box. Consecutive layers are disjoint with full-clique union, and both end layers lie on the boundary. All side parameters are positive integers. This weak version follows Seijo. It includes the versions imposing balanced sizes and injectivity. In a good box with a side $n$, replace each point at entry $t$ there by all the points of $Q_t$ in the new coordinates. This preserves adjacency and the boundary condition. The numbers of points per layer alternate between two values adding to $2^m$. Exactly half the old points have either parity in the replaced coordinate, so the resulting clique is full.

**Theorem 1.** Put $B_m=m(H(m)+1)^2$ and $\ell(x)=1+\log(1+x)$, with $\log$ natural. For every expansion with $m\ge2$,

$$
 a_1\le n+O(B_m\,\ell(n/B_m)),\qquad
 a_1>n\ \Longrightarrow\ a_2\le2n+O(B_m\,\ell(n/B_m)).
$$

If $a_2\ge(1+\delta)n$ for fixed $\delta>0$, then $a_1\le n+O_\delta(B_m)$. The other implied constants are absolute. Consequently a fixed proportional gain on every side requires

$$
 m(H(m)+1)^2=\Omega_\delta(n),\qquad m=\Omega_\delta(n^{1/3}).
$$

The same two conclusions hold if $a_1>n$ and $a_2\ge(2+\delta)n$.

**Theorem 2.** Suppose a finite sequence of expansions starting at $B(1)$ produces $d$ sides, all at least $N$. Let $M\ge2$ bound the number of outputs of every expansion and write $u=\log_2(N/B_M)$. As $u\to\infty$,

$$
 \log_2 d\ \ge\ \tfrac12u^2-u\log_2 u-O(u).
$$

The constant is uniform in $M,N$. In particular if $M=N^{o(1)}$, the leading coefficient $1/2$ of the classical construction is unavoidable. More generally, for any fixed $0\le\alpha<1/3$, a bound $M=O(N^\alpha)$ forces

$$
 \log_2 d\ \ge\ \big(\tfrac12(1-3\alpha)^2-o(1)\big)(\log_2 N)^2.
$$

There is also a consequence in the other direction. Suppose $0<\alpha<1$ and along some sequence $N\to\infty$ one can achieve $\log d=o((\log N)^2)$ with $M\le N^\alpha$. Then for $k=\lfloor N^\alpha\rfloor$ along this sequence

$$
 L(k)\ge 2H(k)+1\ge k^{(1-\alpha)/(2\alpha)-o(1)}.
$$

Indeed $B_k\ge N^{1-o(1)}$ by Theorem 2. Thus such an improvement would already force polynomial-size odd girth in good boxes at the smaller dimension $k$. We do not assume that the requisite sequence exists.
