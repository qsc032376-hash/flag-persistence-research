"""Round VI read-only verification. Python 3.10+, no optimizer."""
import csv
from pathlib import Path
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("assertions required")

ROOT = Path(__file__).resolve().parent
CERT = ROOT/"certificates"
PROGRAMS = ["time6", "dual6", "rank6", "focus6", "focus6_deletion",
            "focus6_realizations", "focus6_large", "attachment6", "variation6",
            "variation6_terminal", "verify_e6_price", "verify_e6_isolates",
            "global6", "endpoint6"]


def run(name):
    path = ROOT if name != "parent" else ROOT.parent/"round-5"
    actual = "replay" if name == "parent" else name
    script = actual+".py"
    target = path/"replay.log" if name == "parent" else CERT/(name.removeprefix("verify_")+".log")
    got = subprocess.check_output([sys.executable, "-BS", script], cwd=path)
    if got != target.read_bytes():
        raise ValueError("transcript mismatch for "+name)
    return "PASS "+name+" "+sha256(got).hexdigest()


def rows(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def check():
    assert set(PROGRAMS) == {p.stem for p in ROOT.glob("*.py")} - {"replay"}
    tasks = rows(ROOT/"TASK_LEDGER.csv")
    assert len(tasks) == 25 and sum(int(t["allocation"]) for t in tasks) == 450
    assert {t["id"] for t in tasks} == (
        {"H"+str(i) for i in range(29, 34)} | {"M"+str(i) for i in range(31, 51)})
    assert all((ROOT/t["proof"]).is_file() and t["limit"] for t in tasks)
    for md in ROOT.glob("*.md"):
        for link in re.findall(r'\]\(([^)]+)\)', md.read_text()):
            if not link.startswith("https://"):
                assert (ROOT/link.split("#")[0]).is_file(), (md.name, link)
    first = rows(ROOT.parent/"round-5"/"remaining_boxes_v4.csv")
    last = rows(ROOT/"boxes_final.csv")
    assert len(last) == len({r["id"] for r in last}) == 416
    for scope, initial, final in [("all",416,394), ("global",403,377)]:
        ids = {r["id"] for r in first if r["status_"+scope] in ("OPEN","SPLIT")}
        assert len(ids) == initial
        remain = {r["id"] for r in last if r["final_"+scope] in ("OPEN","SPLIT")}
        assert remain <= ids and len(remain) == final
        for row in last:
            if row["id"] in remain:
                assert Q(row["sigma_strict_lo_v5_"+scope]) > 0
                assert Q(row["sigma_strict_lo_v5_"+scope]) < Q(row["sigma_weak_hi_v5_"+scope])
        print("PASS boxes", scope, initial, "to", final)
    e = rows(CERT/"e6_round6.csv")
    assert len(e) == len({r["global_id"] for r in e}) == 52
    assert sum(r["all_v6"]=="OPEN" for r in e) == 48
    assert sum(r["global_v6"]=="OPEN" for r in e) == 36
    assert {int(r["global_id"]) for r in e if r["all_v6"]=="CLOSED-ALL"} == {5,55,59,62}
    assert min(Q(r["sigma"][1:-1].split(",")[0]) for r in e) == Q("1e-3704")
    f = rows(ROOT/"FOCUS2_SIGNATURES.csv")
    assert len(f) == 8 and {r["id"] for r in f} == {
        a+b+c for a in "LH" for b in "01" for c in "SL"}
    for scope, picked in [("all", {"L0S","L1S"}), ("global", {"L0S","L1S","H0S","H1S"})]:
        assert {r["id"] for r in f if r["round6_"+scope+"_signature"]!="OPEN"} == picked
    print("PASS E6 remaining 48 and 36. Focus 2 remaining signatures 6 and 4.")
    print("PASS 25 records, file references and positive thresholds.")
    print("Arithmetic and finite controls only. J1, all three Focus rows and E6 ID 66 remain open.")


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=3) as pool:
        for line in pool.map(run, ["parent"]+PROGRAMS):
            print(line, flush=True)
    check()
