"""Exact potential certificate for directional contact caps. Standard library only."""
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise RuntimeError("assertions required")

N = 200                         # radius and relative cap scale
S = 10**6                       # prices in millionths
INF = 10**12                     # unavailable estimate
# lo,hi in percent. Then k,l and (R_A,T_A,v_A),(R_B,T_B,v_B) in 1/N.
CASES = [
    (42, 50, 6, 14, (188, 70, 178), (172, 60, 150)),
    (42, 50, 8, 12, (184, 50, 178), (176, 70, 150)),
    (42, 50, 4, 16, (192, 80, 178), (168, 56, 150)),
    (42, 50, 2, 20, (196, 90, 178), (160, 40, 150)),
    (42, 50, 14, 14, (180, 26, 178), (180, 89, 150)),
    (42, 43, 16, 16, (180, 24, 178), (168, 91, 150)),
    (43, 44, 16, 16, (177, 17, 176), (177, 99, 150)),
    (44, 46, 16, 16, (176, 26, 174), (176, 94, 150)),
    (42, 44, 18, 18, (180, 24, 178), (164, 80, 150)),
    (42, 43, 20, 20, (179, 15, 178), (164, 80, 150)),
    (43, 44, 20, 20, (178, 23, 176), (170, 87, 150)),
    (44, 45, 20, 20, (176, 24, 174), (160, 69, 150)),
    (45, 46, 20, 20, (173, 22, 171), (160, 67, 150)),
    (46, 47, 20, 20, (170, 22, 168), (170, 80, 150)),
    (47, 49, 20, 20, (168, 28, 165), (168, 69, 150)),
    (48, 50, 20, 20, (164, 26, 161), (164, 53, 150)),
]


def up(n, d):
    assert n >= 0 and d > 0
    return (n + d - 1) // d


def trim(i, m):
    """Upper C_m on the radius cell starting at i/N."""
    if not i:
        return INF
    d = i*i - 2*m*N + m*m
    if d <= 0:
        return up((2*N - i)*S, i)
    return up((i - m)*S - isqrt(d*S*S), m)


def strip(i, k, l, v, r=1):
    """Price of L_A <= v/(r*N) times active excess + price times M."""
    if i > l and r*k*(i+l) <= v*(i-l):
        return 0
    if 2*r*k <= v:
        return S
    # theta=(v-r*k)/(r*k) in (0,1). Interpolate the two active estimates.
    return up(S*((v-r*k)**2+(r*k)**2), 2*(v-r*k)*r*k) if v>r*k else INF


def reserve(a, k, R, t, v):
    """Lagging side has mass >= a/100. Divide both terms by its squared mass."""
    a, k, t, v = Q(a, 100), Q(k, N), Q(t, N), Q(v, N)
    c, R = ((1-a)/a)**2, Q(R, N)
    assert 0 < t < Q(3, 4) <= v < R
    assert 16*c*v*(1-v) <= 3

    def primitive(y):
        return 3*y/16 - c*(y*y/2 - y**3/3)

    assert (Q(3, 4)-t)*(primitive(R)-primitive(v)) > k*t**3/3


def retreat(i, l):
    """Upper on x minus the strong fraction, scaled by N*S. Else use x."""
    return l*trim(i, l) if i*i > 2*l*N-l*l else INF


def price_y(i, j, k, l, a, b, RA, RB, t, fee):
    """Test y increment. Opposite mass >= a/100 and own mass <= b/100."""
    U, V = N-i-1, N-j-1
    if j < t and i >= RB:
        # Lagging y paid by reserved J_A. Need L_A <= V times its excess.
        assert i > l and k*(i+l) <= V*(i-l)
        return 0
    if not (j > k and l*(j+k) <= U*(j-k)):
        return fee
    # L_B <= U times its excess. Test b^2*y*k*x <= H_a(x)+J_B.
    p = max(0, 3*N//4-i-1)
    h = 16*a*a*p*p
    cost = 48*b*b*(j+1)*min(k,N-j)
    r = retreat(i, l)
    if cost <= h or (r < INF and cost*r <= h*i*S):
        return 0
    J = max(0, 3*a*a*N*N - 16*b*b*j*(N-j)) if j >= RA else 0
    D = cost*min((i+1)*S, r)
    unpaid = max(0, D-S*(h*i+3*p*J))
    assert D > 0 and (not unpaid or fee < INF)
    return up(fee*unpaid, D)


def check(LO, HI, k, l, ra, rb):
    assert 0 < k <= 20 and 0 < l <= 20
    assert 42 <= LO <= HI <= 50
    reserve(LO, k, *ra)
    reserve(100-HI, l, *rb)
    X = [trim(i, l) for i in range(N)]
    Y = [trim(j, k) for j in range(N)]
    A = [[0]*N for _ in range(N)]
    B = [[0]*N for _ in range(N)]
    for i in range(N):
        U = N-i-1
        for j in range(N):
            V = N-j-1
            fee = min(X[i]+Y[j], Y[j]+strip(i, k, l, V),
                      X[i]+strip(j, l, k, U),
                      strip(i, k, l, V, 2)+strip(j, l, k, U, 2))
            A[i][j] = price_y(j, i, l, k, 100-HI, HI, rb[0], ra[0], ra[1], fee)
            B[i][j] = price_y(i, j, k, l, LO, 100-LO, ra[0], rb[0], rb[1], fee)
            assert max(A[i][j], B[i][j]) < INF, (i,j)

    z = LO*(100-LO)
    assert max(A[0][0], B[0][0]) <= 2*S
    assert HI**2+(100-LO)**2 < z*(N-2*max(k, l))
    # Piecewise bilinear in (x^2,y^2). Scale 2*N^2*S*100^2.
    dp = [[0]*(N+1) for _ in range(N+1)]
    worst, where = 0, None
    for i in range(N+1):
        for j in range(N+1):
            if i:
                m = max(A[i-1][max(0, j-1)], A[i-1][min(N-1, j)])
                dp[i][j] = dp[i-1][j]+HI**2*(2*i-1)*m
            if j:
                m = max(B[max(0, i-1)][j-1], B[min(N-1, i)][j-1])
                dp[i][j] = max(dp[i][j], dp[i][j-1]+(100-LO)**2*(2*j-1)*m)
            if i and j and i+j > 2:
                debit = 2*S*z*max((N-2*k)*(i-1), (N-2*l)*(j-1))
                e = min(k, l)
                joint = S*((N-e)*N - (N-i+1)*(N-j+1)) - e*N*(X[i-1]+Y[j-1])
                row = S*(N-k)*(i-1) - k*retreat(i-1, l)
                col = S*(N-l)*(j-1) - l*retreat(j-1, k)
                debit = max(debit, 2*z*max(joint, row, col))
                ratio = up(dp[i][j]*S, debit)
                if ratio > worst:
                    worst, where = ratio, (i, j)
    assert worst < S
    print("caps /200", k, l, "aspect %", LO, HI, "max ppm excluding initial cell", worst,
          "upper corner", where)
    return worst


if __name__ == "__main__":
    y = Q(1, 10)
    for d in [Q(42, 100), Q(58, 100)]:
        assert Q(42, 100)**2*(Q(3, 4)-y)**2/3 >= (d*d/2+(1-d)**2/3)*y
    assert 3*(Q(3, 4)-y)/16 >= y*y/6
    for case in CASES:
        check(*case)
    print("PASS asymmetric and symmetric contact certificates")
