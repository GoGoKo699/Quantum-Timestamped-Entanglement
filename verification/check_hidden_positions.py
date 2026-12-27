"""Exhaust raw histories and separable completions using Python 3.10+."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial


def subsets(items, k):
    return map(frozenset, combinations(items, k))


def patterns(items, m):
    """List matchings without using the location of any excitation."""
    if m == 0:
        yield ()
        return
    first, *rest = items
    if len(rest) >= 2*m:
        yield from patterns(rest, m)
    for i, second in enumerate(rest):
        for tail in patterns(rest[:i] + rest[i+1:], m-1):
            yield ((first, second),) + tail


def records(n, b):
    m = min(b, n-b)
    choices = list(patterns(range(n), m))
    result = {}
    for bob in subsets(range(n), b):
        compatible = [h for h in choices if all((i in bob) != (j in bob) for i, j in h)]
        assert len(compatible) == comb(b, m)*comb(n-b, m)*factorial(m)
        result[bob] = compatible
    return result


def raw_histories(genuine, a, choices, leak=False):
    """Hidden labels index the input mixture only. Amplitudes share a scale."""
    histories = defaultdict(lambda: [0, 0, 0, 0])
    total = 0
    for alice in subsets(genuine, a):
        bob = genuine - alice
        for pattern in choices[bob]:
            total += 1
            counts = tuple(len(alice.intersection(edge)) for edge in pattern)
            if not any(counts):
                continue
            pair = pattern[counts.index(1)]
            record = (pattern, counts, alice.difference(pair), bob.difference(pair))
            if leak:
                record += (bob,)
            i, j = pair
            # Alice's bit uses the first slot, Bob's the second.
            output = 2*int(i in alice) + int(j in bob)
            histories[record][output] += 1
    norm = sum(sum(x*x for x in v) for v in histories.values())
    overlap = sum((x + y)**2 for x, _, _, y in histories.values())
    if not leak:
        assert all(v == [1, 0, 0, 1] for v in histories.values())
    return F(norm, total), F(overlap, 2*total), norm


def check_blocks():
    canonical = 0
    trials = 0
    for n in range(2, 9):
        success = {}
        for b in range(n+1):
            choices = records(n, b)
            for a in range(min(b, n-b)+1):
                k = a+b
                m = min(b, n-b)
                expected = 1-F(comb(n-b-m, a), comb(n-b, a))
                ratio = F(comb(n, a), comb(n-b, a))-1
                assert expected <= min(1, ratio)
                if a <= 1 or a + 2*b > n:
                    assert expected == min(1, ratio)
                for genuine in subsets(range(n), k):
                    prob, overlap, count = raw_histories(genuine, a, choices)
                    trials += 1
                    if genuine == frozenset(range(k)):
                        canonical += count
                    assert prob == overlap == expected
                    if n <= 5:
                        leaked, bad_overlap, _ = raw_histories(genuine, a, choices, True)
                        assert leaked == prob and 2*bad_overlap == prob
                success[a, b] = success[b, a] = prob
        if n == 6:
            assert success[2, 2] == F(5, 6)
        for q, p in [(F(4, 5), F(1, 2)), (F(2, 7), F(1, 3)), (F(3, 5), F(5, 7))]:
            u, v, w = q*p, q*(1-p), 1-q
            score = sum(comb(n, a)*comb(n-a, b)*u**a*v**b*w**(n-a-b)*prob
                        for (a, b), prob in success.items())
            assert score <= (1+u*v/w)**n - 1
            if n == 3:
                assert score == 3*u*v
            if q == F(4, 5) and n in (4, 5):
                assert score == {4: F(432, 625), 5: F(484, 625)}[n]
                target = F(19, 20)
                acceptance = min(1, score/(2*target-1))
                assert score + (acceptance-score)/2 == target*acceptance
                print(f"n={n}, perfect success {score}, acceptance at 95% {acceptance}")
    print(f"{trials} support/count cases, {canonical} accepted orientations on canonical supports")


def check_sector_completion():
    # Phase averaging preserves precisely the groups with equal total counts.
    # Compare the resulting matrix entries against direct genuine-set vectors.
    for n in range(2, 7):
        for b in range(1, n):
            for a in range(1, min(b, n-b)+1):
                groups = defaultdict(list)
                for left in subsets(range(n), a):
                    for right in subsets(range(n), b):
                        occupation = tuple(int(i in left) + int(i in right) for i in range(n))
                        groups[occupation].append((left, right))
                assert all(all(bool(left & right) == (2 in key) for left, right in group)
                           for key, group in groups.items())
                shared = Counter((s, t) for key, group in groups.items() if 2 not in key
                                 for s in group for t in group)
                direct = Counter()
                for genuine in subsets(range(n), a+b):
                    labels = [(left, genuine-left) for left in subsets(genuine, a)]
                    direct.update(product(labels, repeat=2))
                assert shared == direct
                disjoint = sum(shared[s, t] for s, t in shared if s == t)
                whole = sum(map(len, groups.values()))
                assert F(disjoint, whole) == F(comb(n-b, a), comb(n, a))
                # Independent endpoint phases retain only identical labels.
                assert len(shared) > disjoint


def check_product_completion():
    # Raw amplitude triples (vacuum, Alice, Bob), before normalization.
    # Four auxiliary phases integrate all exponents from -2 through 2 exactly.
    for z, a, b in [(2, 1, 2), (1, 3, 1), (3, 3, 2)]:
        scale = z*z + a*a + b*b
        for phase in [1, 1j, -1, -1j]:
            for i, j in product(range(4), repeat=2):
                total = 0j
                for t in [1, 1j, -1, -1j]:
                    local_a, local_b = [z, t*phase*a], [z, t*b]
                    vector = [s*r for s in local_a for r in local_b]
                    total += vector[i]*vector[j].conjugate()
                pair = [0, b, a*phase, 0]
                raw = pair[i]*pair[j].conjugate() + z*z*(i == j == 0)
                correction = a*a*b*b*(i == j == 3)
                assert total == 4*(z*z*raw + correction)
        w, u, v = (F(h*h, scale) for h in (z, a, b))
        assert F(a*a*b*b, z*z*scale) == u*v/w


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run checks with Python assertions enabled.")
    check_sector_completion()
    check_product_completion()
    check_blocks()
    print("PASS hidden positions, orientation leak and both separable comparisons")
