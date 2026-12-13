"""Corrupt one item at a time in disposable copies. Never changes the certificates."""
import gzip
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from shutil import copytree
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

def reject(target, fragment, changed, name, args, expected):
    with TemporaryDirectory() as tmp:
        place = Path(tmp)/'e6'
        copytree(Path(__file__).resolve().parent, place)
        f = place/target
        if fragment is None:
            tape = bytearray(gzip.decompress(f.read_bytes()))
            tape[0] ^= 1
            f.write_bytes(gzip.compress(tape, compresslevel=1, mtime=0))
        else:
            raw = f.read_text()
            assert fragment in raw
            f.write_text(raw.replace(fragment, changed, 1))
        p = run([sys.executable, '-BS']+args, cwd=place, capture_output=True, text=True)
        assert p.returncode != 0 and expected in p.stderr, p.stderr
        print('REJECT', name)

ledger = ['-c', 'import verify; verify.review_ledger()']
reject('ledger.csv', '1e-3704', '0', 'zero gate', ledger, 'AssertionError')
reject('ledger.csv', ',OPEN\n', ',STRICT\n', 'unproved score promoted', ledger, 'AssertionError')
reject('focused.chart.txt','14 17','15 16','input indices changed', ['domain/verify.py'], 'chart hash')
reject('path/potential.gz',None,None,'invalid defining pointer', ['path/verify.py'], 'exit status 2')
reject('envelope/support.gz',None,None,'damaged support leaf', ['envelope/verify.py'], 'AssertionError')
