"""Round XV exact controls plus complete recursive upstream verification."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

if not __debug__: raise RuntimeError("assertions required")
ROOT=Path(__file__).resolve().parent
CERT=ROOT/"certificates"
P=ROOT.parent/"round-14"
RUN=["h74","h75","h76","h77","h78","focus15"]

def check(name):
    folder,script,log=ROOT,name,CERT/(name+".log")
    if name=="parent": folder,script,log=P,"replay",P/"replay.log"
    out=subprocess.check_output([sys.executable,"-BS",script+".py"],cwd=folder)
    if out!=log.read_bytes(): raise RuntimeError("transcript mismatch for "+name)
    return "PASS "+name+" "+sha256(out).hexdigest()

def rows(p):
    with p.open(newline="") as f: return list(csv.DictReader(f))

def inventory():
    assert {f.stem for f in ROOT.glob("*.py")}==set(RUN)|{"replay"}
    assert {f.stem for f in CERT.glob("*.log")}==set(RUN)
    tasks=rows(ROOT/"TASK_LEDGER.csv")
    assert [t["id"] for t in tasks]==["H"+str(i) for i in range(74,79)]
    assert {v for t in tasks for v in t["checks"].split()}==set(RUN)
    for t in tasks:
        assert t["status"]=="PARTIAL" and t["result"] and t["limit"]
        assert all((ROOT/v).is_file() for v in t["proof"].split())
    links=0
    for doc in ROOT.glob("*.md"):
        for url in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
            if not url.startswith(("https://","#")):
                assert (ROOT/url.split("#")[0]).is_file(),(doc.name,url)
                links+=1
        assert all(b>=32 or b in (9,10,13) for b in doc.read_bytes()),doc.name
    hist=(ROOT/"ROUND_HISTORY.md").read_text()
    assert all(re.search(r"^### "+roman+r" —",hist,re.M) for roman in ("I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV")) or ("### I and II" in hist and all(re.search(r"^### "+roman+r" —",hist,re.M) for roman in ("III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV")))
    gates=rows(ROOT/"focus15_domains.csv");old=rows(P/"focus14_domains.csv")
    opened={g["gate"] for g in gates if g["scope"]=="OPEN"}
    assert opened=={g["gate"] for g in old if g["scope"]=="OPEN"}=={"L0L","L1L","H0L","H1L"}
    assert len(gates)==len({g["gate"] for g in gates})
    for g in gates:
        assert (ROOT/g["proof"]).is_file()
        if g["scope"]=="OPEN": assert not any(g[k] for k in ("quantity","op","bound"))
    assert len([g for g in gates if g["scope"]=="CLOSED-GLOBAL"])==7
    print("PASS all five task ledgers, fifteen-round history, proof links",links)
    print("OPEN L0L L1L H0L H1L and J1; analytic arguments require review.")

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--local",action="store_true",help="skip recursive upstream Round XIV")
    a=ap.parse_args()
    with ThreadPoolExecutor(max_workers=3) as pool:
        for line in pool.map(check,([] if a.local else ["parent"])+RUN):
            print(line,flush=True)
    inventory()
