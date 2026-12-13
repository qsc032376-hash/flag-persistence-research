# Junrui — J1 residual-strip audit

## Latest continuation: finite graph snapshot premises

Status **PARTIAL**; task **J1-20261213-14-R**; node **LXXVI-J1**.
Actual working HEAD: `1b88686ad859594f29a0fd327ac13d7a225141a5`.
[FINITE_SNAPSHOT.md](FINITE_SNAPSHOT.md) independently proves the finite
variance identity, diagonal-inclusive omission covers, covariance bounds,
and paired endpoint inequality for arbitrary supergraphs and uniform
live-edge thinning. This discharges graph snapshot premises assumed by
the earlier rounding audit, with no change to the annular cutoff.

Actual replay: `python -BS workstreams/junrui/v2/f3259de3fbd3ba5fd009/finite_snapshot.py`,
exit 0; see [finite_snapshot.log](finite_snapshot.log). All 43,833 nested
snapshots of 438 triangle-free labeled originals through five vertices
passed, including 1,543 zero-variance snapshots and 131,499 thinning checks.
The note distinguishes its finite-degree paired regression from the
continuum proof and records the corrected development error.

Sicheng receives the finite snapshot proof; Junqi's N=44/5 annular
interface is unchanged; Youyang still needs the full-free-graph transfer.
All three pinned revisions were inspected via git show; exact paths and
SHAs are in the note. Static comparison and production high-tail loss
remain dependencies. Full residual annular separation remains OPEN.
No ledger, scheduling or publication action was taken. Historical
continuations below are preserved.

## Previous continuation: snapshot rejection and machine ranges

Status **PARTIAL**, task **J1-20261213-14-R**, node **LXXVI-J1**.
Actual working HEAD: `b49f0326d89326d8d42ee404da23d99c88223a27`.
New evidence is in [SNAPSHOT_ROUNDING.md](SNAPSHOT_ROUNDING.md):
an analytical audit of the rounded covariance rejection, the thinning
argument that makes bisection safe without predicate monotonicity, and
conservative integer bounds for the inspected high.cpp. These supplement
the earlier price proof; no completed strip result was recomputed.

Actual replay (exit 0):

```
python -BS workstreams/junrui/v2/f3259de3fbd3ba5fd009/snapshot_audit.py
```

See [snapshot_audit.log](snapshot_audit.log): 2,380 exact root checks,
including 611 zero-variance cases; all printed signed 64/128-bit bounds
pass. This is not a C++ sanitizer run or a production uniform-loss replay.
The arithmetic implications are **PROVED**; regression checks are
**COMPUTATIONALLY CERTIFIED**; graph exclusions remain **CONDITIONAL**
on the stated upstream inputs. The general residual annulus stays OPEN.

Re-reviewed at actual commits using git show: Sicheng
`994566d1b464eaa609271013f488902e7e8933c7` (HIGH.md, high.cpp), Junqi
`fb073b762606464a43855d2b7b28f51df7330990` (ANNULI.md), Youyang
`8062abac0d911696285a2959bd60bb2aff13e2d5` (BETTI_LOCAL_ENTRY.md).
Sicheng receives the implementation audit; Junqi's N=44/5 interface is
unchanged; Youyang still needs the full-free-graph transfer. The precise
hypotheses, dependencies and remaining gaps are in the new note.
No supported C++ compiler was found on PATH. The production high-tail
loss remains independently unverified; next work should replay it in a
supported environment and address the residual chronological inequality.
The controller retains ACK, ledger and publication. No node was closed.

Task: **J1-20261213-14-R**. Active node: **LXXVI-J1**, still OPEN.
Status: **PARTIAL**. Research scope only; the local controller owns ACK,
ledger, scheduling, commits, push and PR publication. No ledger was edited.
Working HEAD actually observed: `6ca260558f19d162fb10dbc6766046b10850fdae`.
The supplied ACK HEAD `e906427816f71fe37a855254acb8f8517d88c810`
is historical, not the HEAD observed during this audit.
Baseline comparison input: `7c808e7b14b8a871d38a402dc5da35abd0d16cc6`;
it was not substituted for the three actual reviewed team revisions below.

## New result and its scope

