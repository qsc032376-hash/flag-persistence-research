"""Offline certificate verification. Does not import or invoke core.py."""
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("enable assertions")
here=Path(__file__).resolve().parent
root=here.parents[1]


def run(path,log=None):
    data=subprocess.check_output([sys.executable,"-BS",path.name],cwd=path.parent)
    if log is not None and data!=log.read_bytes():
        raise AssertionError(f"output mismatch {path.name} vs {log}")
    print(data.decode("utf-8").rstrip(),flush=True)


run(root/"effective-local-radius/verify_curvature.py")
run(here/"fees.py",here/"fees.log")
run(here/"focus.py")
run(here/"verify.py")
run(here/"regression.py")
labelled=root/"e6-final/labelled"
run(labelled/"verify.py",labelled/"replay.log")
print("PASS fixed inputs and finite regressions. J1 and global separation OPEN.")
