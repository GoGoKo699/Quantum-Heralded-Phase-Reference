"""Exact four-signal, span-four certificates. Run with Python 3 and SymPy."""
from math import comb

import sympy as sp

R = sp.Rational
EVEN = [1, 0, 6, 0, 1]
ODD = [0, 4, 0, 4, 0]
T, S, t, d = sp.symbols("T S t d")
LO = R(26850414067213622, 10**16)
HI = LO + R(1, 10**16)
QUARTIC = sp.Poly(T**4 + T**3 - 19*T**2 + 17*T + 20, T)
DEN = T**3 - 7*T + 4
S_NUM = 2*T*DEN + 2*T*(4-T)*(2*T-4)


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def conv(u, v):
    return [
        sum(u[i]*v[j-i] for i in range(len(u)) if 0 <= j-i < len(v))
        for j in range(len(u)+len(v)-1)
    ]


def residuals(w, scaled_shifts):
    """Multiplying every weight by the same positive scalar preserves signs."""
    shifts = [0, *scaled_shifts, 0]
    return [conv(w, [x-y for x, y in zip(h, shifts)]) for h in (EVEN, ODD)]


def check_disposable():
    diff = [e-o for e, o in zip(EVEN, ODD)]
    y = conv([9, 20, 26, 20, 9], diff)
    require(y == [9, -16, 0, 0, 14, 0, 0, -16, 9], "overlap")
    require(R(sum(map(abs, y)), 16*84) == R(1, 21), "disposable failure")
    dual = [21, -21, -11, 11, 21, 11, -11, -21, 21]
    require(max(map(abs, dual)) == 21, "dual norm")
    for k in range(5):
        require(sum(a*b for a, b in zip(dual[k:k+5], diff)) == 16,
                f"dual window {k}")
    forced = [j for j, h in enumerate(dual) if abs(h) < 21]
    rows = [[diff[j-i] if 0 <= j-i <= 4 else 0 for i in range(5)]
            for j in forced]
    require(sp.Matrix(rows + [[1]*5]).det() == 1176, "uniqueness")
    print("Disposable optimum 1/21 and uniqueness verified.")


def check_example(profile, norm, masses, divisor, loss):
    require(sum(profile) == norm and min(profile + masses) >= 0, "input")
    require(R(sum(masses), divisor) == 1-loss, "success")
    scaled = [R(8*m, divisor) for m in masses]
    for slack in residuals(profile, scaled):
        require(min(slack) >= 0, f"infeasible at failure {loss}")
    print(f"Verified exact return with failure {loss}.")


def sign(f):
    """Sign of f(T,S) after substituting S=S_NUM/DEN at the isolated root."""
    poly = sp.Poly(f, S)
    if poly.is_zero:
        return 0
    # DEN is positive. Clear the denominator, then evaluate a cubic at T.
    g = sum(v*S_NUM**j*DEN**(poly.degree()-j) for (j,), v in poly.terms())
    reduced = sp.Poly(g, T).rem(QUARTIC)
    if reduced.is_zero:
        return 0
    lower = sum(min(v*LO**j, v*HI**j) for (j,), v in reduced.terms())
    upper = sum(max(v*LO**j, v*HI**j) for (j,), v in reduced.terms())
    if lower > 0:
        return 1
    require(upper < 0, f"interval sign undecided for {reduced}")
    return -1


def check_optimal_point():
    require(QUARTIC.count_roots(LO, HI) == 1, "root isolation")
    require(LO**3 - 7*HI + 4 > 0, "positive denominator")
    require(sign(S-R(749, 100)) == sign(R(15, 2)-S) == 1, "range of S")
    require(sign(S-8*(1-R(25, 384))) == 1, "strict improvement")
    B = S-2*T
    X = T*T+B-6
    require(sign(B-R(212, 100)) == 1, "low range denominator bound")
    require(sign(B*X-2*T*(4-T)) == 0, "central odd equality")
    require(sign(B*(B*T-(4-T))-2*T*(4-T)**2) == 0, "adjacent odd equality")
    w = [1, T, X, T, 1]
    shifts = [T, B, T]
    require(all(sign(v) == 1 for v in w + shifts), "positive inputs")
    even, odd = residuals(w, shifts)
    require(list(map(sign, even)) == [1, 0, 0, 1, 1, 1, 0, 0, 1], "even")
    require(list(map(sign, odd)) == [0, 1, 1, 0, 0, 0, 1, 1, 0], "odd")
    print("Verified the quartic construction in every sector.")


def certify(name, f, left, right, degrees, zero, margin):
    """Map the rectangle to the unit square and check each Bernstein coefficient."""
    scaled = f.subs({t: left+(right-left)*t, d: d*R(51, 100)})
    poly = sp.Poly(scaled, t, d)
    m, n = poly.degree_list()
    require((m, n) == degrees, f"{name} bidegree")
    for i in range(m+1):
        for j in range(n+1):
            coefficient = sum(
                v*R(comb(i, r)*comb(j, s), comb(m, r)*comb(n, s))
                for (r, s), v in poly.terms() if r <= i and s <= j
            )
            label = f"{name} coefficient ({i}, {j})"
            if (i, j) == zero:
                require(sign(coefficient) == 0, label)
            else:
                require(sign(coefficient-margin) == 1, label)
    print(f"{name} verified. Zero index {zero}, all other coefficients > {margin}.")


def check_converse():
    a, c, b = t+d, t-d, S-2*t
    alpha, gamma, K = 4-a, 4-c, 6-b
    G = b*(b*t-(4-t))-2*t*(4-t)**2
    Q = gamma*(c*c-K)+2*(b*c-alpha)
    P = (b*(a*a-K)-gamma*a)*Q-3*alpha*gamma*c*(a*a-K)
    H = (a*(a*a-K)-K*a+c)*(c*c-K)-c*(a*a-K)
    certify("G", G, 2, T, (3, 0), (3, 0), R(13, 20))
    certify("P", P, T, R(31, 10), (6, 5), (0, 0), R(59, 100))
    certify("H", H, R(31, 10), R(15, 4), (5, 5), None, R(29, 10))


if __name__ == "__main__":
    check_disposable()
    check_example([9, 20, 26, 20, 9], 84, [65, 80, 65], 234, R(4, 39))
    check_example([3, 8, 10, 8, 3], 32, [5, 4, 5], 15, R(1, 15))
    check_example([29, 79, 101, 83, 31], 323, [130, 101, 128], 384, R(25, 384))
    require(R(25, 384) < R(1, 15), "asymmetric improvement")
    check_optimal_point()
    check_converse()
