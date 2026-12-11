# LX — Continuous moment-dual boxes and a uniform positive-defect integral

Scope: arbitrary finite triangle-free designated prefix H, arbitrary suffix order, all coefficient fields via the established homological transfer for the unrestricted objective. This phase gives two local continuous capacity certificates and a uniform leading-score bound on a high-defect class of designated prefixes. It does **not** establish rigidity for every positive defect, does not lower the unrestricted global upper bound, and does not use a Lean kernel check. The global bound independently audited by Junqi remains 0.04535734976750359.

## 1. From point certificates to continuous boxes

Retain the exact LIX 52-variable capacity model and the two independently replayable LIX budget certificates. The parameter order is (a,x,y,D,L,k_R,k_S,h,sigma_min,V_min,I). Each coordinate is allowed to vary independently in a closed interval of radius epsilon=3/100000 about its recorded center, intersected with the nonnegative half-line. Thus the zero threshold in each certificate is allowed to vary from 0 to epsilon. All nonzero centers use both endpoints. The actual state must satisfy the capacity model's conditions: current missing cross mass <=D, cross-live mass >=L, original internal mass <=I, original density h, original sigma>=sigma_min, variance>=V_min, and the actual internal omission fractions t(k_R)^2,t(k_S)^2, where t(k)=2k/(1+k^2). The support classes are nonempty throughout both boxes. No assumption is made that every parameter tuple is feasible or realized by a graph.

For each point let its LIX upper objective be B+c^T z under A z<=b and 0<=z<=cap. For any fixed nonnegative rational multiplier p, its bound is B+b^T p+sum cap_i*(c_i-(A^T p)_i)_+. Evaluate each scalar coefficient using closed exact rational intervals. A uniform upper bound is

 U=B_hi+sum p_j b_j,hi + sum cap_i,hi max(0,c_i,hi-sum_j p_j A_ji,lo).

The implementation uses the inherited formulas with interval arithmetic, including signed products, ratios with denominators separated from zero, interval min/max, powers, and outward integer square-root brackets. Uncertain comparisons that could alter the row structure abort rather than silently choose a branch. A fixed nonnegative multiplier remains valid for each actual matrix; no uniform optimality or differentiability is needed. Interval arithmetic may overestimate because repeated parameter occurrences are treated independently. The exact point replay checks the inherited certificate values first. The separate LIX primal replayer checks the old center witnesses; they are not asserted to remain feasible throughout the boxes.

Positive-defect center:
 (43/100,41/100,17/50,3/200,23/1000,63/100,2/5,2401/10000,237699/31250000,0,1/1000).
 Variance center:
 (57/100,13/25,19/100,9/500,13/125,21/100,3/4,1971/10000,0,1042659/25000000,1/1000).

For the first box U=0.33213128332241687... < T=0.33213622966632816... . For the second U=0.2597078280513312... < T=0.259719410624154... . Both thresholds are the respective arithmetic means of the old center feasible value and the new center certified bound. The full exact fractions are pinned by replay_LX.py. Each is a genuine uniform exclusion of density >=T throughout its box, not a comparison to an old feasible witness at every point. These are local density thresholds, not persistence integral thresholds or all-support time-bin certificates. The fixed original prices have positive structural budget price in their respective examples. Halfwidth 1/20000 fails with these fixed prices in both examples; it has no credit. These boxes do not cover all support and omission parameters.

## 2. Cut-independent moment integral

Set h=e(H)/n^2, f(v)=deg_H(v)/n, Q=E f^2, V=Q-4h^2, sigma=Sigma/n^3=h-Q where Sigma counts unordered triples with exactly one original edge. All identities hold exactly for finite triangle-free H, by summing n-deg(u)-deg(v) over its edges. Thus sigma+V=h-4h^2. For a fixed threshold s>=0, sigma>=s implies h<=H(s)=(1+sqrt(1-16s))/8 whenever s<=1/16; above 1/16 the class is empty. More generally V>=v_min gives H(s+v_min). This is a density cap, independent of partitions.

At a suffix state with edge density T, let mu=1-2T, m(v)=1-deg_J(v)/n, and g(v) be degree/n in the surviving original subgraph. Put ell=E g/2. Each live edge has disjoint current neighborhoods, so m(u)+m(v)>=1. Summation gives ell<=E(gm)<=E(fm)=R. Since m+f<=1, E m^2<=mu-R. Cauchy-Schwarz yields (R-2h mu)^2<=V[mu(1-mu)-R]. In particular, with A=2h mu and B=mu(1-mu),
 ell<=B, (ell-A)_+^2<=V(B-ell).
For A>=B the cap is B; otherwise it is
 K(h,V,T)=min(B,A+(sqrt(V^2+4V(B-A))-V)/2).
