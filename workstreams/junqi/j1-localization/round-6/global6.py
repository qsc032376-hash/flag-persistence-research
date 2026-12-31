"""H33, M48 and M49. Exact overlays on the two R5 ledgers."""
import csv
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from io import StringIO
from math import isqrt
from functools import lru_cache
import sys
import verify_e6_price as vp

if not __debug__:
    raise RuntimeError('assertions required')

ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent/'round-5'
OUT=ROOT/'certificates'
B=F('.04372729422144104836')
GOAL=F('.043727')
C=F('.044832')
CAP=F('.043726')
H=F(13,64)
S=10**12
LO=F('1e-3704')
READ='s_lo s_hi h_lo h_hi sigma_strict_lo sigma_weak_hi'.split()

def load(path,digest):
    data=(BASE/path).read_bytes()
    assert sha256(data).hexdigest()==digest
    return list(csv.DictReader(data.decode().splitlines()))

def output(path,data):
    f=StringIO()
    w=csv.DictWriter(f,list(data[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(data)
    raw=f.getvalue().encode()
    if sys.argv[1:]==['--write']:
        path.write_bytes(raw)
    assert path.read_bytes()==raw
    print(path.name,len(data),sha256(raw).hexdigest())

def price():
    # The full replay separately reproduces all the rank certificates.
    lines=(OUT/'e6_price.log').read_text().splitlines()
    tab=[(F(i[1])/10**6,F(i[2])/10**6,F(i[8])/10**18) for s in lines
         if (i:=s.split())[0]=='density']
    assert len(tab)==23 and tab[0][0]==F('.2001') and tab[-1][1]==F(1,4)
    assert all(v==x for (_,v,_),(x,_,_) in zip(tab,tab[1:]))
    assert tab[3][1]==H and max(t for _,_,t in tab[:4])<=vp.CAP<CAP<GOAL<B
    assert max(t for _,_,t in tab)<C
    defects=[(F(i[1])/10**6,F(i[2])/10**6,F(i[8])/10**18) for s in lines
             if (i:=s.split())[0]=='defect37000']
    assert len(defects)==5 and defects[0][0]==H and defects[-1][1]==F('.205')
    assert all(v==x for (_,v,_),(x,_,_) in zip(defects,defects[1:]))
    assert max(y for _,_,y in defects)<CAP
    return tab

def ceiling(h):
    return max([CAP]+[v for a,b,v in TABLE if a<h])

def root_upper(t):
    return F(isqrt(t*S*S//1)+1,S)
def lower(t):
    return F(t*S//1,S)
def weighted(p,h):
    return h*(1-p-h/p)
def pair(r,k):
    return tuple(map(F,r[k][1:-1].split(',')))

def charts():
    rows=load('certificates/e6_round5.csv','8610bb02d17958993d22fdb8b639e04d629a8e141c96765fdcd2de7cfc577927')
    assert len(rows)==52
    new=[]
    for r in rows:
        i=int(r['global_id'])
        s,S1=pair(r,'sigma')
        a,b=pair(r,'h')
        d,D=pair(r,'D')
        assert s>=LO and D>=d>=0
        end=min(b,F(1,4)-d/2)
        U=min(F(r['bound']),ceiling(end))
        closed=U<B
        if closed and r['arbitrary_suffix']=='OPEN':
            new.append(i)
            assert d==F(3,32) and end==H
        if i==66:
            assert s==LO and S1==F(1,128) and (d,D)==(0,F(1,32))
            assert pair(r,'x')==(F(7,16),F(1,2)) and pair(r,'y')==(F(1,2),F(9,16))
            assert (a,b)==(F(7,32),F(1,4))
        yield {**r,'h_cap':end,'upper_v6':U,'window_extra':0,'rounding_extra':0,
            'all_v6':'CLOSED-ALL' if closed else 'OPEN',
            'global_v6':'EXCLUDED' if closed else r['global_maximizer'],
            'reason_v6':'DENSITY' if U<F(r['bound']) else 'R5',
            'gap_all_v6':B-U if closed else ''}
    assert new==[55,59,62]
    print('new E6 whole cells',new,'uniform floor gap',B-CAP)

@lru_cache(None)
def thresholds(scope):
    rows=[]
    for i in range(500,625 if scope=='global' else 667):
        l=F(i,1000);p=min(F(2,3),l+F(1,1000))
        if scope=='global':
            assert p*p/2<=H
            T=(4*l-2)*B
        else:
            assert p*p/2<=H/F('.90')
            T=max((GOAL-C*(1-l+l*w)**4/w**2)/(1-w)
                  for w in map(lambda i:F(i,100),range(60,91,2)))
        rows.append((l,p,T))
    return rows

@lru_cache(None)
def sigma(hi,scope):
    assert H<=hi<=F(1,4)
    floor=max(0,weighted(F(1,2),hi))
    for l,p,t in thresholds(scope):
        rad=3*hi*(p*p*hi/2-t)
        if rad<0:continue
        Z=max(0,p*hi-root_upper(rad))
        floor=min(floor,max(Z,weighted(p,hi)+(2*l-1)*Z/l))
    return lower(floor)

def boxes():
    data=load('remaining_boxes_v4.csv','99057bf1ca8967824f6e08645a5e04dea6ab76abcca974b4c811a8d3e8c75fd9')
    assert len(data)==431 and len({r['id'] for r in data})==431
    tally=Counter()
    out=[]
    for x in data:
        if not x['h_lo_all']:
            assert not x['h_lo_global']
            continue
        row={'id':x['id']}
        for scope in ('all','global'):
            def put(code,values):
                for k,v in zip(READ,values,strict=True):row[f'{k}_{code}_{scope}']=v
            old=[x[k+'_'+scope] for k in READ]
            put('v4',old)
            if not old[2]:
                assert scope=='global' and x['status_global']=='CLOSED-GLOBAL'
                put('v5',old)
                row.update({'status_global':'R5-EXCLUDED','rules_global':x['rules_global'],
                    'score_global':'','gap_global':x['gap_floor_global']})
                continue
            tally[scope,'input']+=1
            s,t,l,u,d,D=map(F,old)
            assert 0<=s<t and F('.2001')<=l<=u<=F('.25') and 0<d<D
            actions=[]
            bound=ceiling(u)
            gap=''
            if u<=H or d>=F('.037'):
                actions+=['DENSITY' if u<=H else 'DEFECT']
                bound=CAP
                status='CLOSED-ALL'
                gap=B-bound
                put('v5',['']*6)
                assert gap>0
            else:
                if l<=H:
                    actions+=['DENSITY-TAIL']
                    old[2]=max(H,l)
                if D>F('.037'):
                    old[5]=D=F('.037')
                    actions+=['DEFECT-TAIL']
                floor=sigma(u,scope)
                if floor>D:
                    actions+=['CUBIC']
                    status='CLOSED-ALL' if scope=='all' else 'CLOSED-GLOBAL'
                    gap=(B-GOAL) if scope=='all' else (floor-D)
                    if scope=='all':bound=GOAL
                    put('v5',['']*6)
                else:
                    if floor-F(1,S)>d:
                        actions+=['CUBIC-TAIL']
                        old[4]=floor-F(1,S)
                    put('v5',old)
                    status='SPLIT' if actions else 'OPEN'
            row.update({f'status_{scope}':status,f'rules_{scope}':'+'.join(actions) or 'R5',
                        f'score_{scope}':bound,f'gap_{scope}':gap})
            tally[scope,status]+=1
        out.append(row)
    for s,n in [('all',416),('global',403)]:
        assert tally[s,'input']==n
        a,g,z,w=(tally[s,k] for k in ('CLOSED-ALL','CLOSED-GLOBAL','OPEN','SPLIT'))
        assert a+g+z+w==n
        print(s,'inputs',n,'new all',a,'new global-only',g,'open',z,'split',w,'remaining',z+w)
    print('density whole IDs',[r['id'] for r in out if r['rules_all']=='DENSITY'])
    print('defect whole IDs',[r['id'] for r in out if r['rules_all']=='DEFECT'])
    return out

def audit66():
    q=F(9,16)
    assert weighted(q,F('.2267'))>F(1,128)
    for h in ['.227','.228','.229','.230','.232','.233']:
        x=F(h)
        r=max(F(i,10000) for i in range(5000,5626) if weighted(F(i,10000),x)>F(1,128))
        print('66 density <=',h,'requires p>',r)
    assert H==F(1,4)-F(3,32)/2 and H<F(1,4)-F(1,16)/2
    assert not weighted(q,F('.227'))>F(1,128)
    print('negative controls: adjacent D and h extensions rejected')

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--write'])
    TABLE=price()
    e6=list(charts())
    print('E6 remaining',sum(x['all_v6']=='OPEN' for x in e6),sum(x['global_v6']=='OPEN' for x in e6))
    output(OUT/'e6_round6.csv',e6)
    output(ROOT/'remaining_boxes_v5.csv',boxes())
    audit66()
