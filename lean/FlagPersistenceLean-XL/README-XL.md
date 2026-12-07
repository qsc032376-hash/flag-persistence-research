# Lean-XL — Common-neighbor certificates for forced deaths

Scope: arbitrary triangle-free prefix H, arbitrary suffix, prefix-only Q*. The finite forced-death theorem below is unconditional; numerical asymptotic comparisons import the previous static envelope (Lean-X/XII, Phase VI, based on Gruslys–Letzter). That external theorem is not independently reaudited here. Comparison uses B0=0.0437272, strictly below Junqi's certified B*. No unrestricted upper constant improvement is claimed.

## 1. Finite forced-death theorem

Let H have h0 edges, and let J contain H after j missing-pair insertions. Let L be the original edges still in no triangle in J; write P=H minus L, q=|P|. Fix an integer t>=1. Call an H-nonedge uv strong if |N_H(u) intersect N_H(v)|>=t; let W_t be the number of other (weak) nonedges. At least r=max(0,j-W_t) strong pairs have been inserted. One may use the actual number of inserted strong pairs instead for a stronger state bound.

For every inserted strong pair uv, each common H-neighbor z makes a triangle uvz in J. Both uz and vz belong to P. Consequently both endpoints of every such pair have P-degree at least t. Put U={v:d_P(v)>=t}, s=|U|. Then binom(s,2)>=r and
 2q>=ts,
 q>=ts-e_P(U)>=ts-s^2/4.
The first follows by summing P-degrees over U; the second follows because that sum is at most q+e_P(U), and P[U] is triangle-free, so Mantel applies. Let s0 be the smallest nonnegative integer with binom(s0,2)>=r (zero if r=0). The function phi_t(s)=max(ts/2,ts-s^2/4) is nondecreasing for s>=0: the quadratic branch dominates up to 2t and increases there, while the linear branch dominates thereafter. Thus
 q >= ceil(max(t*s0/2,t*s0-s0^2/4)).
This is a uniform dual-style certificate: many inserted pairs force a common degree support in the graph of dead original edges. It does not assume independence of their witness sets or count a dead edge twice as distinct deaths. Compared with degree summation alone the additional Mantel term is useful for small support. It works at every suffix step and for every insertion order, without assuming a bipartition or legal suffix.

## 2. Continuous consequence

Normalize h=h0/n^2, gamma=t/n, w=W_t/n^2, u=j/n^2. Since s0/n>=sqrt(2*(u-w)_+), the finite theorem implies
 q/n^2 >= f_gamma((u-w)_+),
 f_g(r)=g sqrt(2r)-r/2 for 0<=r<=2g^2,
         g sqrt(r/2) for r>=2g^2.
These branches agree at the breakpoint. The function is nonnegative, continuous and nondecreasing in r and g>=0, by the monotonicity of phi_g in its argument and g. For limiting parameters apply the inequality along finite graph sequences; the rounding of t and diagonal terms vanish. In particular a graph at total edge density x>=h has original live mass at most max(0,h-f_gamma((x-h-w)_+)).

Import the previous uniform static envelope E(x) for nontriangular edges at x in [1/4,1/2]. Its parametric form is x=t(v)=(v^4-v^2+2v)/(2(1+v^2)^2), E(t(v))=v/(1+v^2)^2 for v>=1. Here t(1)=1/4, t(infinity)=1/2; t'(v)=(v-1)(3v^2-1)/(1+v^2)^3>=0 and E decreases. Since original live edges are nontriangular, the envelope applies regardless of whether the suffix is normal. Prefix reward divided by n^4 tends to h^2/2; integrate the live bound over the suffix. The resulting upper is
 h/4-h^2/2 - integral_0^{(1/4-h-w)_+} f_gamma(r) dr
 + integral_{1/4}^{1/2} min(E(x),max(0,h-f_gamma((x-h-w)_+))) dx.
For h<=H<=1/4, gamma>=G>0, w<=W, replace h by H, gamma by G, w by W everywhere to get an upper bound: the first baseline increases in h, the subtracted integral decreases in h,w and increases in gamma, and the tail integrand increases in h,w and decreases in gamma. This certificate is valid uniformly for sequences with limiting parameters in the closed box. No fixed-prefix Betti equality is asserted.

## 3. Exact rational implementation

certify.py uses Fraction and integer square root at resolution R=10^12. The lower square-root bound is floor(sqrt(floor(R^2*r)))/R. Substituting it in either branch gives a lower death bound; clip negative roundoff to zero. Integrate the subtracted term by 1000 equal cells and left endpoint lower evaluations; use monotonicity of the true death function, not of the rounded evaluation. Integrate the tail on v in [1,20] with 1900 rational cells of width 1/100; at each left endpoint both E and the true live upper decrease in x, so the minimum of their upper enclosures there times the exact interval length is an upper sum. Beyond v=20 use E(t(20)) times the remaining interval length. Round the resulting total up at scale 10^12 and compare exactly to B0. No floating-point decision.

46 cases executed, 18 passed; see certificate-output.txt. Representative (H,G,W; upper):
 .200,.100,.010: .043598097290
 .200,.150,.030: .043648098593
 .205,.150,.010: .043603003066
 .205,.180,.020: .043635393875
 .210,.200,.010: .043591067940
 .210,.250,.020: .043650725660
 .220,.250,0: .043648930068
All are strictly below B0. Failed cases are retained, not counterexamples. Some passing boxes may be empty or already excluded by other theorems; no claim of novelty of coverage relative to all prior phases.

## 4. Nonbipartite example

A complete C5 blow-up with class masses (.25,.20,.20,.20,.15) in cyclic order has h=.1975, every missing pair has common-neighbor mass at least .15 (except finite rounding), so gamma=.10,w=0 is admissible in the limit. It has positive distance from bipartiteness: the maximum cut can be attained assigning each entire class to one side (the cut objective is affine in each class's split separately, so successively choose endpoints). Every such cut misses at least one cycle pair, with minimum mass .03; cutting four pairs attains that minimum. Hence I/n^2 tends to .03 even at a maximum cut. This example demonstrates that the hypotheses allow macroscopic internal edge mass; it is not claimed to be a previously unresolved individual graph.

## 5. Executed independent validation

g++ -O3 -std=c++17 verify.cpp -o verify && ./verify
For every nonempty labeled triangle-free H on 3..6 vertices, enumerate every J containing H. Compute live edges directly by triangle masks. For every threshold t=1..n-2 with at least one inserted strong pair, check the actual strong-pair support count, both degree inequalities, and the final integer bound. Also check that actual strong insertions are at least max(0,j-W_t), including zero cases. Cumulative columns n, graphs, (H,J) states, nonzero strong-pair threshold comparisons, strict improvement over ceil(ts0/2), largest improvement:
3 6 18 3 0 0
4 46 590 217 9 1
5 433 42734 26684 2389 2
6 6221 8031726 7144766 1039914 3
All assertions passed. Counts are labeled state/threshold comparisons, not graph isomorphism classes. No independent exhaustive optimization of full Q* claimed in this phase.

## 6. Remaining work

This theorem excludes certain macroscopic codegree profiles, including some nonbipartite templates, but not arbitrary concentrated missing rectangles. In particular missing cross edges in a bipartite prefix have zero codegree, so the weak-pair budget can be too large. The certificate imports the prior static envelope and does not improve the unrestricted global upper bound. The finite proof is independent of that envelope and Junqi's transfer. No Lean kernel verification, external review, or novelty certification. Main only; collaborators' branches unchanged. Next target: multiple codegree thresholds simultaneously and a sharp joint bound for weak missing pairs.
