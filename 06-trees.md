## 6. A uniform bound for expansion trees

*Proof of Theorem 2.* We adapt Seijo's potential, now starting its decay at a polynomial scale in the number of outputs. Put $B=B_M$ and $l=\log_2(n/B)$. Since $b\mapsto b(1+\log(1+n/b))$ is increasing, Theorem 1 supplies an absolute $K\ge1$ such that whenever $m\le M$, $a_1>n$ and $l\ge1$, we have $m\ge2$ and

$$
 \frac{a_1-n}{n}\le K l2^{-l},\qquad
 \frac{a_2-2n}{n}\le K l2^{-l}.
$$

In addition, when $a_2\ge 5n/4$, we have $(a_1-n)/n\le K2^{-l}$. Choose an absolute $c>0$ with $2^{c-3}>K$, then a sufficiently large absolute integer $l_0$. Let $\gamma(w)=w-\log_2 w-c$, positive and increasing for $w\ge l_0$. Define $\psi(x)=1$ for $x\le B2^{l_0}$ and otherwise

$$
 \psi(x)=2^{-\int_{l_0}^{\log_2(x/B)}\gamma(w)\,dw}.
$$

We claim that $\sum_i\psi(a_i)\ge\psi(n)$. An output at most $n$ suffices by monotonicity. For $n<B2^{l_0}$ we can increase the input parameter to the integer $B2^{l_0}$, keeping all outputs. In fact prepending $Q_1,Q_2$ preserves the expansion conditions and increases the input parameter by one. This uses exactly the weak expansion conditions, and leaves the potential of the input unchanged.

We may thus assume $l\ge l_0$ and $a_1>n$. We have $a_1,a_2\le4n$ for $l_0$ sufficiently large. With $g=\gamma(l+2)\le l$, each ratio $\psi(a_i)/\psi(n)$ for $i=1,2$ is at least $(a_i/n)^{-g}$. By convexity it suffices to check

$$
 g(a_1-n)/n\le(a_2/n)^{-g}.
$$

If $a_2\ge5n/4$, the left side is at most $Kl2^{-l}$. The right side is at least

$$
 2^{-g}(1+Kl2^{-l}/2)^{-g}\ge 2^{-g-1}
 =2^{c-3}(l+2)2^{-l},
$$

where the second factor tends uniformly to 1 as $l\to\infty$ since $g\le l$. Otherwise the left side is at most $Kl^2 2^{-l}$ while the right side is at least $(5/4)^{-l}$. The latter dominates for all large enough $l$. This proves the claim with a single absolute $l_0$.

Start with potential 1. The sum over all sides never decreases and ends at most $d\psi(N)$. For $u=\log_2(N/B)\ge l_0$ it follows that

$$
 \log_2 d\ge\int_{l_0}^u(w-\log_2 w-c)\,dw
 =\tfrac12u^2-u\log_2 u+O(u).
$$

This proves Theorem 2. Its stated applications use $B_M=O(M^3)$ and monotonicity. $\square$

The result restricts constructions replacing one side at a time. It does not impose a restriction on arbitrary edge-colourings or on good boxes constructed without such an arity bound.