**COMPUTATIONALLY CERTIFIED scalar theorem.** The closed-cell coefficient
in Junqi's ANNULI equation (5), with denominator **N = 44/5**, is greater
than **7/10000**, on the full rectangle
`0 <= s <= 1/4, 0 <= p <= 1/2`, excluding only cells violating the
necessary edit constraint. The 5,000-cell minimum is exactly

```
3051843759927837036978737179204913018589025 /
4140333655526346294627843009749950404468611646
```

Its downward rounding to multiples of 10^-9 is 0.000737100.
This is a fresh certificate beyond the published N=9 cutoff, not a
republication of that cutoff. The moment allowance increases by 45/44.

**CONDITIONAL graph consequence (upstream analytical inputs specified
below).** For a triangle-free designated original graph, any completion,
unordered normalized masses, and prescribed fractional edit `s=D_*`,

    sigma <= 5 s^2/44  implies  q <= B_* - 7 s^2/10000.

The statement is limiting; for the finite post-insertion score add
`1/(8 n^2)` to the right. For nearest-integer target edit D_n use
`s=(D_n-1/(2n))_+` in the hypothesis and gap. In particular, on every fixed
annulus `D_* >= rho > 0`, the newly covered portion

    D_*^2/9 < sigma <= 5 D_*^2/44

has uniform limiting gap at least `7 rho^2/10000`. There is no restriction
on h or V for this implication, so it applies to the assigned residual
domain. No assertion is made that every numerical point in this strip
is graph-realizable. No full-annulus separation or C*=B* claim is made.

## Proof of the certificate-to-theorem implication

Here a=alpha_*, b=1-a, and F is the optimal biclique profile. Use the
fixed minimum-discrepancy coloring and the auxiliary deletion procedure
of ANNULI, without modifying the given chronological completion. Let E
be unrestricted cut discrepancy, e deleted mass, c=1-e, D retained
discrepancy in whole-space units, and p the smaller core-side fraction.
For a threshold K let X=D+Ke. The needed inputs are

1. E <= 3 sigma, X <= E, and maximum initial mismatch degree <= 1/2.
2. If K+2E/K <= 1/2, then
   `sigma >= (1-K-2X/K)X`.
3. With t=|p-a| and g(t)=t(1-t),
   `s <= g(t)+D+(1-p)e`.
4. Writing J(p)=4.165(1-2p(1-p))-p(1-p)-1.27(1-2p),
   `B_*-q+1/(8n^2) >= c^4(B_*-F(p))-(J(p)+D)D-.15843e`.
   Drop the finite correction in the limit.

These are the analytical premises from ANNULI §§1–2, ranks (1),(1a),
and LOCALIZATION. They retain a single history and a single shared
discrepancy budget. They are not proved merely by this scalar replay.

For each closed s interval [l,u] of width 1/200 choose, independently
of the core split,

    d=u^2/N, K=max(.09+u/5,.85u), A0=1-K-6d/K,
    A(j+1)=1-K-2d/(K A(j)), A=A4, Z=d/A.

The replay certifies `A0 >= 8781/14960 > 1/2`; hence the threshold
condition holds even at the upper endpoints. Starting from X<=3d,
premise 2 gives `sigma>=A0 X`. Iteration gives `sigma>=A X`, and thus
`D+Ke<=sigma/A<=Z`. All A values stay positive and increase. Moreover
`c>=1-Z/K>=2645933462803729/2780483565908229>0`, so normalization of
the core is legitimate, including all boundary cells.

Let [x,y] be a closed core-split interval of width 1/200. Put

    L=.432584, U=.432585,
    t0=max(0,L-y,x-U), t1=max(U-x,y-L).

Discard only when `l>g(t1)+max(1,(1-x)/K)Z`. This strict inequality
and premise 3 ensure that no feasible face is discarded. The curvature
input gives `B_*-F(p)>=r g(t)^2`, where

    r0=.23367 if y<=L, else .23489-.345 t1,
    r=max(.23489,r0/(1-t0)^2).

For a cell straddling a, t0=0 and the first alternative .23489 suffices.
Else concavity of the gap quotient gives the indicated endpoint chord.
J is convex, so its maximum on the cell is at an endpoint.

Set Y=D+(1-p)e. From `s<=g(t)+Y` follows
`g(t)^2>=s^2-2sY`, also when its right side is negative. Multiplying
by c^4 and using `c^4>=1-4e` on the positive s^2 term, `c^4<=1` on
the negative term, premise 4 gives

    B_*-q+1/(8n^2)
      >= r s^2 - [J(p)+D+2sr]D
                 - [.15843+2sr(1-p)+4s^2r]e.

