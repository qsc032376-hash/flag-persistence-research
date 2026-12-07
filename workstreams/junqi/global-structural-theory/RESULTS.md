# Results on unrestricted asymptotic flag persistence

For every coefficient field the unrestricted asymptotic degree-one persistence constant satisfies
$$
 B_*\ \le C_*\ \le\frac1{48}+\frac{\pi}{128}-\frac{4919043}{250000000000}
 =0.04535734976750359\ldots ,
 \qquad 0.0437272942214410\le B_*\le0.0437272942214411 .
$$
The certificate improves the independently reproduced LII upper by exactly $2726916/10^{12}$. Every sequence of designated triangle-free prefixes reaching $B_*-o(1)$ must have degree variance bounded away from zero after normalizing degrees by $n$. A fixed positive edit distance together with a nonconstant limiting degree function remains possible under the present results. [Global audit](GLOBAL_CERTIFICATE_AUDIT.md) · [Degree theorem](QUALITATIVE_RIGIDITY.md) · [Previous restricted constant](../BIPARTITE_RESULTS.md)

## Theorem ledger

| Status | Claim and scope |
|---|---|
| Proved, finite | Every switch of a nearest cut obeys an exact discrepancy inequality. On nondegenerate cuts with side sizes $a\le b$ and $D=o(n^2)$ cross omissions, the internal count is at most $(b-a)D/(2a)+O(D^{3/2}/n)$. The first coefficient is attained. A connected path blow-up traps all improving switches below linear radius. [Cut structure](MINIMUM_EDIT_STRUCTURE.md) |
| Proved, continuum | Fractional nearest-cut minimizers of triangle-free graphons are integral, with explicit fractional-mass penalty. Near-minimizing cuts have strongly convergent aligned subsequences. [Cut integrality](MINIMUM_EDIT_STRUCTURE.md) |
| Disproved by construction | Selecting the unique nearest cut can fail even without a defect penalty. For the connected balanced-cut example with $e=1/1000$, a legal order beats that cut by more than $1/41000$ in leading coefficient. The family approaches the balanced benchmark as $e\downarrow0$. [Construction](ADAPTIVE_COMPARISON.md) · [Rational check](ordered_checks.json) |
| Proved equivalences | Arbitrary unpenalized choice of a split is equivalent to the global value conjecture. A universal adaptive quadratic defect penalty is equivalent, up to constants, to one imposed at the optimal split. [Adaptive comparison](ADAPTIVE_COMPARISON.md) |
| Proved, computer-assisted | Every asymptotically regular triangle-free sequence has leading upper $13984847628569851/320000000000000000=0.04370264883928078\ldots$. This includes unconstrained suffix orders and irregularities on $o(n)$ exceptional vertices. [Chronological and cut certificates](QUALITATIVE_RIGIDITY.md) |
| Proved, restricted class | For bipartite prefixes approximately biregular within each side, a fixed positive hole fraction through $1/1250$ gives a linear loss of at least $\kappa/25000$ at smaller-side proportions in $[1/4,1/2]$. Exact chronological grids and a static density cap exclude all $\kappa\ge1/50$ and exclude proportions at most $1/4$. [Biregular bounds](QUALITATIVE_RIGIDITY.md) |
| Proved, variational | A uniform rank of original deaths and a price on each suffix pair suffice for the exact indicator-prefix optimum. The independent birth-order compactness and support purification enter from the preceding branch. Scalar edge prices have an exact biclique cloning theorem, but even their full marginal convex relaxation permits $1/16$. Two-bin balanced optimum $9/256$, versus mixture value $3/64$. [Death ranks and linear prices](ORDERED_GRAPHON_THEORY.md) |
| Proved, finite and asymptotic | On a $k$-batch schedule, neighborhood cloning preserves original density and gives support at most $5+\lfloor(k+1)/\delta\rfloor$ with loss at most $\delta/2$. Without truncation all live moments can be preserved and the final protected graph has maximum degree at most $k+1$ for $k\ge2$. Ordinary cloning of an arbitrary nonedge is obstructed. [Cloning proofs](SYMMETRIZATION.md) |
| Proved, algorithmic | A hierarchy of finite matching-moment LPs bounds $C_*$ with explicit sampling and rank-rounding errors. A six-vertex variant gives a necessary and sufficient finite-test criterion for each strict positive-defect gap, plus a finite realization estimate with defect slack. A one-bin fixed-parameter test has exact LP optimum $61/1944$ by matching rational primal and dual certificates. This is the optimum of that relaxation. [Hierarchy and criterion](UNRESTRICTED_PROOF_ARCHITECTURE.md) · [Certificate](defect_lp_certificate.json) |
| Proved, computer-assisted | Stratified sampling gives a uniformly convergent arbitrary-weight hierarchy. The catalogue covers all 31 connected triangle-free templates through six vertices, including their face masks. Full-dimensional positive-weight cells are excluded for $P_5,C_5,C_7$ with largest-to-smallest weight ratio at most $2,3/2,6$, respectively. There are further asymmetric seven- and eight-vertex cells. [Solver and regions](WEIGHTED_TEMPLATE_THEOREMS.md) · [Catalogue](weighted_template_certificates.json) |
| Independently verified | Nine original LII searches, all 81 credited bins, an independent box implementation, and the strengthened 85-cap certificate. The independent local decoder reproduces LIV's 22-leaf cover, LV's perspective comparison and LVI's 71-leaf cover, as well as the LIII witness. Their bounds retain their specified parameter domains. [Global](GLOBAL_CERTIFICATE_AUDIT.md) · [Local](LOCAL_CERTIFICATE_AUDIT.md) |
| Conditional | A strict gap at each fixed positive one-edge-triple density would establish both $C_*=B_*$ and qualitative edit rigidity, identifying the extremal split as $\alpha_*$. The value alone requires an upper bound at every support and allows equality elsewhere. [Four regimes](UNRESTRICTED_PROOF_ARCHITECTURE.md) |
| Open | The unrestricted value, positive-defect rigidity, a universal adaptive quadratic penalty, and the full-simplex maxima on $P_5,C_5,C_7$. The all-fields transfer and the vanishing-edit regime are established. [Precise open cases](OPEN_OBSTRUCTIONS.md) |

