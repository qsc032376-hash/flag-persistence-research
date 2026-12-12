# LXXIII-F: uniform scoring for arbitrary interleavings

All results here concern **designated-prefix lifetime**, not actual Betti
persistence. They do not settle the unrestricted asymptotic conjecture.

- [Window envelope](theorems/window-envelope.md): no bound on witnesses; exact
  graph-state DP with an additive error uniform in the interleaving, and a
  sampling/lifting estimate after normalization.
- [Exact reverse cover](theorems/reverse-cover-and-hardness.md): an alternative
  exact formulation and the hardness boundary for a prescribed next window.
- [Growing connected twin family](theorems/twin-family.md): exact fixed-prefix
  value for every n >= 5. See also the [analytic cross-check](theorems/analytic-crosscheck.md)
  and [induction](theorems/induction.md).
- [Anytime certificates](anytime/README.md): feasible orders and independently
  replayable upper bounds. The nine-vertex example tightens [181, 182] to
  [181, 181]; the ten-vertex example certifies [262, 262].
- [Six-vertex overlap replay](overlap/README.md): local coverage relaxation
  tested against all 8! suffix orders; this is **not** the historical eight-clock grid.

Replay from this directory with Python 3.10+ (without `-O`):

```sh
python3 -B certificates/verify_family.py
python3 -B certificates/verify_reverse_cover.py
python3 -B certificates/rank8.py
python3 -B certificates/check_twins.py
python3 -B anytime/anytime.py --verify anytime/certificate9-20.json
python3 -B anytime/anytime.py --verify anytime/certificate9-200.json
python3 -B anytime/anytime.py --verify anytime/certificate10.json
python3 -B anytime/regression.py
python3 -B overlap/replay.py
```

The regression compares certificates against a full insertion-subset DP on
436 labeled triangle-free prefixes on three through five vertices. The legacy
grid (`T=240, J=64, S=10^6`) is not reproduced: its original parameter box,
transition/reward rules, and pruning certificate are unavailable here.
