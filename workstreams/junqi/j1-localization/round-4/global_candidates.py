"""M20 supplement. One-sided retests for global maximizers only."""
from fractions import Fraction as Q
from pathlib import Path
import csv
from contact_strips import root, run, B1

# L,width,v,m,E,A,k,j,d,d' in the units documented in GLOBAL_CANDIDATES.md
DATA = [
 (210000,5,3,4010,8730,4938,13,12,1590,1600),
 (220000,15,10,4085,10600,4916,12,11,1180,1200),
 (230000,38,30,4205,20200,4852,11,10,752,800),
 (235000,38,30,4280,17900,4865,10,9,556,600),
 (240000,165,30,4255,10610,4899,10,9,363,400),
 (245000,38,30,4335,9870,4904,9,8,170,200),
 (246000,38,30,4335,9210,4907,9,8,131,160),
]


def verify():
    assert __debug__
    src = Path(__file__).with_name('remaining_boxes_v3.csv')
    rows = list(csv.DictReader(src.read_text().splitlines()))
    active = [x for x in rows if x['status'] in ('SPLIT','OPEN')]
    assert len(active)==431
    covered=set()
    for t,w,v,m,E,A,k,j,d,D in DATA:
        L,H,v,E=map(lambda x:Q(x,10**6),(t,t+w,v,E))
        m,A=Q(m,10**4),Q(A,10**4)
        assert Q('.4') < m < L*(2-E)
        assert m > max((1-A)*(1-Q(k,60)),(1-Q(j,60))/2)
        c=1-E
        g=2*L-m-(Q(1,4)-m/2)*E
        assert g>0 and E*g*g>c*v
        assert L*(1-2*A)-E*(m-2*L*A)>root(v)/2 and m>2*L*A
        assert 1-(H+(root(v*E)+E*E/4)/c**2)/(A*(1-A)) > Q(d,10000)
        assert (1-4*L)*10000==D
        loss=run(60,16,k,j,int(A*10000),5000,d,D)
        gap=c**4*(loss-Q('1e-19'))-6*B1*E**2
        assert gap>Q('.000001')
        ids=[]
        for x in active:
            l,u,b=map(Q,[x['h_lo_v3'],x['h_hi_v3'],x['sigma_strict_lo_v3']])
            if L<=l<=u<=H and l-4*l*l-b<=v:
                ids.append(int(x['id']))
        assert ids and not set(ids).intersection(covered)
        covered.update(ids)
        print('L',L,'margin floor in trillionths',gap*10**12//1,'ids',ids)
    print('CLOSED-GLOBAL only',len(covered),'remainder',len(active)-len(covered))


if __name__=='__main__':
    verify()
