"""Replay the supplied exact inputs. Never generate candidate orders or call a solver."""
import csv
import io
import runpy
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

HERE = Path(__file__).resolve().parent
OLD = HERE.parent/'e6-final'
A = 10**18
BASE = F('.04372729422144104836')
GATE = F(1, 10**3704)
LOW = F('.043727294221440456')
VAR = F('.043698621849550941')
FOCUS = F('.045237348793137020')
WORLD = F('.045267823866514259')
COLUMNS = ['rule', 'base_upper', 'window_extra', 'rounding_extra',
           'total_upper', 'signed_margin', 'status']


def run(folder, script='verify', log='replay'):
    p = subprocess.run([sys.executable, '-BS', script+'.py'], cwd=folder,
                       stdout=-1, check=True)
    assert p.stdout == (folder/(log+'.log')).read_bytes(), folder
    return folder.name


def chronology():
    output = (OLD/'labelled'/'replay.log').read_text()
    for x in ['REJECT CHRONOLOGY 1 - decreasing side clock',
              '-82369/8000000', 'REJECT CHRONOLOGY 2 - side 1 changed old labels',
              'integrated loss 1/37500000']:
        assert x in output
    chart = (OLD/'focused.chart.txt').read_text().splitlines()[1:]
    for x in chart:
        assert x+' w ' in (HERE/'delayed'/'replay.log').read_text()
        assert x+' ' in (HERE/'paired'/'replay.log').read_text()


def read_tables():
    data = (HERE/'late'/'replay.log').read_text().splitlines()
    assert data[-2:] == [f'global upper /1e-18 {int(WORLD*A)}',
                         f'focused upper /1e-18 {int(FOCUS*A)}']
    assert 'focus 9930 gaps/1e-18' in data[0]
    late = []
    for line in data:
        if line[0].isdigit():
            l,r,early,loss,score = map(int,line.split())
            assert loss >= 0 and score == early-loss
            assert 0 <= l < r and F(l,10**6) == (late[-1][1] if late else 0)
            late.append((F(l,10**6), F(r,10**6), F(early,A), F(loss,A)))
    assert late[-1][1] == F(1,4) and max(p-q for _,_,p,q in late) == WORLD
    cover = {}
    for line in (HERE/'cover'/'replay.log').read_text().splitlines():
        fields = line.split()
        if fields[0] == 'a':
            a = F(fields[1])
            cover[a] = []
        elif line[0].isdigit():
            l,r,u,v,w = map(F,fields)
            assert r > l == (cover[a][-1][1] if cover[a] else F(3,16))
            assert min(u,v) >= 0
            cover[a].append((l,r,u/10**30,w/A))
    assert all(table[-1][1]==p*(1-p) for p,table in cover.items())
    assert (HERE/'variance'/'replay.log').read_text().endswith(
        f'final upper/1e-18 {int(VAR*A)}\n')
    test = runpy.run_path(str(HERE/'degree'/'verify.py'))
    degree = {}
    printed = (HERE/'degree'/'replay.log').read_text().splitlines()[-9:]
    for trial,text in zip(test['ROWS'],printed,strict=True):
        j,s,d,h,r,w = trial
        line = text.split()
        assert int(line[0]) == j and int(line[3]) == max(int(line[1]),int(line[2]))
        degree[j] = (f'6 9 6 {s} {d} 0 0', F(h), F(int(line[3]),test['S']))
    assert sorted(degree)==list(range(28,37))
    return late,cover,degree


def update(record, tables):
    late,cover,degree = tables
    global_row = record['chart']=='global'
    j = int(record['id'])
    x,y,k,s,d,P,K = map(int,record['indices'].split())
    assert P==K==0
    if global_row:
        raw = record['sigma'][1:-1].split(',')
        assert list(map(F,raw)) == [max(GATE,F(s,128)), F(s+1,128)]
        if not s:
            assert raw[0]=='1e-3704' and F(raw[0])*10**3704==1
    previous = F(record['total_upper'])
    if record['status'] != 'OPEN':
        return record
    cap = F(record['density_cap'])
    choices = [(previous,record['rule'])]
    if not global_row:
        assert cap==F('.24013') and record['h']=='[24007/100000,24013/100000]'
        assert record['sigma']=='[473523/62500000,477273/62500000]'
        choices.append((FOCUS,'late-variance'))
    else:
        # Each row is intersected with all applicable closed density slabs.
        # A cap integral can replace the pre-debit bound only for a static row.
        high = F(1,4)-F(k,32)
        low = F(1,4)-cap
        assert low<=high
        def clip(p):
            return min(p,previous) if record['rule']=='static' else p
        price = max(clip(p)-v for l,r,p,v in late if r>=low and l<=high)
        choices.append((max(LOW,price),'late'))
        if x in (4,5):
            assert y == 15-x and k>=6
            a = F(y,16)
            assert a in cover and cap<=a*(1-a)
            u = max(min(w,previous-inside) for l,r,inside,w in cover[a]
                    if l<=cap and r>=F(k,32))
            assert record['rule']=='static'
            if x==5:
                u=max(u,LOW)
            choices.append((u,'independent-'+str(y)))
        if j==15:
            assert [x,y,k,s,d]==[5,10,6,4,1]
            choices.append((VAR,'side-variance'))
        if j in degree:
            key,hcap,top = degree[j]
            assert key == record['indices'] and cap == hcap
            choices.append((top,'degree'))
    upper,method = min(choices)
    if upper >= previous:
        return record
    row = record.copy()
    row.update(zip(COLUMNS,map(str,[method,upper,0,0,upper,BASE-upper,
                                    'STRICT' if upper < BASE else 'OPEN']),strict=True))
    return row


