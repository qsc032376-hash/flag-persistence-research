"""Companion scalar checks for OPTIMIZED_GATE.md."""
from fractions import Fraction as F
a,b=F('.432'),F('.567')
assert F('.25')+F('.568')*(F('.26')+F('.005'))<F('.5')
assert 4*((a*b)**2/2+a*b**3/6)>F('.125')
assert 2*F('.568')*15/40<F('.76')**3
assert 2*F('.52')<F('1.02')**2
assert F('1.02')*15+15==F('30.3')
assert 1+F('.568')*F('30.3')+16<35
assert 70+F('.568')*F('1.02')*15<79 and 32*79<F('7.2')**4
assert 20*35+11*15==865
assert F('3.17')**2>10
assert 4*F('.26')**3*865<(F('2.83')-F('.26')*F('3.17')/40)**4
assert F('.26')*(F('.76')+F('3.17')/40)<F('.22')
assert sum(map(F,('7.2','.76','2.83','.22')))+F('.26')*F('14.4')<15
d=F('1e-11')
assert 40**7 <=7500**7*d
assert F(201,2)+F(79,6)*F('2.01')<127
x=F('.00035')
assert 127*d+(x+204*d)**2/10 <=x*x/5
assert 2*F('2.01')/F('.01999')/a<500
assert (F('2.01')+500**2*d/4)/F('.01999')/a<233
assert 233/(1-233*d)<234 and 3/(1-233*d)**2<4
assert F('.01999')/(1-233*d/a) < F('.02')
assert F('.432584')-x-233*d>a and F('.432585')+x+233*d<F('.433')
assert 7**7*F(15*234,8)**8<7330**7
assert d**6<F('1e-8')**7 and d**5<F('1e-3')**14
assert 7330+(6*234**2+F('.3')*450**2)*F('1e-8')+16*234*F('1e-3')<7500
assert 7500**7*F('2e-5')**8<F('.032')**7 and F('.02')**4==F('1.6e-7')
print("Optimized projection, cut, gate and crossover passed")
