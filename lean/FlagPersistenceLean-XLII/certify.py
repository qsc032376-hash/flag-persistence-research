from fractions import Fraction as F
R=10**9
K=F(43,250)
assert K>0 and (3-K)**2<8 # K>3-2sqrt(2)
def cap(h,g,method):
    # Both polynomials are convex, constant <=0, so a single positive root
    # unless h=1/4, where zero and possibly a second nonnegative root occur.
    # On this integer grid, choose upper end of root enclosure.
    L=h-4*h*h
    k=F(1,8) if method=='basic' else K
    p=F(1) if method=='basic' else 1-2*h
    def f(w):return 2*k*w*w+(2*h-g-k*p)*w-L
    m=F(1,2)-h
    if f(m)<=0:return m
    lo=0;hi=-(-m.numerator*R//m.denominator)
    while hi-lo>1:
        mid=(lo+hi)//2
        if f(F(mid,R))>0:hi=mid
        else:lo=mid
    return min(m,F(hi,R))
if __name__=='__main__':
    for h,g in [(220,200),(230,300),(240,300),(245,400),(249,400)]:
        a,b=cap(F(h,1000),F(g,1000),'basic'),cap(F(h,1000),F(g,1000),'new')
        print(h,g,f'{float(a):.9f}',f'{float(b):.9f}', a,b)
