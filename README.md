# How many coordinates does a good-box expansion need?

**A partial result on [Erdős problem 609](https://erdosproblemaday.com/problem/609).** The problem asks how short a monochromatic odd cycle is guaranteed in a $k$-edge-colouring of $K_{2^k+1}$. This work limits the good-box expansion method for producing lower examples. The order of the extremal function remains open.

[Manuscript](expansions.pdf) · [Resumen en español](RESUMEN.md) · [Research log](RESEARCH.md)

## Main results

An expansion replaces a side of parameter $n$ by $m$ sides of parameters $a_1\le\cdots\le a_m$. Our statements allow unequal layer sizes and repetitions outside consecutive pairs.

* For any fixed $\delta>0$, increasing every parameter to at least $(1+\delta)n$ requires $m=\Omega_\delta(n^{1/3})$. The same holds for $a_1>n$ and $a_2\ge(2+\delta)n$. The earlier necessary growth in the first case was logarithmic.
* For fixed $m$ we have $a_1\le n+O_m(\log(2n))$, and $a_2\le2n+O_m(\log(2n))$ if $a_1>n$. Both general errors were previously of square-root size. A constant first error for well-separated parameters was known.
* Starting at $B(1)$ and using at most $M=N^{o(1)}$ outputs per step, reaching $d$ sides all at least $N$ requires $\log_2 d\ge(1/2-o(1))(\log_2 N)^2$. This gives the leading coefficient of Zhu's construction throughout that range of arities. The previous range for this conclusion was $M=o(\log N)$.

The stronger forms below use the largest uniform good-box parameter attainable in $m$ dimensions. We do not obtain a new bound on the odd-cycle function for all colourings.

## Proof

1. [Definitions, statements and consequences](01-results.md)
2. [Prior work and the cycle-label bound](02-background.md)
3. [A good box as the exact obstruction to short cut lists](03-cuts.md)
4. [Simultaneous control or a reset](04-step.md)
5. [Individual offsets and geometric separation of charges](05-count.md)
6. [A uniform lower bound for expansion trees](06-trees.md)

## Reproduce

The main theorems use no computational assumptions. Optional finite checks need only Python 3.10+ and the standard library.

~~~sh
python3 -I -B cuts.py
python3 -I -B bounded.py
~~~

The first program checks 7,128 clipped entries, 560 projections with 1,260 fibres and 1,443,400 safety comparisons. The second checks all 15 local types through dimension 3 and six matching lower witnesses. [Details of that finite search](LOCAL.md) include its normalization and stopping rule. Running either program with the additional flag -O gives the same checks.

To regenerate the manuscript, run the following in a working copy with Python and Tectonic.

~~~sh
python3 -I -B typeset.py expansions.tex
tectonic expansions.tex
~~~

## Provenance

Prepared under the direction of elcontemplador with OpenAI Codex (GPT-6). Codex developed the mathematical arguments, wrote the exposition and code, and used separate AI agents for adversarial checks. No independent human review, formal verification or solution of the general problem is claimed.
