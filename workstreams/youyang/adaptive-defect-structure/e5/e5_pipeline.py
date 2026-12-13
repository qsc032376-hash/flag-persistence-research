"""E5 pipeline over the PR #9 residual ledgers.  Codes for every originally unresolved box:
  'S'  score-certified: all graphs in the box have h <= H0 so q < B*
  's'  remainder (h >= H0) rejected by PR #9 rules / coupled Mantel rules
  'r'  every child of a one-level bisection rejected
  'O'  contains the exact optimal biclique K_{a*,1-a*} (with some partition): no strict exclusion possible
  'R'  contains an exactly verified realizable blow-up witness with h >= H0 (global) / in the window (focused)
  '?'  still unresolved
Soundness assertions: no witness may lie in a box coded S/s/r, nor in a box PR #9 rejected."""
import json, gzip, sys
from collections import Counter
from fractions import Fraction as Fr
from e5common import load, cell, N, H0
from rules import reject, refine_reject
from witness import params
from locate import boxes_containing
import optimal_biclique

def witnesses(name, files):
    out = {}
    for f in files:
        for v in json.load(open(f))["seen"].values():
            w = [Fr(z) for z in v["w"]]; part = [[Fr(z) for z in r] for r in v["part"]]
            p = params(v["adj"], w, part)
            if name == "global" and p["h"] < H0: continue
            for b in boxes_containing(p, name == "focused"):
                out.setdefault(b, v)
    return out

def run(name, files, depth):
    codes, ax, keys, shape = load(name)
    W = witnesses(name, files)
    O = optimal_biclique.boxes(name)
    for b in list(W) + list(O):
        assert codes[b] == '?', ("witness in a PR #9 rejected box", name, b, codes[b])
    out = bytearray(codes.encode()); cnt = Counter()
    for i, c in enumerate(codes):
        if c != '?': continue
        box = cell(i, ax, keys, shape)
        r = reject(box)
        if r == 'S': new = 'S'
        elif r: new = 's'
        elif depth and refine_reject(box, depth): new = 'r'
        elif i in O: new = 'O'
        elif i in W: new = 'R'
        else: new = '?'
        if new in "Ssr":
            assert i not in W and i not in O, ("soundness: realizable point in an excluded box", name, i, new)
        out[i] = ord(new); cnt[new] += 1
    return bytes(out), cnt, W

if __name__ == "__main__":
    depth = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 1
    import glob
    summary = {}
    for name in ("global", "focused"):
        files = sorted(glob.glob(f"wit_{name}_*.json")) if "--merged" not in sys.argv else []
        if "--merged" in sys.argv:
            merged = json.loads(gzip.decompress(open(f"e5_witnesses_{name}.json.gz", "rb").read()))
            json.dump(dict(seen=merged), open(f"_merged_{name}.json", "w")); files = [f"_merged_{name}.json"]
        codes, cnt, W = run(name, files, depth)
        cur = codes.decode()
        keep = {str(b): v for b, v in W.items() if cur[b] == 'R'}
        open(f"e5_witnesses_{name}.json.gz", "wb").write(gzip.compress(json.dumps(keep, sort_keys=True).encode(), mtime=0))
        open(f"e5_{name}.codes.gz", "wb").write(gzip.compress(codes, mtime=0))
        summary[name] = dict(sorted(cnt.items())); print(name, summary[name])
    json.dump(summary, open("e5_summary.json", "w"), indent=1)
