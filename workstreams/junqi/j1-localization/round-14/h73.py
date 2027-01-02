"""H73 unequal-tail retained-clock proof replay. All arithmetic exact."""
from contextlib import ExitStack
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

if not __debug__:
    raise RuntimeError('assertions required')
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'round-10'))
from focus10 import forward_source, reverse_source, grid, oracle, profile, up, BLO

F=Q
PROFILES = (
 ('S', tuple(map(F, ('.335','.42','.035','.030','.025','.08'))), 270, F('.043561227')),
 ('T', tuple(map(F, ('.305','.41','.025','.025','.035','.065'))), 240, F('.043421')),
)
ASPECTS = ((4880,4910),(4910,4930),(4930,4950))
TERMINALS = tuple(map(F, (
 '64043290215477506628247/32000000000000000000000000',
 '48951778724275668697193/24000000000000000000000000',
 '201940782364436755963733/96000000000000000000000000',
 '138067030052479214064121/96000000000000000000000000',
 '2205419786105856339029/1500000000000000000000000',
 '36258671111940227663131/24000000000000000000000000',
)))
CEILINGS = tuple(map(F, (
 '.043561226033382','.043501018802065','.043468888574145',
 '.043420437386002','.043358674404704','.043320695610820',
)))


def arithmetic():
    rows = (
      ('S', F('.021'), F('1.15'), PROFILES[0][3], F('2.74e-6'),
       F('12640764251770705212756088805151/4600000000000000000000000000000000000')),
      ('T', F('.030'), F('1.10'), PROFILES[1][3], F('1.45e-6'),
       F('40149530204192287465305071/27500000000000000000000000000000')),
      ('T', F('.021'), F('1.50'), PROFILES[1][3], F('3.63e-5'),
       F('21803270412351918044258455471/600000000000000000000000000000000')),
    )
    for label, d, v, U, target, expected in rows:
        assert v > (1+(v-1)*d)**4
        assert U < BLO
        gap = ((v-(1+(v-1)*d)**4)*BLO-(v-1)*(1-d)**4*U)/v
        assert gap==expected and gap>target
        print('H73 gap',label,d,v,gap)


def ceilings():
    with TemporaryDirectory() as tmp, ExitStack() as stack:
        def build(name,source):
            p=Path(tmp)/(name+'.cpp');p.write_text(source)
            exe=p.with_suffix('')
            subprocess.run(['g++','-std=c++17','-O3','-fsanitize=signed-integer-overflow',
                            '-fno-sanitize-recover=all',str(p),'-o',str(exe)],check=True)
            return stack.enter_context(subprocess.Popen([str(exe)],stdin=subprocess.PIPE,
                                                        stdout=subprocess.PIPE,text=True))
        f,r=build('forward',forward_source()),build('reverse',reverse_source())
        slow=oracle()
        for j,(label,cs,D,U) in enumerate(PROFILES):
            for i,(a,A) in enumerate(ASPECTS):
                for n in (48,80,400):
                    k,l,k0,l0,ea,eb=[ceil(n*x) for x in cs]
                    assert 0<k0<=k<n/2 and 0<l0<=l<n/2
                    assert F(D,10000)*n <= min(k,l,k0,l0)
                    args=(n,n//4,k,l,a,A,0,D,k0,l0,ea,eb,D)
                    psi=grid(f,args)
                    print(*args,file=r.stdin,flush=True)
                    assert psi==Q(int(r.stdout.readline()),48*n**4*10**19*(n//4)**2)
                    if n<400:
                        assert psi==slow(args)
                    z=F(a,10000)*(1-F(a,10000))
                    top=Q(up(profile(a)+max(z*psi,psi/4)))
                    if n==400:
                        kidx=3*j+i
                        assert psi==TERMINALS[kidx] and top==CEILINGS[kidx] and top<U<BLO
                    print('H73 cell',label,*args,'psi',psi,'upper',up(top),flush=True)
        for p in (f,r):
            p.stdin.close()
            assert p.wait()==0
        print('PASS H73 6 full ceilings, both directions, 12 small Python oracles')


if __name__=='__main__':
    arithmetic()
    ceilings()
