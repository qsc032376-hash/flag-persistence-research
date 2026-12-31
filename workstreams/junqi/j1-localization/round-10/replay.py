"""Exact checks for LXXVI-J1 Round X. Run without -O."""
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
P = ROOT.parent/"round-9"
RUN = ["bilateral10","match10","focus10","reverse10","completion10","exchange10","focus10_examples"]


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
    assert [t["id"] for t in tasks] == ["H"+str(i) for i in range(49, 54)]
    assert set(RUN) == {p for t in tasks for p in t["checks"].split()}
    for t in tasks:
        assert t["status"] == "PARTIAL" and t["result"] and t["limit"]
        assert all((ROOT/name).is_file() for name in t["proof"].split())
    for doc in ROOT.glob("*.md"):
        for url in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
            if not url.startswith(("https://", "#")):
                assert (ROOT/url.split("#")[0]).is_file(), (doc.name, url)
    print("PASS H49-H53 ledger and local references")
    gates = rows(ROOT/"focus10_domains.csv")
    old = rows(P/"focus9_domains.csv")
    opened = {x["gate"] for x in old if x["scope"] == "OPEN"}
    assert opened == {"L0L","L1L","H0L","H1L"}
    assert opened == {x["gate"] for x in gates if x["scope"] == "OPEN"}
    assert len(gates) == len({x["gate"] for x in gates}) == 11
    logs = {n: [line.split() for line in (CERT/(n+".log")).read_text().splitlines()]
            for n in RUN}
    scores = {}
    for t in logs["match10"]:
        if t[0] == "cell":
            case = t[t.index("case")+1]
            scores[case] = max(scores.get(case,0), Q(t[t.index("top")+1]))
    for case in "ABC":
        cells = [t for t in logs["focus10"] if t[0] == case]
        assert len(cells) == 4 and sum(Q(t[t.index("reserve")+1])>0 for t in cells)==2
        scores[case] = max(Q(t[t.index("all")+1]) for t in cells
                           if Q(t[t.index("reserve")+1])>0)
        witnesses = [t for t in logs["focus10_examples"] if t[0]==case and t[1] in opened]
        assert {t[1] for t in witnesses} == opened
        assert len(witnesses) == (4 if case=="A" else 6)
        assert sum(int(t[3]) for t in witnesses) == len(witnesses)-4
    balls = [Q(t[-1]) for t in logs["focus10_examples"] if t[1]=="ball"]
    assert len(balls) == 3
    scores["Balls"] = max(balls)
    assert len(logs["reverse10"]) == 12
    assert set(scores) == {"Balls","A","B","C","J","K"}
    for t in gates:
        g = t["gate"]
        assert (ROOT/t["proof"]).is_file()
        if g in opened:
            assert not t["bound"]
        elif g=="Bilateral":
            assert (t["scope"],t["quantity"],t["op"]) == ("CLOSED-GLOBAL","C-V",">")
            assert Q(logs["bilateral10"][-1][-1]) > Q(t["bound"]) > 0
        else:
            assert t["scope"] == ("CLOSED-LOCAL" if g=="Balls" else "CLOSED-ALL")
            assert t["quantity"]=="V" and t["op"] == ("<" if g=="Balls" else "<=")
            upper = Q(t["bound"])
            assert scores[g] <= upper < Q(".04372729422144104836")
            if t["op"]=="<":
                assert scores[g] < upper
    print("PASS 23 signed grids in both directions and 24 smaller integer checks")
    print("PASS structural witnesses 12 proper and 4 odd, and 16 closed cut balls")
    print("OPEN L0L L1L H0L H1L and J1. Continuous proofs require review.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", action="store_true", help="skip recursive upstream replay")
    args = parser.parse_args()
    with ThreadPoolExecutor(max_workers=3) as pool:
        for line in pool.map(check, ([] if args.local else ["parent"])+RUN):
            print(line, flush=True)
    inventory()
