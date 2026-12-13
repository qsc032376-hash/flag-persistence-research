"""Rational scalar implications only, not formal verification of the lemmas."""
from fractions import Fraction as F
a,b=F('.433'),F('.568')
S=F('.52')
assert a*a+b*b<S
assert F('.432')*F('.567')>F('.24')
assert S/8<F('.97')*F('.24')*F('.96')
assert F('.07')*S<F('.97')*F('.24')*F('.96')/4
assert F('.07')*S+F('1.22')*(F('.375')*F('.36')+F('.05')*F('.16'))<F('.97')*F('.24')*F('.96')*F('.95')
assert F('.000105')<F('.9')*F('.000122')
assert F('.26')<40*F('.03')*F('.24')*F('.96')
assert 2*a*10/F('.04')<15**2 and 2*b*15 < 6**3
assert a+F('.26')/(F('.432')*F('.75'))<F('1.5')
assert b+F('.26')/F('.49')<F('1.5')
assert 2*15+4*F('1.5')==36
assert 1+2*36+2*40==153
assert 2*153+2*15==336 and 32*336<11**4
assert 10*306+11*15==3225 and 3225<F('7.6')**4
assert 2*(F('7.6')+1)**2<13**2
assert 11+12+22+13+8<=70 and F('.25')+4+1+1+1<=8
print("Ordinary slack, weighted rank deficit and projection constants passed")
d=F('1e-10')
assert F('39.5')+F('.9')/4<40 and 40**7 <=150000**7*d
x=F('.00035')
assert F('39.5')*d+(x+3*d)**2/10 <=x*x/5
assert 3/F('.019')*(1/F('.432')+1/F('.567'))<645
assert F('.432584')-x-645*d>F('.432')
assert F('.432585')+x+645*d<F('.433')
assert 645/(1-645*d)<650 and 3/(1-645*d)**2<4
assert F('.019')/(1-645*d/F('.432')) < F('.02')
assert (1+a)*F('.4887') <1 and F(3,4)+650*d/3+F(3,32)*(650*d)**2<1
assert 7**7*F(70*650,8)**8 <137000**7
assert d**6<F('1e-8')**7 and d**5<F('1e-3')**14
assert 137000+(6*650**2+F('.3')*660**2)*F('1e-8')+8*650*2*F('1e-3') <150000
assert 150000**7*F('1e-6')**8<F('.025')**7
print("Superlinear gate and 7/4-power corollary passed")
