# Phase XVII — Mixed-class bound and signed second-order exclusion on the P4 face

Research draft. This is a new inequality for the prefix-only disjoint-edge-pair objective, conditional on the restricted bipartite formula F and existence of Phi established in Phases V and XII. It does not depend on the Phase XVI many-isolate repair theorem. No claim of external review, novelty, Lean certification or general C5 exclusion.

## Setup
Take the C5 weight vector (a,b,c,0,e), with nonnegative entries summing to one. The prefix has precisely the complete class pairs AB, BC, AE. Thus its bipartition is (A union C, B union E), missing CE. Put s=c+e, t=c/s if s>0, m=a+b. Phi is the asymptotic optimal normalized count of disjoint successful pairs (prefix edge first, later disjoint edge, prefix edge still triangle-free after the later insertion). F(x) is the corresponding spanning complete bipartite optimum. Each matching on a four-set contributes at most one successful pair. The count differs from the all-pair prefix-only lifetime objective by O(n^3).

## Theorem 1 (mixed-class comparison)
For s>0,

Phi(a,b,c,0,e) <= t F(a+s)+(1-t)F(a)+ce K,

K=m^2-(a^2+b^2)/2+c(a/2+b)+e(a+b/2) <= 3/4.

If c=0 or e=0, the prefix is a spanning complete bipartite graph on the positive classes (with the zero-edge case interpreted as F(0)=F(1)=0); equality holds in the comparison. F is symmetric about 1/2.

Proof. For any order separate successful disjoint pairs into those involving only A,B, those involving C but not E, those involving E but not C, and mixed pairs involving both C,E. Denote the normalized contributions with exactly j C endpoints and no E endpoint by P_j, and those with exactly j E endpoints and no C by Q_j. Let P_0=Q_0 denote the core contribution. All are nonnegative. Restrict to A,B,C and expand the C class by 1/t, leaving the core masses fixed. Every original successful pair survives restriction and has at least (1/t)^j times its normalized contribution in the expansion. To justify noninteger factors, take arbitrarily large integer clone multiplicities with common core multiplicity and with the required rational ratio on the small class, or approximate these ratios. Order the clone edge blocks in the restricted original order, preserving the required triangle-free prefix, and finish the within-vertex clone edges last. A triangle witness for a retained pair cannot arise earlier: triangles with three distinct original vertices correspond to original triangles, and triangles with repeated original vertices require an internal clone edge not yet inserted. The expanded prefix is spanning complete bipartite with part masses a+s and b. The same argument for E uses factor 1/(1-t) and part masses a and b+s. Taking limits yields

t F(a+s)+(1-t)F(a) >= P_0 + sum_{j>=1} (t^(1-j) P_j+(1-t)^(1-j) Q_j).

One can apply this argument to every finite order and then take limsup, without assuming convergence of individual P_j. In particular all unmixed contributions are covered; there is additional surplus from the j=2 terms. Prefix pairs on two C and two B vertices contribute exactly two matchings regardless of prefix order, so P_2 >= c^2 b^2/2 asymptotically. Similarly Q_2 >= e^2 a^2/2. The surplus is therefore at least ce(a^2+b^2)/2.

For mixed contributions, classify the four vertices. With one C, one E and two core vertices, there are at most two matchings with a prefix edge (for all three choices AA, AB, BB). Thus the contribution is bounded by ce*m^2. With two C, one E, one A there is at most one such matching; with two C, one E, one B at most two. This gives c^2 e (a/2+b). For one C and two E the symmetric bound is ce^2(a+b/2). There is no prefix edge on a four-set containing only C and E. These are all possibilities. Subtract the surplus to obtain K. Since a^2+b^2>=m^2/2 and a/2+b, a+b/2 <=m, K<=3m^2/4+sm=3/4-s/2-s^2/4<=3/4. QED.

This comparison holds for every ordering of the prefix and every subsequent edge ordering, not only canonical or block schedules.

## Theorem 2 (signed quadratic bound)
Let alpha be the smaller unique maximizer of F, B=F(alpha). For 17/40<=a<=a+s<=11/25,

Phi(a,b,c,0,e) <= B - (9/40)(a+c-alpha)^2 + (21/40)ce.

In particular if (a+c-alpha)^2>(7/3)ce, then Phi<B.

Proof. On I=[17/40,11/25], F''<=-9/20 and alpha lies in I, as verified by the exact rational certificate below. Taylor's theorem gives F(x)<=B-(9/40)(x-alpha)^2 for x in I. The weighted second moment identity

t(a+s-alpha)^2+(1-t)(a-alpha)^2=(a+c-alpha)^2+ce

then gives the bound via Theorem 1. The c=0 or e=0 cases follow directly. QED.

An explicit strictly excluded positive P4 vector is (a,b,c,d,e)=(.426,.572,.001,0,.001). Using alpha in (.43258,.43259), the guaranteed gap B-Phi is at least .00000648069. No new global constant bound is implied. In particular the bound is positive rather than negative in its ce term at a+c=alpha; balanced-split second-order stability remains OPEN.

## Exact rational calculus certificate
Phase V expresses F, for x<=1/2, as

F(x)=x^4/3-x^3/2+x/6+sum_{k>=1} C_k*x^(2k+3)*(1-x)^(1-2k),

where C_k=A_k/8 times integral_(1/2)^1 (1+v)*v*(1-v^2)^k dv, and A_k=binom(2k,k)/(4^k*(2k-1)). This follows by expanding 1-sqrt(1-z) in the J(r) integral and substituting v=sqrt(1-4u). The coefficients are positive rational numbers and C_k <= (3/4)^k/8. The series and its first two derivatives converge uniformly on I, by a geometric majorant with polynomial factors k,k^2. On I the polynomial base second derivative 4x^2-3x is increasing; every positive series term has an increasing second derivative there (differentiate the product x^A*(1-x)^(-b), A=2k+3, b=2k-1). Thus F'' is at most its value at R=11/25.

For derivative order d=0,1,2, the omitted terms after N are bounded at a point x by

x^3*(1-x)/8 * (5/x+2/(1-x))^d * sum_{k>N} k^d * z^k,

where z=(3/4)*(x/(1-x))^2. This follows from A<=5k and b<=2k, b+1<=2k and the explicit product derivatives. Closed geometric tail sums are implemented in verify.py. With N=24 and exact Fraction arithmetic, the assertions F'(17/40)>0, F'(11/25)<0, F''(11/25)<-9/20 hold. The same code gives the sign bracket .43258<alpha<.43259 using the uniqueness from Phase V. The displayed decimals are approximations to rational certificate bounds, not the basis of the assertions.

## Reproduction and limitations
Run `python verify.py`. It checks all 10 mixed four-vertex class multisets, 316250 integer simplex grid points for the K bound (the algebraic proof covers the continuum), and the rational derivative and example-gap assertions. It does not recompute earlier large searches, prove the global Betti/lifetime equivalence, or establish the Phase XVI many-isolate theorem. No GitHub changes. The next problem is to bound the mixed-class contribution at the balanced split more tightly, incorporating the death-time constraints of the missing CE rectangle instead of just counting possible matchings.
