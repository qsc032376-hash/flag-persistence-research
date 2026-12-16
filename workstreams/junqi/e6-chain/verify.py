"""Replay exact files and recompute every row. No searches or external inputs."""
import csv
import io
import subprocess
import sys
from pathlib import Path
from fractions import Fraction as F
from concurrent.futures import ThreadPoolExecutor

if not __debug__:
    raise RuntimeError('enable assertions')
HERE = Path(__file__).resolve().parent
OLD = HERE.parent/'e6-next'
BASE = F('.04372729422144104836')
GATE = F(1,10**3704)
STATIC = F('.04359')
SCALE = 10**18
WINDOW = F('.19459467983998')
WHOLE = F('.044977025277618004')
FOCUS = F('.044946420793777187')


def run(folder, script='verify', log='replay'):
    result = subprocess.run([sys.executable,'-BS',script+'.py'],cwd=folder,
                            stdout=-1,check=True)
    assert result.stdout == (folder/(log+'.log')).read_bytes(), folder
    return script if folder==HERE else folder.name


def panels():
    # All logs used below are verified by replay before ledger acceptance.
    assert F(1,48)+F(22,7*128)-F('.06')**2/2 < STATIC < BASE
    specs = {
        'GLOBAL': (190000,250000,F(0)), 'BAND': (199700,202100,F(31,800)),
        'HIGH': (199300,201700,F(5,128)), 'FOCUS': (240070,240130,F('.007576368'))}
    out = {}
    for line in (HERE/'levels'/'replay.log').read_text().splitlines():
        if line in specs:
            k = line
            assert k not in out
            out[k]=[]
        elif line[0].isdigit():
            left,right,sig,_,_,_,_,_,upper = line.split()
            l,r = int(left),int(right)
            assert l<r and F(sig)==specs[k][2]
            assert l==(out[k][-1][1]*10**6 if out[k] else specs[k][0])
            out[k].append((F(l,10**6), F(r,10**6), F(int(upper),SCALE)))
    assert set(out)==set(specs)
    for k,(_,end,sig) in specs.items():
        H=F(end,10**6)
        assert out[k][-1][1]==H
        if k in ['HIGH','BAND']:
            assert H-4*H*H < sig
    assert max(u for _,_,u in out['FOCUS']) == FOCUS < F('.044947')
    assert max(u for _,_,u in out['GLOBAL']) == WHOLE < F('.044978')
    assert max(u for _,r,u in out['GLOBAL'] if r<=F('.1997'))<F('.043726')
    for k in ['HIGH','BAND']:
        assert max(u for _,_,u in out[k])<F('.043727')<BASE
    return out


def interval(raw):
    assert raw[0]=='[' and raw[-1]==']'
    a,b = map(F,raw[1:-1].split(','))
    assert a<=b
    return a,b


def candidate(r,tables):
    h0,h1=interval(r['h'])
    s0,s1=interval(r['sigma'])
    x,y,k,s,d,P,K = map(int,r['indices'].split())
    assert P==K==0
    if r['chart']=='focused':
        assert (h0,h1,s0,s1)==tuple(map(F,['.24007','.24013','.007576368','.007636368']))
        return FOCUS,'chain-focus','h=[.24007,.24013]'
    assert r['chart']=='global' and (h0,h1)==(F(k,32),F(k+1,32))
    assert (s0,s1)==(max(F(s,128),GATE),F(s+1,128))
    if s==0:
        assert r['sigma'].startswith('[1e-3704,') and s0*10**3704==1
    if r['status']=='STRUCTURAL':
        if h0>WINDOW:
            assert r['rule']=='empty'
            return F(0),'empty','no graph'
        h1 = min(h1,WINDOW)
    else:
        h1 = min(h1,F(r['density_cap']))
        assert h1>=WINDOW
    # First select a proven covering family, then take the maximum over
    # ALL its intersecting slabs. Keep the stronger HIGH block where eligible.
    candidates = []
    if h0<=F('.19'):
        candidates.append((STATIC,'static-low','h<=.19'))
    special = s0>=F(5,128)
    for l,u,score in tables['GLOBAL']:
        if l>h1 or u<h0 or (special and l>=F('.1993')):
            continue
        candidates.append((score,'chain',f'h=[{l},{u}]'))
    if special:
        for l,u,score in tables['HIGH']:
            if l<=h1 and u>=h0:
                candidates.append((score,'chain-high',f'h=[{l},{u}]'))
    assert candidates
    return max(candidates)