This cap is monotone under upward relaxation of A,B,V: this follows directly from the inequality for ell in [0,B]. The formula also holds for V=0. Replacing V by max(0,h-4h^2-s) therefore gives a necessary capacity condition under a fixed positive defect. This is precisely LIX's moment inequality, now integrated uniformly, not an extrapolation from the two local boxes.

Use the inherited static envelope E(T) of Gruslys–Letzter and its parametrization T(u)=(u^4-u^2+2u)/(2(1+u^2)^2), E(T(u))=u/(1+u^2)^2, u>=1. E(T)=T up to T=1/4. Its integral is 1/48+pi/128, as established in Junqi's global audit. T(u) increases and E(T(u)) decreases. For every order the normalized lifetime score is bounded in the limit by the integral of min(E(T),h,K) for T>=1/4, and min(T,h) before 1/4. The prefix cap loses (1/4-h)^2/2. On a late interval [T(u_i),T(u_{i+1})], the uniform loss is at least its time width times [E(T(u_{i+1}))-cap]_+, where cap is an upper bound on both the minimum of h and K throughout the interval. Ignoring all losses outside u in [1,2] is safe.

## 3. Uniform finite arithmetic certificate

First cover all h<=0.1945 by the static cap alone, with 10000 right-endpoint rectangles on u in [1,2]. This gives a strict upper 0.04372152544926682. For s=.043009, the ceiling of H(s) in units 1e-6 is .194806. The remaining h range is covered by 306 closed cells of width 1e-6. In each cell [h_l,h_u] use V_upper=max(0,h_l-4h_l^2-s) since h>=1/8, and h_upper=h_u. Use 10000 closed time cells from u=1 to u=2. At the left time endpoint mu is maximal and mu(1-mu) is maximal since 0<=mu<=1/2. Thus A<=2h_u mu_left, B<=mu_left(1-mu_left). Evaluate the cap with all three upper inputs. The time width and right-hand static envelope are rounded down to scale R=10^15, A,B,V,h are rounded up, and the square root is rounded upward by integer isqrt and a correction. Multiply downward width and downward loss, floor the result again. These operations give an exact lower bound on the integrated deficit. The prefix loss uses h_u. The full h cover is contiguous and the minimum loss across all cells and the low-h regime is taken, not their sum. Finite lattice approximations converge uniformly for these fixed finite partitions; the same asymptotic statement holds at a limiting threshold sigma>=s by passing to a subsequence with converging h and sigma and using the closed inequalities and finite time cells in the limit. In particular no equality at the threshold is lost due to graphon sampling. For finite graphs the normalized score has uniform o(1) corrections inherited from the static envelope and the Riemann lattice.

Pi is upper bounded by 355/113; the code proves the rational bound by the alternating Machin arctangent series. The final certified leading upper is
 U(.043009)=7411765309987321/169500000000000000
          =0.04372722896747682...,
 strictly below the rational lower endpoint 0.0437272942214410 of B_* by 22121093857/339000000000000000=6.5253964e-8. Hence all triangle-free prefix sequences with limiting sigma>=.043009 are excluded from attaining B_*. In the marked-law formulation of Junqi, using its finite approximation theorem, this also establishes C(s)<B_* for s>=.043009. At s=.04302, a coarser 143-cell h cover gives U=2964636527886619/67800000000000000=.04372620247620382, gap 1.0917452e-6. At s=.04301 the finer cover gives .04372711728583782. The fine s=.043008 trial fails to establish a strict gap; this is not evidence for a counterexample. The static-only method first passed at .04313 among the tested thresholds (lower thresholds are not claimed impossible for that method). Therefore the moment bound genuinely extends the proven high-defect exclusion beyond the static-only tested threshold. No claim is made that the smallest possible threshold is .043009.

## 4. Reproduction and limitations

From this directory, with Python 3 and assertions enabled:
```
python3 -S replay_budgets.py
python3 -S replay_LX.py
python3 -S box_replay.py
python3 -S integrate.py
python3 -S moment_integral.py
```
The first two are the fixed exact replays. The latter scripts give exploratory width/threshold scans, including failures. No SciPy or third-party library is used for the certified replays. The interval variants are explicit copies of the pinned LIX formulas with interval arithmetic. Results logs retain all completed trials. The uniform integral uses the cheap cut-independent LIX moment constraint, not the 52-variable moment LP over all outer boxes. Neither the full all-support outer cover nor uniform exclusion for 0<s<.043009 is established. No new global upper bound, no paper update, no formal Lean proof. Main research branch report; source bundle accompanies it. Further work should target the small-defect region and avoid counting isolated local certificates as global integration.