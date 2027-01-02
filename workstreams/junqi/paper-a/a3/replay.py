"""A3 exact local readers, relevant upstream proofs, and recursive J1 regression."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("assertions required")
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
LOCAL = {
    "a3_2": "verify_a3_2.py",
    "a3_3": "verify_a3_3.py",
    "a3_4": "verify_a3_4.py",
    "a3_4_joint": "verify_a3_4_joint.py",
    "a3_fractional": "verify_a3_fractional.py",
}
UPSTREAM = {
    "A1.6": "workstreams/sicheng/paper-a/a1/verify_a1.py",
    "A2.7": "workstreams/sicheng/paper-a/a2/verify_a2.py",
    "biclique_constant": "workstreams/junqi/certify_constant.py",
    "root_constant": "workstreams/junqi/exceptional-vertex-rigidity/verify_constants.py",
    "core_chronology": "workstreams/junqi/second-order-rigidity/verify_core_chronology.py",
    "capped_core_patch": "workstreams/junqi/second-order-rigidity/verify_patch.py",
    "positive_column": "workstreams/junqi/second-order-rigidity/verify_positive_column_degree.py",
    "trimmed_clock": "workstreams/junqi/low-degree-attachment-rigidity/verify_trimmed_clock.py",
    "root_receipts": "workstreams/junqi/low-degree-attachment-rigidity/verify_root_receipts.py",
    "sharp_modulus": "workstreams/junqi/low-degree-attachment-rigidity/verify_sharp_modulus.py",
    "edit_rounding": "workstreams/junqi/low-degree-attachment-rigidity/verify_edit_rounding.py",
    "isolated": "workstreams/junqi/low-degree-attachment-rigidity/verify_isolated.py",
    "J1_round19_recursive": "workstreams/junqi/j1-localization/round-19/replay.py",
}

def run(item):
    name, script = item
    path = HERE / script if name in LOCAL else ROOT / script
    cwd = path.parent if name == "J1_round19_recursive" else ROOT
    out = subprocess.check_output([sys.executable, "-BS", str(path)], cwd=cwd)
    if name in LOCAL:
        assert out == (HERE / "certificates" / (name + ".log")).read_bytes(), name
    elif name == "J1_round19_recursive":
        assert out == (path.parent / "replay.log").read_bytes()
    return "PASS " + name + " " + sha256(out).hexdigest()

def inventory():
    for p in HERE.glob("*.md"):
        assert all(b >= 32 or b in (9, 10, 13) for b in p.read_bytes()), p.name
        for url in re.findall(r"\]\(([^)]+)\)", p.read_text()):
            if not url.startswith(("http://", "https://", "#")):
                assert (HERE / url.split("#")[0]).exists(), (p.name, url)
    assert set(LOCAL) == {f.stem for f in (HERE / "certificates").glob("*.log")}
    print("PASS scoped proof links and five exact local transcripts")
    print("A3 local implication under stated upstream analytical dependencies; no formal proof/J1 closure.")

if __name__ == "__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--local", action="store_true", help="run only new A3 exact controls")
    args=parser.parse_args()
    jobs=list(LOCAL.items()) + ([] if args.local else list(UPSTREAM.items()))
    with ThreadPoolExecutor(max_workers=3) as pool:
        for line in pool.map(run, jobs):
            print(line, flush=True)
    inventory()