def expected():
    tables=panels()
    records=list(csv.DictReader(io.StringIO((OLD/'ledger.csv').read_text())))
    examples={(r['chart'],r['id']):r for r in
              csv.DictReader(io.StringIO((OLD/'open.csv').read_text()))}
    assert len(records)==79 and len(examples)==63
    demos=(HERE/'regression.log').read_text().splitlines()[-3:]
    buf,open_buf=io.StringIO(),io.StringIO()
    writer=csv.DictWriter(buf,list(records[0]),lineterminator='\n')
    residual=csv.DictWriter(open_buf,list(next(iter(examples.values()))),lineterminator='\n')
    writer.writeheader()
    residual.writeheader()
    changed=[]
    for r in records:
        old=F(r['total_upper'])
        top,rule,reason = candidate(r,tables)
        key=(r['chart'],r['id'])
        if top<old:
            changed.append(key)
            if r['status']=='STRUCTURAL':
                rule='low-or-empty-chain'
            else:
                r['status']='STRICT' if top<BASE else 'OPEN'
            r.update(rule=rule,base_upper=str(top),window_extra='0',rounding_extra='0',
                     total_upper=str(top),signed_margin=str(BASE-top))
        elif key in examples:
            reason=examples[key]['limiting_test']
        upper=F(r['total_upper'])
        assert upper==sum(F(r[f]) for f in ('base_upper','window_extra','rounding_extra'))
        assert upper<=old and F(r['signed_margin'])==BASE-upper
        assert (upper<BASE)==(r['status']!='OPEN')
        writer.writerow(r)
        if r['status']=='OPEN':
            case=examples[key].copy()
            if key[0]=='focused':
                demo=demos[int(key[1])-1]
                assert demo.startswith('focus '+r['indices']+' w ')
                case.update(example_p=demo.split()[-3],example_D=demo.split()[-1],
                            example_source='regression.log')
            else:
                case['example_source']='../e6-final/structural/witnesses.txt'
            case.update(upper=str(upper),excess_over_B0=str(upper-BASE),limiting_test=reason)
            residual.writerow(case)
    return buf.getvalue().encode(),open_buf.getvalue().encode(),changed


def check():
    ledger,unproved,changed=expected()
    assert ledger==(HERE/'ledger.csv').read_bytes(),'ledger mismatch'
    assert unproved==(HERE/'open.csv').read_bytes(),'unresolved ledger mismatch'
    records=list(csv.DictReader(io.StringIO(ledger.decode())))
    assert sum('1e-3704' in r['sigma'] for r in records)==16
    for name,count in [('focused',3),('global',76)]:
        rows=[r for r in records if r['chart']==name]
        assert [int(r['id']) for r in rows]==list(range(1,count+1))
        top=max(F(r['total_upper']) for r in rows)
        assert top==(FOCUS if count==3 else WHOLE)
        print(name,'upper',top,'rows',[int(r['id']) for r in rows if F(r['total_upper'])==top])
        print(name,'improved',sum(t==name for t,_ in changed))
        for state in ['STRICT','STRUCTURAL','OPEN']:
            ids=[int(r['id']) for r in rows if r['status']==state]
            print(name,state,len(ids),ids)
            if state=='STRICT' and ids:
                margin=min(F(r['signed_margin']) for r in rows if r['status']=='STRICT')
                print('minimum STRICT margin',margin)
    print('PASS partial certificates. Macro separation OPEN. Global closure OPEN.')


if __name__=='__main__':
    assert len(sys.argv)==1
    with ThreadPoolExecutor(max_workers=2) as pool:
        for name in pool.map(run,[OLD,HERE/'levels',HERE/'tail']):
            print('REPLAY',name,flush=True)
    print('REPLAY',run(HERE,'regression','regression'))
    check()