The maximum price per unit of the *single* budget D+Ke is bounded by

    P=max(max(J(x),J(y))+Z+2ur,
          (.15843+2ur(1-x)+4u^2r)/K).

Consequently the loss is at least `s^2 [r-P/(N A)]` when
`sigma<=s^2/N`. Every retained cell has this bracket >7/10000 by exact
rational comparison. This proves the stated consequence of the inputs.

There is no division by s: the s=0 and p=0,1/2 endpoints are covered.
For limiting hypotheses holding only at equality, take subsequential
limits of the finite cut/deletion parameters and choose K from the
limiting s cell. The strict threshold slack and positive core bound
permit passage to the same closed inequalities. No eventual finite
inequality sigma_n<=s_n^2/N is assumed in this limiting argument.

## Boundary and upstream audit

* Junqi's published `sigma<=s^2/9` includes equality. The independent
  N=9 replay here reproduces the published floor 0.006144840, including
  weakest cell indices (13,99). This is a regression check, not a new
  mathematical result.
* The deletion formula before its final simplification exceeds
  `(1-K-2X/K)X` by exactly `2eD+Ke^2`, which is nonnegative. Triples
  involving deletions must be charged to their **first** deleted vertex;
  separately charging two endpoints would invalidate this argument.
* The deleted-label cost uses the four-label comparison bound, not a
  general Betti bound. The finite count is
  `T(v)=2 binom(v,4)+binom(v,3)+binom(v,2)`.
  The forward difference of `v^4-12T(v)` is `12v^2-10v+1>=1`
  for integer v>=0. Its sign gives the needed direction of the
  repeated-label correction.
* Sicheng's HIGH cutoff includes `liminf sigma>=.040900`, through
  the relaxed eventual input `.040899`. Using its displayed rational
  upper and the restricted benchmark lower .0437272942214410, the
  exact final margin is `20310345354949/339000000000000000000`,
  greater than `59/10^9`. This final subtraction was replayed; the
  7000-cell high-tail computation and its 120,060,000 interval audit
  were **not** independently replayed in this execution.
* Sicheng's VARIANCE includes `limsup V<=4e-11`. Its stated upper
  .043723 is below the benchmark lower by more than 4e-6, as checked
  here. The trimming and pentagon/table numerical inputs remain
  upstream dependencies, not newly certified results.
* Assuming those exclusions, the residual for a benchmark-reaching
  positive-distance limit can now be narrowed to
  `h>.1945, V=h-4h^2-sigma>4e-11, 5s^2/44<sigma<.040900`.
  Equality at the new lower cutoff is excluded. This set remains OPEN.
  Under these assumptions the union of the excluded regions on
  `s>=rho>0` has gap at least `min(7rho^2/10000,59/10^9)`.

## Exact team interfaces and dependencies

All the following were inspected via **git show at the full SHA**;
branch labels and PR descriptions were not treated as proof evidence.

* **Junqi**, `fb073b762606464a43855d2b7b28f51df7330990`:
  `workstreams/junqi/j1-localization/{README.md,ANNULI.md,LOCALIZATION.md,verify.py}`,
  `j1-localization/ranks/README.md`, and
  `effective-local-radius/SPLIT_CURVATURE.md`.
  Input interface: the four premises and curvature bounds above.
  Output interface: substitute N=44/5 into the same deletion/rank
  framework; the certificate needs no new rank estimate or local radius.
  Junqi can continue improving the analytic prices or residual structure.
* **Sicheng**, `994566d1b464eaa609271013f488902e7e8933c7`:
  `workstreams/sicheng/lxxvi-j1/{README.md,MIDDLE.md,VARIANCE.md,HIGH.md}`.
  Input interface: separate low-density, variance, and high-sigma
  exclusions. Output interface: replace only the lower residual sigma
  cutoff with 5s^2/44, retaining their exact hypotheses. Integrating
  their certificates remains Sicheng's role. The new graph consequence
  itself does not require the PR18 exclusions.
