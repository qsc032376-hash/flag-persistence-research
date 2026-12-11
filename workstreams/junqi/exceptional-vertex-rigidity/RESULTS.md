# Exceptional vertices at the optimal biclique

Let $a=\alpha_*$, $b=1-a$, and let $B_*=F(a)$ be the optimal complete-bipartite leading coefficient. At a complete core of this split, the maximum first-order gain per unit of added mass is exactly $4B_*$. It is attained by every partial neighborhood on the smaller core side. A partial neighborhood on the larger core side incurs a strictly positive loss with an explicit formula. This asymmetry comes from the order in which the two cliques grow.

The results concern the designated-original lifetime $Q^*$ of a triangle-free prefix followed by an arbitrary edge order. The all-fields transfer theorem identifies its unrestricted leading extremal constant with the leading degree-one persistence constant. It does not identify every designated-prefix score with a finite persistence optimum. The certified unrestricted interval is still
$$
 B_*\ \le C_*\ \le\frac1{48}+\frac{\pi}{128}-\frac{4919043}{250000000000}
 =0.04535734976750359\ldots .
$$
[Homological transfer](../TRANSFER.md) · [Global upper certificate](../global-structural-theory/GLOBAL_CERTIFICATE_AUDIT.md) · [Restricted optimum](../BIPARTITE_OPTIMUM.md)

## First-order classification

Let $e$ be the exceptional fraction of the whole graph and $t=e/(1-e)$ the same mass in units of the original core. Write $V(t)$ for the optimum in core units, so that $q=(1-e)^4V(t)$. Write $S$ for the side **containing the neighbors** of a root and $d$ for its original degree in core units. For one independent binary type,
$$
 V'(0+)=4B_*-\lambda(S,d),\quad
 \lambda(A,d)=0,\quad
 \lambda(B,d)=\min\!\left\{a^2d-\frac{ad^2}{2}-\frac{d^3}{6},
                                  \frac{(b-d)^3}{6}\right\}.
$$
For a partial neighborhood on $B$, the early-switch schedule attains the first loss up to the crossover $0.102579550375<d_0<0.102579550376$. Filling the missing cross pairs first attains the second loss above the crossover. Both schedules work at $d_0$. The function is positive on $0<d<b$.

**PROVED — ANALYTICAL.** For a general fixed typed population the maximizing first derivative equals $4B_*$ **if and only if** almost every root has its neighbors on $A$, has no neighbors, or has all of $B$ as neighbors. Indeed the integrated one-root bound forces the mass of genuinely partial $B$ rows to vanish at equality. Conversely the common-order theorem (J) applies to precisely this combination with zero slow-column omission, even in the presence of exceptional original edges allowed by triangle-freeness. Thus separation from perfect clones in neighborhood edit distance alone cannot imply a first-order gap. [One-root proof](EXCEPTIONAL_PROFILE_OPTIMIZATION.md) · [Joint attainment](JOINT_PROFILES.md)

## Theorem ledger

