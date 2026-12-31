"""Integer checks for the short-list construction in Sections 3 and 4.

No search result enters the proofs. Python 3.10+ and standard library only.
"""
from itertools import product, combinations
from random import Random


def require(test, message):
    if not test:
        raise ValueError(message)


def adjacent(x, y):
    return any(abs(u-v) == 1 for u, v in zip(x, y, strict=True))


def verify_full(f, d):
    require(len(f) == 1 << d and all(len(x) == d for x in f), "size")
    require(all(adjacent(x, y) for x, y in combinations(f, 2)), "adjacency")


def accepts(o, v):
    return v >= o+2 if v % 2 else v <= o-1


def kept(f, cuts):
    return [x for x in f if all(accepts(o, x[i]) for i, o in cuts.items())]


def clamp(v, j):
    return max(1 if v % 2 else 2, min(2*j - (v % 2), v))


def select_one(f, intervals, j):
    """Intervals have first odd cut and a count. Keep entire coordinates in x."""
    for x in f:
        choices = {}
        for i, (low, n) in intervals.items():
            require(n >= j and low % 2 == 1, "list length")
            corrected = x[i] + 1-low
            q = clamp(corrected, j)
            if q in (1, 2*j):
                break
            choices[i] = low if x[i] % 2 else low+2*(j-1)
            require(accepts(choices[i], x[i]), "cut")
        else:
            require(kept(f, choices) == [x], "unique lift")
            return choices
    raise ValueError("all points obstructed")


def many(fs, intervals, j):
    """The recursive thirds argument of Lemma 3."""
    if len(fs) == 1:
        return select_one(fs[0], intervals, j)
    middle = {i: (o+2*(n//3), n//3) for i, (o, n) in intervals.items()}
    cuts = select_one(fs[0], middle, j)
    x, = kept(fs[0], cuts)
    sub = {i: (o + (0 if x[i] % 2 else 4*(n//3)), n//3)
           for i, (o, n) in intervals.items()}
    result = many(fs[1:], sub, j)
    require(kept(fs[0], result) == [x], "lost earlier point")
    return result


def zhu(n):
    return [[(t+2*b, 2*t-b) for b in (0, 1)] for t in range(1, 2*n+1)]


def iterate(n, d):
    """Expand the first coordinate d-1 times."""
    sides = [n]
    layers = [[(t,)] for t in range(1, 2*n+1)]
    while len(sides) < d:
        old = sides[0]
        expansion = zhu(old)
        layers = [[z + x[1:] for x in layer for z in expansion[x[0]-1]]
                  for layer in layers]
        sides = [old+1, 2*old] + sides[1:]
    return sides, layers


def verify_expansion(sides, layers):
    d = len(sides)
    for x in (x for layer in layers for x in layer):
        require(all(1 <= v <= 2*a for v, a in zip(x, sides, strict=True)), "range")
    for first, second in zip(layers, layers[1:]):
        verify_full(first+second, d)
    for x in layers[0]+layers[-1]:
        require(any(v in (1, 2*a) for v, a in zip(x, sides, strict=True)), "boundary")


def test_projection():
    rng = Random(20261231)
    count, checks = 0, 0
    for m in range(1, 8):
        # H(m) < 3m by Section 2. A larger list is allowed.
        j = 3*m+1
        length = 27*j
        for n in (1, 2, 4, 9):
            sides, layers = iterate(n, m)
            verify_expansion(sides, layers)
            for x1, x2 in zip(layers, layers[1:]):
                # Independent reflections in the box preserve the hypotheses.
                flip = [rng.randrange(2) for _ in sides]
                f = [tuple(2*a+1-v if b else v for a, b, v in zip(sides, flip, x))
                     for x in x1+x2]
                for r in range(min(m, 2)+1):
                    axes = sorted(rng.sample(range(m), r))
                    groups = [[x for x in f if tuple(x[i]%2 for i in axes) == bits]
                              for bits in product(range(2), repeat=r)]
                    other = [i for i in range(m) if i not in axes]
                    intervals = {i: (2*rng.randint(-length, sides[i])+1, length)
                                 for i in other}
                    cuts = many(groups, intervals, j)
                    lifted = kept(f, cuts)
                    verify_full([tuple(x[i] for i in axes) for x in lifted], r)
                    require(all(len(kept(g, cuts)) == 1 for g in groups), "fibre")
                    count += 1
                    checks += len(groups)
    return count, checks


def test_clamping():
    checks = 0
    for j in range(1, 37):
        cuts = range(1, 2*j, 2)
        for v in range(-80, 2*j+81):
            a = clamp(v, j)
            require(1 <= a <= 2*j and (a-v)%2 == 0, "parity")
            require(abs(clamp(v+1, j)-a) == 1, "clipped adjacency")
            hit = any(accepts(o, v) for o in cuts)
            require(hit or a in (1, 2*j), "blocked entry")
            if j > 1:
                require(hit == (a not in (1, 2*j)), "interior equivalence")
            checks += 1
    # Threshold example in dimension two. Every tuple of two cuts misses.
    f = [(1, 2), (4, 3), (3, 1), (2, 4)]
    verify_full(f, 2)
    require(not any(kept(f, dict(enumerate(c))) for c in product((1, 3), repeat=2)),
            "threshold")
    return checks


def test_safe():
    def safe(v, s, n):
        return v >= 2*s+3 if v % 2 else v <= 2*n-2*s

    count = 0
    for n in range(1, 101):
        for s in range(1, n//2+1):
            for parity, pair in enumerate(((2*n-2*s+1, 2*n-2*s+3), (2*s-1, 2*s+1))):
                for o in pair:
                    for v in range(-3, 2*n+7):
                        if v % 2 == parity and safe(v, s, n):
                            require(accepts(o, v), "lost safe entry")
                        if accepts(o, v):
                            require(safe(v, s-1, n), "unsafe successor")
                        count += 1
    return count


if __name__ == "__main__":
    print("Clipping tests:", test_clamping())
    print("Projections, fibres:", *test_projection())
    print("Safety tests:", test_safe())
