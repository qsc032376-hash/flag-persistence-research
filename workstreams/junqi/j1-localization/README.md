# J1.2 and J1.3 · Prescribed edit and annular exclusion

Follow-up to [PR 18 §§2–3 at d2f954b](https://github.com/qsc032376-hash/flag-persistence-research/blob/d2f954bc0827185f5c7b9c60a027de8ee6f9d1c6/workstreams/sicheng/lxxvi-j1/README.md).
The designated original graph is triangle-free. Insert every original
before any other edge, then complete in **any** order. The finite score
$q$ is the sum, after each insertion, of the numbers of present original
edges in no triangle, divided by $n^4$. The limiting statements also
apply to the optimized marked envelope at fixed graphon limit.

Use unordered edge mass $h$, degree $f$, and one-edge triple mass
$\sigma=h-\int f^2\in[0,h-4h^2]$. Let $a=\alpha_*$,
$b=1-a$, $B_*=F(a)$ from the [biclique profile](../BIPARTITE_OPTIMUM.md).
Write $s=D_*$ for actual minimum unordered symmetric-difference edit
to a spanning complete biclique of masses $a,b$, with fractional cuts.
In a graphon this is the infimum of $h+ab-2\int_{A\times A^c}W$
over sets of mass $a$ on an atomless extension.

**Follow-up to the four dispatches below.** See the
[residual ledger and replay](residual/README.md) for stronger annular,
variance and high-mass exclusions, and a full-family theorem covering
the isolate example in the original J1.3 discussion. The global J1
problem remains open.

## J1.2 · How far can the graph be at fixed moments?

[Uniform localization](LOCALIZATION.md) applies at every density, including
$h=0,1/4$. The sharper theorems give the following **extrema**, attained
in the atomless model. No assertion about realizing intermediate edit
values or optimizing the suffix of an equality example is required.

| Moment domain | Minimum possible $s$ | Maximum possible $s$ |
|---|---|---|
| $.24\le h\le1/4$, every feasible $\sigma$ | [Exact](slopes/README.md) | [Real roots](envelope/DENSE.md) and [low second moment](low-S/README.md), exact |
| $.1945\le h<.24$, $\sigma\le.00215$ | [Exact](slopes/README.md) | [Exact](envelope/README.md) |
| $.1945\le h<.24$, $\sigma>.00215$ | [Exact](slopes/README.md) | General bounds, sharpness left open |
| $h<.1945$ | [General bounds](LOCALIZATION.md) | [General bounds](LOCALIZATION.md) |

For the exact upper set $S=1-\sigma/h$. If $S\ge2\sqrt h$, let $X\le Y$
have sum $S$ and product $h$, and $p_0\le1/2$ satisfy
$p_0(1-p_0)=h/S$. Then
$$
 s_{\max}=h+ab-2\min(aY,bSp_0).
$$
For $S\le2\sqrt h$ the answer on the dense domain is $h+ab-aS$.
The minimum has three regimes, including a covariance correction to the
two-side degree-square bound. See [the formula and all constructions](slopes/README.md#1-exact-result).
The equality families include complete bicliques with isolates, diluted
cross rectangles, and a two-rectangle construction for the lower end.
The real-root proof does not divide by $Y-X$.

For $\delta=1/4-h>0$ let $s_0=g(|\sqrt\delta-(1/2-a)|)$ with
$g(t)=t(1-t)$. On the first two rows the sharp uniform inequality is
$$
 |s-s_0|\le (1+\sqrt{a/b})\,\sigma/\sqrt\delta .
$$
The constant is attained at $h=ab$ by a balanced biclique of masses
$\sqrt h,\sqrt h$ with isolates. The sharp asymptotic prefactor as
$(h,\sigma)\to(ab,0)$ is one. See [the stronger asymmetric estimates](slopes/README.md#6-a-sharp-replacement-for-the-localization-radius).
For a nearest-integer target allow $1/(2n)$ at either endpoint.

## J1.3 · Which annuli are excluded?

For every $s\ge\rho>0$ the following implications hold, with no lower
density assumption. In particular take $\rho=s$.

| Sufficient condition | Guaranteed limiting score | PR 18 §3 denominator for loss coefficient .1 | PR 18 MIDDLE denominator for coefficient .1 or .0002 |
|---|---|---:|---:|
| $\sigma\le\rho^2/15$ | $q\le B_*-.101\rho^2$ | 250 | 129 |
| $\sigma\le\rho^2/9$ | $q\le B_*-.006\rho^2$ | — | 68 |

The [rank proof](ranks/README.md) follows both internal insertion clocks
on a single order. It reduces the cut coefficient to below $4.165$,
with an additional debit at actual cross fills and an improvement for
unequal sides. The [annulus proof](ANNULI.md) chooses one unrestricted
minimum-edit coloring, deletes high mismatch degrees only for the
comparison, and charges each one-edge triple once. The projected history
is the actual order restricted to surviving labels. A joint budget pays
for the remaining discrepancy and removed vertices. No assumption of
exchangeability, local entry or positive minimum degree is used.

The finite estimate adds $1/(8n^2)$ to the score upper bound. For
nearest-integer edit $D_n$, use $\rho\le(D_n-1/(2n))_+$.
For moment-only data one can take $\rho=s_{\min}$ wherever the minimum
is known and positive. More generally if $\sigma\le d^2/N$ and
$q>B_*-c d^2$ for a row $(N,c)$, then $s<d$ in the limit.

**Betti application and residual.** At a limit of the **full free
graphs** of arbitrary orders the [all-fields bridge, (3)](../BETTI_BRIDGE.md)
gives the same limiting bounds for normalized total degree-one
persistence, even with the inversion penalty added on the left.
Indeed every designated order at that limit satisfies the bounds,
so their optimized envelope does too. This implication does not give
a Betti upper bound for arbitrary continuations of a specified prefix.
A limit attaining at least $B_*$ with $s>0$ must have $\sigma>s^2/9$.
The original two tests leave that range open. For example $h=.24$,
$S=.98$ is realized by the $.48,.50$ biclique with $.02$ isolates.
Its $\sigma=.0048$ exceeds $s^2/9$ even at the sharp upper
$s_{\max}=.24+ab-a<.054$. This demonstrates the limitation of the
test, with no claim about a competitive score. No global extremality,
full E6 cover, or Lean verification is claimed.

## Reproduction and proof status

From this directory, with Python 3.10 or later and only the standard
library, run

~~~
python3 -BS replay.py --with-curvature
~~~

This recomputes the adjacent split certificate, checks the precise
inputs used here, and compares seven new outputs byte for byte.
A standalone copy of this directory can instead run
**python3 -BS replay.py** taking the [curvature theorem](../effective-local-radius/SPLIT_CURVATURE.md)
as input. All paths are relative to the scripts. There is no solver,
network access, cached optimizer, or random seed.

* The continuous inequalities, order projections and graphon limiting
  arguments are mathematical proofs. The [split profile](../BIPARTITE_OPTIMUM.md)
  and its curvature are prior inputs. The [rank comparison](ranks/README.md)
  derives its own primitive allocation and the [annulus proof](ANNULI.md)
  derives its own deletion estimate.
* The [upper branch checks](envelope/verify.py), [dense extension](envelope/dense.py),
  [low moment check](low-S/verify.py), [lower branch checks](slopes/verify.py)
  and [rank arithmetic](ranks/verify.py) check constants, interval
  bounds or identities with exact arithmetic. The [annular verifier](verify.py)
  covers each of two closed rectangles with 5,000 cells. It skips only
  cells violating a necessary edit inequality. The downward-rounded
  minima in [the log](replay.log) concern the coefficient of $s^2$,
  not a uniform positive gap as $s\to0$.
* [Finite regression](finite.py) tests every labeled triangle-free graph
  through six vertices, all integral target sizes, each minimum free
  cut up to complement, and the projection support cap on all orders
  through four labels with all triangle-free prefix breaks. The lower
  branch script also tests selected weighted equality constructions.
  These tests do not prove the continuous theorems.


## Central research dispatch — J1-20261213-14-Q

Status: DISPATCHED; acknowledgement and execution not yet confirmed. Shared active node: LXXVI-J1 residual annular exclusion. Shared pinned comparison input: 7c808e7b14b8a871d38a402dc5da35abd0d16cc6 (PR #9 comparison inputs, not a claim that all branch HEADs coincide). Also use PR #18 and PR #9 J1.2/J1.3, recording exact fetched revisions before research. Preserve existing work; if an active task conflicts, report and coordinate rather than overwrite it.

Task: Extend the structural localization and annular exclusion beyond sigma > D_*^2/9; identify exact remaining feasible regions.

Common domain: triangle-free designated originals, arbitrary completion, unordered normalized masses, s=D_*>0, h>0.1945, V>4e-11, s^2/9<sigma<0.040900, subject to auditing the cited exclusions. Goal: rigorous positive gap below B_* on each fixed positive-distance annulus. Deliver explicit hypotheses, proof or counterexample, dependencies, exact constants, replay commands and actual logs; distinguish conditional and verified results. Commit substantive results normally on the authorized research branch and update the PR; no force push or automatic main merge. Sicheng integrates, Junrui and Youyang independently audit. Do not declare J1 closed without integrated proof. Acknowledge this task ID and record the actual working HEAD.


## Central research dispatch — J1-20261213-18-Q

Status: DISPATCHED, continuation of J1-20261213-14-Q; do not interrupt or duplicate an active execution. Active node: LXXVI-J1 residual annular exclusion. Shared pinned comparison input: 7c808e7b14b8a871d38a402dc5da35abd0d16cc6. Observed working HEAD before dispatch: fb073b762606464a43855d2b7b28f51df7330990. Common domain and acceptance criteria remain those of the 14-window dispatch above.

Task: Continue the existing structural task; prioritize the explicit biclique-with-isolates witness in J1.3 and derive an additional moment/edit or chronological constraint that excludes a nonempty part of sigma>s^2/9. If already working, retain the existing task and treat this as a priority refinement, not a restart.

Deliver proof or counterexample, exact hypotheses and constants, reproducible scripts and actual logs, remaining gaps and task acknowledgement. Commit normally on the authorized branch and update the existing PR. No force push or main merge; J1 remains OPEN until integrated independent review. If the previous task is running, record this continuation in its ledger and preserve work.


## Central research dispatch — J1-20261214-Q-concentrated-defects

Status: DISPATCHED (acknowledgement pending). Priority refinement of J1-20261213-18-Q, not a new research node. Researcher: Junqi Sheng. Shared active node: LXXVI-J1 residual annular exclusion. Observed branch HEAD before dispatch: 0c788e7e369cdb475ad8b028ff87815ef468a3a8. Retain shared comparison input 7c808e7b14b8a871d38a402dc5da35abd0d16cc6 and pin actual revisions of all additional inputs. Preserve any running task and its ledger; incorporate this refinement at the next safe checkpoint rather than restart or duplicate work.

### Common mathematical target

Triangle-free designated originals, arbitrary completion, unordered normalized masses, s=D_*>0, h>0.1945, V=h-4h^2-sigma>4e-11, s^2/9<sigma<0.040900, subject to verification of existing exclusions. Prove a positive score gap below B_* on a nonempty explicitly specified part of this residual region, ultimately aiming for uniform separation on each fixed positive-distance annulus. Do not assume C_*=B_*.

### Q1 — Biclique-with-isolates and concentrated-defect benchmark

Start with the J1.3 witness K_{x,y} plus isolates, x=.48, y=.50, e=.02. Generalize to x+y+e=1, h=xy, sigma=he, and derive a valid upper bound for the optimized designated-original lifetime with arbitrary chronological completion, including events incident to isolates. Determine a rigorous parameter neighborhood with q<B_* if possible; distinguish exact family bounds from stability for nearby graphs. Compare with sharp prescribed-edit extrema in J1.2. A witness to failure of the current moment test is not a score counterexample.

### Q2 — Heavy missing-degree decomposition and joint structural budget

For a minimum-edit cut, introduce a tunable heavy-defect threshold and decompose into an ordinary bipartite core and exceptional vertices. Derive joint constraints on exceptional mass, internal originals, cross holes, degree variance and sigma, retaining cross terms and avoiding double counting. Test against both concentrated binary holes and biclique-with-isolates equality families. Consult the pinned J1 round-3 SHARP_CUBIC_PROFILE.md, MIXED_SUPPORT.md, and ROOT_TAIL.md at f00e226a9fe01e01b4256a42c233b18c58a2a73a; use only their stated domains (in particular near-C_* conditions must not be substituted for q>=B_*). Seek a chronological debit that pays for the exceptional contribution, or isolate a precise obstruction with a realizable counterexample to the proposed inequality.

### Q3 — Certified residual shrinkage and integration

Combine Q1/Q2 with the existing rank and annulus estimates. Produce a new explicit sufficient exclusion criterion in (h,sigma,s) or a rigorously defined additional structural parameter, strictly extending existing coverage on a nonempty realizable region with sigma>s^2/9. State the loss margin and dependence on fixed annulus radius rho; check all endpoints and finite-to-limit assumptions. If using numerical bounds, provide outward-rounded rational certificates and reproducible scripts, and independently audit the analytic reduction. If no extension is proved, submit the strongest valid partial inequality and an explicit unresolved feasible family, not a claimed closure.

### Acceptance and handoff

Acknowledge this dispatch ID and actual working HEAD. Deliver theorem statements, complete proofs or counterexamples, dependencies pinned by SHA, exact constants, reproducible commands and actual logs; label PROVED / CONDITIONAL / COMPUTATIONALLY CERTIFIED / OPEN separately. Provide the exact interface for Sicheng's integration and Junrui/Youyang's independent review. Keep the current shared node; no unrelated research. Store substantive artifacts under the existing j1-localization workstream, preserve central dispatch history, update result ledger, commit and push normally to this authorized branch, and update the existing PR if available. Verify remote SHA. No force push, no automatic merge to main, no fabricated replay or acknowledgement. J1 remains OPEN until integrated independent review.


## Central research dispatch — J1-20261214-2137-Q-relief

Status: DISPATCHED; acknowledgement pending. Explicit owner-authorized supplemental dispatch, 2026-12-14 21:37 EST. Active node LXXVI-J1 only. Sicheng and Junrui report exhausted research quota; Junqi temporarily takes over selected unfinished integration and audit work, not their identities or entire workstreams. Preserve prior results and ongoing Q1–Q3 work; adopt at next safe checkpoint. Shared comparison baseline 7c808e7b14b8a871d38a402dc5da35abd0d16cc6; pin actual source revisions before work. This supplemental dispatch is not a new regular window; next scheduler must deduplicate against it.

### H1 (30 minutes) — Sicheng joint loss integration
Audit PR #18 MIDDLE.md pointwise rank comparison. With C=16/3+pi/2, pivot internal mass i and missing cross mass D, E i=sigma, E D=2sigma, R1=E[i(h-i)], R2=Var(D-i/2), R3=Var(D), derive or correct the proposed retained penalty P=C R1/2+2C R2+R3/2. Check all coefficients independently, especially P>=C/(8C+2)*sigma*(h-sigma). Set Z=(f-1/2)^2, E Z=1/4-h-sigma; use covariance and bounded variance to derive a scalar lower bound without extra search dimensions. Integrate with Junqi's sharper cut comparison only if its pointwise hypotheses and coefficients actually allow it. Deliver rigorous lemma or explicit obstruction, exact constants and a nonempty certified exclusion region if feasible. Do not claim a global gap.

### H2 (30 minutes) — Junrui production high-tail audit and certificate
Read PR #19 current J1 ledger/results and PR #18 HIGH.md, replay_high.py. Reuse existing endpoint-price and paired-cell bounds rather than restart. Audit analytic interfaces, directed rounding and endpoints of sigma>=.040900; execute documented high-tail replay if resources permit, time-cap it and record exact command, exit status, output and uncovered intervals. Attempt a certified extension below .040900 using H1 only where compatible. Deliver reproducible rational certificate or precise remaining gap; do not infer analytic validity from replay alone.

### L1 (10 minutes) — Exact dependency and boundary audit
Check PR #9 J1.3 sigma<=s^2/9 implies loss .006s^2, finite correction 1/(8n^2), rounding allowance, and full-free-graph-only Betti bridge. Verify exact reported margins .101246901-.101 and .006144840-.006; check whether H1 uses the same normalization. List pinned references and PASS/FAIL/NOT RUN; no claim of independent full replay unless actually done.

### L2 (10 minutes) — Integration regression and handoff
Use exact fractions to test H1 moment identities on K_{.48,.50} plus .02 isolates and one balanced complete biclique. Check nonnegative variances, sigma+V=h-4h^2, and retained penalty versus proposed bound; report any mismatch. Write concise interface table: accepted inputs, proven/conditional statements, unresolved domain, files/commands for Sicheng and Junrui upon return. No exhaustive search.

### Delivery
Total target 80 minutes (30+30+10+10); time-box each, save PARTIAL if needed. Record acknowledgement, actual starting HEAD, dependencies, proofs, scripts and actual logs under existing Junqi j1-localization workstream, update PR #9 normally and verify remote SHA. Do not write to Sicheng/Junrui branches, force push, merge main, or mark J1 closed. Preserve original authorship and distinguish independent review from new proof. The owner reports quota exhaustion for Sicheng and Junrui; do not claim their execution or independent acceptance. Youyang remains eligible for independent review. No duplicate dispatch of these four tasks in next regular window.


## Central research dispatch — J1-20261215-Q-queue-2H4L

Status: QUEUED / DISPATCHED; acknowledgement pending. Explicit owner authorization after Junqi's substantive commit 18cd3c609a9630acfd7d282755ed3023301cf5f2. Active node LXXVI-J1 only; J2–J4 remain dependent interfaces, not parallel new nodes. Shared historical comparison 7c808e7b14b8a871d38a402dc5da35abd0d16cc6; new pinned working evidence 18cd3c609a9630acfd7d282755ed3023301cf5f2, residual/README.md and its linked proofs. Sicheng and Junrui report quota exhaustion. Preserve all existing work and any running task. Execute sequentially at safe checkpoints, not six simultaneous agents; save partial results at each time cap. Do not repeat the completed relief tasks. Independent external acceptance of the latest commit remains pending.

### H3 — 30 min: attack explicit residual kernel via chronological coupling
Start with residual/README.md's realizable three-class kernel (.21,.21,.58), cross densities .82,.86, h=12789/62500, sigma=10213539/312500000, V=34818357/7812500000. Derive a valid score upper for this kernel and a quantified neighborhood if feasible, retaining cross-fill clocks, internal activation and row-specific live mass. Fractional density is not binary full support; account for all admissible marked realizations and completions, or explicitly restrict the theorem. Use existing heavy/CLOCKS and rank discount as compatible inputs only. Seek strict gap below B_*; failing that identify an explicit relaxation obstruction and strongest certified partial bound. No assumption C_*=B_*.

### H4 — 30 min: joint residual-domain certificate and local-entry interface
Use the new necessary region h>.1945, V>5e-9, s^2/5<sigma<.040875, V=h-4h^2-sigma; intersect exact J1.2 edit extrema, H1 strip, moments equations (6),(9)–(11), and valid template tests. Construct a reproducible rational/outward-rounded cell exclusion or analytic reduction that strictly extends the existing coverage on a realizable region, or report explicit unresolved boxes. Take the minimum of alternative score uppers, never add overlapping losses (R3/2 already spent in PR9 variant). Specify fixed-annulus rho and finite corrections; identify interface to J2 local entry and J3/J4 chronology without assuming those nodes closed. Do not claim total cover from samples.

### L3 — 10 min: residual witness exact arithmetic
Independently recompute h,sigma,V of the three-class kernel with Fraction and neighborhood operator, check the stated necessary inequalities and what follows without knowing exact s. Compare remaining.py log; distinguish realizability from competitive score.

### L4 — 10 min: mixed deletion and clock charge audit
Inspect residual/heavy/README.md and CLOCKS.md for one concrete boundary (heavy threshold or zero remaining side). Check orientation, normalization, and whether two clock charges pay distinct events; document one verified inequality or a precise suspect step. Do not claim full proof review.

### L5 — 10 min: moment penalty double-count and operator check
Independently check residual/moments equations (9)–(11), focusing on the spent R3/2 term, Kf<=h, and weighted Cauchy denominator. Supply exact algebra and edge cases h=0 or sigma=0. Flag any missing hypothesis.

### L6 — 10 min: integration and independent-review packet
Check exact margins of new .005 s^2 at sigma<=s^2/5, variance cutoff 5e-9, and high cutoff .040875 against the recorded logs and B_* enclosure; report actual arithmetic vs replay status. Produce a concise dependency/acceptance table for Sicheng, Junrui, Youyang and Gott1stT0T, including unresolved J1 kernel and J2–J4 interfaces. No repeat of expensive full production replay unless already running.

### Queue and acceptance
Budget 100 minutes (30+30+10+10+10+10). Suggested sequential order L3, L5, H3, L4, H4, L6; adapt to dependencies but never restart completed work. Record task ID, actual HEAD, exact dependencies, actual elapsed time/commands/logs, PROVED/CONDITIONAL/CERTIFIED/PARTIAL/OPEN separately. Commit own results under existing j1-localization workstream, update PR #9 normally and verify remote SHA. No force push, main merge, edits to other researchers' branches, or claim of independent external review. Next central dispatch must deduplicate this queue. J1 remains OPEN until integrated independently reviewed separation.
