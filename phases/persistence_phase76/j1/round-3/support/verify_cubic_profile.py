"""Exact scalar checks for SHARP_CUBIC_PROFILE; uses the original two-cap lemma."""
from fractions import Fraction as Q
K, lam, s, b2 = map(Q, ('.02', '.2', '.52', '.36'))
assert K/(2*(lam-2*K)) == Q(1,16)
assert Q('.25')-K-lam == Q('.03')
c = Q('.07')*s+b2/64
assert c < Q('.24')*Q('.96')/4
assert Q(9,8)*s/8 < Q('.24')*Q('.96')
tail = c+Q('1.22')*(Q('.375')*b2+Q('.05')*Q('.16'))
assert tail < Q('.24')*Q('.96')*Q('.95')
def reserve(r):
    return (Q('.75')-r)*Q(3,16)*(1-2*Q('.47'))
ra = reserve(Q('.5'))-Q('.04')*b2/8
assert ra > Q('.001')
r = Q('.19')
rb = reserve(r)-b2*(r**2/2-r**3/3)
assert rb > Q('.0006')
print('central charge:',c,'tail charge:',tail,'unspent inversion A:',ra,'B:',rb)
# Profile, exact layer integrals and tail rearrangement on a small rational grid.
from itertools import combinations_with_replacement
count=0
for cap,r in ((K,Q('.5')),(Q(1),Q('.19'))):
    for prof in combinations_with_replacement(range(5),10):
        ds=[cap*j/4 for j in reversed(prof)]
        z=sum(ds)/(10*cap)
        if z==0 or z>r: continue
        L=J=T=Q(0)
        H=sum(ds)/10
        for j,d in enumerate(ds):
            l,u=Q(j,10),Q(j+1,10)
            L+=d*max(0,u-max(l,z))
            J+=d*((min(u,r)**3-min(l,r)**3)/3+r*r*max(0,u-max(l,r)))/2
            v=min(u,r)
            if v>l: T+=(H+d*l)*(v*v-l*l)/2-d*(v**3-l**3)/3
            H-=d/10
        assert J==T and J>=cap*z**3/6+z*L*L/(3*cap)
        count+=1
print(count,'nonzero profiles checked')
# Mixed support: all rates in bracket units
assert (Q('.36')/2+Q('.25'))*Q('.04')**2<Q('.71')*Q(3,16)*Q('.06')
assert Q('.07')*s+Q('1.22')*(Q('.375')*b2+Q('.05')*Q('.16'))<Q('.24')*(Q('.96')*Q('.95')-K)
assert Q('.07')*s < Q('.24')*(Q('.96')/4-K)
assert s/8 < Q('.24')*(Q('.96')-K/Q('.06'))
assert Q('.05')*s*Q('.06')/2 < Q('.24')*(Q('.96')-1/Q('1.05'))
assert Q('.05')*b2*(Q('1.05')**2-1)/2 < Q('.00134')
assert Q('.00134')*Q('.05')*6<Q('.002')/4
print("mixed-support scalar checks passed")