All inequalities credited as computational results use integer or rational replay, or analytic constants with explicit bounds. Decimal values summarize exact expressions. The existing SC-E witnesses play no role in the regularity theorem, the upper certificate, or the death-rank reduction. The earlier independent reconstruction remains available with its own exact solver. [Earlier SC-E audit](../asymptotic-rigidity/SC_E_AUDIT.md)

## Reproduce the checks

From this directory use Python 3.10+ with assertions enabled and a C++17 compiler. The Python certificate checkers below require only the standard library. The global drivers compile their own temporary UBSan binaries. Full original searches and the additional finite validations are documented in the respective audit notes.

~~~sh
export PYTHONDONTWRITEBYTECODE=1
python3 verify_minimum_edit.py --check
python3 verify_ordered.py | diff - ordered_checks.json
python3 finite_rank_lp.py 2 4 1/2 --dual ordered_lp_dual.json
python3 finite_rank_lp.py 1 6 1/3 --one-edge 1/9 --dual defect_lp_certificate.json
python3 verify_symmetrization.py | diff - symmetrization_checks.json
python3 verify_weighted_templates.py
python3 qualitative_horizons.py | diff - qualitative_horizons.log
g++ -std=c++17 -O3 qualitative_bipartite.cpp -o /tmp/junqi-biregular
/tmp/junqi-biregular | diff - qualitative_bipartite.log
python3 audit_global.py | diff - audit_global_replay.txt
python3 audit_global_caps.py | diff - audit_global_caps_replay.txt
python3 audit_local.py
~~~

The six-vertex rank check prescribes oriented original probability $1/3$ and one-edge-triple probability $1/9$. Omitting the dual option exports its entire equality LP as rational JSON. This example fixes both parameters. The unrestricted problem optimizes the density and allows arbitrarily fine palettes. [LP tool](finite_rank_lp.py) · [Six-vertex log](defect_lp_replay.txt)

The research branch builds on Junqi's preceding asymptotic-rigidity work and incorporates main through LVI for the requested audit. LVII and LVIII were subsequently synchronized during the investigation. Running their supplied rational decoders reproduced the two fixed-branch separations. The checkout at cad7185 omits the optional LVII 154-leaf cover JSON, so that decoder did not check that additional cover. These later separations are not inputs to the global bound. The proofs here are mathematical and computer-assisted where indicated; no Lean kernel run is claimed.
