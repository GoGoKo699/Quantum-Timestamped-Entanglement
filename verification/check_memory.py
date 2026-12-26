"""Check three-link memory strategies by enumerating raw input amplitudes.

Genuine-link phases are quarter turns, so all amplitudes before normalization
are Gaussian integers. Keep squared branch weights as exact fractions.
Only the clock calculation at the end uses real floating-point arithmetic.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import exp, prod

EDGES = tuple(combinations(range(3), 2))
STATIC = (0, 0, 0)


def source(labels, phases):
    """Each label denotes a genuine link G or a product link 00 or 11."""
    options = []
    for label, turn in zip(labels, phases):
        if label == "G":
            options.append(((0, 1, 1), (1, 0, 1j**turn)))
        else:
            options.append(((int(label), int(label), 1),))
    for assignment in product(*options):
        alice, bob, amplitudes = zip(*assignment)
        yield alice, bob, prod(amplitudes)


def full(a, b):
    """Yield success record, output bits and squared Kraus scaling."""
    ca, cb = sum(a), sum(b)
    if (ca, cb) not in {(1, 1), (1, 2), (2, 1)}:
        return
    i = a.index(1 if ca == 1 else 0)
    j = b.index(1 if cb == 1 else 0)
    for edge in EDGES:
        if i in edge and j in edge:
            yield (ca, cb, edge), edge.index(i), edge.index(j) ^ (ca == cb), F(1, 2)


def carry(a, b):
    """Enumerate Alice's three overlapping first-stage outcomes."""
    if sum(a[:2]) == sum(b[:2]) == 1:
        # Distinct discarded bits label different Kraus operators.
        yield ("first", a[2], b[2]), a[0], 1 - b[0], F(1, 2)
    for keep, discard in ((0, 1), (1, 0)):
        if a[discard] == 0 and a[keep] + a[2] == b[keep] + b[2] == 1:
            yield ("later", keep, b[discard]), a[keep], 1 - b[keep], F(1, 2)


def squared(z):
    return int((z * z.conjugate()).real)


def contributions(receiver, labels, phases=STATIC):
    """Return accepted norm and Bell overlap for each genuine Alice count."""
    outcomes = defaultdict(lambda: [0j] * 4)
    for alice, bob, amplitude in source(labels, phases):
        charge = sum(x for x, label in zip(alice, labels) if label == "G")
        for key, u, v, scale in receiver(alice, bob):
            outcomes[charge, key, scale][2*u + v] += amplitude
    for (charge, _, scale), vector in outcomes.items():
        norm = scale * sum(map(squared, vector))
        bell = scale * squared(vector[0] + vector[3]) / 2
        yield charge, norm, bell


def mixture(receiver, q, alpha, beta, phases=STATIC, p=F(1, 2)):
    """Average every label and charge after summing coherent amplitudes."""
    weights = {"G": q, "0": alpha, "1": beta}
    assert sum(weights.values()) == 1
    success = overlap = F(0)
    for labels in product(weights, repeat=3):
        weight = prod(weights[label] for label in labels)
        genuine = labels.count("G")
        for charge, norm, bell in contributions(receiver, labels, phases):
            probability = weight * p**charge * (1 - p)**(genuine - charge)
            success += probability * norm
            overlap += probability * bell
    return success, overlap


def check_sectors():
    # Unnormalized three-genuine sectors. The sum of the two middle entries
    # is four with one retained qubit. Removing the restriction yields six.
    for receiver, target in ((carry, [0, 3, 1, 0]), (full, [0, 3, 3, 0])):
        norms = [F(0)] * 4
        for charge, norm, bell in contributions(receiver, "GGG"):
            assert norm == bell
            norms[charge] += norm
        assert norms == target
        for labels in ("GG0", "G0G", "0GG"):
            # Each hidden pair has two orientations before normalization.
            assert sum(v for _, v, _ in contributions(receiver, labels)) == 1
    for r in range(3):
        single = tuple(int(t == r) for t in range(3))
        diagonal = list(full(single, single))
        assert sum(term[-1] for term in diagonal) == 1
        # Unit weights without the squared 1/2 scaling violate completeness.
        assert len(diagonal) == 2


def check_optima():
    for q in (F(1, 7), F(1, 2), F(4, 5), F(99, 100)):
        for turn in range(4):
            args = (q, 1-q, 0, (turn,)*3)
            assert mixture(full, *args) == (3*q*q/4,)*2
            assert mixture(carry, *args) == (q*q*(3-q)/4,)*2
        print(f"q={q}: full {3*q*q/4}, one retained {q*q*(3-q)/4}")
    for q in (F(1, 4), F(4, 5), F(15, 16)):
        for p in (F(1, 13), F(1, 4), F(2, 5), F(1, 2)):
            mass = q*q*p*(1-p)
            assert mixture(full, q, 1-q, 0, p=p) == (3*mass,)*2
            assert mixture(carry, q, 1-q, 0, p=p) == ((3-2*q*p)*mass,)*2
    q = F(4, 5)
    # The first mover should have the smaller excitation probability.
    assert mixture(carry, q, 1-q, 0, p=F(3, 4))[0] < mixture(carry, q, 1-q, 0, p=F(1, 4))[0]


def check_phase_and_clock():
    slipped = mixture(full, F(4, 5), F(1, 5), 0, (0, 2, 0))
    assert slipped == (F(12, 25), F(4, 25))
    print("Phase-slip success and accepted overlap:", *slipped)
    noisy = (F(4, 5), F(1999, 10000), F(1, 10000))
    for q, a, b in ((F(1, 2), F(1, 3), F(1, 6)), noisy):
        for phases in product(range(4), repeat=3):
            cosine_sum = sum(int((1j**(phases[i]-phases[j])).real) for i, j in EDGES)
            visibility = F(cosine_sum, 3)
            success, overlap = mixture(full, q, a, b, phases)
            assert success == 3*(q*q+4*a*b)*(q+a)/4
            assert overlap == 3*q*q*(q+a)*(1+visibility)/8

    delta = 0.0002
    success, perfect = map(float, mixture(full, *noisy))
    floor = exp(-0.003 * max(2*0.1, 1+0.1))
    overlap = perfect * (1+floor)/2
    rate = exp(-3)*27/36 * (success-delta)
    assert overlap - 0.995*success >= delta
    assert rate >= 0.017916323
    print("Window lower bounds:", success-delta, (overlap-delta)/success, rate)


if __name__ == "__main__":
    check_sectors()
    check_optima()
    check_phase_and_clock()
    print("All sector, branch, phase and negative-control checks passed.")
