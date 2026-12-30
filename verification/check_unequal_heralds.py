"""Enumerate every accepted transcript in the five-label sector."""

from itertools import combinations
from math import isclose, sqrt


def score(left, right, balanced):
    success = 0.0
    flawed = False
    for subset in combinations(range(1, 5), 2):
        for j in subset:
            def amplitude(a, b):
                if a not in (0, j) or b not in (0, j):
                    return 0.0
                alice = 1 / sqrt(6 if a == 0 or not balanced else 3)
                bob = 1 / sqrt(2) if b == 0 else 1
                return alice * bob / sqrt(2)
            x = amplitude(left, right)
            y = amplitude(right, left)
            flawed |= not isclose(x, y)
            success += x*x + y*y
    return success, flawed


odds = [2, 1, 1, 1, 1]
total = numerator = 0.0
for i, j in combinations(range(5), 2):
    weight = odds[i] * odds[j]
    probability, flawed = score(i, j, True)
    assert not flawed
    assert isclose(probability, 0.5 if i == 0 else 0)
    total += weight
    numerator += weight * probability

assert isclose(numerator / total, 2/7)
fixed = max(odds[i] * odds[j] + odds[k] * odds[l]
            for i, j in combinations(range(5), 2)
            for k, l in combinations(set(range(5)) - {i, j}, 2))
assert fixed / total == 3/14
assert score(0, 1, False)[1]
print("All ten pairs, adaptive 2/7 versus fixed 3/14. OK")
