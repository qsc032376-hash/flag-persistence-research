"""Read-only replay for J1 Round VII, Python 3.10+ with GNU C++17."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

ROOT = Path(__file__).resolve().parent
CERT = ROOT / "certificates"
PARENT = ROOT.parent / "round-6"
RUN = ["rank7", "right7", "terminal7", "block7", "capacity7",
       "holes7", "odd7", "focus7_witness", "stop7", "focus7"]


def replay(name):
    cwd, script, target = ROOT, name, CERT/(name+".log")
    if name == "parent":
        cwd, script, target = PARENT, "replay", PARENT/"replay.log"
    elif name == "asymmetric":
        cwd = ROOT.parent/"refinement"
        target = cwd/"asymmetric.log"
    elif name == "curvature":
        cwd = ROOT.parents[1]/"effective-local-radius"
        script, target = "verify_curvature", None
    out = subprocess.check_output([sys.executable, "-BS", script+".py"], cwd=cwd)
    if target and out != target.read_bytes():
        raise ValueError("transcript mismatch for "+name)
    return "PASS "+name+" "+sha256(out).hexdigest()


def rows(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def inventory():
    assert set(RUN) == {f.stem for f in ROOT.glob("*.py")} - {"replay"}
    assert set(RUN) == {f.stem for f in CERT.glob("*.log")}
    tasks = rows(ROOT/"TASK_LEDGER.csv")
    assert len(tasks) == 5 and {t["id"] for t in tasks} == {"H"+str(i) for i in range(34,39)}
    assert {s for r in tasks for s in r["checks"].split()} == set(RUN)
    for t in tasks:
        assert t["status"] == "PARTIAL" and t["result"] and t["limit"]
        assert all((ROOT/t[f]).is_file() for f in ("proof", "secondary"))
    for doc in ROOT.glob("*.md"):
        for url in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
            if not url.startswith(("https://", "#")):
                assert (ROOT/url.split("#")[0]).is_file(), (doc.name,url)
    print("PASS H34-H38 references, scope and outstanding claims")

    gates = rows(ROOT/"focus7_domains.csv")
    old = {r["id"] for r in rows(PARENT/"FOCUS2_SIGNATURES.csv")
           if r["round6_global_signature"]=="OPEN"}
    assert old == {"H0L","H1L","L0L","L1L"}
    assert len(gates)==len({r["gate"] for r in gates})==13
    assert {r["gate"] for r in gates if r["scope"]=="OPEN"}==old
    assert sum(r["scope"]=="CLOSED-GLOBAL" for r in gates)==4
    assert sum(r["scope"]=="CLOSED-ALL" for r in gates)==5
    logs = [(CERT/(name+".log")).read_text() for name in ("focus7","focus7_witness","stop7")]
    cases = rows(CERT/"focus7_cells.csv")
    assert len(cases)==390
    paid = [r for r in cases if r["test"].isdigit()]
    assert len(paid)==305
    for r in gates:
        assert (ROOT/r["proof"]).is_file()
        if r["scope"]=="CLOSED-ALL":
            v=Q(r["bound"])
            assert r["comparison"]=="<=" and r["certified_quantity"]=="V"
            assert v<Q(".04372729422144104836") and str(int(v*10**15)) in "".join(logs)
        elif r["scope"]=="CLOSED-GLOBAL":
            assert r["comparison"]==">" and r["certified_quantity"]=="C-V"
            assert min(Q(cell["gap"]) for cell in paid)>Q(r["bound"])>0
    witnesses = [r.split()[:2] for r in logs[1].splitlines() if " tail " in r]
    assert len(witnesses)==16
    assert set(map(tuple,witnesses))==set(product(old,["mixed","sparse","selective","correlated"]))
    print("PASS Focus 2, 390 leaves, 305 clock bounds, 85 infeasible, 16 structural examples")
    print("Four global and five all-order sufficient tests. Four global signatures still open.")
    print("Exact scalar, ledger and finite regression checks. Continuous proofs require review. J1 open.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local",action="store_true",help="skip Round VI and its Round V replay")
    args=parser.parse_args()
    jobs=([] if args.local else ["parent"])+["curvature","asymmetric"]+RUN
    with ThreadPoolExecutor(max_workers=3) as pool:
        for line in pool.map(replay,jobs):
            print(line,flush=True)
    inventory()
