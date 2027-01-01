"""Exact Round XIII certificates; default includes recursive upstream replay."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("assertions required")
ROOT=Path(__file__).resolve().parent
CERT=ROOT/"certificates"
P=ROOT.parent/"round-12"
RUN=["h64","h65","h66","h67","focus13"]

def check(name):
    folder,script,log=ROOT,name,CERT/(name+".log")
    if name=="parent":
        folder,script,log=P,"replay",P/"replay.log"
    out=subprocess.check_output([sys.executable,"-BS",script+".py"],cwd=folder)
    if out!=log.read_bytes():
        raise RuntimeError("transcript mismatch for "+name)
    return "PASS "+name+" "+sha256(out).hexdigest()

def rows(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))

def inventory():
    assert {f.stem for f in ROOT.glob("*.py")}==set(RUN)|{"replay"}
    assert {f.stem for f in CERT.glob("*.log")}==set(RUN)
    tasks=rows(ROOT/"TASK_LEDGER.csv")
    assert [t["id"] for t in tasks]==["H"+str(i) for i in range(64,69)]
    assert {t["checks"] for t in tasks}==set(RUN)
    for t in tasks:
        assert t["status"]=="PARTIAL" and t["result"] and t["limit"]
        assert (ROOT/t["proof"]).is_file()
    for doc in ROOT.glob("*.md"):
        for url in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
            if not url.startswith(("https://","#")):
                assert (ROOT/url.split("#")[0]).is_file(),(doc.name,url)
    gates=rows(ROOT/"focus13_domains.csv")
    old=rows(P/"focus12_domains.csv")
    opened={g["gate"] for g in gates if g["scope"]=="OPEN"}
    assert opened=={g["gate"] for g in old if g["scope"]=="OPEN"}
    assert opened=={"L0L","L1L","H0L","H1L"}
    assert len(gates)==len({g["gate"] for g in gates})
    for g in gates:
        assert (ROOT/g["proof"]).is_file()
        if g["scope"]=="OPEN": assert not any(g[k] for k in ("quantity","op","bound"))
    assert len([g for g in gates if g["scope"]=="CLOSED-GLOBAL"])==3
    print("PASS task ledger, local links and four remaining signatures")
    print("OPEN L0L L1L H0L H1L and J1; analytic arguments require review.")

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--local",action="store_true",help="skip recursive Round XII")
    a=ap.parse_args()
    with ThreadPoolExecutor(max_workers=3) as pool:
        for line in pool.map(check,([] if a.local else ["parent"])+RUN):
            print(line,flush=True)
    inventory()
