"""A two-percent low-pivot deletion. Check both scalar and signed-clock bounds."""
from focus6 import Q, L, H, vmin, vmax, T, signed, BLO, BHI, G

p = Q('.5')
E = Q('.020')
c = 1-E
delta = (vmin-(p-2*L)*(2*H-T))/p
assert delta == Q('.0020888016') and T > L+delta and T < (2-E)*L
assert (T-E)/c == Q(3,7) > Q('.4')
a = Q('.4762')
z = a*(1-a)
assert (L-T*E+delta)/(p*c) > a
hi = Q('.2466')
D = (hi-H)*c*c-(Q('.25')-L)*E*E
assert D>0 and D*D > vmax*E*c
assert 1-hi/z > Q('.011') and 1-4*(L+delta)<Q('.0318')
assert c*z*Q('.98')/p > Q('.478')
print('low pivot tail deficit',delta,'aspect floor',a,'density ceiling',hi)
U = BHI-Q('.000118')
for l,r,d,D,k,j in ((4780,4840,110,200,24,16),(4760,4840,200,318,24,16),
                    (4840,5000,110,210,23,19),(4840,5000,210,318,23,19)):
    # The first two active bands have true common lower aspect .4762.
    lo = max(a,Q(l,G))
    assert (T-E)/c > max((1-Q(k,132))*(1-lo),(1-Q(j,132))*Q(r,G))
    assert signed((132,44,k,j,l,r,d,D,k,j,1,1,j)) < U
u = Q('1.01')
assert u > (1+(u-1)*E)**4
gap = ((u-(1+(u-1)*E)**4)*BLO-(u-1)*c**4*U)/u
assert gap > Q('.00000004')
print('low pivot through two percent global gap',gap)