def expected():
    tables = read_tables()
    with (OLD/'ledger.csv').open(newline='') as f:
        rows = list(csv.DictReader(f))
    assert len(rows)==79 and list(rows[0])[-7:]==COLUMNS
    changed = []
    out = io.StringIO()
    writer = csv.DictWriter(out, list(rows[0]),lineterminator='\n')
    writer.writeheader()
    for row in rows:
        rec = update(row,tables)
        if rec!=row:
            assert F(rec['total_upper'])<F(row['total_upper'])
            changed.append((row['chart'],int(row['id'])))
        assert F(rec['total_upper'])==sum(F(rec[k]) for k in COLUMNS[1:4])
        writer.writerow(rec)
    return out.getvalue().encode(),changed


def open_records(rows):
    """Keep actual prefix examples separate from worst relaxed states."""
    real = runpy.run_path(str(OLD/'structural'/'verify.py'))['rational_witnesses']()
    demo = (HERE/'delayed'/'replay.log').read_text().splitlines()
    old = {(r['chart'],int(r['id'])):r for r in
           csv.DictReader(io.StringIO((OLD/'ledger.csv').read_text()))}
    late,cover,_ = read_tables()
    degree = (HERE/'degree'/'replay.log').read_text().splitlines()[-9:]
    out = io.StringIO()
    writer = csv.writer(out,lineterminator='\n')
    writer.writerow(['chart','id','upper','excess_over_B0','limiting_test',
                     'example_p','example_h','example_sigma','example_D','example_source'])
    for row in rows:
        if row['status']!='OPEN':
            continue
        j = int(row['id'])
        name,rule = row['chart'],row['rule']
        top,cap = F(row['total_upper']),F(row['density_cap'])
        k = int(row['indices'].split()[2])
        prior = old[name,j]
        last = F(prior['total_upper'])
        if name=='focused':
            p,d = map(F,demo[2+4*(j-1)].split()[1:5:3])
            sample = (p,F('.2401'),F('.007606368'),d)
            source = 'delayed/replay.log'
            label = 'late variance at delta=[.00987,.00993]'
        else:
            sample = real[j]
            source = '../e6-final/structural/witnesses.txt'
            if rule=='late':
                intervals = [(l,r) for l,r,b,v in late
                             if r>=F(1,4)-cap and l<=F(1,4)-F(k,32) and
                             (min(b,last) if prior['rule']=='static' else b)-v==top]
                assert intervals
                label = 'late delta='+' '.join(f'[{l},{r}]' for l,r in intervals)
            elif rule=='degree':
                _,a,b,*_ = degree[j-28].split()
                label = 'degree '+('small' if int(a)>=int(b) else 'large')+' orientation'
            elif rule=='independent-10':
                intervals = [(l,r) for l,r,u,v in cover[F(5,8)]
                             if l<=cap and r>=F(k,32) and min(v,last-u)==top]
                assert intervals
                label = 'cover h='+' '.join(f'[{l},{r}]' for l,r in intervals)
            else:
                assert rule=='static'
                label = 'static at h cap '+str(cap)
        assert top>BASE and sample[1]<=cap
        writer.writerow([name,j,top,top-BASE,label,*sample,source])
    return out.getvalue().encode()


def check_ledger():
    data,changed = expected()
    assert (HERE/'ledger.csv').read_bytes()==data, 'ledger mismatch'
    rows = list(csv.DictReader(io.StringIO(data.decode())))
    assert open_records(rows) == (HERE/'open.csv').read_bytes(), 'open cases mismatch'
    for name,size in [('focused',3),('global',76)]:
        group = [r for r in rows if r['chart']==name]
        assert [int(r['id']) for r in group]==list(range(1,size+1))
        worst = max(F(r['total_upper']) for r in group)
        assert worst==(FOCUS if size==3 else WORLD)
        print(name,'upper',worst,'at',[int(r['id']) for r in group
                                      if F(r['total_upper'])==worst])
        print(name,'improved',[j for table,j in changed if table==name])
        for status in ['STRICT','STRUCTURAL','OPEN']:
            chosen = [int(r['id']) for r in group if r['status']==status]
            print(name,status,len(chosen),chosen)
            if status=='STRICT' and chosen:
                print('minimum strict margin',min(F(r['signed_margin']) for r in group
                                                   if r['status']=='STRICT'))
    assert sum('1e-3704' in r['sigma'] for r in rows)==16
    print('Minimum strip margin vs lower.txt: (49999999999959 * 10^38 - 1) / 10^7460')
    print('PASS partial bounds only. MACRO SEPARATION OPEN. GLOBAL CERTIFICATE OPEN.')


if __name__=='__main__':
    assert len(sys.argv)==1
    with ThreadPoolExecutor(max_workers=2) as pool:
        names = [HERE/s for s in ('paired','delayed','cover','variance','degree','late')]
        for name in pool.map(run,[OLD]+names):
            print('REPLAY',name,flush=True)
    chronology()
    check_ledger()
