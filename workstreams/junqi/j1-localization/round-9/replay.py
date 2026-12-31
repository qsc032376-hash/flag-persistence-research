"""Exact checks for LXXVI-J1 Round IX. Run without -O."""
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
P = ROOT.parent/"round-8"
RUN = ["completion9", "compression9", "swap9", "odd9", "joint9", "tail9"]


def check(name):
    folder, script, log = ROOT, name, CERT/(name+".log")
    if name == "parent":
        folder, script, log = P, "replay", P/"replay.log"
    if name == "curvature":
        folder = ROOT.parents[1]/"effective-local-radius"
        script = "verify_curvature"
    out = subprocess.check_output([sys.executable, "-BS", script+".py"], cwd=folder)
    if name == "curvature":
        assert b"Verified all split bands" in out
    elif out != log.read_bytes():
        raise RuntimeError("transcript mismatch for "+name)
    return "PASS "+name+" "+sha256(out).hexdigest()


def rows(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def inventory():
    assert {f.stem for f in ROOT.glob("*.py")} == set(RUN)|{"replay", "independent9"}
    assert {f.stem for f in CERT.glob("*.log")} == set(RUN)|{"independent9", "python4"}
    tasks = rows(ROOT/"TASK_LEDGER.csv")
    assert [t["id"] for t in tasks] == ["H"+str(i) for i in range(44, 49)]
    assert set(RUN) == {p for t in tasks for p in t["checks"].split()}
    for t in tasks:
        assert t["status"] == "PARTIAL" and t["result"] and t["limit"]
        assert all((ROOT/name).is_file() for name in t["proof"].split())
    for doc in ROOT.glob("*.md"):
        for url in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
            if not url.startswith(("https://", "#")):
                assert (ROOT/url.split("#")[0]).is_file(), (doc.name, url)
    print("PASS H44-H48 ledger and local references")
    old = rows(P/"focus8_domains.csv")
    tests = rows(ROOT/"focus9_domains.csv")
    assert len(tests) == len({x["gate"] for x in tests}) == 13
    opened = {x["gate"] for x in tests if x["scope"] == "OPEN"}
    assert opened == {x["gate"] for x in old if x["scope"] == "OPEN"}
    assert opened == {"L0L", "L1L", "H0L", "H1L"}
    logs = {n: (CERT/(n+".log")).read_text() for n in RUN}
    scores = {}
    for line in logs["odd9"].splitlines():
        t = line.split()
        if t[0] in "ABCP" and len(t[0]) == 1:
            case = t[0]
        if t[0] == "grid":
            scores[case] = max(scores.get(case, Q(0)), Q(t[t.index("U")+1]))
    cells = [line.split() for line in logs["tail9"].splitlines() if line.startswith("cell ")]
    assert len(cells) == 10
    scores["Proper75"] = max(Q(t[-1]) for t in cells[7:9])
    scores["Proper15"] = max(Q(logs["tail9"].split("all-order ")[1].split()[0]),
                             Q(".043720012416069"))
    gap = {}
    for name, source, prefix in [
        ("Seven", "tail9", "global minimum gap >= "),
        ("Nine", "joint9", "minimum gap "),
        ("Exceptional", "joint9", "pre-deletion 1/2500 minimum gap ")
    ]:
        gap[name] = Q(logs[source].rsplit(prefix, 1)[1].split()[0])
    for t in tests:
        g = t["gate"]
        assert (ROOT/t["proof"]).is_file()
        if g in opened:
            assert not t["bound"]
        elif t["scope"] == "CLOSED-ALL":
            assert (t["quantity"], t["op"]) == ("V", "<=")
            assert scores[g] <= Q(t["bound"]) < Q(".04372729422144104836")
        else:
            assert t["scope"] == "CLOSED-GLOBAL"
            assert (t["quantity"], t["op"]) == ("C-V", ">")
            assert gap[g] > Q(t["bound"]) > 0
    for g in opened:
        assert logs["tail9"].count(g+" extreme mass") == 2
    assert logs["odd9"].count("Focus ") == 2
    print("PASS six all-order and three global tests plus ten Focus examples")
    from independent9 import jobs
    expected = [" ".join(map(str, (n, *args, mode, target)))
                for n, args, mode, target in jobs()]
    assert len(expected) == 27
    assert (CERT/"independent9.log").read_text().splitlines() == expected + [
        "All 27 terminal potentials matched by reverse propagation."]
    assert (CERT/"python4.log").read_text().splitlines() == expected[:4]
    print("PASS 27 reverse and four arbitrary-integer totals on record (--deep reruns reverse)")
    print("OPEN L0L L1L H0L H1L and J1. Continuous proofs require review.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", action="store_true", help="omit parent rounds")
    parser.add_argument("--deep", action="store_true", help="repeat second large propagation")
    options = parser.parse_args()
    names = ([] if options.local else ["parent"])+["curvature"]+RUN
    with ThreadPoolExecutor(max_workers=3) as pool:
        for line in pool.map(check, names):
            print(line, flush=True)
    inventory()
    if options.deep:
        print(check("independent9"))
