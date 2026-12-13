"""Replay for E5 (E5_RESIDUAL_BOXES.md).  Python 3.10+, numpy not needed.  Run from this directory.

1. PR #9's joint cover regenerates and matches its archive (their script, unmodified).
2. The static score threshold H0 = 9729/50000 is re-certified in exact rationals.
3. The block-refined capacity bound is evaluated exactly at the optimal biclique partition.
4. The E5 ledgers are rebuilt from the stored witnesses (exact Fractions) and the rules,
   including the soundness assertions, and compared byte for byte with the archived ledgers.
"""
import gzip, hashlib, json, subprocess, sys
from fractions import Fraction as Fr

subprocess.run([sys.executable, "-B", "cover_joint_budgets.py"], check=True)

from score_static import upper, B_LO
from e5common import H0
assert upper(H0) < B_LO, "H0 certificate"
print(f"H0 = {H0}: U(H0) = {float(upper(H0)):.16f} < B*_lo")

from block_cap import box_upper
a = Fr("0.4325840424700965"); b = 1 - a
u = box_upper((a, a), (b, b), (a*b, a*b), (Fr(0), Fr(0)), (Fr(0), Fr(0)), (Fr(0), Fr(0)))
print(f"block-refined bound at the optimal biclique partition: {float(u):.12f} (static 0.045366647, B* 0.043727294)")

old = {n: hashlib.sha256(gzip.decompress(open(f"e5_{n}.codes.gz", "rb").read())).hexdigest() for n in ("global", "focused")}
subprocess.run([sys.executable, "-B", "e5_pipeline.py", "1", "--merged"], check=True)
new = {n: hashlib.sha256(gzip.decompress(open(f"e5_{n}.codes.gz", "rb").read())).hexdigest() for n in ("global", "focused")}
assert old == new, "ledger replay differs"
summary = json.load(open("e5_summary.json"))
assert sum(summary["global"].values()) == 243932 and sum(summary["focused"].values()) == 57765
print("E5 ledgers replayed identically:", summary)
print("== E5 ALL PASS")
