from sympy import Rational as R, Poly, symbols
from math import comb
B=R(".0437272942214410")
U=R(".185557")
d=R(".1155")
t,v=symbols("t v")
def check(lo,hi,c,use):
    e=lo+(hi-lo)*t
    s=(d-R(3,2)*e-c*e**2)*v
    x=(1-e-s)/2
    y=x+s
    z=x*y; w=x*x+y*y; G=y*y-x*x
    L=B*((1-4*e)*w+G*(2-4*y))-z*z*w/2-2*z**3*U
    L-=G*e*(x*x*y+R(".47141")*x**3)
    if use:
        assert (1-lo)**2/4<=R(".24")
        L+=(w-2*G)*(R(".24")-z)**2/2
    p=Poly(L-R(".0000056")*w,t,v)
    m,n=p.degree_list()
    terms=p.terms()
    q=min(sum(coef*R(comb(i,l)*comb(j,k),comb(m,l)*comb(n,k))
              for (l,k),coef in terms if l<=i and k<=j)
          for i in range(m+1) for j in range(n+1))
    print(lo,hi,m,n,float(q))
    assert q>0
assert R(".47141")**2>R(2,9)
for c,end in [(R(40,3),R(".0525")),(R(7125,841),R(".058"))]:
    assert d-R(3,2)*end-c*end**2 == 0
    if c>10:
        check(0,end,c,False)
    else:
        check(0,R(".021"),c,False)
        check(R(".021"),end,c,True)

assert 1+R('.1155')/(1-R('.058')) < R('1.123')
assert R('1.123')*R('.1155') < R('.131')
tau=R('.00065')
a=tau*R('.131')
gap=(R('.0000056')*tau-(3*a**2+4*a**3+a**4)/12)/(1+2*tau)
print("gap",float(gap))
assert gap>R('.0000000018')
def f(t): return R(5,2)*t+R(7125,841)*t*t
for A,T in [('.4541','.00919'),('.46','.01357'),('.47','.02074'),
            ('.48','.02761'),('.49','.03422'),('.5','.04061')]:
    assert f(R(T))<2*R(A)-R('.8845')
assert f(R('.0092'))>2*R('.4541')-R('.8845')
assert R('.0711')/R('.4449')<R('.16')
assert R('.0109')/R('.4449')**2<R('.065')

