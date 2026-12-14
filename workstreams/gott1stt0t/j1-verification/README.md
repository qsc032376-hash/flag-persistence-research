# J1 lightweight verification — @Gott1stT0T

Dispatch ID: J1-20261214-G-lightweight. Status: DISPATCHED; acknowledgment pending.
Shared active node: LXXVI-J1 residual annular exclusion / concentrated missing edges.
Pinned baseline: e42c7c1991f624e577ab46187bb39c457cf90d19. Main structural task: [Junqi's dispatch](https://github.com/qsc032376-hash/flag-persistence-research/blob/e42c7c1991f624e577ab46187bb39c457cf90d19/workstreams/junqi/j1-localization/README.md).

Welcome! These five bounded tasks support Junqi's Q1–Q3 and the team's common node. No need to prove the global conjecture, run long searches, use Lean, or install specialized solvers. Python 3 standard library and short written arguments suffice. Suggested total effort: about 2–4 hours, not a deadline. Work in any order; report partial progress honestly.

## G1 — Exact moments of bicliques with isolates (20–30 min)
- [ ] Derive h=xy, Q=xy(x+y), sigma=xy(1-x-y), V=Q-4h^2 for K_{x,y} plus isolates of mass e=1-x-y.
- Check x=12/25, y=1/2, e=1/50 with fractions.Fraction, and check h, sigma, V against the shared residual inequalities where s is known. Verify sigma+V=h-4h^2.
- Deliver moments.py and a short table of 5 rational examples; no claim that a feasible moment point has competitive score.

## G2 — Prescribed edit for small biclique-plus-isolate graphs (30–45 min)
- [ ] For finite K_{p,q} plus r isolates, n<=10, enumerate all target subsets A of size k (1<=k<=n-1), compute |E(G) symmetric difference E(K_{A,A^c})| directly, and independently compare to minimizing over counts i,j,l in A with i+j+l=k. Cross originals = i(q-j)+j(p-i); edit = pq+k(n-k)-2*cross.
- Check at least 10 (p,q,r,k) instances including isolates, balanced cases, and k=floor(alpha_* n), using the documented alpha_* enclosure. State unordered normalization n^2 and rounding caveat.
- Deliver edit_check.py and replay log; hand off exact cases to Q1/Q2.

## G3 — Tiny chronological lifetime oracle (40–60 min)
- [ ] Implement a direct reference score: original edges first, then suffix; after each insertion count present original edges lying in no triangle. Include the prefix contribution, divide by n^4 only after summing integer counts.
- Exhaust all suffix permutations for selected biclique-with-isolate instances n<=5 and at most 7 suffix edges (e.g. K_{2,2}+one isolate); use a fixed original order (triangle-free so prefix contribution is fixed). Compare best suffix to a fill-cross-holes-first / clique-growing candidate when applicable; record actual maximizing order and score.
- Deliver tiny_oracle.py and results.json. This is a finite regression, not evidence of a global bound; do not equate designated lifetime with Betti persistence.

## G4 — Concentrated versus spread hole examples (30–45 min)
- [ ] Construct two explicit bipartite binary graphs with same n, split, and number of missing cross edges: a concentrated pattern and a spread pattern. Compute row/column missing-degree lists, h, Q, sigma, V, max relative missing degrees, and exact prescribed edit via G2's direct enumeration or an independent small helper. Use n<=10 and at least two pairs of examples.
- Record which patterns satisfy the hypotheses of the two-cap/weighted-support theorems in [SHARP_CUBIC_PROFILE](https://github.com/qsc032376-hash/flag-persistence-research/blob/f00e226a9fe01e01b4256a42c233b18c58a2a73a/phases/persistence_phase76/j1/round-3/support/SHARP_CUBIC_PROFILE.md). Binary holes must not be treated as fractional full support. Small finite examples need not meet the asymptotic caps.
- Deliver hole_examples.py and CSV or Markdown table. No unsupported chronology conclusions.

## G5 — Independent boundary arithmetic and scope audit (20–30 min)
- [ ] Read J1.3 in the pinned baseline; independently check using Fraction that .101246901>.101 and .006144840>.006, and verify the denominator improvement ratios 250/15 and 250/9. Inspect the recorded replay.log; distinguish checking reported numbers from replaying certificates. Optionally run the documented replay with a reasonable time cap after inspecting code, and report actual exit status.
- Write a one-page AUDIT.md listing hypotheses, finite correction 1/(8n^2), target rounding allowance, the distinction between a failed sufficient test and a conjecture counterexample, and any reproducible inconsistencies. Do not claim the whole proof independently verified.

## Submission
Acknowledge via the assigned GitHub issue or README progress section. Commit only your own workstream files on this branch; preserve the task history and other researchers' files. Record Python version, commands, actual output, and PASS/FAIL/NOT RUN per task. Push normally and open a PR for review against the Junqi baseline branch (coordinate with Sicheng if it has advanced). Do not merge automatically or force-push. The coordinator will review each result before counting it as a contribution. No requirement to run unattended automation.