| Status | Claim |
|---|---|
| PROVED — ANALYTICAL | On compact typed order laws the four-vertex credit separates into five coefficients. The right derivative is the optimum of the one-exception coefficient over core-maximizing laws. Explicit multiple-exception terms have a uniform quadratic bound. Passing to optimal core orders gives a uniform upper error $o(t)$ without a claimed quadratic rate. [Proof](FIRST_VARIATION.md) |
| PROVED — ANALYTICAL | For binary neighborhoods and no exceptional-to-exceptional originals, the average of the individual bounds is attained exactly when one common activation ranking makes each low-degree $B$ neighborhood and each higher-degree $B$ missing set an initial segment. Either choice is possible at the crossover. Disjoint original neighborhoods of degree $1/20$ in two equally weighted classes force additional loss at least $150759/40000000$. [Compatibility theorem and example](COMPATIBLE_PROFILES.md) |
| PROVED — RESTRICTED CLASS | If all partial $B$ rows have degree at least $47/100$, the exact derivative for multiple types depends on the decreasing rearrangement of their aggregate missing-column mass. Two equally weighted disjoint holes of size $1/20$ cost $1/12000$ in the derivative, compared with $1/48000$ for coincident holes. Arbitrary $A$ rows are allowed. [Common-order theorem](JOINT_PROFILES.md) |
| PROVED — RESTRICTED CLASS | If at least a fraction $\gamma>0$ of all roots sees $[1/5,2/5]$ core mass on $B$, the exceptional gain relative to the intrinsic complete core is at most $(4B_*-\gamma/2800)e+O(e^2)$ uniformly near $a$ and for all sufficiently small $e$. The score loses at least $(\gamma/44800)D_{\alpha_*}^2$ up to finite $O(1/n)$. Here $D_{\alpha_*}$ counts unordered edits per $n^2$ to a biclique of the target size. [Uniform exclusion](INFINITESIMAL_DEFECT.md) |
| PROVED — ANALYTICAL | For a bipartite core of order $m$ with aspect tending to $a$ and cross omission density tending to zero, the same averaged one-root upper bounds the relative gain $Q^*(H)-Q^*(C)$ to $o(km^3)$ for $1\le k=o(m)$ exceptions. The statement includes one root and arbitrary internal exceptional originals. Pairing high roots with crossing missing sets gives an additional explicit loss. [Finite centering, (2) and (6)](HIGH_DEGREE_EXCEPTIONS.md) |
| PROVED — RESTRICTED CLASS | The centered estimate combines with a signed bound for sufficiently diffuse, potentially nonuniform core holes. An absorbing-cut schedule gives a lower comparison for near-clones. Concentrated core omissions can exceed the signed estimate's range. [Conditions and proof](HIGH_DEGREE_EXCEPTIONS.md) |
| PROVED — RESTRICTED CLASS | For an independent population with all original neighbors on $A$, the exact quadratic coefficient **on the core-maximizing face**, in core units, is $a/2-(a-\bar d)^2/2$ where $\bar d$ is mean original degree into $A$. The same upper holds with arbitrary exceptional originals. Delayed full-clone schedules are included. [Equality clocks and direct quadratic term](EXCEPTIONAL_PROFILE_OPTIMIZATION.md) |
| PROVED — ANALYTICAL | Formula (S) expresses the unrestricted upper quadratic coefficient through direct two-exception credits and the change of order off the maximizing core face. For a single independent partial $A$ type the latter term exceeds $1/500$ somewhere on the joint face. Freezing the core before evaluating the second coefficient misses an attainable gain. [Envelope and lower bound](SECOND_ORDER_ENVELOPE.md) |
| PROVED — RESTRICTED CLASS | For full positive biclique support and sufficiently small exceptional fast columns, the exact score is $F(x)-D^2/2-\tfrac12\int_0^{e_f}r^2d^\downarrow(r)\,dr$ in whole-graph units. Here $D$ is total missing cross mass and $d^\downarrow$ is decreasing missing degree. For binary holes on those columns this is the exact completion-first value. Complete-clone redistribution has rank-one split Hessian. [Precise finite-width condition and proof](SECOND_ORDER_RIGIDITY.md) |
| PROVED — COMPUTER-ASSISTED | Rational enclosures certify $0.4325840424700965\le a\le0.4325840424700966$, $0.0437272942214410\le B_*\le0.0437272942214411$, curvature, the crossover and the margins used in the switch comparisons. A separate finite-state hierarchy encloses six continuous template domains in 14 leaves with 28 replayed corner certificates. [Arithmetic](CONSTANT_CERTIFICATE.md) · [Hierarchy and truncation errors](CERTIFICATES.md) |
| DISPROVED | Even one high-degree binary nonclone with a fixed positive neighborhood deficiency permits $q\ge B_*-D^2/2-De^2/6$ with actual nearest edit $D=e/8$. A uniform linear loss for profiles separated from complete clones fails. A two-type example with $D=e^2/4$ permits $q\ge B_*-e^4/24$, ruling out a uniform quadratic penalty in $e$ alone. Both obstructions admit maximal triangle-free finite prefixes. [Orders, distance proofs and replay](COUNTEREXAMPLES.md) |
| CONDITIONAL | At a fixed flat profile and fixed optimal core aspect, an upper bound strictly below $6B_*$ in (S) yields a strict quadratic loss in whole-graph units. A uniform edit inequality also requires estimates across varying profiles and splits. [Criterion](SECOND_ORDER_ENVELOPE.md) |
| OPEN | An unrestricted upper with positive loss in actual edit distance for every sufficiently small binary defect. The single fast-side binary rectangle with arbitrary interleaved insertions remains a test case. Global equality $C_*=B_*$ is open. [Obstruction ledger](OPEN_OBSTRUCTIONS.md) |

## Sources and replay

The predecessor includes an independent reconstruction of the reported nine-vertex SC-E witnesses. Its edge lists, orders and field-independent combinatorial solver distinguish one tree from one unicyclic graph. The present proofs use neither the report's characterization nor any maximum-cut or nearest-cut comparison. The repository's nonuniform-hole phase and exceptional capacity phases provide antecedents for the diffuse bounds and for the fixed positive-mass clocks. The new one-root tangent uses chronological equality of the optimal complete core. The advertised sources contain the exceptional sequence through LXVI. No separately labeled LXVII or LXVIII result was available to use as a premise. [SC-E reconstruction](../asymptotic-rigidity/SC_E_AUDIT.md) · [Nearest-cut obstruction](../global-structural-theory/ADAPTIVE_COMPARISON.md) · [LXIII](../../../lean/FlagPersistenceLean-LXIII/README-LXIII.md) · [LXIV](../../../lean/FlagPersistenceLean-LXIV/README-LXIV.md) · [LXV–LXVI](../../../lean/FlagPersistenceLean-LXV-LXVI/README.md) · [Source inventory](phase_source_inventory.log)

Run from this directory with Python 3.10 or newer. These commands require only the standard library and should run with assertions enabled.

~~~sh
python3 -B verify_constants.py
python3 -B verify_joint_profiles.py
python3 -B verify_second_order.py
python3 -B verify_counterexamples.py
python3 -B exception_hierarchy.py exception_cases.json --check exception_certificates.json
python3 -B verify_exception_hierarchy.py
~~~

The 8,480 arbitrary suffix states check a finite accounting identity. The four witness replays count all credits and enumerate competing cuts. The rational rank-order examples test the common-order rearrangement. The analytical theorems supply the conclusions for unbounded orders, continuous parameters and vanishing exceptional fractions. [State replay](verify_second_order.log) · [Witness replay](counterexamples_replay.txt) · [Rank-order replay](joint_profiles_replay.txt) · [Independent hierarchy replay](exception_replay.txt)

**PROVED — COMPUTER-ASSISTED.** The Lean 4.24.0 kernel accepted seven standalone algebraic lemmas for the two-root overlap penalty and the completed-square bound in (S). The chronological comparisons, graph limits and variational theorems have ordinary mathematical proofs. Replay with the following command. [Lean source](ExceptionalAlgebra.lean) · [Kernel axiom reports](lean_replay.log)

~~~sh
lean -DwarningAsError=true -o /tmp/ExceptionalAlgebra.olean ExceptionalAlgebra.lean
~~~
