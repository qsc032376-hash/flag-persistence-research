"""Replay the J1 residual certificates from any working directory."""
import argparse
import json
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent


def compare(folder, log, *commands):
    work = HERE / folder
    got = b""
    for command in commands:
        file, *args = command.split()
        path = (work / file).resolve()
        got += subprocess.check_output([sys.executable, "-BS", path.name, *args],
                                       cwd=path.parent)
    if got != (work / log).read_bytes():
        raise SystemExit(f"FAIL {folder}/{log}: fresh output differs")
    print(f"PASS {folder}/{log}", flush=True)


def main():
    if not __debug__:
        raise SystemExit("assertions required")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--high", action="store_true",
                        help="also replay the extended C++ high tail")
    parser.add_argument("--variance", action="store_true",
                        help="also replay the variance horizon and C++ clocks")
    parser.add_argument("--production", action="store_true",
                        help="also replay the two upstream Git revisions")
    args = parser.parse_args()
    compare("boundaries", "upstream.log", "../../replay.py --with-curvature")
    split = json.loads((HERE.parents[1] / "effective-local-radius" /
                        "curvature_certificate.json").read_text())
    a, b = map(F, split["alpha_star"])
    lo, hi = map(F, split["B_star"])
    assert F(".43258404247009") <= a <= b <= F(".43258404247010")
    assert F(".0437272942214410") < lo <= hi < F(".04372729422145")
    band = split["split_bands"]["whole_smaller_side"]
    assert F(band["sharp_quadratic_gap"][0]) >= F(".2116")
    print("PASS benchmark and split enclosures", flush=True)
    for folder in ("boundaries", "moments", "isolates"):
        compare(folder, "replay.log", "verify.py")
    compare("isolates", "benchmark.log", "benchmark.py")
    compare("heavy", "replay.log", "verify.py", "examples.py")
    compare(".", "remaining.log", "remaining.py")
    if args.variance:
        compare("variance", "replay.log", "verify.py")
    if args.high:
        compare("high", "replay.log", "verify.py")
    if args.production:
        compare("high", "production.log", "production.py")


if __name__ == "__main__":
    main()
