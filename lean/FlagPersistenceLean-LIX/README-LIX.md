# LIX — Original-degree moments, one-edge-triple defects, and a joint capacity dual

Scope: finite triangle-free designated prefix H, any suffix J containing H, and live originals not in any triangle of J. No maximum-cut or nearest-cut assumption. Fixed support and internal omission parameters in the numerical LP, not yet a complete outer parameter cover. All masses are normalized by n for vertices and n^2 for unordered edges; integrals are sums divided by n. Diagonal ordered pairs count as missing. The latest global upper bound remains Junqi's independently audited 0.04535734976750359; no new global integration or Lean kernel check here.

## 1. Exact defect and variance budget

Put f(v)=deg_H(v)/n, h=e(H)/n^2, Q=integral f^2, V=Q-4h^2, sigma=Sigma/n^3, where Sigma counts unordered triples inducing exactly one original edge. Triangle-freeness gives Sigma=sum_{uv in H}(n-deg_H(u)-deg_H(v))=n e(H)-sum deg_H(v)^2. Thus sigma=h-Q and V+sigma=h-4h^2 exactly, including finite n. Fixed h and sigma determine V, not an independent second parameter. Thresholds sigma>=s0,V>=v0 impose 4h^2+v0<=Q<=h-s0. In particular s0+v0<=h-4h^2 is necessary.

Write j(v)=deg_J(v)/n, m(v)=1-j(v), g(v)=normalized degree in any subset of live originals, and ell=integral g/2. Each protected original uv has disjoint J neighborhoods, so j(u)+j(v)<=1, m(u)+m(v)>=1, and m(u)>=f(v). Thus
 integral g(v)(j(v)-f(v)) <= sum_live (1-f(u)-f(v))/n^2 <= sigma.
All original edge slack terms are nonnegative. This is an exact insertion-incidence budget, not an additive estimate of persistence. Its left side counts incident added edges with multiplicity; no claim of a count of distinct added edges.

There is also a cut-independent cheap test. Let T=e(J)/n^2, mu=1-2T, R=integral f m. Since m+f<=1 and g<=f, ell<=integral gm<=R, and integral m^2<=mu-R. By Cauchy-Schwarz, (R-2h mu)^2<=V[mu(1-mu)-R]. Hence ell<=mu(1-mu) and
 (ell-2h mu)_+^2 <= (h-4h^2-sigma)[mu(1-mu)-ell].
This is a simultaneous structural/live-capacity constraint valid without specifying a cut. It can be evaluated before a large LP. No claim it improves the global integral.

## 2. Four-block degree-moment lift

Use LVIII's X,R,Y,S partition, each mass b_i, and fixed internal omission parameters. Introduce 10 unordered original block masses O_ij (i<=j), 16 directed original moments W_ij=integral_i f(v) f_j(v), where f_j is the original degree into block j, and 16 directed cross-live moments Z_ij=integral_i f(v) g_j(v), R_ij=integral_i m(v) g_j(v), for ordered cross pairs. Here R_ij denotes a moment, not a vertex set. These 42 new variables plus LVIII's 10 give 52 variables. No extra branch dimension is introduced for fixed h and the chosen support/omission parameters.

Let F_i=integral_i f=sum_j O_ij with diagonal term doubled, Q_i=sum_j W_ij, M_i=integral_i m, I_i=original same-cut-side degree incidence, G_i=integral_i g for CROSS live originals, Z_i=sum_cross Z_ij, R_i=sum_cross R_ij. Present J block capacities are affine in the old omissions; O_ij<=present_ij, sum O=h, cross ell_ij<=O_ij, optional original internal-edge budget I0. M_i=b_i minus present J degree incidence. The shared moment constraint is sum W=Q; use upper and lower rows for sigma>=s0 and V>=v0. These are global rows, not separately spent on each block.

Original slack: W_ij+W_ji<=O_ij for i!=j and W_ii<=O_ii, because f(u)+f(v)<=1 on each H edge. In a cross block, the analogous live and dead-original inequalities give Z_ij+Z_ji<=ell_ij, W_ij+W_ji-Z_ij-Z_ji<=O_ij-ell_ij. Also 0<=Z_ij<=W_ij, W_ij-Z_ij<=O_ij-ell_ij. Current live pair constraints: R_ij+R_ji>=ell_ij, Z_ij+R_ij<=ell_ij, Z_ji<=R_ij, R_ij<=b_j M_i. These follow by summing the pointwise conditions in section 1. The global insertion-incidence budget becomes 2 sum_cross(unordered) ell_ij - sum_directed_cross(Z_ij+R_ij) + sum W <= h.

For every block, Jensen gives Q_i>=F_i^2/b_i, W_ij>=O_directed_ij^2/b_i, Z_ij>=ell_ij^2/b_i, and Z_i>=G_i^2/b_i, using f>=f_j,g_j and f>=g. Terms for zero masses are interpreted as zero and can be omitted. The linear tangent x^2/b>=2 lambda x-b lambda^2 holds for all real lambda. Our code uses eight nonnegative rational grid tangents. If beta_i is the opposite cut mass, f<=beta_i+internal_degree and f<=1 imply Q_i<=beta_i F_i+I_i.

