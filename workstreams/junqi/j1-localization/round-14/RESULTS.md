# Round XIV results: one-window integration

All five tasks advance the previous frontier, with precise sufficient
domains and explicit obstructions. **J1 and all four joint temporal
and stationarity intersections remain OPEN.** A positive loss of a
particular trial is not automatically a contradiction to global
attainment.

## H69: floor-aware alignment and an exact optimization

Even when a packed tuple touches a common guard floor, the two
compulsory moving roles are strictly above it. Retain one actual
matching conflict on each such tuple (two on a floor-free tuple).
The new projected matching has mass $2q-q_B$. If its common
submeasure with the reference has mismatch $\varepsilon_*$,
the actual residual cost obeys
$$
 R(1-z)\ge K-2q-q_B-\varepsilon_*.
$$
This improves the previous floor coefficient from two to one, at the
cost of requiring the newly specified projection and its own mismatch.
The optimum reference tradeoff is exact:
$$
 \inf_{\mu,\eta\le\mu,\rho}(J+|\rho|-|\eta|)
 =P-|F|-|\rho|-\mathcal M(1-z_\rho)=J_\rho .
$$
One may force full overlap with a loss of at most the old overlap
mismatch in reference matching mass. A residual single-paid Hall
deficit $\mathfrak d$ gives the structural bound
$D_o\le J_\rho\le D_o+\mathfrak d$. The remaining task is to
actually certify a small Hall deficit or reference gap on the same
packed trial; equal slot marginals are insufficient.

## H70: exact joint extra payment and physical exception cones

The actual reservation density alone gives
$$
 E_\mathrm{act}=\int_{P_2}z_\pi=4q-\int_{X\cup Y} z_\pi.
$$
The weighted analogue improves BRIDGE12 with the same guard,
and the common-submeasure comparison retains the actually aligned
double-paid endpoint mass, rather than subtracting its crude worst
case. If only partial marginals are available, the two exceptional
indicators share the actual common-request cone, with both
$s-t\in(\delta/2,\delta)$ and a necessary request-height bound.
Source-cell union inequalities and explicit weighted cover
certificates sharpen the joint upper without treating separate
marginals as independent budgets.

A new real continuous neutral **restricted feasible** trial has
$q=x/128>0$ yet $E_\mathrm{act}=0$, despite uniform original
ranks and minimal raises. Its guaranteed old score $3/128<B_-$;
it is not an unrestricted optimum. The prior midpoint exact-trigger
counterexample, with positive replacement packing but sparse exact
witnesses, remains unchanged. Hence positive six-packing alone is
not a universal surplus proof.

## H71: genuine recovery and recovered-root separation

The normalized old blocker curve $R_g(t)\in[0,1]$, evaluated at
every actual trial price, gives
$$
 G\le\inf_{j\ge1}\int R_g(t)^j\,dg\,d\beta'(t)=Z_\infty\le Z_1.
$$
The single-power expression is an actual shared crossing-contact
incidence integral, not a separate budget per recovered original.
Near-rank strips and surviving witnesses give quantitative conditions
even at price atoms. The closed receiving endpoint is essential.

Using H65's actual threshold, restrict the open/closed recovery
integrals to event colors. The resulting signed interval gives
distance $d$ from zero after adding the guaranteed color $m-n$.
Actual root pressure yields
$$
 C-q'\ge\kappa d^2,\qquad L\ge U^-+\kappa d^2.
$$
In particular even if $m=n$, asymmetry of actual recovery can give
strict loss. The latter necessary inequality can exclude an alleged
global old optimum, unlike just observing a particular trial loses.
No universal strict recovery bound is asserted.

## H72: exact missing threshold and directional impossibility

For the actual floor-aware projection set
$\delta_C=C-B_->0,\ \mathfrak e=J_\rho-D_o,\ s_E=E_\mathrm{act}-E$.
The optimized threshold slack decomposes exactly:
$$
 \Phi=2\delta_C+D_o-D_n+q_{B1}+2\mathfrak e+s_E.
$$
The target requires *new* double-paid mass to exceed old by the
benchmark excess, one-floor population and residual Hall surplus.
If $D_n\le D_o$, the target is impossible at any unrestricted
attaining old history on that packing, even with an optimally
aligned reference. This is a rigorous certified obstacle, not a
failed matching search. In the inherited real restricted midpoint
construction, the corresponding **actual-price** alignment target
fails by at least $q/(2M)$; no global benchmark claim is made.

The new ledger identifies the exact required residual matching
lower (original and floor-aware), directs how to compare certified
lower and upper intervals, and combines it with the same-trial
recovery bracket. A nonpositive sufficient threshold can disprove
an independently required price neutrality; a strictly positive
sorted loss can disprove independently required true neutrality.
Neither implies a global contradiction without such a premise.
The genuinely necessary recovered-root test H71.5 supplies a
different global exclusion route when violated. No construction of
a universally applicable common window and trial is known.

## H73: escaping full-medium deletion, retaining both orientations

Two new actual-cap asymmetric layered clock domains on a single
retained cut allow both medium populations. Their continuous
retained ceilings and one-union reweighting imply:

| Domain | Strict lower on $C-V_W$ |
|---|---:|
| S, deletion $\le .021$ | $2.74\cdot10^{-6}$ |
| T, deletion $\le .030$ | $1.45\cdot10^{-6}$ |
| T, deletion $\le .021$ | $3.63\cdot10^{-5}$ |

The six new real binary centers and six closed $10^{-7}$ boxes
cover all four residual signatures and evade H68's full-medium
deletion scheme in both orientations. Their two full-orientation
deletions have masses .02962262 and .04470046; even using the old
clock table on these larger actual cuts does not yield a positive
old one-union bound for any valid multiplier. The new *low-only*
deletion retains both medium populations and falls inside T, giving
$C-V_W>3.63\cdot10^{-5}$ on these boxes. This is a strict global
exclusion, not an all-order upper below benchmark; joint chronological
realizability at the benchmark is not proved.

## Verification

Six standalone readers and the complete recursive upstream
verification are provided in [replay.py](replay.py). Independent
mathematical readings checked H69/H72, H70/H71 and both H73
derivations, including strict and closed threshold endpoints.
H73's six full signed-integer grids agree in both directions, with
twelve smaller independent Python oracle checks; the separate
family reader uses exact outward rational interval arithmetic for
each center and closed box. Finite controls are bookkeeping,
not general continuum proofs. No Lean formalization.
