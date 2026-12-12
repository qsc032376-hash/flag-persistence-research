"""Replay the field-uniform search in independent batches, verifying all result rows."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter
import subprocess
import sys
import hashlib
from itertools import combinations
from verify import bipartite, bipartite_witness

root=Path(__file__).resolve().parent
n=int(sys.argv[1])
assert n in (13,14) and __debug__
exe=Path(sys.argv[2]).resolve()
jobs=int(sys.argv[3]) if len(sys.argv)>3 else 1
graphs=(root/f'graphs{n}.txt').read_text().splitlines()
env=(root/f'env{n}.txt').read_bytes()
assert len(graphs)==(6825 if n==13 else 84968)
assert len(env.split())==n*(n-1)//2+1
def run(batch):
    with TemporaryDirectory() as tmp:
        path=Path(tmp)
        (path/f'graphs{n}.txt').write_text('\n'.join(batch)+'\n')
        (path/f'env{n}.txt').write_bytes(env)
        result=subprocess.run([str(exe)],cwd=path,capture_output=True,text=True)
        assert result.returncode==0, result.stderr
        lines=result.stdout.splitlines()
        assert len(lines)==len(batch)
        for i,(s,row) in enumerate(zip(batch,lines),1):
            g=list(map(int,s.split()))
            assert len(g)==n and all(0<=v<1<<n for v in g)
            assert all(not(g[u]>>u&1) for u in range(n))
            assert all((g[u]>>v&1)==(g[v]>>u&1) and not ((g[u]>>v&1) and g[u]&g[v])
                       for u,v in combinations(range(n),2))
            a=row.split()
            assert int(a[0])==i and 2*int(a[1])==sum(x.bit_count() for x in g)
            if len(a)==3:
                if n==13:
                    cut=g[0]
                    assert a[2]=='bipartite' and all(g[v]==((1<<n)-1)^cut if cut>>v&1
                                                    else g[v]==cut for v in range(n))
                else:
                    assert a[2]=='dominated' and any((g[u]|g[v]|1<<u|1<<v)==(1<<n)-1
                                                      for u,v in combinations(range(n),2))
            else:
                assert len(a)==6 and a[3]=='1'
        return lines

batches=[graphs] if n==13 else [graphs[i:i+250] for i in range(0,len(graphs),250)]
totals=Counter()
digest=hashlib.sha256()
with ThreadPoolExecutor(max_workers=jobs) as pool:
    for batch in pool.map(run,batches):
        for row in batch:
            a=row.split()
            h=int(a[1])
            totals[h,'all']+=1
            digest.update((' '.join(a[1:])+'\n').encode())
            if len(a)==3:
                totals[h,'special']+=1
            else:
                totals[h,'states']+=int(a[4])
                totals[h,'children']+=int(a[5])
print('n',n,'prefixes',len(graphs),'normalized search output sha256',digest.hexdigest())
print('edges total special expanded generated')
for h in sorted({key[0] for key in totals}):
    print(h,*(totals[h,c] for c in ('all','special','states','children')))
print('Totals',*(sum(v for (h,key),v in totals.items() if key==c) for c in ('all','special','states','children')))
vals=[bipartite(p,n-p) for p in range(1,n//2+1)]
print('Restricted optima',vals)
assert max(vals)==(756 if n==13 else 1055)
bipartite_witness(6,n-6)
print('PASS')
