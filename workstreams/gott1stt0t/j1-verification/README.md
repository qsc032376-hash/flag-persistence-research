# J1 lightweight verification — @Gott1stT0T

Dispatch ID: J1-20261214-G-lightweight. Status: DISPATCHED; acknowledgment pending.
Shared active node: LXXVI-J1 residual annular exclusion / concentrated missing edges.
Pinned baseline: e42c7c1991f624e577ab46187bb39c457cf90d19. Main structural task: [Junqi's dispatch](https://github.com/qsc032376-hash/flag-persistence-research/blob/e42c7c1991f624e577ab46187bb39c457cf90d19/workstreams/junqi/j1-localization/README.md).

Welcome! Revised microtask scope: **at most 10 minutes per task, including checking and writing the result.** Five tasks, at most 50 minutes total of task work. No installations, new standalone programs, exhaustive searches, or full proof replays required. Use a calculator, a few lines of Python, or hand arithmetic. Stop at 10 minutes and mark PARTIAL if unfinished. This replaces the previous longer task scope, not any submitted results.

## G1 — One exact moment check (5–8 min)
- [ ] For x=12/25, y=1/2, e=1/50, compute h=xy, Q=xy(x+y), sigma=h-Q, V=Q-4h^2. Check sigma+V=h-4h^2 using exact fractions.
- Deliver four numbers and one identity check.

## G2 — One tiny edit check (5–8 min)
- [ ] For K_{2,2} plus one isolate, n=5, k=2, enumerate the ten 2-element subsets or the equivalent count triples. Find minimum edit using 4+6-2[i(2-j)+j(2-i)]. Verify one minimizing cut by counting symmetric-difference edges directly.
- Deliver minimum integer edit and normalized edit (divide by 25).

## G3 — One chronology sanity check (5–10 min)
- [ ] Label K_{2,2} by parts {1,2}, {3,4}, isolate 5. Insert its four originals first. Compare suffix orders (12,34,15,25,35,45) and (15,35,12,34,25,45), where ij denotes edge {i,j}. Count live original edges after each insertion, sum all ten counts (including prefix), divide by 625.
- Deliver two count lists and scores. No optimization or exhaustive permutation search.

## G4 — One concentrated-vs-spread example (5–8 min)
- [ ] Take K_{3,3} with left {1,2,3}, right {4,5,6}. Delete {14,15} in one copy and {14,25} in another. List the two sides' missing-degree vectors and compute sigma=h-Q with h=|E|/36 and Q=sum(deg(v)^2)/216. Explain in one sentence why equal missing mass need not imply equal sigma.
- Deliver two rows of results; no edit enumeration or chronology search.

## G5 — Two exact margin checks (3–5 min)
- [ ] In the pinned Junqi README J1.3 and its replay.log, compare reported lower coefficients 0.101246901 and 0.006144840 against claimed 0.101 and 0.006. Calculate the two positive differences. State that checking these reported margins does not independently verify the certificate or theorem.
- Deliver two differences and one scope sentence.

## Submission
Acknowledge via the assigned GitHub issue or README progress section. Commit only your own workstream files on this branch; preserve the task history and other researchers' files. A single short Markdown results file is sufficient for all five tasks; alternatively post results in Issue #21. Record actual calculations and PASS/FAIL/PARTIAL per task. No separate scripts or PR required for issue-only submissions. If using the branch, push normally and optionally open a PR for review. Do not merge automatically or force-push. The coordinator will review each result before counting it as a contribution. No requirement to run unattended automation.