* **Youyang**, `8062abac0d911696285a2959bd60bb2aff13e2d5`:
  `workstreams/youyang/adaptive-defect-structure/{RESULTS.md,BETTI_LOCAL_ENTRY.md}`.
  The latter's J3.4 interface may replace its moment condition with
  `sigma<=5d^2/44` and require `epsilon<7d^2/10000`, provided its
  full-free-graph transfer input is retained. This is a conditional
  interface, not a newly audited Betti-transfer proof. Do not apply it
  to an arbitrary chosen initial prefix. The old denominators and tail
  cutoff in J3's residual are superseded only after integrating the
  newer exclusions. Youyang's cap-free arbitrary-chronology comparison
  remains open; none is assumed here.

## Actual replay evidence

From the repository root, Python standard library only:

```
python -BS workstreams/junrui/v2/f3259de3fbd3ba5fd009/verify.py --N 44/5 --target 0.0007
python -BS workstreams/junrui/v2/f3259de3fbd3ba5fd009/verify.py --N 9 --target 0.006
python -BS workstreams/junrui/v2/f3259de3fbd3ba5fd009/verify.py --N 44/5 --scale 400 --target 0.0007
```

All exited 0. Actual stdout is preserved in `replay.log`. The first
cover retained 3144 and discarded 1856 closed cells. The N=9 regression
retained 3137 and discarded 1863. The finer 20,000-cell check retained
12400 and discarded 7600; its coefficient floor is .002519886, stronger
than the advertised coefficient. The theorem conservatively uses the
coarse certificate, and does not depend on interpreting a floating value.
All comparisons use Fraction; there is no optimization solver, external
repository execution, secret access, or network operation.

This independently implemented scalar verifier follows the published
equation (5); agreement is not an independent derivation of that equation
or a formalization of the graph lemmas. No Lean verification is claimed.

## Remaining gaps and subsequent directions

The general high-variance region `sigma>5s^2/44` still has no uniform
annular gap here. No counterexample to the conjecture was obtained.
Further mesh tuning alone is not a solution of that region. The useful
next mathematical step is to retain additional joint information on
deleted vertices and core discrepancy, or combine the residual with
a chronology-sensitive structural inequality. The upstream analytical
rank, curvature, and projection inputs need continued independent
review; the large high-tail and regular-neighborhood certificates need
independent full replay before labeling their exclusions verified here.

Git publication metadata belongs to the controller. This execution
created research files only in this output folder and did not commit,
push, change a PR, or mark the shared node closed.

## Resumed audit: independent high-tail arithmetic

Observed working HEAD on resumption:
`e1fc222c7f9836e55bc1b230251f9540eaa711c4`. Status remains **PARTIAL**.
Re-read with `git show` Junqi's ANNULI.md at
`fb073b762606464a43855d2b7b28f51df7330990`, Sicheng's HIGH.md,
high.cpp, check_pairs.cpp and replay_high.py at
`994566d1b464eaa609271013f488902e7e8933c7`, and Youyang's
BETTI_LOCAL_ENTRY.md at `8062abac0d911696285a2959bd60bb2aff13e2d5`.
No upstream code was executed. The earlier strip result was preserved.

New replay, from the repository root:

```
python -BS workstreams/junrui/v2/f3259de3fbd3ba5fd009/high_audit.py
```

Actual successful stdout is saved in `high_audit.log`; exit code 0.
The independently written integer/Fraction implementation verifies:

* All 7,000 static time intervals: strict monotonicity of T and E,
  downward rounding of each integration width and right-endpoint E,
  and upward rounding of the omission mass. It does not test the
  density/time rejection decisions that determine the uniform loss.
* The complete 500-cell small-density cap integral and a rational
  Machin upper enclosure for pi. Its loss is at least
  `1654104537/10^12` (downward rounding). Its benchmark gap is at least
  `4370735/10^12`, hence strictly greater than `4/10^6`.
* 719,640 endpoint quadratic inequalities over all 30 dual parameter
  choices and all 2,000 omission bins, using the first, middle and last
  available x interval in each bin, both orientations, and both
  endpoints. This is explicitly a subset of the full paired table.
  Each individual check proves nonnegativity on the entire permitted
  degree interval by exact quadratic minimization, not degree sampling.

**Conditional theorem.** Assuming the static comparison and its limiting
integration interface stated in Sicheng's HIGH.md, every triangle-free
designated-prefix sequence with limiting original density at most
`389/2000` and arbitrary completions has
`limsup q < B_* - 4/10^6`. Indeed the static cap loss decreases with h,
so the h=389/2000 right-endpoint sum bounds every smaller h. The
remaining integral beyond u=2 is discarded with nonnegative loss.
This independently verifies numerical inputs to an existing exclusion;
it is not a new expansion of the residual domain or a new static theorem.

