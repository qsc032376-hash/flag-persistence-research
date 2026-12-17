"""Check the recorded run, source digests and the exact benchmark interface."""
from fractions import Fraction as F
from pathlib import Path
import hashlib, json, subprocess, sys

if not __debug__:
    raise RuntimeError('assertions required')
root = Path(__file__).resolve().parent
records = [json.loads(line) for line in (root/'production.log').read_text().splitlines()]
assert records[-1] == {'status':'PASS'}
pin = '994566d1b464eaa609271013f488902e7e8933c7'
for name, item in zip(('high.cpp','check_pairs.cpp'), records[:2]):
    raw = subprocess.check_output(['git','show',pin+':workstreams/sicheng/lxxvi-j1/'+name],cwd=root)
    assert item == dict(commit=pin, source=name, sha256=hashlib.sha256(raw).hexdigest())
    assert (root/name).read_bytes().replace(b'\r\n',b'\n') == raw.replace(b'\r\n',b'\n')
for stage in ('compile','execute'):
    runs = [r for r in records if r.get('stage') == stage]
    assert len(runs) == 2 and all(r['exit_code']==0 for r in runs)
assert all(not r['stderr'] for r in runs)
sig, step, cells, at, loss, old = map(int,runs[0]['stdout'].split())
assert (sig,step,cells,at,loss,old)==(40899000,2000,7000,197022000,1649793714680991,1629282253322874)
assert runs[1]['stdout'].strip()=='120060000 oriented intervals checked'
assert subprocess.check_output([sys.executable,'-BS',str(root/'boundary.py')], text=True).splitlines()==(root/'boundary.log').read_text(encoding='utf-16').splitlines()
def atan(x,n):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))
assert 16*atan(F(1,5),7)-4*atan(F(1,239),4)<F(355,113)
h,t=F('.1945'),F(1,4)
small=(t-h)**2/2
for i in range(1,501):
    u=1+F(i,500)
    end=(u**4-u*u+2*u)/(2*(1+u*u)**2)
    small+=(end-t)*max(0,u/(1+u*u)**2-h)
    t=end
assert small>F('.0016541')>F(loss,10**18)
base=F(1,48)+F(355,113*128)
benchmark=F('.0437272942214410')
upper=base-F(loss,10**18)
assert base-F(old,10**18)>benchmark
assert benchmark-upper>F(59,10**9)
print('PASS pinned source hashes, both runs, boundary replay and 500 low-density cells')
print('loss',F(loss,10**18),'upper',upper,'margin',benchmark-upper)
print('The limiting score bound still requires the analytical comparison and integration hypotheses.')
