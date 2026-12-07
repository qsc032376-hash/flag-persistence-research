"""Emit an exact finite rank LP or verify a rational upper dual. Standard library."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from verify_ordered import columns, lp_system


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bins", type=int)
    parser.add_argument("vertices", type=int)
    parser.add_argument("density", type=Fraction, help="oriented original edge probability")
    parser.add_argument("--one-edge", type=Fraction,
                        help="prescribe the probability z of a one-edge triple, adding (H1)")
    parser.add_argument("--dual", type=Path,
                        help="verify a JSON list of equality-row multipliers or an object with key dual")
    args = parser.parse_args()
    m, k, tau, z = args.bins, args.vertices, args.density, args.one_edge
    if m < 1 or k < 4 or not 0 <= tau <= Fraction(1, 2):
        parser.error("require m >= 1, k >= 4 and 0 <= density <= 1/2")
    if z is not None and (k < 6 or not 0 <= z <= 1):
        parser.error("triple moments require k >= 6 and 0 <= z <= 1")
    states = columns(m, k, track_defect=z is not None)
    cols, rhs, obj = lp_system(m, k, tau, states, one_edge_frequency=z)
    if args.dual is None:
        print(json.dumps({"problem": "maximize objective times x with columns times x = rhs, x >= 0",
                          "bins": m, "vertices": k, "density": str(tau),
                          "one_edge": None if z is None else str(z),
                          "columns": [list(map(str, row)) for row in cols],
                          "rhs": list(map(str, rhs)), "objective": list(map(str, obj))}))
        return
    data = json.loads(args.dual.read_text())
    dual = list(map(Fraction, data["dual"] if isinstance(data, dict) else data))
    if len(dual) != len(rhs):
        raise ValueError("wrong number of multipliers for this LP")
    for idx, (row, value) in enumerate(zip(cols, obj)):
        if sum(y * a for y, a in zip(dual, row)) < value:
            raise ValueError(f"dual inequality fails on column {idx}")
    upper = sum(y * b for y, b in zip(dual, rhs))
    if isinstance(data, dict) and "primal" in data:
        active = {int(i): Fraction(x) for i, x in data["primal"].items()}
        if any(i < 0 or i >= len(cols) or x < 0 for i, x in active.items()):
            raise ValueError("invalid primal column or probability")
        totals = [sum(x * cols[i][j] for i, x in active.items()) for j in range(len(rhs))]
        score = sum(x * obj[i] for i, x in active.items())
        if totals != rhs or score != upper or score != Fraction(data["value"]):
            raise ValueError("primal feasibility or matching objective failed")
        print(f"matching primal on {len(active)} columns")
    print(f"columns={len(cols)}, labeled_colorings={sum(states.values())}, upper={upper}")


if __name__ == "__main__":
    main()
