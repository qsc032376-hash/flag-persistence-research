"""Fixed Bernstein certificates for the maximum-cut repair table, Python 3."""
from fractions import Fraction as F
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions to verify the certificates")

# delta in millionths, upper J in millionths, e cap in 1/10000,
# and the marked-part mass of a lower witness in 1/100000.
ROWS = [
    (5000, 329, 268, 4337),
    (6000, 442, 327, 4783),
    (6500, 504, 357, 4994),
    (6750, 536, 373, 5097),
    (7000, 569, 388, 5198),
    (7150, 589, 397, 5258),
    (7300, 609, 407, 5318),
    (7500, 637, 419, 5397),
    (8000, 708, 451, 5590),
    (9930, 1016, 581, 6297),
]
M = F(".30")
K = F(".585")
L = F(".275")
U = F(".35")
T = F(".10")
SMALL = F(".034")
BLOCKS = 128


def bernstein(values):
    a, b, c, d, e = values
    v = (-13*a+48*b-36*c+16*d-3*e)/12
    w = (-13*e+48*d-36*c+16*b-3*a)/12
    return a, v, (16*c-a-e-4*(v+w))/6, w, e


def check_basis():
    # Test the exact conversion on each basis vector.
    for i in range(5):
        vector = [F(i == j) for j in range(5)]
        coefs = bernstein(vector)
        for j in range(5):
            x = F(j, 4)
            assert sum(comb(4, k)*x**k*(1-x)**(4-k)*v
                       for k, v in enumerate(coefs)) == vector[j]


def positive(fn, start=F(0)):
    # Every polynomial has degree at most four. All intervals are closed.
    step = (T-start)/(4*BLOCKS)
    values = [fn(start+j*step) for j in range(4*BLOCKS+1)]
    for j in range(0, 4*BLOCKS, 4):
        assert min(bernstein(values[j:j+5])) > 0


def common():
    delta = F(".00993")
    h = F(1, 4)-delta
    assert F(".4")*F(".6") < h and M == F(".6")/2
    assert 4*delta/h < F(1, 2)
    assert 8*delta < F(".09")*(1-F(".09"))
    assert F(".2")-F(".09")/2-2*delta/M > 0
    assert delta < T*T
    assert (2-K)**2 > 2
    assert K > L and L > 0 and L < U
    assert F(329, 10**6) > L*SMALL**2
    for d in (SMALL, T):
        lower = F(".2")-d*(1+L/2)
        assert lower > 0
        assert L*M-d-(K-L)*lower < 0


def row(delta_code, j_code, cap_code, witness_code):
    delta = F(delta_code, 10**6)
    J = F(j_code, 10**6)
    cap = F(cap_code, 10000)
    assert 0 < delta <= F(".00993") and j_code >= 329
    assert 0 < cap < F(".09") and cap*(F(".2")-cap/2) >= delta

    # Thin regime.
    positive(lambda d: d**4-(delta+2*J)*d*d+J*d/2-J*J/4, SMALL)

    def gap(d, e, price):
        k = M+price
        return ((k-d)*J-d*(delta-d*d+e*(price-F(".2")+d+e/4))
                -(k*e-d*d-K*price*d)**2/(4*k))

    # Middle regime, then large regime. Exact endpoints by concavity in e.
    positive(lambda d: gap(d, L*d, T))
    positive(lambda d: gap(d, U*d, T))
    positive(lambda d: gap(d, U*d, 0))
    positive(lambda d: gap(d, cap, 0))

    # A pentagon whose cheapest monochromatic edge exceeds the previous grid point.
    d = F(witness_code, 100000)
    e = (J-F(99, 10**8))/d
    v = (1-e)/2-d
    masses = (e, d, v, v, d)
    assert min(masses) > 0 and sum(masses) == 1
    weights = [x*masses[k-1] for k, x in enumerate(masses)]
    assert sum(weights) >= F(1, 4)-delta
    assert J-F(1, 10**6) < min(weights) == e*d < J
    print(f"delta {delta_code}/10^6  I < {j_code}/10^6  witness I = {100*j_code-99}/10^8")


if __name__ == "__main__":
    check_basis()
    common()
    for data in ROWS:
        row(*data)
    print(len(ROWS)*5*BLOCKS, "quartic cells positive. All lower witnesses passed.")
