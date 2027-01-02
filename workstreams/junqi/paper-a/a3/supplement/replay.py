"""Reproducible independent A3-completion exact and full upstream audit."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("assertions required")
HERE=Path(__file__).resolve().parent
PARENT=HERE.parent
ROOT=HERE.parents[4]
RUN={
 "a3_1_audit":"verify_a3_1_audit.py",
 "a3_5":"verify_a3_5.py",
 "a3_6":"verify_a3_6.py",
 "a3_7_geometry":"verify_a3_7_geometry.py",
 "a3_7_clock":"verify_a3_7_clock.py",
}
def check(name):
    if name=="base_A3_full":
        path=PARENT/"replay.py"
        out=subprocess.check_output([sys.executable,"-BS",str(path)],cwd=PARENT)
        expected=(PARENT/"replay.log").read_bytes()
    else:
        path=HERE/RUN[name]
        out=subprocess.check_output([sys.executable,"-BS",str(path)],cwd=ROOT)
        expected=(HERE/"certificates"/(name+".log")).read_bytes()
    assert out==expected,name
    return "PASS "+name+" "+sha256(out).hexdigest()

def inventory():
    assert {p.name for p in HERE.glob("*.py")}==set(RUN.values())|{"replay.py"}
    assert {p.stem for p in (HERE/"certificates").glob("*.log")}==set(RUN)
    count=0
    for p in HERE.glob("*.md"):
        assert all(b>=32 or b in (9,10,13) for b in p.read_bytes()),p.name
        for url in re.findall(r"\]\(([^)]+)\)",p.read_text()):
            if not url.startswith(("https://","http://","#")):
                assert (HERE/url.split("#")[0]).exists(),(p.name,url)
                count+=1
    print("PASS five supplement transcripts and",count,"local proof links")
    print("A3 independent local proof complete under stated analytic dependencies; Qian reciprocal review outstanding; J1 paused/open.")
if __name__=="__main__":
    ap=ArgumentParser(description=__doc__)
    ap.add_argument("--local",action="store_true",help="skip full #40 A3 and its recursive upstream replay")
    args=ap.parse_args()
    with ThreadPoolExecutor(max_workers=3) as pool:
        for line in pool.map(check,list(RUN)+([] if args.local else ["base_A3_full"])):
            print(line,flush=True)
    inventory()
