from fractions import Fraction as Q
C=Q('12.74')
assert Q(32,3)+Q(1,2)+Q(355,226)<C
for k,h in [(270,Q(0)),(180,Q(".1945"))]:
    v=(1-Q(3,2*k))**2/5-(2*C+Q(1,2)-(7*C/2+Q(1,2))*h)/k
    assert v>Q(1,10)
    print("moment-score gate", h, k, v)
lo,hi=Q(".1346"),Q(".135")
rho=Q(".0015")
assert (1-hi**2)/4-rho>Q(".422")*(1-Q(".422"))
assert (1-hi**2)/4-rho>Q(".243")
assert hi**2/4+rho<Q(".0061")
assert hi**2+4*rho<Q(".157")**2
assert lo**2-4*rho>Q(".109")**2
assert lo**2-10*rho>0
assert Q(".079")**2>Q(".0061")
assert Q(".079")/Q(".243")<Q(".33")
assert Q(".422")-Q(".0061")/Q(".422")>Q(".4")
assert Q(".157")+2*Q(".079")<Q(".32")
assert Q(".32")<Q(".422")
assert (1-Q(".33"))/Q(".157")>2
print("sharp two-moment comparison constants passed")

# Exact envelope endpoint constructions at rational target aspects near alpha*.
for a in (Q(".43258"),Q(".4326")):
    b=1-a
    h=a*b
    c=b-a
    for t in (Q(1,10000),Q(1,100000),Q(1,1000000)):
        p=a+t
        Y=h/p
        e=1-p-Y
        sigma=h*e
        S=1-sigma/h
        assert 0<e and 2*Y>S and Y*Y-S*Y+h==0
        assert h+a*b-2*a*Y==2*t*Y
        assert (2*t*Y)/sigma==2/(c-t)
        # Lower endpoint: A,R\Y,Y,X masses. Edges A×R and X×Y.
        w=[a,b-t-a,a,t]
        E=[(0,1),(0,2),(2,3)]
        assert sum(w[i]*w[j] for i,j in E)==h
        d=[sum(w[j] if i==k else w[k] if i==j else 0 for k,j in E) for i in range(4)]
        sigma_lo=h-sum(w[i]*d[i]**2 for i in range(4))
        assert sigma_lo==2*a*t*(c-t)
        assert 0<sigma_lo/c<2*a*t
assert (1-hi**2)/4-rho>Q(".2439")
assert lo**2-10*rho>Q(".003")
assert (1-2*Q(".473"))**2<Q(".003")
assert Q(".2439")/Q(".473")>Q(".515")
assert Q(".515")**2>(1-lo**2)/4+rho
assert Q(".578")-Q(".344")<Q(".422")
assert 2*Q(".578")+2*Q(".079")<Q("1.32")
assert Q("1.39")**2<8*Q(".2439")
print("exact envelope endpoints and auxiliary intervals passed")
