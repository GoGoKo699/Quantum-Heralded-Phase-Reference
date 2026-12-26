"""Two sequential, zero-error sign tests. Requires Python 3.8+ and NumPy."""
from fractions import Fraction as F
from itertools import product

import numpy as np


CHARGES = np.array([sum(bits) for bits in product((0, 1), repeat=3)])
TOKEN = np.array([0.5, 0.5])
SIGNS = (-1, 1)


def sector_rows(length, q):
    """Twice the mass of each signal parity, per unit of input mass."""
    for parity in (0, 1):
        yield [F(sum(1 for k in CHARGES if k % 2 == parity and i + k == q), 4)
               for i in range(length)]


def optimum(span, return_first):
    """Pack terminal token pairs, allowing every first-step window."""
    m = span + 1
    starts = range(1, 5 - m)  # eligible first sectors are 1, 2, 3
    # In a window, keep m free weights, or m-1 adjacent equal-mass
    # pairs if a pure token must already factor out after step one.
    n = m - int(return_first)
    variables = len(starts) * (m + n)
    units = np.eye(variables, dtype=int).astype(object)
    demands = np.zeros((3, variables), dtype=object)
    constraints = []
    objective = np.zeros(variables, dtype=object)
    for j, start in enumerate(starts):
        off = j * (m + n)
        x, y = units[off:off+n], units[off+n:off+n+m]
        w = np.pad(x, ((0, 1), (0, 0))) + np.pad(x, ((1, 0), (0, 0))) if return_first else x
        demands[start-1:start-1+m] += w
        objective += 2 * y.sum(axis=0)
        for q in range(1, m + 2):
            need = y[max(0, q-2):q].sum(axis=0)
            for row in sector_rows(m, q):
                constraints.append((need - row @ w, F(0)))
    for q, demand in enumerate(demands, 1):
        for row in sector_rows(2, q):
            constraints.append((demand, sum(row, F(0)) / 2))
    return simplex(objective, constraints)


def simplex(c, constraints):
    """Exact primal simplex, zero feasible, Bland's rule for ties."""
    basis = list(range(len(c), len(c) + len(constraints)))
    table = [[F(v) for v in row] + [F(i == j) for j in range(len(basis))] + [rhs]
             for i, (row, rhs) in enumerate(constraints)]
    cost = [-F(v) for v in c] + [F(0)] * (len(basis) + 1)
    while any(z < 0 for z in cost[:-1]):
        k = next(j for j, z in enumerate(cost[:-1]) if z < 0)
        _, _, i = min((r[-1] / r[k], basis[h], h)
                      for h, r in enumerate(table) if r[k] > 0)
        basis[i] = k
        pivot = [z / table[i][k] for z in table[i]]
        for r in table + [cost]:
            if r[k]:
                r[:] = [z - r[k] * p for z, p in zip(r, pivot)]
        table[i] = pivot
    return cost[-1]


def conclusive(w, children):
    """Build both sign maps on the full ordered three-qubit input space."""
    total = np.repeat(np.arange(len(w)), 8) + np.tile(CHARGES, len(w))
    parity = np.tile(CHARGES % 2, len(w))
    amplitude = np.repeat(np.sqrt(w / 8), 8)
    maps = {}
    for label, (shift, out) in enumerate(children):
        for sign in SIGNS:
            rows = []
            for j, mass in enumerate(out):
                sector = amplitude * (total == shift + j)
                even, odd = sector * (1 - parity), sector * parity
                rows.append(np.sqrt(mass) * (even / (even @ even)
                                             + sign * odd / (odd @ odd)) / 2)
            maps[label, sign] = np.array(rows)
    effect = sum(k.T @ k for k in maps.values())
    return maps, np.linalg.eigvalsh(effect).max()


def vector(w, phase):
    return np.sqrt(w) * np.exp(1j * np.arange(len(w)) * phase)


def signal(sign, phase):
    return (sign * np.exp(1j * phase)) ** CHARGES / np.sqrt(8)


def verify(first, flows, expected):
    """Check the maps on every sign word, before any later filtering."""
    initial, top = conclusive(TOKEN, first)
    assert top <= 1 + 1e-12
    for a, (shift, w) in enumerate(first):
        pairs = [(j, np.array([v, v])) for j, v in enumerate(flows[a], 1)]
        last, top = conclusive(w, pairs)
        assert top <= 1 + 1e-12
        for phase, s, t in product((0.0, 0.73, -2.1), SIGNS, SIGNS):
            incoming = np.kron(vector(TOKEN, phase), signal(s, phase))
            assert np.linalg.norm(initial[a, -s] @ incoming) < 1e-12
            kept = initial[a, s] @ incoming
            target = np.exp(1j * shift * phase) * vector(w, phase)
            np.testing.assert_allclose(kept, target, atol=1e-12, rtol=0)
            if len(w) == 3 and np.array_equal(w, np.array([1, 2, 1]) / 8):
                # The middle charge maps to the symmetric one-excitation vector.
                h = 1 / np.sqrt(2)
                lift = np.array([[1, 0, 0], [0, h, 0], [0, h, 0], [0, 0, 1]])
                token = vector(TOKEN, phase)
                product_state = np.exp(1j * shift * phase) * np.kron(token, token) * h
                np.testing.assert_allclose(lift @ kept, product_state, atol=1e-12, rtol=0)
            incoming = np.kron(kept, signal(t, phase))
            for b, (delta, pair) in enumerate(pairs):
                assert np.linalg.norm(last[b, -t] @ incoming) < 1e-12
                target = np.exp(1j * (shift + delta) * phase) * vector(pair, phase)
                np.testing.assert_allclose(last[b, t] @ incoming, target, atol=1e-12, rtol=0)
    assert 2 * sum(map(sum, flows)) == expected


if __name__ == "__main__":
    # All first weights and terminal endpoint flows use denominator 64.
    # (1,2,1)/8 is a pair of balanced tokens compressed by total charge.
    cases = [
        (1, True, F(1, 4), [[8, 8], [8, 8]], [[2, 2], [2, 2]]),
        (1, False, F(5, 16), [[8, 12], [12, 8]], [[3, 2], [2, 3]]),
        (2, True, F(3, 8), [[8, 16, 8]], [[4, 4, 4]]),
        (2, False, F(7, 16), [[8, 24, 8]], [[6, 2, 6]]),
    ]
    for span, required, score, weights, endpoints in cases:
        assert optimum(span, required) == score
        first = list(enumerate(np.array(weights) / 64, 1))
        verify(first, np.array(endpoints) / 64, score)
        print(f"span {span}, first return {required}: {score}")
    # Keeping the entire 5/8 first score while balancing both windows
    # would spend too much in the outer sectors.
    _, norm = conclusive(TOKEN, [(i, TOKEN * 5 / 16) for i in (1, 2)])
    assert abs(norm - 1.25) < 1e-12
    print("Rejected balanced split at full first score: effect norm 5/4")
