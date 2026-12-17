# Bounded insertion costs in the chronological score certificate

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Working HEAD: f9956bacb04663c9324e17279a5f3fe66631871f.

## Theorem H (PROVED)

Use the finite hypotheses and notation of WEIGHTED_SCORE.md, Theorem E:
simple triangle-free H, n>=2, h>0, a full nested completion partition,
M=1-1/n-2h>0, delta_j=mu_(j-1)-mu_j, and nonnegative beta_i.
Set b_j=sum_(i=j)^(k-1) beta_i, X=f-2h and
a_j=E[X(m_(j-1)-m_j)]. Then

    -2h delta_j <= a_j <= M delta_j,
    sum a_j=-V,
    sum_(delta_j>0) a_j^2/delta_j <= R_n=(1-1/n)V-V^2/(2h).

Zero delta_j forces a_j=0. These strengthen the full-suffix energy
relaxation D; they do not invalidate its weaker bound.

Proof. Since 0<=f<=1-1/n, -2h<=X<=M. Multiply by the nonnegative
increment and average. For the energy statement the partition weights
are f, the increments, and the constant 1/n. Weighted Cauchy--Schwarz
for the first two groups gives

    V^2/(2h)+sum a_j^2/delta_j
      <= E[X^2(f+sum increments)] = (1-1/n)V.

This retains the diagonal contribution discarded in D. The identity
sum a_j=-V follows from sum increments=1-f-1/n. All these statements
also hold without triangle-freeness if V is defined as Var(f), rather
than inferred from sigma.

For any rational lambda>=0 and eta in R, define l=-2h, u=M and

    psi_j = max_(l<=x<=u) (-(b_j+eta)x-lambda*x^2),
    A0 = 2h sum_i beta_i mu_i - V sum_i beta_i,
    U = A0 - eta V + lambda R_n + sum_j delta_j psi_j.       (H)

Then sum beta_i C_i<=U. If lambda>0 the maximizing x is
clip(-(b_j+eta)/(2lambda),l,u). If lambda=0 use the larger endpoint
value. Thus every rational choice yields an exact rational certificate;
no square root or convergence of an optimization algorithm is required.

Proof. For positive delta_j put x_j=a_j/delta_j. The defining maximum
implies -b_j*x_j <= eta*x_j+lambda*x_j^2+psi_j. Sum against delta_j:
the eta term is -eta V. The exact identity
sum beta_i C_i=A0-sum b_j a_j finishes the proof.

For Theorems F/G replace their A+(tE+B/t)/2 by U, keeping their D,
prefix correction, original increments, and admissible score weights.
The resulting bound is q<=h^2/2+h/(2n^2)+D+U. One may take the minimum
with the old bound. A fully covered cell below B_lo-eta_gap, eta_gap>0,
would certify a gap. This note does not supply that coverage.

For fixed partitions the limiting version uses M=1-2h and
R=V-V^2/(2h). Require h,M>0; the formulas remain continuous for fixed
lambda,eta, including lambda=0 via the endpoint formula. Repeated
snapshots and V=0 require no division by delta or V in the certificate.

## Exact obstruction to omitting the interval bounds

In limiting units take h=1/5, V=1/1000, sigma=39/1000,
delta=(1/10000,5999/10000) and b=(1,0) (beta=(0,1)).
The vector a=(-1/5000,-1/1250) satisfies sum a=-V and
sum a_j^2/delta_j<R=399/400000, but its first conditional cost is
a_1/delta_1=-2<-2h. Its objective -sum b_j*a_j=1/5000 therefore
exceeds the bounded optimum 1/25000. This is a COUNTEREXAMPLE to
the implication from the energy constraints to bounded insertion costs,
not a graph realization or counterexample to the extremal conjecture.

The bounded optimum is attained in this scalar relaxation by
a=(-1/25000,-3/3125), which satisfies the energy and both interval
constraints. The rational dual lambda=eta=0 gives exactly 1/25000.
The improvement is 1/6250 in this support objective, not a score gap
for a realizable graph or a full residual cell. No edit s is assigned.

## Dependencies, team interface, evidence

Only the finite snapshot definitions, chronological partition proof and
score-mixture proof are needed. No static theorem or curvature estimate
is needed for H. The recorded successful production.log, interface.log
and verify_interface.py were read and preserved; production was not rerun.
The previous folder's FINITE_SNAPSHOT.md and log were read before extension.

Relevant actual commits reviewed with git show:

* Sicheng 994566d1b464eaa609271013f488902e7e8933c7, HIGH.md:
  supplies paired snapshot caps with complete omission-bin coverage.
  H supplies an additional rational common-chronology constraint, and
  cannot substitute for that coverage or the static comparison.
* Junqi 0c788e7e369cdb475ad8b028ff87815ef468a3a8, ANNULI.md:
  existing rank/curvature strip sigma<=5s^2/44 is unchanged; H does not
  assume or strengthen that strip.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5,
  BETTI_LOCAL_ENTRY.md: any resulting designated-score gap still needs
  the full-free-graph transfer, not an arbitrary initial prefix.

Run python -BS workstreams/junrui/v2/c65d0014fec2134c8070/boxed_costs.py.
Actual output is saved in boxed_costs.log. Exact finite checks are
regression evidence, not annular coverage or Lean formalization.
Uniform separation on 5s^2/44<sigma<40899/1000000 remains OPEN under
the assigned h,V restrictions. Next: incorporate H in the paired-cap
optimization and certify entire parameter/trajectory cells with a margin.
Controller retains ACK, ledger, Git and PR work. No node closure.
