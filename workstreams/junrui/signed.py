"""Replay all connected non-complete-bipartite classes for 7 through 15 vertices."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from itertools import combinations
from collections import Counter
from hashlib import sha256
import subprocess, sys
from verify import bipartite

root=Path(__file__).resolve().parent
exe=Path(sys.argv[1]).resolve()
assert __debug__
n=int(sys.argv[3])
assert 7<=n<=15
tasks=[]
complete=[]
for index,s in enumerate((root/f'graphs{n}.txt').read_text().splitlines(),1):
    g=list(map(int,s.split()))
    assert len(g)==n and all(0<=x<1<<n for x in g)
    assert all(not(g[u]>>u&1) for u in range(n))
    assert all((g[u]>>v&1)==(g[v]>>u&1) and not ((g[u]>>v&1) and g[u]&g[v])
               for u,v in combinations(range(n),2))
    cut=g[0]
    if all(g[v]==(((1<<n)-1)^cut if cut>>v&1 else cut) for v in range(n)):
        complete.append(min(cut.bit_count(),n-cut.bit_count()))
        continue
    tasks.append((index,s))
assert index==len(tasks)+len(complete) and index>0
assert max(bipartite(p,n-p) for p in complete)==(37,74,134,221,350,520,756,1055,1441)[n-7]
print('complete splits and scores',[(p,bipartite(p,n-p)) for p in complete],flush=True)
print('searching',len(tasks),flush=True)
def run(batch):
    p=subprocess.run([str(exe)],input=''.join(s+'\n' for _,s in batch),
                     text=True,capture_output=True,cwd=root)
    rows=p.stdout.splitlines()
    assert p.returncode==0 and len(rows)==len(batch),(p.returncode,batch[len(rows)-1],rows[-1:])
    out=[]
    for (i,s),line in zip(batch,rows):
        h,score,ok,v,c,t=map(int,line.split())
        assert 2*h==sum(int(x).bit_count() for x in s.split())
        out.append((i,h,score,v,c,t,ok))
    return out

records=[]
with ThreadPoolExecutor(max_workers=int(sys.argv[2])) as pool:
    jobs=[pool.submit(run,tasks[i::1024]) for i in range(min(len(tasks),1024))]
    for k,job in enumerate(as_completed(jobs),1):
        records.extend(job.result())
        if k%64==0: print('batches completed',k,flush=True)
counts=Counter()
digest=sha256()
for i,h,p,v,c,t,ok in sorted(records):
    digest.update(f'{i} {h} {p} {v} {c} {t} {ok}\n'.encode())
    counts[h,0]+=1
    counts[h,1]+=v
    counts[h,2]+=c
print('h classes expanded children')
for h in sorted({h for h,_ in counts}):
    print(h,*(counts[h,j] for j in range(3)))
print('totals',*(sum(v for (h,k),v in counts.items() if k==j) for j in range(3)))
print('sha256',digest.hexdigest())
print('attempts',sorted(Counter(r[-2] for r in records).items()))
failed=[r[0] for r in records if not r[-1]]
print('unresolved',failed)
assert not failed
print('PASS')
