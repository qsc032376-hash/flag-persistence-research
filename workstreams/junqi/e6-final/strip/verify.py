"""Exact numeric hypotheses for the two applications of LXXIII-D.

No external data, floating-point comparisons or approximations to B_*.
The analytic receipt estimates are inputs, not conclusions of this program.
"""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def ten(n):
    return Q(10) ** n


tau = ten(-54)
rho = tau / 2
a_min, a_max = Q(".432"), Q(".433")
b_max = 1 - a_min
alpha_lo, alpha_hi = Q(".43258"), Q(".43259")
small_loss = Q(".49999999999959")
wide_loss = Q(".0039")


def verify_endpoint(factor, exponent, L, coefficient):
    """sigma <= factor * 10^(-exponent), L = H^(1/24). All entries are rationals."""
    sigma = factor*ten(-exponent)
    H = L**24
    E = L**2
    assert H == E**12 and 0 < H < 1 and 0 < coefficient < Q(1, 2)

    # Initial cut and absorption. The slope bound uses E, not H.
    s0 = 3*sigma
    split_error = 15*ten(-(exponent//2))
    assert 5*(Q(79, 6)*s0 + sigma**2/2) < split_error**2
    assert s0 < tau*tau/16 and 2*s0/tau < tau/8
    assert alpha_lo-split_error-2*s0/tau > Q(".4")
    assert (Q(".4")-tau)**2 > s0
    r, w = s0/tau, Q(5, 2)*s0
    U = 1-r
    assert U >= Q(15, 16)
    D, t = 4*s0, Q(16, 15)*s0/tau
    assert (s0+w)/U**2 <= D and r/U <= t <= tau/15
    assert (tau+2*s0/tau)/U < 2*tau
    displacement = split_error+2*r+w
    assert displacement < E
    assert a_min <= alpha_lo-displacement and alpha_hi+displacement <= a_max
    # |F''|<.4887 on this interval and F'(alpha_*)=0.
    assert Q(".4887")*displacement <= E
    assert 2*tau < ten(-52) and 2*tau < Q(1, 8)
    assert 1+t/a_min < Q(5, 2)
    assert 1+b_max/a_min+t/(2*tau) < Q(5, 2)
    assert Q(1, 2)*Q(5, 2)**2 <= 8
    N = D+t
    R = t/2+3*t*t/4+t**3/3+3*t**4/32+8*N*N
    assert N <= 2*H and R+D <= H
    assert 2*R < ten(-8) and 4*D < ten(-16)
    assert (a_min-4*tau)*Q(".49") > Q(".20")
    assert ten(6)*R < tau/2 and ten(12)*R < 1

    # D, Section 2. Bounds on the common-clock projection and reward.
    K0 = 4*E**2
    eta = E**8
    zeta = E**6
    assert eta**3 == H**2 and zeta**2 == H
    assert 448 < 6**4 and K0 < E and K0 < ten(-4)
    assert 280+121*16 == 2216 < 7**4
    assert 14*E+zeta <= 20*E
    # sqrt(2) <= 2 and 2216^(1/4) <= 7.
    contact = (28*E+zeta)/4+2*K0+4*E**4+2*H/eta
    demoted = 14*E+zeta
    activation = K0+2*E**4+14*E+2*E**4
    assert contact+H+demoted+H/zeta+activation < 100*E

    # D, Section 3. One common early clock, per-root CDF tests.
    tol = 102*E
    delta = ten(9)*E
    p = ten(4)*delta
    v0 = ten(31)*L
    assert 0 < p < 1 and 0 < v0 < Q(".1")
    assert tol < ten(-9)*rho**3
    assert 7*101 < 1640*a_min and 2*1515 < 7020*a_min
    assert 100*tol+20*E < delta
    assert 2020*tol+20*E+K0 < delta
    assert 1640*tol/Q(".05")+20*E < delta
    assert Q(".1")+K0 < Q(".47") and Q(".1")-K0 > Q(".05")
    assert 7020*tol/rho < (v0/8)**2
    assert K0+2020*tol+20*E < v0/8
    assert Q(".1")-v0/4 > Q(".05")
    assert 1640*tol/v0+20*E < v0
    assert a_min-Q(".005") > Q(".4")
    assert 1-a_max-Q(".1") > Q(".4")
    assert Q(".1")*p*a_min > delta
    assert 2*delta/p < Q(".0005")
    assert rho*b_max < Q(".05")
    assert (1-rho)*(a_max-ten(6)*R) >= a_max-tau
    assert (Q("8.3")+7/tau)*250+6603 <= ten(7)/tau
    assert 2*H < E
    assert 2*D/v0+v0**2/4 < v0
    # A direct upper on all error terms. Here t may exceed H.
    C_R = ten(7)/tau
    assert C_R*t <= Q(1, 2)
    error = ((5*p+10*delta)/tau
             + (4*v0+5*ten(11)*delta+C_R*t+t/3+3*t*t/32)/tau**2)
    B = Q(1, 2)-error
    C = 1+ten(64)*E
    assert 2*t <= E/4 and N+t/2 <= E/4
    assert (delta+t/2)/tau <= C-1
    assert B > coefficient*C**2
    if exponent == 3412:
        assert error + (C-1) < Q('.49601')
        assert sigma < Q('.01')**3
    print("PASS sigma <= %d * 10^(-%d), loss coefficient >= %s" %
          (factor, exponent, coefficient))


if __name__ == "__main__":
    verify_endpoint(2, 3703, ten(-152), small_loss)
    verify_endpoint(1, 3412, Q(31, 25)*ten(-140), wide_loss)
    assert wide_loss*(2*ten(-3703))**2 > small_loss*ten(-2*3704)
    assert small_loss == Q(49999999999959, 10**14)
    print("PASS uniform gap 49999999999959 / 10^7422 on [10^-3704, 10^-3412]")
    # An explicit candidate nearly attaining the strip upper.
    threshold = ten(-3704)
    width = ten(-1234)
    area = (1+3*width)*threshold
    height = area/width
    defect = area*(1-width-height)
    assert width < a_min and height < 3*(1-a_max)/4
    assert threshold < defect < 2*ten(-3703)
    assert area**2/2+width*height**3/6 < (Q(1, 2)+ten(-1233))*threshold**2
    print("PASS thin rectangle lower bound at the strip's lower endpoint scale")
