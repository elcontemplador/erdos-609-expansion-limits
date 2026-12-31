## 2. Context and the linear estimate

[Day and Johnson](https://arxiv.org/abs/1602.07607) obtained the lower growth rate $2^{(1+o(1))\sqrt{2\log_2 k}}$. [Zhu](https://arxiv.org/abs/2402.10025) constructs good boxes of side parameter $N$ in dimension $r_N$, the number of partitions of $2N-2$ into powers of two. His basic step is $(n;n+1,2n)$. See also the higher-output constructions of [Davis](https://github.com/1337isnot1337/solved-conjectures/blob/0972242df8ece6e8e61479847f5f0091cf5dd20e/research/erdos-609-short-odd-cycles/README.md) and [Tomar](https://hexagonmath.org/2612.04819v3). The first question in [§10 of Tomar's version 3](https://hexagonmath.org/pdf/2612.04819v3#page=28) includes whether $\log d=o((\log N)^2)$ is possible for good boxes without restrictions.

For fixed $m$, [Davis](https://github.com/1337isnot1337/solved-conjectures/blob/0972242df8ece6e8e61479847f5f0091cf5dd20e/research/erdos-609-short-odd-cycles/fixed-dimension.md) bounds $a_1$ by $n+O_m(\sqrt n)$ and obtains a logarithmic lower bound on $m$ for fixed proportional gain. [Seijo](https://github.com/palmentropyc/erdos-609/blob/59d64df0a2f5138470524e5555a17e0c1e8aaae6/PROOF.md) also bounds $a_2$ by $2n+O_m(\sqrt n)$ when $a_1>n$, obtains constant first-side error for $a_2\ge(1+\delta)n$ at fixed $m$, and proves the recursion bound with leading coefficient $1/2$ for $M=o(\log N)$. Our argument uses his cuts, initial layers and potential method. We address growing arity and reduce both general fixed-arity square-root errors to logarithms.

For two outputs Seijo (§0) reports Mergen's sharp bounds for binary expansions. For the special case where the parity of the sum of the entries is determined by the layer, [Tomar, Theorem 7.2](https://hexagonmath.org/pdf/2612.04819v3#page=21), gives $a_1\le2\lfloor n/2\rfloor+H(m)$. No restriction on such parity patterns occurs in Theorems 1 and 2. Whether the additive gain is bounded at every fixed arity remains open (Tomar, §10, question 5).

### Why $H(m)$ is at most linear

In a good box of uniform side parameter $u$, adjoin the zero word, reading entries modulo $g=2u+1$. Every pair among these $2^m+1$ words differs by $\pm1$ in some coordinate modulo $g$. Assign one such coordinate as the edge colour. A monochromatic odd cycle yields an odd closed walk in the corresponding $g$-cycle and has length at least $g$. This proves $L(m)\ge g$.

We recall [Davis's cycle-label argument](https://github.com/1337isnot1337/solved-conjectures/blob/0972242df8ece6e8e61479847f5f0091cf5dd20e/research/erdos-609-short-odd-cycles/cycle-labels.md) to bound $g$. Represent entry $s$ by the unit vector of angle $2\pi bs/g$, where $b$ is the nearest integer to $g/4$. The scalar product at a witnessing coordinate is the same number $\lambda$ for every edge, with $|\lambda|=\sin(\pi/(2g))$. Write $G_S$ for the Gram matrix of the tensor products with the coordinates of $S$ deleted, $G=G_\varnothing$, $R=\|G\|$. Then $\|G_S\|\le2^{|S|}R$. Indeed the corresponding sum of outer products has the same norm as the Gram matrix. Tracing out the factors of $S$ from the full sum gives the shorter sum since all vectors have norm one, and multiplies the norm bound by at most their dimension $2^{|S|}$.

Subtract $\lambda$ from every single-coordinate inner product and multiply across coordinates. Off the diagonal the result vanishes, hence

$$
 (1-\lambda)^m I=G+\sum_{S\ne\varnothing}(-\lambda)^{|S|}G_S.
$$

Compare unit eigenvectors of $G$ at $R$ and at zero, the latter existing by dimension. Each $G_S$ has quadratic forms in $[0,2^{|S|}R]$, so $R\le R((1+2|\lambda|)^m-1)$. It follows that $g\le\pi m/\log 2$. This shows that $H$ is finite and proves the estimate used above.
