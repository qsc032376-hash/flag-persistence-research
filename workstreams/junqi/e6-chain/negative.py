"""Old and new failure controls in temporary directories only."""
import tempfile
from pathlib import Path
from shutil import copytree
from subprocess import run
import sys
import verify

if not __debug__:
    raise RuntimeError("enable assertions")


def reject(name,file,frag,new):
    with tempfile.TemporaryDirectory() as directory:
        dst=Path(directory)/'e6-chain'
        copytree(verify.HERE,dst)
        f=dst/file
        raw=f.read_text()
        assert frag in raw
        f.write_text(raw.replace(frag,new,1))
        script=f'import verify; verify.HERE=verify.Path({str(dst)!r}); verify.check()'
        p=run([sys.executable,'-BS','-c',script],cwd=verify.HERE,capture_output=True,text=True)
        assert p.returncode and 'AssertionError' in p.stderr,p.stderr
        print('REJECT',name)


if __name__=='__main__':
    verify.run(verify.OLD,'negative','negative')
    print((verify.OLD/'negative.log').read_text(),end='')
    reject('gate reset','ledger.csv','1e-3704','0')
    reject('focused status upgrade','ledger.csv',',OPEN\n',',STRICT\n')
    reject('unsupported smaller score','ledger.csv','44946420793777187/','44946420793777186/')
    reject('gap in slab coverage','levels/replay.log','199300 199390','199301 199390')
    reject('missing residual class','open.csv','global,66,','global,65,')
