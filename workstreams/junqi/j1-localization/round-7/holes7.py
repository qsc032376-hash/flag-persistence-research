"""H35 scalar and continuous path certificates. Run with python3 -BS."""
import sys
from pathlib import Path
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("assertions required")
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"refinement"))
import asymmetric as ac

N, S = ac.N, ac.S
assert N == 200 and S == 10**6
X0, Y0, KEEP = Q(6, 100), Q(4, 10), Q(3, 1000)
cases = [case for case in ac.CASES if case[2:4] == (20,20) and case[0] in (42,43,44)]
assert sorted((x[0],x[1]) for x in cases) == [(42,43),(43,44),(44,45)]
cases.append((43,44,3,45,(196,120,176),(154,43,150)))


def verify(lo, hi, k, l, ra, rb):
    """Regenerate directional prices and certify the continuous monotone potential."""
    assert 42 <= lo < hi <= 45 and 0 < k < N//2 and 0 < l < N//2
    ac.reserve(lo,k,*ra)
    ac.reserve(100-hi,l,*rb)
    X = [ac.trim(i,l) for i in range(N)]
    Y = [ac.trim(j,k) for j in range(N)]
    a2, b2 = hi**2, (100-lo)**2
    z = lo*(100-lo)
    # Worst and best possible vertical switch within each range, rounded out.
    v0, v1 = (Q('0.12'),Q('0.1271')) if k==20 else (Q('0.02'),Q('0.029'))
    assert v0*N == int(v0*N)
    A,B = [[[0]*N for _ in range(N)] for _ in range(2)]
    for i in range(N):
        for j in range(N):
            u,v = N-1-i,N-1-j
            f = min(X[i]+Y[j],X[i]+ac.strip(j,l,k,u),
                    Y[j]+ac.strip(i,k,l,v),
                    ac.strip(i,k,l,v,2)+ac.strip(j,l,k,u,2))
            H = ac.price_y(j,i,l,k,100-hi,hi,rb[0],ra[0],ra[1],f)
            V = ac.price_y(i,j,k,l,lo,100-lo,ra[0],rb[0],rb[1],f)
            assert 0 <= min(H,V) <= max(H,V) < ac.INF
            A[i][j],B[i][j] = H,V
            if i < N*X0 and j < N*Y0:
                assert H >= S
                if j < N*v0:
                    assert V >= S

    # Scale potential by 2*N^2*S*100^2. Check both incoming slopes on each face.
    p = [[0]*(N+1) for _ in range(N+1)]
    worst = 0
    for i in range(N+1):
        for j in range(N+1):
            if i:
                p[i][j] = p[i-1][j]+a2*(2*i-1)*max(A[i-1][max(j-1,0):min(j+1,N)])
            if j:
                p[i][j] = max(p[i][j],p[i][j-1]+b2*(2*j-1)*max(
                    B[r][j-1] for r in range(max(i-1,0),min(i+1,N))))
            if not (i and j and i+j>2):
                continue
            x,y,e = i-1,j-1,min(k,l)
            w = max(S*(N-2*k)*x,S*(N-2*l)*y,
                    S*((N-e)*N-(N-x)*(N-y))-e*N*(X[x]+Y[y]),
                    S*(N-k)*x-k*ac.retreat(x,l), S*(N-l)*y-l*ac.retreat(y,k))
            assert w>0
            worst = max(worst,ac.up(p[i][j]*S,2*z*w))

    assert max(A[0][0],B[0][0]) <= 2*S
    assert (a2+b2)*S < worst*z*(N-2*max(k,l))
    assert worst <= (984093 if k==20 else 969592)
    k,l,a,b,z = Q(k,N),Q(l,N),Q(lo,100),Q(100-lo,100),Q(z,10000)
    gap = 3*(1-2*Q(hi,100))/16
    J = b*b*min(l*Y0**3/6,k*Y0**2/2)
    assert gap*X0*(Q(3,4)-Y0) > J
    U = 1-X0
    assert U >= 3*l and v1 > k and U*(v1-k) >= 2*l*v1
    assert X0+l < (1-l)*(1-Y0-2*k)
    assert 2*k*b*b*Y0 <= a*a*(Q(3,4)-X0)**2/3
    assert 2*k*Q(hi,100)**2*X0**2 <= gap*(Q(3,4)-Y0)
    extra = b*b*(v1*v1-v0*v0)/(2*z*(1-2*l)*v0)
    keep = 1-Q(worst,S)-extra
    assert keep >= KEEP
    print('a %',lo,hi,'caps',k,l,'pooled debit ppm',worst,
          'extra fraction <=',extra,'retained fraction >=',keep)


for args in cases:
    verify(*args)
# Counterexample to uniform Hall comparison.
s = Q(1,100)
assert 4*s <= Q('.432')/4
assert 4*(Q('.432')-4*s) > 2*Q('.568')
assert 4*Q('.433') < 5*Q(3,4)*Q('.567')
assert s*s/10+2*s**6 < 2*s
assert s/Q('.432') < Q('.1') and s**6/Q('.567') < Q('.1')
assert 2*s**6/Q('.567') < Y0
margin = Q(1,5)-2*Q('.568')/100-Q('.433')*s-s*s/2-2*s**9
assert margin > Q('.17')
print('all-rank counterexample, violation / s^5 >=',margin)
# Two-sided extreme omissions.
D = Q('.8')*Q('.01')*Q('.98') + Q(1,10**10)
assert Q('.8')*Q('.42')/Q('.43') > Q('.75')
assert Q('.8')*Q('.56')/Q('.57') > Q('.75')
assert Q(1,4*10**5) < D**2/2
print('rectangle-projection example, D',D,'Hall margin >=',D**2/2-Q(1,4*10**5))
print('PASS H35')
