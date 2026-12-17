# Retaining the shared pivot variance in an operator certificate

Junrui; LXXVI-J1; J1-20261213-18-R; status PARTIAL.
Observed working HEAD: `19faaf9dd9cbe47267adc9d0937c0822a81619fe`.
This continues Theorems N--Q. It supplies a stronger penalty certificate,
not a completed residual cover or a new annular cutoff.

## Theorem R (PROVED)

Let H be a finite simple triangle-free graph, or a finite weighted
triangle-free template with nonnegative vertex weights summing to one.
Use the notation and unordered normalizations of PIVOT_PENALTY.md:
f is original degree, h is edge mass, K the adjacency operator,
i=h-Kf, D=f(1-f)-Kf, sigma=E i, X=i-sigma, Y=D-2sigma,
W=sigma(h-sigma), R=E[i(h-i)], T=E X^2, and
L=E[(Y-lambda X)^2]. Fix C=833/200,
lambda=(2C+1)/(4C), A=1/2+2C lambda^2 and P=A R+2C L.
For every u,v>0 define

    alpha=lambda+u-1/(4v),
    M=max(alpha/A,v/(2C))>0,
    J(u,v)=max(0,[(lambda-1/(4v))W+2sigma^2-h/(4u)]/M).

Then P>=J(u,v). In particular rational u,v give a wholly rational
certificate without square roots. Any finite collection can be combined
by taking its maximum. All zero-density, zero-variance and zero-weight
faces are included; no division by h, W, R or T occurs.

Proof. Theorem N independently proved R+T=W, R,T,L>=0 and

    (E iD)^2<=hR,
    E iD>=2sigma^2+lambda T-sqrt(TL).

These imply the stronger, unrelaxed constraint

    lambda W+2sigma^2<=lambda R+sqrt(hR)+sqrt((W-R)L).    (R1)

Unlike N3 and upstream (11), keep W-R in the last square root and
keep lambda R linear. The two completed squares give

    sqrt(hR)<=uR+h/(4u),
    sqrt((W-R)L)<=vL+(W-R)/(4v).

Substitution in R1 gives

    (lambda-1/(4v))W+2sigma^2-h/(4u)<=alpha R+vL
                                                   <=M(A R+2C L).

The last inequality remains valid when alpha is negative since R>=0;
M is positive because v/(2C)>0. Combine with P>=0. This proves the
theorem analytically. It also holds for any nonnegative scalar R,T,L
satisfying these operator premises, without a graph realization claim.

## Closed-cell certificate and score interface

Suppose a cell provides h<=hu, 0<=wl<=W<=wu and sigma>=sl>=0.
For a fixed rational u,v use k=lambda-1/(4v) and set

    Jcell=max(0,[k*(wl if k>=0 else wu)+2sl^2-hu/(4u)]/M). (R2)

Then P>=Jcell on the entire closed cell. The sign switch is essential:
using wl for a negative k would be unsound. These bounds need no
independent endpoint feasibility assumption. They may be intersected
with Theorem Q's exact moment constraint V=h-4h^2-sigma.

Under Junqi's complete chronological comparison (9), take Plo to be
the maximum of R2, Theorem N's bounds, and zero. With Theorem Q's
certified minimum LQ, and uniform m>=ml>=0 and
I-2sigma^2/h>=Elo>=0, the resulting certificate is

    B_*-q+h/(2n^2)>=(529/2500)ml^2+Plo+(127/100)Elo+LQ. (R3)

It applies to every completion of the designated originals. A positive
right side eta yields limiting gap eta and finite gap eta-h/(2n^2).
This score assertion is CONDITIONAL on the complete rank/curvature
comparison, with its prescribed fractional edit s=D_* and m definition.
Neither penalties for the same P nor alternative score losses are added.
No complete feasible residual cover or uniform positive eta is supplied.

## Exact strictness example

The weighted complete biclique with sides 12/25 and 1/2 and isolated
mass 1/50 has h=6/25, sigma=3/625, W=sigma(h-sigma).
At the rational dual choice u=178,v=50, R gives

    J=41140404880413/7032439839218750000.

The prior exact upstream (11) is

    Jold=(lambda W+2sigma^2)^2 /
         [(h+lambda^2 W+2lambda sqrt(hW))/A+W/(2C)].

An 80-step rational enclosure of sqrt(hW) certifies
J-Jold>13/40000000. Thus the improvement is over the exact old
formula, not merely a loose rational evaluation of it. This is an
improvement of a penalty lower bound, not a new score exclusion for
this already studied family. It is not a counterexample to the
extremal conjecture, and no claim that every dual choice improves
the old bound is made.

## Actual verification and team interface

Command (exit 0):

    python -BS workstreams/junrui/v2/c65d0014fec2134c8070/coupled_penalty.py

`coupled_penalty.log` records 267 weighted templates (231 bicliques
with isolates and 36 weighted pentagons), 4,272 dual checks, 4,272
outward-cell checks, and 61 zero-penalty cases. All use Fraction.
The rational template families include zero weights. Negative-alpha
and negative-k choices are tested as well as the strictness example.
These are COMPUTATIONALLY CERTIFIED regression checks; the continuum
inequality is proved above, not inferred from sampled templates.
No Lean verification or full residual replay was performed.

Relevant sources actually inspected by git show during this continuation:

* Junqi `306a1405df5cddce43242954eb6a9088c5011d6f`,
  `workstreams/junqi/j1-localization/residual/moments/README.md`:
  equations (9)--(11). Receives R1--R3 as a refinement of the same
  pivot penalty, using the same h,sigma,s,m and finite correction.
  Full chronological comparison remains an explicit upstream input.
* Sicheng `994566d1b464eaa609271013f488902e7e8933c7`,
  `workstreams/sicheng/lxxvi-j1/HIGH.md`: receives an alternative
  score certificate to combine with the paired endpoint upper by
  minimum. It is not an additional debit from the production upper.
* Youyang `8062abac0d911696285a2959bd60bb2aff13e2d5`,
  `workstreams/youyang/adaptive-defect-structure/BETTI_LOCAL_ENTRY.md`:
  any Betti application still requires full-free-graph transfer.
  R3 gives no general local-entry claim for arbitrary initial prefixes.

Previous-folder FINITE_SNAPSHOT.md and its log, the N/O/Q proofs and
logs, and successful production.log, verify_interface.py and interface.log
were read and preserved. No completed production replay was repeated.
No ledger or publication operation was performed. The controller owns
commit/PR metadata; working HEAD above is not a new result commit.

The remaining obstacle is simultaneous feasible coverage with positive
R3 margins on the general residual annulus. Next use rational dual
choices inside that cover alongside certified edit and imbalance data;
retain every nonpositive cell as OPEN. Shared node closure remains
with the coordinator.
