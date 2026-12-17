from fractions import Fraction as F
def f(*xs):
    return map(F,xs)
a,b,h,l,y,sl,w,ds,eps0=f('.432','.568','.247','.041','.534','.069','.214','.031','.005')
assert h/(2*a)*(1-a/b)<sl
assert (2*y-1+F('.0015')/F('.245'))**2 < F('.134')**2-2*F('.0015')/F('.245')
assert F('.0015')+F('.866')*(b-y)<ds
assert (1-a/b)/(2*a)<F('.28')
N=1/(F('.81')*(a-w))
No=1/(F('.19')*(a-w))
M=max((1+l/a)*N,1/(F('.8')*(y-l)),1/(F('.38')*a))
assert M<F('6.3') and M*sl<F('.435')
G=1/(2*a)+max(1/(F('.075')*y),1/(F('.2')*(y-l)*y),No/a)*sl
assert G<F('5.2')
assert y-No*sl*eps0*ds/a>F('.53')
assert F('.435')/F('.0084')<52 and 52*eps0*ds<F('.009')
print('Multipliers M, trim initialization:',float(M),float(G))
for row in [('.005','.57','.15','.001'),('.0037','.50','.25','.005')]:
    d,k,t,eta=f(*row)
    assert F('.28')+F('57.48')*d<k
    assert k*ds<F('.02')
    assert 4*(t*t-1)+(1+t**3)*F('.02')<0
    assert 6*(1+t)*F('.02')**2<F('.98')**4
    U=6*(1+t)*F('.043728')*k**2+(1+1/t)*eta
    u=(1-F('.568')*k)**2-(2+2/(1+t))*U
    v=1-(5*F(102,98)**2+2+2/(1+t))*U
    print(row,'Cauchy margins:',float(u),float(v))
    assert min(u,v)>0
