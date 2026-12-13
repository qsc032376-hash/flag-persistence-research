# J2 · Two passes for the local rigidity radius

**Result in the marked limit model of [LXXIII-D](../../persistence_phase73/lxxiii-d/local-proof.md).**
For a triangle-free designated prefix and any admissible chronology let
$s=D_*$ denote unordered edit to the prescribed optimal split. Then
$q\le B_*-c s^2$ with either row below, including the endpoint.

| sufficient radius | $c$ | fine scale $r$ | cut radius $w$ |
|---|---|---|---|
| $10^{-193}$ | .1597 | $10^{-46}$ | $2\cdot10^{-16}$ |
| $10^{-257}$ | .1598167563 | $10^{-62}$ | $2\cdot10^{-24}$ |

These are sufficient radii. Optimality of the radius, global separation,
and the unrestricted finite Betti optimum are open here. The finite
[lift correction](../../persistence_phase73/lxxiii-d/finite-transfer.md)
still applies at fractional edit inside either radius.

Run `python -B verify.py` for [exact scalar checks](verification.log).
They do not formalize the analytic arguments.

## Dependencies and losses audited

Use the definitions and intermediate proofs in
[Junqi's audit §§1–4](https://github.com/qsc032376-hash/flag-persistence-research/blob/493f3c09b895a5b62d545f48b1582b6080b1e2f4/workstreams/junqi/PR9_AUDIT.md)
and [PR #9 notes](https://github.com/qsc032376-hash/flag-persistence-research/tree/a8a9e86855b1ac9dbb28fabc0ff59a4345a64297/workstreams/junqi/effective-local-radius).
We reuse the marked expansion, pooling, curvature, ideal-star lemma,
one-root integration by parts and two-root cut inequality. We recheck
the size-dependent steps below without invoking a final small-radius
theorem beyond its domain.

* The $10^{-54}$ reabsorption cap in LXXIII-D costs its inverse square
  in the two-root comparison. A symmetric degree argument allows $10^{-6}$.
* Global projection spends the positive live error on the entire clock
  to bound a short episode of simultaneous advances. Local charging
  replaces the old $H^{1/12}$ scale by $H^{1/6}$ on the first pass.
* Only the first pass needs the crude ordinary deficit $R=O(H)$.
  Reserving part of its negative coefficient gives $R=O(H^2)$.
  Using current missing mass on the second pass permits $r$ of order
  $H^{1/4}$ at the certified scales. The final optimization releases
  this reserve.

## 1. Reduction and symmetric caps

Write $s_0$ for the chosen **table radius**, $H=10s_0/\tau$,
$\tau=10^{-6}$, $\epsilon=2\tau$. For $0<s\le s_0$ take an initial
prescribed cut costing at most $2s$. Apply the construction in
EFFECTIVE_EDIT (1)–(3). Indeed marked mass is at most
$4s/\tau\le\tau/8$, both unmarked parts exceed .4 and the forbidden
rectangle has area at least $(.4-\tau)^2>2s$. Residual mass and switched
mass cost at least $\tau$ and .4 per vertex respectively. Thus, in
ordinary mass units, the exceptional mass $t\le32s/(15\tau)$, ordinary
missing area $D\le8s$, both maximum missing degrees are at most
$(\tau+4s/\tau)/(1-2s/\tau)<\epsilon$, and residual roots miss
at least $\tau$ on each side. For ordinary split $a,b=1-a$ set
$p_0=a/(1+t)$, $h=|p_0-\alpha_*|$, $m=a-\mathbb E d_A$,
$N=D+tm$, $N'=N/(1+t)^2$. We have $a,p_0\in[.432,.433]$,
$h,|a-\alpha_*|,D+t\le H$, $m\ge\tau$ (take $m=a$ at $t=0$).
The comparison cut gives $s\le h+5N'/2$ by $ad_B\le D+b(a-d_A)$.

Let $V=(1+t)^4q$, $G=(1+t)^4 F(p_0)$ and
$R=F(a)-D^2/2-P_0$ for the ordinary score $P_0$. As in LXXIII-D
we may test $V\ge G-8N^2$ (justification below). The expansion gives
$R\le t/2+3t^2/4+t^3/3+3t^4/32+8N^2$, hence $D+R\le H$.

### Rechecking the ordinary trim

Use radial coordinates $x,y$, widths $u=a-x,v=b-y$, internal clock
$d\sigma=x\,dx+y\,dy$ of length $T=(a^2+b^2)/2$, live mass $\ell$,
unfilled area $M$, and $L=uv$. The audit's pooling identity gives
$I\le R+\int(\ell-L)d\sigma$ for inversion cost $I=I_++I_-$.
Already before any corridor assumption the heavy-set inequality (3)
of EFFECTIVE_ROOT_CLOCK with threshold $10^{-124}$ gives
$\ell-L\le4\cdot10^{-62}+2D\,10^{124}$. Thus $I<10^{-8}$.
The two audit rectangles give $x\le.005$ through $y=.49$,
$x\ge.31$ from $y=.52$, and $x_0\le500000 I_-$ for the last early
radius. This argument also covers negative candidate $R$.

Here are details for substituting $\epsilon$ into the common trim of
audit §2. An active vertex has live degree at most $\epsilon$.
For active column mass $R_B=y+g_B$ and mass $q_B$ of columns with
degree exceeding the row deficit $m_0$, use
$y^2\le q_B^2+2m_0(R_B-q_B)$ and
$y^2\le R_B q_B+m_0(R_B-q_B)$, also transposed. Trimming to the lowest
$b-y$ degrees costs at most $(y-q_B)_+$ per row.

* Early, $u\ge.427,v\ge.077$. The inactive loss dominates
  $.02vg_A+.98ug_B$ for active excesses. For $y\ge6\epsilon$ at most
  $1.5g_B$ active columns have degree at most $\epsilon$, by factoring
  the first inequality at threshold $\epsilon$. Other columns of higher
  degree cannot be live. Thus $\epsilon(x+g_A)+1.5g_B/8$ leaves
  $.01vg_A+.1ug_B$ with fee $\epsilon x$. Below $6\epsilon$ use
  $R_B/8$ if at most $.8ug_B$, else $2R_B/y<3.3$ and trim columns
  for $3.3M$, retaining the row slack and fee. At zero no column fee
  is necessary.
* Middle, $.49<y<.52$, $q_B>.4899$ gives column fee $.161M$.
  If $(v-\epsilon)g_A/2\ge\epsilon x$, keep inactive rows and
  pay active rows with the lost width (the retained column width is $v$).
  Otherwise $R_A\le1.001x$. For $x/2\le q_A<x$ the pair bound gives
  factor $.668$. For $q_A<x/2$ the degree sum gives
  $x(x-q_A)\le .001x q_A+m_0 R_A$, hence factor $1.001/.999$.
  Total fee is at most $1.18M$.
* Late, $q_B>.5199$, and $q_A>.136$ even at column deficit $1/8$ by
  the degree sum. Both pair factors total less than 1.44.

Retain the audit's common contact product and $.01$ weighted activation
slack on untrimmed sides as $Z_z$ (integrated over internal time).
Each fill at radii $x_f,y_f$ pays its preceding fees by Tonelli.
Early the bill is at most $1.65(.005+6\epsilon)\max(x_f,y_f)$
against debit at least $\max((a-.25)y_f,(b-2\epsilon)x_f)$.
Later debit is at least $(a-4\tau).49$. Upper bills are computed
in verify.py by integrating the three fees, using the smallest allowed
$x=.31$ at $y=.52$ for a late fill. Each leaves $.004(x_f+y_f)$.
The early extra costs at most $\epsilon T x_0\le I_-/2$.
Consequently, writing $X=\int(x_f+y_f)df$,

$$
R\ge I_++I_-/2+.004X+Z,\qquad
\int M\,d\sigma\le X\le250R,\qquad
\int(\ell-L)_+d\sigma\le826R.
$$

Here $Z$ can be a single typical root charge or its subpopulation
integral under the original root probability, by the common rectangle.
The last bound uses $3.3M+\epsilon x_0$. In particular $R\ge0$.
At $t=0$ the ordinary estimate suffices.

Continue to [§2, short-interval projection](projection.md) and
[§3, two passes and the conclusion](absorption.md).


## Central research dispatch — J1-20261213-14-R

Status: DISPATCHED; acknowledgement and execution not yet confirmed. Shared active node: LXXVI-J1 residual annular exclusion. Shared pinned comparison input: 7c808e7b14b8a871d38a402dc5da35abd0d16cc6 (PR #9 comparison inputs, not a claim that all branch HEADs coincide). Also use PR #18 and PR #9 J1.2/J1.3, recording exact fetched revisions before research. Preserve existing work; if an active task conflicts, report and coordinate rather than overwrite it.

Task: Independently audit J1 residual-domain inequalities, exact constants and boundary cases; produce reproducible rational certificates.

Common domain: triangle-free designated originals, arbitrary completion, unordered normalized masses, s=D_*>0, h>0.1945, V>4e-11, s^2/9<sigma<0.040900, subject to auditing the cited exclusions. Goal: rigorous positive gap below B_* on each fixed positive-distance annulus. Deliver explicit hypotheses, proof or counterexample, dependencies, exact constants, replay commands and actual logs; distinguish conditional and verified results. Commit substantive results normally on the authorized research branch and update the PR; no force push or automatic main merge. Sicheng integrates, Junrui and Youyang independently audit. Do not declare J1 closed without integrated proof. Acknowledge this task ID and record the actual working HEAD.


## Central research dispatch — J1-20261213-18-R

Status: DISPATCHED, continuation of J1-20261213-14-R; do not interrupt or duplicate an active execution. Active node: LXXVI-J1 residual annular exclusion. Shared pinned comparison input: 7c808e7b14b8a871d38a402dc5da35abd0d16cc6. Observed working HEAD before dispatch: bf6f36038f75bba76c2e66fc4339c8fbd7b4be56. Common domain and acceptance criteria remain those of the 14-window dispatch above.

Task: Continue the existing PARTIAL audit without restarting. Prioritize production high-tail integral replay, exact rational boundary certificates for the residual annulus, and explicit interfaces from the endpoint-price and paired-cell bounds to a positive score gap. Preserve all existing results.

Deliver proof or counterexample, exact hypotheses and constants, reproducible scripts and actual logs, remaining gaps and task acknowledgement. Commit normally on the authorized branch and update the existing PR. No force push or main merge; J1 remains OPEN until integrated independent review. If the previous task is running, record this continuation in its ledger and preserve work.
