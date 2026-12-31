"""Exhaustive integer test of the simultaneous-control step for small d.

No package required. Active coordinates are the first a. If reserved, the
first coordinate always has the cost-two cap whenever it is even. Each
coordinate is normalized so the old entry is even at most zero and the cut
list starts at 1. If its score is positive the old entry is exactly zero.

Write f for the first cut in the score list. For even y map x to x-f+1
and cut o to o-f+1. For odd y map x to f+2-x and cut o to f+1-o.
Transform the centre as a point in each case. The score is unchanged
since the reflection reverses parity. The transformed centre is in [0,2)
unless the score was positive, when it is below zero. In all cases a
valid even entry at most D has score at most max(0, original score)+D.

For a positive even cap D, some choice from 1,3,...,D+1 accepts x iff
each entry is even at most D or odd at least 3. Negative evens saturate to 0, negative odds
to 1, high evens to D+2 and high odds to D+1. These truncations preserve
adjacency and those tests. An active odd at least 3 supplies a reset.
We ask for a sufficient property, using only resets by odd entries.
The cap column reports the first positive even D for which this sufficient
test works on every clique of the indicated dimension and active type.
Additional short witnesses establish matching lower bounds for the worst
active sets in the local three-layer problem (not a whole expansion).
"""
from functools import lru_cache
from itertools import product


def passes(row, cap, a, reserve):
    if any(v == 1 or v == cap + 2 for v in row):
        return False
    if reserve and not (row[0] % 2 or row[0] <= 2):
        return False
    if any(v % 2 for v in row[:a]):
        return True
    return all(v <= (4 if reserve else 2) for v in row[:a])


def adjacent(x, y):
    return any(abs(u - v) == 1 for u, v in zip(x, y))


def search(d, cap, allows):
    options = [
        [point for point in product(*(range(b, cap + 3, 2) for b in bits))
         if not allows(point)]
        for bits in product(range(2), repeat=d)
    ]

    @lru_cache(maxsize=None)
    def compatible(point, j):
        return sum(1 << r for r, other in enumerate(options[j])
                   if adjacent(point, other))

    visits = 0

    def recur(domain):
        nonlocal visits
        visits += 1
        if not domain:
            return []
        idx = min(domain, key=lambda j: domain[j].bit_count())
        choices = domain.pop(idx)
        while choices:
            bit = choices & -choices
            choices ^= bit
            point = options[idx][bit.bit_length() - 1]
            new = {}
            for j, mask in domain.items():
                new[j] = mask & compatible(point, j)
                if not new[j]:
                    break
            else:
                rest = recur(new)
                if rest is not None:
                    return [point] + rest
        return None

    witness = recur({j: (1 << len(col)) - 1 for j, col in enumerate(options)})
    if witness is not None:
        if len(witness) != 2 ** d or any(allows(x) for x in witness):
            raise RuntimeError("Bad witness")
        if not all(adjacent(x, y) for i, x in enumerate(witness) for y in witness[:i]):
            raise RuntimeError("Witness not a clique")
    return witness, visits


def check_witness(old, middle, new, a, reserve, required):
    """Translate by an even vector to work with positive box coordinates.

    Every old origin becomes 10 and each centre is 19/2. All initial
    scores there equal 1/2. A new even coordinate v has gain v in the
    original, untranslated coordinates. A positive odd value resets.
    """
    d = len(old[0])
    if (0,) * d not in old or not (len(old) == len(middle) == len(new) == 2 ** (d - 1)):
        raise RuntimeError("Bad sizes or anchor")
    for pair in (old + middle, middle + new):
        if any(len(x) != d or any(v + 10 not in range(1, 19) for v in x)
               for x in pair):
            raise RuntimeError("Outside translated box")
        if not all(adjacent(x, y) for i, x in enumerate(pair) for y in pair[:i]):
            raise RuntimeError("Bad clique")
    gains = []
    for x in new:
        # Twice the absolute final scores at the actual half-integer centre.
        scores = [(1 + 2 * v) * (-1 if v % 2 else 1) for v in x]
        if reserve and scores[0] > 1 + 2 * 2:
            continue
        if all(v >= 0 for v in scores[:a]):
            if max(scores[:a]) > 1 + 2 * (4 if reserve else 2):
                continue
        gains.append(max(scores) - 1)
    if not gains or min(gains) != 2 * required:
        raise RuntimeError("Witness failed the exact score check")


def lower_bounds():
    for reserve in (False, True):
        check_witness([(0,)], [(1,)], [(2,)], 1, reserve, 2)
        check_witness([(0, 0), (2, 1)], [(1, 2), (3, 1)],
                      [(2, 4), (4, 3)], 2, reserve, 4)
    check_witness(
        [(0, 0, 0), (0, -1, 4), (1, 4, 2), (2, 0, -1)],
        [(1, 1, 3), (1, 5, 2), (2, 1, 5), (3, 0, 1)],
        [(2, 3, 6), (3, 6, 2), (4, 2, 3), (4, 4, 4)],
        1, False, 6)
    check_witness(
        [(0, 0, 0), (1, 3, 6), (2, 3, -1), (2, -1, 0)],
        [(1, 2, 5), (1, 4, 6), (2, 4, 1), (3, 1, 7)],
        [(2, 6, 2), (3, 3, 8), (4, 3, 3), (4, 5, 4)],
        3, True, 8)


def main():
    lower_bounds()
    totals = [0, 0]
    for d in (1, 2, 3):
        worst = [0, 0]
        for a in range(d + 1):
            for reserve in range(1 + int(bool(a))):
                total = 0
                for cap in range(2, 2 ** d + 1, 2):
                    witness, visits = search(d, cap, lambda x: passes(x, cap, a, reserve))
                    total += visits
                    if witness is None:
                        totals[0] += 1
                        totals[1] += total
                        worst[reserve] = max(worst[reserve], cap)
                        print("d", d, "active", a, "reserved", reserve, "cap", cap,
                              "calls", total, flush=True)
                        break
                else:
                    raise RuntimeError("Exceeded the known cut bound")
        if worst != [2 * d, 2 ** d]:
            raise RuntimeError("Unexpected local upper bound")
    print("Local test passed:", totals[0], "cases,", totals[1],
          "recursive calls and 6 matching witnesses")


if __name__ == "__main__":
    main()
