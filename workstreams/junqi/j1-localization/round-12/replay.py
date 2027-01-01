"""Exact checks for LXXVI-J1 Round XII. Run without -O."""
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
ROOT = Path(__file__).resolve().parent
CERT = ROOT/"certificates"
P = ROOT.parent/"round-11"
RUN = ["diagonal12", "bridge12", "pressure12", "passage12", "extended12", "focus12", "focus12_retention"]

def check(name):
    folder, script, log = ROOT, name, CERT/(name+".log")
    if name == "parent":
        folder, script, log = P, "replay", P/"replay.log"
    out = subprocess.check_output([sys.executable, "-BS", script+".py"], cwd=folder)
    if out != log.read_bytes():
        raise RuntimeError("transcript mismatch for "+name)
    return "PASS "+name+" "+sha256(out).hexdigest()


def rows(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def inventory():
    assert {f.stem for f in ROOT.glob("*.py")} == set(RUN)|{"replay"}
    assert {f.stem for f in CERT.glob("*.log")} == set(RUN)
    tasks = rows(ROOT/"TASK_LEDGER.csv")
    assert [t["id"] for t in tasks] == ["H"+str(i) for i in range(59, 64)]
    assert set(RUN) == {p for t in tasks for p in t["checks"].split()}
    for t in tasks:
        assert t["status"] == "PARTIAL" and t["result"] and t["limit"]
        assert all((ROOT/name).is_file() for name in t["proof"].split())
    for doc in ROOT.glob("*.md"):
        for url in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
            if not url.startswith(("https://", "#")):
                assert (ROOT/url.split("#")[0]).is_file(), (doc.name, url)
    print("PASS H59-H63 ledger and local references")
    gates = rows(ROOT/"focus12_domains.csv")
    old = rows(P/"focus11_domains.csv")
    opened = {x["gate"] for x in old if x["scope"] == "OPEN"}
    assert opened == {"L0L", "L1L", "H0L", "H1L"}
    assert opened == {x["gate"] for x in gates if x["scope"] == "OPEN"}
    assert len(gates) == len({x["gate"] for x in gates}) == 9
    logs = {n: [line.split() for line in (CERT/(n+".log")).read_text().splitlines()]
            for n in RUN}
    benchmark = Q(".04372729422144104836")
    cases=logs["focus12"]
    assert len(cases)==51 and cases[0]==["radius","0"] and cases[25]==["radius","1/10000000"]
    for j in (1,26):
        for name in ("I","II","III","IV"):
            batch=[z for z in cases[j:j+24] if z[0]==name]
            assert len(batch)==6 and {z[1] for z in batch}==opened
            assert sorted(z[1] for z in batch if z[3]=="1")==["H1L","L1L"]
    values=logs["passage12"]+logs["extended12"]
    by_gate={g["gate"]:g for g in gates}
    scores={}
    for name in ("U","U+","W"):
        g=by_gate[name]
        assert (g["scope"],g["quantity"],g["op"])==("CLOSED-ALL","V","<=")
        runs=[z for z in values if z[0]==name]
        assert sorted(z[1] for z in runs)==["0","1"]
        for z in runs:
            if "raw" in z:
                assert 0<=Q(z[-1])-Q(z[z.index("raw")+1])<Q(1,10**15)
        scores[name]=max(Q(z[-1]) for z in runs)
        assert scores[name]==Q(g["bound"])<benchmark
    assert len([z for z in values if "psi" in z])==11
    assert sum(z[0]=="cell" for z in logs["focus12_retention"])==6
    for name,value in [("V",logs["passage12"][-2][-1]),
                       ("Overlap",logs["focus12_retention"][0][-1])]:
        g=by_gate[name]
        assert (g["scope"],g["quantity"],g["op"])==("CLOSED-GLOBAL","C-V",">")
        assert Q(value)>Q(g["bound"])>0
    for t in gates:
        assert (ROOT/t["proof"]).is_file()
        if t["gate"] in opened:
            assert not (t["quantity"] or t["op"] or t["bound"])
    print("PASS 11 passage and 6 retention grids with paired readers")
    print("PASS 24 exact centers and 24 closed boxes across four signatures")
    print("All-order gate minimum margin against benchmark lower",benchmark-max(scores.values()))
    print("OPEN L0L L1L H0L H1L and J1. Analytical arguments require review.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", action="store_true", help="skip recursive upstream replay")
    args = parser.parse_args()
    with ThreadPoolExecutor(max_workers=3) as pool:
        for line in pool.map(check, ([] if args.local else ["parent"])+RUN):
            print(line, flush=True)
    inventory()
