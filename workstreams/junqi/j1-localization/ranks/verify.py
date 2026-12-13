"""Exact rank-primitive and scalar checks. No input data, no search."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError('enable assertions')


def atan(x, terms):
    assert 0 < x < 1
    return sum((-1)**j * x**(2*j+1)/(2*j+1) for j in range(terms))


def analytic_constants():
    # Machin's identity, with upper/lower alternating partial sums.
    pi_hi = 16*atan(F(1, 5), 9)-4*atan(F(1, 239), 4)
    assert pi_hi < F('3.141593')
    # log(3) = 2 atanh(1/2). Bound all omitted denominators by the first.
    x = F(1, 2)
    log_lo = 2*sum(x**(2*j+1)/(2*j+1) for j in range(12))
    log_hi = log_lo + 2*x**25/(25*(1-x*x))
    assert F('1.098612') < log_lo < log_hi < F('1.098613')
    assert F(11, 18)+log_lo > F(8, 3)-F(7, 6)
    imbalance = (F(11, 18)+log_lo-F(3, 2))/2
    assert imbalance+F(7, 6) > F('1.27')
    assert imbalance+F(3, 2) > F('1.60')
    mass_first = F(3, 4)*F(1, 4)-F(3, 2)*F(1, 4)**2+F(4, 3)*F(1, 4)**3
    mass_tail = (1-F(3, 4)**2)/2
    assert (mass_first, mass_tail) == (F(11, 96), F(7, 32))
    pooled_hi = F(16, 3)*(mass_first+F(3, 16)*log_hi)
    assert pooled_hi == F(11, 18)+log_hi
    assert F(16, 3)*mass_tail == F(7, 6)
    c_hi = 1+pi_hi/8+(pooled_hi+F(7, 6)+F(8, 3))/2
    assert c_hi == 1+pi_hi/8+F(20, 9)+log_hi/2
    assert c_hi < F('4.165')
    print('C <', -(-c_hi*10**9//1), '/ 10^9 < 4.165')


def imbalance():
    # Quartic identities below the join, verified at five distinct arguments.
    join = F(3, 4)
    for j in range(5):
        r = F(j, 6)
        early = 2*r-2*r*r/3
        factor = (1-r/2)*(F(8, 3)-16*r/9)
        assert early+factor*F(7, 16) == F(7, 6)+23*r/36-5*r*r/18
        assert early+factor*(F(53, 80)-2*r*r/5) == (
            F(53, 30)-11*r/180-103*r*r/90+56*r**3/45-16*r**4/45)
        # Tail identity after multiplying through by r.
        assert early*r+(1-r/2)*(1-r*r) == r*r+1-r/2-r**3/6
    assert F(23, 36)-5*join/9 > 0
    assert F(56, 45)*join < F(103, 90)
    assert join+1/join-F(1, 2)-join**2/6 == F(143, 96) < F(3, 2)
    assert F(8, 3)-F(7, 6) == F(3, 2)
    assert F(8, 3)-F(3, 2)*(1-F(2, 5)) == F(53, 30)
    assert F(39, 61)**2 > F(2, 5)
    print('Imbalance corrections passed: 1.27 always, 1.60 above .39 inclusive.')


def polynomials():
    # Cubic identities are certified by equality on four distinct rationals.
    for i in range(4):
        u = F(i, 4)
        w = u*(1-u)
        G = F(3, 16)
        assert u*(F(3, 4)-u)**2/3 == G*u-u*u/2+u**3/3
        assert G*(1-F(4, 3)*u)**2 == G-u/2+u*u/3
        assert u+4*(G-w) == F(3, 4)-3*u+4*u*u
        assert 1-(1-F(4, 3)*u)**2 == u*(F(8, 3)-16*u/9)
        assert 2*u+(1-u/2)*(F(8, 3)-16*u/9) == F(8, 3)-u*(10-8*u)/9
    assert 10-8*F(3, 4) > 0
    assert F(3, 4)+F(4, 3) == F(25, 12) < F(8, 3)
    # Exact square completion after charging the actual missing mass.
    C = F('4.165')
    l = (2*C+1)/(4*C)
    # These expressions have degree at most two in each variable.
    for i in range(3):
        for j in range(3):
            for k in range(3):
                h, D, internal = F(i, 8), F(j, 8), F(k, 8)
                assert (1-2*(h+D-internal))*D == (
                    (1-2*h)*D+internal**2/2-2*(D-internal/2)**2)
                z = h+D-internal
                before = ((1-2*z)*C*D-D*D/2-D*(z-3*D/2)
                          +internal*(F(1,2)-h)+internal**2/2)
                after = (((1-2*h)*C-h)*D+(F(1,2)-h)*internal
                         +(F(1,2)+2*C*l*l)*internal**2-2*C*(D-l*internal)**2)
                assert before == after
    print('Rank primitives, endpoint estimates and pivot identity passed.')


def annuli():
    k = F('.2116')
    C = F('4.165')
    for h, strong, weak in [(F(0),80,42), (F('.1945'),51,27), (F('.24'),44,23)]:
        l = (2*C+1)/(4*C)
        slope = 4*C+F(5,2)-2*C*l*l
        assert slope > 0
        loss = 2*C+F(1,2)-slope*h
        for n, objective in [(strong,F('.1')), (weak,F('.0002'))]:
            assert n >= 3 and k-loss/n >= objective
            print('h >=',h,'N =',n,'loss coefficient >=', k-loss/n)


if __name__ == '__main__':
    analytic_constants()
    imbalance()
    polynomials()
    annuli()
