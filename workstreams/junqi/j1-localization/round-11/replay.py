"""Exact checks for LXXVI-J1 Round XI. Run without -O."""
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
P = ROOT.parent/"round-10"
RUN = ["dual11", "neutral11", "completion11", "layers11", "focus11", "focus11_examples"]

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
    assert [t["id"] for t in tasks] == ["H"+str(i) for i in range(54, 59)]
    assert set(RUN) == {p for t in tasks for p in t["checks"].split()}
    for t in tasks:
        assert t["status"] == "PARTIAL" and t["result"] and t["limit"]
        assert all((ROOT/name).is_file() for name in t["proof"].split())
    for doc in ROOT.glob("*.md"):
        for url in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
            if not url.startswith(("https://", "#")):
                assert (ROOT/url.split("#")[0]).is_file(), (doc.name, url)
    print("PASS H54-H58 ledger and local references")
    gates = rows(ROOT/"focus11_domains.csv")
    old = rows(P/"focus10_domains.csv")
    opened = {x["gate"] for x in old if x["scope"] == "OPEN"}
    assert opened == {"L0L", "L1L", "H0L", "H1L"}
    assert opened == {x["gate"] for x in gates if x["scope"] == "OPEN"}
    assert len(gates) == len({x["gate"] for x in gates}) == 11
    logs = {n: [line.split() for line in (CERT/(n+".log")).read_text().splitlines()]
            for n in RUN}
    benchmark = Q(".04372729422144104836")
    controls = logs["focus11_examples"]
    assert len(controls) == 25
    for name in "DEFG":
        sample = [z for z in controls if z[0] == name]
        assert {z[1] for z in sample} == opened and len(sample) == 6
        assert sorted(z[1] for z in sample if z[3] == "1") == ["H1L","L1L"]
    prices = logs["focus11"]
    assert len([z for z in prices if z[1]=="transposed"]) == 12
    for t in gates:
        name = t["gate"]
        assert (ROOT/t["proof"]).is_file()
        if name in opened:
            assert not (t["quantity"] or t["op"] or t["bound"])
            continue
        bound = Q(t["bound"])
        if name=="Layers" or name=="T":
            assert (t["scope"],t["quantity"],t["op"]) == ("CLOSED-GLOBAL","C-V",">")
            if name=="Layers":
                assert Q(logs["layers11"][-2][-1])>bound>0
            else:
                gaps = [Q(z[-1]) for z in prices if z[0]=="derivative"]
                assert len(gaps)==2 and min(gaps)>bound>0
            continue
        assert (t["scope"],t["quantity"],t["op"]) == ("CLOSED-ALL","V","<=")
        vals = [z for z in prices if z[0]==name]
        assert sorted(z[2] for z in vals) == (["0"] if name=="P" else ["0","1"])
        for z in vals:
            assert Q(z[z.index("raw")+1])+Q(z[z.index("fee")+1])<=Q(z[-1])
        assert max(Q(z[-1]) for z in vals)==bound<benchmark
    smallest = benchmark-max(Q(t["bound"]) for t in gates if t["scope"]=="CLOSED-ALL")
    print("PASS 12 paired H58 grids and 24 binary controls")
    print("H58 least certified all-order margin against lower benchmark", smallest)
    print("OPEN L0L L1L H0L H1L and J1. Continuous proofs require review.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", action="store_true", help="skip recursive upstream replay")
    args = parser.parse_args()
    with ThreadPoolExecutor(max_workers=3) as pool:
        for line in pool.map(check, ([] if args.local else ["parent"])+RUN):
            print(line, flush=True)
    inventory()
