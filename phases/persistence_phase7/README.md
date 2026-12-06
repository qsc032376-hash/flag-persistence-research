# Phase VII — A strict temporal gap below the static envelope
Research draft, 2026-12-05. Not externally reviewed or formally verified.

## Main result
With the definitions and the Phase VI asymptotic reduction, for every field,

C_* <= 1/48 + pi/128 - 9/20000000000.

This is a strict but very small improvement of the previous global upper bound. It does not settle complete-bipartite optimality. The Phase V restricted integral formula also gives a certified rational lower bound C_*>0.0437272 (see section 5). The decimal estimate of the optimum from Phase V remains a numerical estimate, not an interval-certified optimizer.

## 1. Transfer to the nontriangular-edge objective
Let T(G) be the number of edges in no triangle, and Q_n the maximum of sum T(G_i) over complete edgewise filtrations. From Phase VI section 4, for every fixed K,eta>0, Q_n >= M_n - O(n^4/K) - O(K eta n^4) - o(n^4). Also beta_1(G)>=T(G)-n for every field, giving M_n>=Q_n-O(n^3). Sending n to infinity, eta to zero and K to infinity shows Q_n/n^4 -> C_*.

The Phase VI static nontriangular-edge bound is T(G)/n^2 <= E(e(G)/n^2)+o(1) uniformly; for t<=1/4, E(t)=t. Above 1/4 the continuous envelope E(t) is the maximum bc over a+b+c=1, a,b,c>=0 and a^2/2+b(a+c)>=t. Its integral is 1/48+pi/128, as computed in Phase VI, using the Gruslys–Letzter theorem.

## 2. Normal form for Q_n
When an edge is added without completing any triangle, T increases by one. When an edge is added completing a triangle, the new edge is triangular and some existing edges can become triangular, so T cannot increase. If a triangle-creating insertion f immediately precedes a non-triangle-creating insertion e, swap them. Both insertion types remain unchanged, by monotonicity of common-neighbor sets, and the only changed intermediate T value increases. Repeating yields an optimal Q_n filtration with a triangle-free prefix H and a suffix of triangle-creating insertions. All nontriangular edges during the suffix are edges of H. In particular T(G_i)<=min(i,e(H)).

## 3. Elementary stability and later-time bound
Set delta=3/100000 and eta=7/1000. Let H be triangle-free and e(H)>=(1/4-delta)n^2. Choose a vertex of maximum degree d, A its neighborhood and B its complement. A is independent in H. Write I=e(H[B]), D=|A||B|-e_H(A,B). Since sum of degrees over B is e(H)+I <= d(n-d), we have I<=delta*n^2, D<=2delta*n^2 and |d/n-1/2|<=sqrt(delta). Thus each side has size at most Cn where C=506/1000>1/2+sqrt(delta).

Let G be a graph later in the normal-form filtration, with t=e(G)/n^2 in [339/1000,341/1000]. At most D cross edges are missing. Call a vertex bad if it misses more than eta*n cross neighbors; there are at most 2D/(eta*n)<=4delta*n/eta bad vertices. Let x and y denote the proportions (relative to n) of vertices in A and B whose internal G-degree is greater than eta*n. The number of internal edges of G is at least (t-1/4)n^2. On the other hand all internal edges with a low internal-degree endpoint number at most eta*n^2, and the remaining edges number at most (x^2+y^2)n^2/2. Thus x^2+y^2>=2(t-1/4-eta)>=0.164.

A nontriangular cross edge uv between two nonbad vertices forces both endpoints to have internal degree <=eta*n: all internal neighbors of either endpoint must be missing cross neighbors of the other, or a triangle would exist. Consequently the number of such edges is <= (C-x)(C-y)n^2. A cross edge incident to a bad vertex contributes at most Cn possibilities per bad vertex, for a total <=4Cdelta*n^2/eta. The nontriangular internal edges are a subset of the original internal edges of H, of which there are at most delta*n^2. Therefore

T(G)/n^2 <= (C-x)(C-y)+4Cdelta/eta+delta.

To maximize the first product, radially reduce (x,y) to length R=sqrt(0.164), which only increases the product; both coordinates remain in [0,C]. If s=x+y at that length, the product is C^2-Cs+(s^2-R^2)/2, convex for s in [R,sqrt(2)R]. Its maximum is at most max(C(C-R),(C-R/sqrt(2))^2). Use R>0.404, R/sqrt(2)>0.286. Rational arithmetic gives

T(G)/n^2 <= 211107/3500000 < 61/1000.

## 4. Integrate the strict deficit
Take an optimal Q_n filtration in normal form. If e(H)<(1/4-delta)n^2, T/n^2<=min(t,1/4-delta), so the loss from the static envelope on [1/4-delta,1/4] is at least delta^2/2 in the limit. Outside that interval use the static envelope bound.

Otherwise section 3 applies throughout t in [0.339,0.341]. The Gruslys–Letzter construction with parameter u=9/4 from Phase VI has t_w=6417/18818>0.341 and bc=576/9409>0.061. It is feasible in the relaxed envelope optimization at every t in this interval, so E(t)>=576/9409. The loss on this interval is at least (0.341-0.339)(576/9409-0.061)=2051/4704500000, greater than delta^2/2. Outside the interval again use the static envelope. Uniform error o(1) and Riemann sums justify both area comparisons regardless of the sequence of cases with n. Hence the limit is bounded by the integral of E minus delta^2/2=9/20000000000. QED, conditional on the Phase VI reduction and published extremal theorem.

## 5. Rational lower certificate and finite verification
Using the Phase V integral F(x) at x=432584/1000000, transform its double integral to the unit square: integrand max(x^2 h_1(s),(1-x)^2 h_1(t)) times x(1-x), where h_1 is nonincreasing and equals 3/16 up to 3/4 and s(1-s) thereafter. Right-endpoint grid sums are lower bounds; left-endpoint sums are upper bounds. At N=100000 the program computes both exactly as rationals using a linear-time merge. In particular F(x)>0.0437272. This certifies a lower bound without trusting floating-point quadrature. It does not bound the optimum of F from above by the left-endpoint sum at this one x.

For n>=3 define insertion time b_e and first triangle time d_e=min over w not in e of max(b_e,b_uw,b_vw), where e=uv. Then exactly sum_i T(G_i)=sum_e(d_e-b_e). The code checks this identity on an optimal filtration recovered by a labeled-state DP and verifies the normal form for all graphs with n=3..6. These are finite tests of a new objective, not new finite Betti-optimality results.

## Reproduction
Run `python verify.py` (standard library only). `verification.txt` records the actual run, `results.csv` the finite DP results. References: Beers–Botnan, SoCG 2025 DOI 10.4230/LIPIcs.SoCG.2025.14; Gruslys–Letzter, arXiv:1605.00528. The bound's improvement is only 4.5e-10, so most of the ~3.77% relative gap remains. No n>=10 full-state verification, external review, Lean certification, novelty certification, or GitHub update was undertaken. The next target is a much stronger bound using the lifetime ordering and multiple time constraints simultaneously.