For each endpoint price y the code proves, in the integer-scaled degree
variable d, `w*d^2-(2*w*c+100*y)*d+C >= 0` on `0<=d<=S-x`,
where `C=w*c^2+100*(x-z+price)*S`. If its vertex is beyond the right
endpoint, it checks that endpoint; otherwise it checks the discriminant.
The coefficients have nonnegative b and C, covering d=0 as well.
This independently checks the rounding direction of sampled A values.
It does not certify the minimum K over unsampled x intervals.

An initial development assertion requested a gap greater than
`547/10^8` and failed. That value belongs to a different cited
low-density certificate and was not established by this 500-cell cap.
The final checker instead asserts the supported bound `4/10^6`.
This failed test is not a counterexample to any upstream theorem.

**Team interface.** Sicheng can use this as an independent replay of
the small-h cap and all time-grid rounding, plus a partial check of A.
The uniform high-sigma loss `1649793714680991/10^18` remains an upstream
dependency: neither its complete density/time loop nor the 120,060,000
oriented-interval checker was replayed. Junqi's N=44/5 interface is
unchanged. Youyang may retain the existing full-free-graph transfer
interface; this audit does not verify that transfer.

No C++ compiler named c++, g++, or clang++ was found on PATH, preventing
the published C++ replay in this environment as currently configured.
The exact Python checks need only the standard library. No Lean claim,
global residual separation, node closure, ledger update, or publication
is made. Next: replay the complete high-tail certificate in a supported
compiler environment and strengthen the unresolved high-variance
chronological inequalities, rather than repeat the completed strip.

## Resumed audit: universal price rounding

Working HEAD observed: `160b7983cab928ed66b492cf6109c0a2679fedaa`.
Status remains **PARTIAL**, active node **LXXVI-J1**. The new
[price-rounding proof](PRICE_ROUNDING.md) proves validity of the exact
integer endpoint formula for every positive integer scale and weight,
nonnegative center and price, and `0<=z<=x<S`. It covers perfect-square
roots, zero radicands, the cap/interior boundary, zero prices, and the
difference between Python floor division and C++ signed truncation.
Its paired-cell theorem covers the full continuum, including x=1/2,
and proves the residual-charge test analytically for every production
table interval, conditional on computing the table as specified.

This is **PROVED** scalar arithmetic and interval coverage, with exact
regression checks classified **COMPUTATIONALLY CERTIFIED**. It adds no
new graph exclusion or improved constant. It supersedes the sampling
limitation for validity of the endpoint formula, but does not establish
the actual production uniform-loss value or machine overflow safety.
No full high-tail executable replay is claimed.

Actual command (exit 0):

```
python -BS workstreams/junrui/v2/f3259de3fbd3ba5fd009/price_rounding.py
```

Actual stdout is saved in `price_rounding.log`: 51,870 endpoint cases
(45,245 cap and 6,625 interior, including 1,634 zero prices), plus
1,680 oriented intervals from complete paired tables at three smaller
scales. Every check minimizes a quadratic on the whole real degree
interval with exact rational arithmetic. No upstream code was executed.
The original strip and low-density artifacts were left unchanged.

Re-inspected via git show: Sicheng's HIGH.md/high.cpp/check_pairs.cpp at
`994566d1b464eaa609271013f488902e7e8933c7`, Junqi's ANNULI.md at
`fb073b762606464a43855d2b7b28f51df7330990`, and Youyang's
BETTI_LOCAL_ENTRY.md at `8062abac0d911696285a2959bd60bb2aff13e2d5`.
Precise interfaces and hypotheses are in PRICE_ROUNDING.md. Sicheng
receives an all-parameter endpoint proof; Junqi's N=44/5 annular
interface and Youyang's full-free-graph transfer requirement are
unchanged. The static graph comparison, uniform high-tail integration,
and transfer remain upstream dependencies. The high-variance residual
has no full annular separation here. No counterexample was obtained.

Next work: independent production loss replay, then additional joint
chronological bounds in the remaining residual. Controller retains all
ACK, ledger, Git publication and PR work. No node closure or Lean claim.
