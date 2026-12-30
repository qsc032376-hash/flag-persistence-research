"""Offline arithmetic replay for the J1 refinement. No writes or search service."""
import csv
import hashlib
from pathlib import Path
import subprocess
import sys
import re

if not __debug__:
    raise RuntimeError("enable assertions")

here=Path(__file__).resolve().parent
scripts=[
    ("../../e6-chain/levels/verify","replay"),
    ("../contacts/replay","replay"),
    ("../contacts/negative","negative"),
    ("../continuation/dense","dense"),
    ("../continuation/entry","entry"),
    ("../low-S/verify","replay"),
    ("../slopes/verify","replay"),
]
ours=["core_optimization","extension","nonuniform_contact","raised","asymmetric",
      "pentagon","pivot","focus_intrinsic","three_clock","focus_tilt","focus_joint",
      "strata25","tilt","joint_moment_edit"]
assert sorted(p.stem for p in here.glob("*.py"))==sorted(ours+["replay"])


def replay(source,receipt):
    path=here/(source+".py")
    target=path.with_name(receipt+".log")
    actual=subprocess.check_output([sys.executable,"-BS",path.name],cwd=path.parent)
    if actual!=target.read_bytes():
        raise AssertionError(f"transcript mismatch for {source}")
    print("PASS",source,hashlib.sha256(actual).hexdigest(),flush=True)


for source,receipt in scripts+[(s,s) for s in ours]:
    replay(source,receipt)

with (here/"TASK_LEDGER.csv").open() as fp:
    rows=list(csv.DictReader(fp))
ids={f"JQ-L{i:02}" for i in range(1,11)}|{f"JQ-H{i}" for i in range(12,16)}
assert len(rows)==14 and {r["task"] for r in rows}==ids
for row in rows:
    assert None not in row and row["scope"]
    assert row["status"] in {"PROVED","CERTIFIED","PARTIAL","COUNTEREXAMPLE","BLOCKED","UNRESOLVED"}
    assert int(row["budget_minutes"])==(30 if "-H" in row["task"] else 10)
    assert all((here/row[k]).is_file() for k in ("primary_record","check_or_witness"))
for doc in sorted(here.glob("*.md")):
    for link in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
        if not link.startswith("https://"):
            assert (here/link.split("#")[0]).exists(),(doc,link)
print("PASS 14 task records and local references")
print("Arithmetic replay only. Whole Focus rows and J1 remain open.")
