"""Exact mixed populations in large-tail ranges, up to .047 mass."""
from focus6 import Q, root, live, prove_cells, signed, BLO, up, G

def certify(a0,m,n,E,cost,levels):
    a,A,k,e = Q(a0,G),Q('.5'),Q('.12'),Q(E)
    b,c = 1-a,1-e
    rate = Q(cost)
    levels = list(map(Q,levels))
    for lo,hi in zip(levels,levels[1:]):
        assert not lo or lo > k
        def charge(x,u,y,v):
            g = max(0,1-k-live(x,u,y,v,k))
            j = root(lo*lo-b*b*(1-min(x,y)**2))**3/3
            return hi*(Q(n,4*G)+(A*A*u*u+b*b*v*v)/2)-a*a*(1-A)/2*g*g-j
        charge.__name__ = f'charge from {lo} to {hi}'
        prove_cells(charge,rate)
    U = signed((100,30,12,5,a0,5000,m,n,12,5,1,1,5))
    d = levels[-1]
    W = Q('.25')*(1-a/2)-a*b*Q(m,G)/2+rate
    Z = Q('.5')+a*(1-k)
    assert 1-2*Z*d>0
    P = Q('.1875')+d-Z*d*d
    R = Q('.25')+d/2
    assert W>4*U
    slope = (W-4*U)*c**3+min(0,2*P-3*W)*e
    slope += min(0,3*R-2*P)*e**2+min(0,Q(1,3)-R)*e**3
    assert slope>0
    upper=c**4*U+e*c**3*W+e**2*c**2*P+e**3*c*R+e**4/12
    print('mass',e,'one-root',W,'higher',P,R,'upper',up(upper))
    assert upper < BLO-Q('.000011')

certify(4880,130,180,'.025','.0102',('0','.205','.217','.225','.23'))
certify(4980,250,400,'.047','.0036',('0','.19','.20','.205','.208'))
