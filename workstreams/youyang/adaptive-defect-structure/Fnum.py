"""Floating evaluation of F(a) (BIPARTITE_OPTIMUM eq. (3)) for orientation only."""
import math
def F(a, M=4000):
    b=1-a
    def h(x,u): return 3*x*x/16 if u<=3*x/4 else u*(x-u)
    # suffix integral = int_0^a int_0^b max(h_a(u),h_b(v)) ; midpoint rule
    s=0.0
    hu=[h(a,(i+.5)*a/M) for i in range(M)]
    hv=sorted(h(b,(j+.5)*b/M) for j in range(M))
    import bisect
    pre=[0.0]
    for v in hv: pre.append(pre[-1]+v)
    for x in hu:
        k=bisect.bisect_left(hv,x)
        s+= x*k + (pre[M]-pre[k])
    return a*a*b*b/2 + s*(a/M)*(b/M)
if __name__=="__main__":
    import sys
    a=float(sys.argv[1]); print(F(a), F(a)-a*a*(1-a)**2/2)
