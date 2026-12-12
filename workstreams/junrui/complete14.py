"""Run after build.py 14 and replay.py 14. Python 3.10+."""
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
tasks=[]
complete=[]
for index,s in enumerate((root/'graphs14.txt').read_text().splitlines(),1):
    g=list(map(int,s.split()))
    assert len(g)==14 and all(0<=x<16384 for x in g)
    assert all(not(g[u]>>u&1) for u in range(14))
    assert all((g[u]>>v&1)==(g[v]>>u&1) and not ((g[u]>>v&1) and g[u]&g[v])
               for u,v in combinations(range(14),2))
    if not any((g[u]|g[v]|1<<u|1<<v)==16383 for u,v in combinations(range(14),2)):
        continue
    cut=g[0]
    if all(g[v]==(16383^cut if cut>>v&1 else cut) for v in range(14)):
        complete.append(min(cut.bit_count(),14-cut.bit_count()))
        continue
    tasks.append((index,s))
assert index==84968 and len(tasks)+len(complete)==31436
print('complete splits and scores',[(p,bipartite(p,14-p)) for p in complete],flush=True)
print('searching',len(tasks),flush=True)
def run(batch):
    p=subprocess.run([str(exe)],input=''.join(s+'\n' for _,s in batch),
                     text=True,capture_output=True,cwd=root)
    rows=p.stdout.splitlines()
    assert p.returncode==0 and len(rows)==len(batch),(p.returncode,batch[len(rows)-1],rows[-1:])
    out=[]
    for (i,s),line in zip(batch,rows):
        h,score,ok,v,c=map(int,line.split())
        assert ok==1 and 2*h==sum(int(x).bit_count() for x in s.split())
        out.append((i,h,score,v,c))
    return out

records=[]
with ThreadPoolExecutor(max_workers=int(sys.argv[2])) as pool:
    jobs=[pool.submit(run,tasks[i::256]) for i in range(256)]
    for k,job in enumerate(as_completed(jobs),1):
        records.extend(job.result())
        if k%32==0: print('batches completed',k,flush=True)
counts=Counter()
digest=sha256()
for i,h,p,v,c in sorted(records):
    digest.update(f'{i} {h} {p} {v} {c}\n'.encode())
    counts[h,0]+=1
    counts[h,1]+=v
    counts[h,2]+=c
print('h classes expanded children')
for h in sorted({h for h,_ in counts}):
    print(h,*(counts[h,j] for j in range(3)))
print('totals',*(sum(v for (h,k),v in counts.items() if k==j) for j in range(3)))
print('sha256',digest.hexdigest())
print('PASS')
