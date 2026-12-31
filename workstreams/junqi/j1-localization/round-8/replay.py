"""Round VIII transcripts and scope checks. Offline, standard library and GNU C++17."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("assertions required")
ROOT=Path(__file__).resolve().parent
P=ROOT.parent/"round-7"
CERT=ROOT/"certificates"
RUN=["tail8","joint8","rowtail8","double8","holes8","holes8_boundary",
     "holes8_repair","odd8","correlated8"]


def check(name):
    if name=="parent":
        folder,script,log=P,"replay",P/"replay.log"
    else:
        folder,script,log=ROOT,name,CERT/(name+".log")
    out=subprocess.check_output([sys.executable,"-BS",script+".py"],cwd=folder)
    if out!=log.read_bytes():
        raise RuntimeError("transcript mismatch for "+name)
    return "PASS "+name+" "+sha256(out).hexdigest()


def rows(file):
    with file.open(newline="") as f:
        return list(csv.DictReader(f))


def inventory():
    assert {f.stem for f in ROOT.glob("*.py")}==set(RUN)|{"replay"}
    assert {f.stem for f in CERT.glob("*.log")}==set(RUN)|{"joint8_full"}
    headline=b"Independent arbitrary-integer propagation matches every large grid\n"
    deep=(CERT/"joint8_full.log").read_bytes()
    assert deep.count(headline)==1 and deep.replace(headline,b"")== (CERT/"joint8.log").read_bytes()
    tasks=rows(ROOT/"TASK_LEDGER.csv")
    assert [t["id"] for t in tasks]==["H"+str(n) for n in range(39,44)]
    assert set(RUN)=={s for t in tasks for s in t["checks"].split()}
    for t in tasks:
        assert t["status"]==("CLOSED-ALL" if t["id"]=="H42" else "PARTIAL")
        assert t["result"] and t["limit"] and all((ROOT/doc).is_file() for doc in t["proof"].split())
    for doc in ROOT.glob("*.md"):
        for url in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
            if not url.startswith(("https://", "#")):
                assert (ROOT/url.split("#")[0]).is_file(),(doc.name,url)
    print("PASS H39-H43, dependencies, local references, paired propagation receipts")
    data=rows(ROOT/"focus8_domains.csv")
    assert len(data)==len({x["gate"] for x in data})==19
    previous={x["gate"] for x in rows(P/"focus7_domains.csv") if x["scope"]=="OPEN"}
    assert previous=={x["gate"] for x in data if x["scope"]=="OPEN"}=={"L0L","L1L","H0L","H1L"}
    logs={n:(CERT/(n+".log")).read_text() for n in RUN}
    leaves=rows(CERT/"tail8_cells.csv")
    assert len(leaves)==537
    scores=[]
    for x in data:
        assert (ROOT/x["proof"]).is_file()
        if x["scope"]=="OPEN":
            assert not x["bound"]
        elif x["scope"]=="CLOSED-GLOBAL":
            assert x["quantity"]=="C-V" and x["op"]==">" and Q(x["bound"])==Q("1e-10")
            assert min(int(t["gap15"]) for t in leaves if t["id"]==x["gate"])>10**5
        else:
            assert x["scope"] in ("CLOSED-ALL","CLOSED-LOCAL")
            assert x["quantity"]=="V" and x["op"]=="<=" and x["bound"] in "".join(logs.values())
            scores.append(Q(x["bound"]))
    assert len(scores)==10 and max(scores)<Q(".04372729422144104836")-Q(".00000685")
    for n in ("correlated8","rowtail8"):
        assert {line.split()[0] for line in logs[n].splitlines() if line[:3] in previous}==previous
    assert sum(line.startswith("Focus ") for line in logs["odd8"].splitlines())==4
    print("PASS four Correlated applications, four larger tails and four odd examples")
    print("PASS ten indexed score tests, five global-gap tests, 537 tail leaves")
    print("OPEN L0L L1L H0L H1L and J1. Continuous proofs require mathematical review.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local",action="store_true",help="skip nested parent replay")
    args=parser.parse_args()
    jobs=([] if args.local else ["parent"])+RUN
    with ThreadPoolExecutor(max_workers=3) as pool:
        for result in pool.map(check,jobs):
            print(result,flush=True)
    inventory()