Further couplings: Q_i+R_i<=F_i follows from f+m<=1 and g<=f. For lambda>=0, (2 lambda+lambda^2)R_i<=Q_i+lambda^2 M_i: expand (f-lambda*m)^2>=0 and use m^2<=m-fm, then R_i<=integral_i fm. Finally
 Q_i >= 2Z_i-beta_i G_i+(F_i-G_i)^2/b_i,
 Q_i <= 2Z_i-G_i^2/b_i+F_i-G_i.
Indeed Q_i=2Z_i-integral_i g^2+integral_i(f-g)^2, with 0<=g<=beta_i and 0<=f-g<=1. Use upper/lower second moments in the appropriate directions. Replace the squares by their lower tangents to obtain linear valid rows. All stated inequalities hold on actual graphs; joint LP points need not be realizable.

## 3. Dual and strict separation

Keep LVIII's density objective base+c^T z and all inherited constraints. For Az<=b, 0<=z<=cap, any nonnegative rational price vector p gives upper base+b^T p+sum cap_i*(c_i-(A^T p)_i)_+. The new structural rows contribute +lambda_sigma(h-s0) and -lambda_V(4h^2+v0), and each directed W coefficient receives -lambda_sigma+lambda_V. This follows directly from the box support function; no numerical optimum assertion is used. Fixed moment equality can use the difference of two nonnegative prices. The model has 496 or 504 rows in the two budget examples (some inherited rows depend on parameters), including the explicitly redundant insertion-incidence budget.

Three distinct comparisons, all exact primal feasibility and exact dual replay:

* Initial comparison, baseline LVIII plus original masses/density constraints, fixed sigma=3782653/250000000 and V=1621137/250000000: old feasible 27848619942795433/73513304068750000 = .3788242182224767, new upper 1508661241312208484457101/4039192531250000000000000 = .37350565234020333. Gap .0053185658822733255. The active dual does NOT price the moment-budget row: this is an improvement of the enlarged moment system, chiefly current missing-incidence constraints, not evidence for an independent sigma/V effect. The same certificate works with the two weaker interval thresholds saved in separation.json.
* Positive-defect-only comparison: hold the full 52-variable model, h=2401/10000 and other parameters fixed, changing only sigma_min from zero to 237699/31250000. Old feasible 151347714160079709079/455393143921370980000 = .3323451751092056. New exact upper 170223534849575180159596531/512833813128125000000000 = .33192728422345075. Gap .0004178908857548473, price on positive-defect row 5989957/12500000 > 0.
* Variance-only comparison: hold the full 52-variable model, h=1971/10000 and other parameters fixed, changing only variance_min from zero to 1042659/25000000. Old feasible 6704776023380508557/25792826204600000000 = .2599473190799367. New exact upper 436701116493778625362719/1682911050437500000000000 = .25949150216837136. Gap .00045581691156534486, price on variance row 24693117/100000000 > 0.

The latter two isolate the requested parameters, not merely the added variables. These are local relaxation separations at fixed h, support and omission parameters. They neither show a static threshold crossing uniformly over all supports nor a strict C(s)<B_* gap. The two new LPs were numerically feasible in discovery; the exact statements only require their upper bounds and the exact older feasible witnesses.

## 4. Actual checks and reproduction

C++17 -O3: all nonempty labeled triangle-free H on n=3..5, on n=6 with >=6 edges; all suffix subsets and all nontrivial cuts modulo exchange. 2768 prefix graphs (all exact triple identities), 1024494 states (cheap cut-independent inequality checked), 31070778 cuts, 799302 valid cuts with all four support blocks nonempty. 3197208 block checks, 12788832 directed pair checks, 6394416 directed live checks. All assertions passed, including the exact insertion-incidence defect budget. Counts are checked entities, not distinct inequalities or exact Q* optimization counts.

Initial 450-candidate scan (before adding aggregate moment couplings): 159 exact baseline witnesses, 157 new numerically feasible, 13 exact strict separations. Positive-defect-only search: 900 attempted, 370 lifted feasible, 370 feasible after threshold, one numerical and exact strict gain. Variance-only search: 900 attempted, 403 lifted feasible, 403 feasible after threshold, one numerical and exact strict gain. For the budget-only searches reconstruct an exact rational active basis when direct rational recovery fails, then check every row. The final code includes an additional redundant explicit defect row added after the scans; exact final replays pass; optimizer tie choices and discovery counts may vary on rerun. The initial scan used fewer aggregate rows than final code. The certificate replay is the authoritative result.

Run:
  g++ -O3 -std=c++17 verify.cpp -o verify && ./verify
  python3 -S replay.py
  python3 -S replay_budgets.py
For discovery only: python3 scan.py, python3 scan_budget.py, python3 scan_variance.py (SciPy, NumPy, SymPy). Inherited LVIII and LVII code pinned in the bundle. The three exact certificates require only standard library. No full global outer-cover integration, no proof of general positive-defect rigidity, no update of the current global constant, no formal Lean proof. Next: permit h in rational intervals, replace the structural lower budget 4h^2+v0 by its lower interval/tangent, upper budget h-s0 by upper h, and cover all supports and omission branches with outward rounding; then integrate uniform loss for fixed s0>0.