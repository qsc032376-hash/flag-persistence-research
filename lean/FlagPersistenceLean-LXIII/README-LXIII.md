# LXIII — Nonuniform diffuse holes and stronger continuous support covers

## Scope
The unrestricted asymptotic equality and full positive-defect rigidity remain open. This phase strengthens Junqi's small-hole theorem for bipartite hosts to nonuniform missing degree distributions and extends the nontrivial support query of LXII to larger current omission budgets. It does not give a new unconditional global upper constant or a Lean kernel proof.

## 1. Diffuse-hole theorem
Let H be a bipartite designated triangle-free prefix with side proportions alpha,beta=1-alpha, both bounded away from zero. Let kappa be the fraction of all cross pairs missing in H, and K the maximum, over vertices of either side, of the fraction of the opposite side missing in H. Work along a sequence with fixed limiting alpha,kappa,K, 0<kappa<=K<=1/16. Let A=alpha^2+beta^2 and mu=alpha^2 beta^2/A. Then

    limsup Q*(H)/n^4 <= F(alpha) - (alpha beta)^2 kappa^2/2
       - alpha beta [mu kappa^3/(6 K^2)
          - A K^2 (17/2 + log(1/(2K)) + 6 sqrt(2K))].                 (1)

F is the complete-biclique restricted leading optimum. This extends the small-hole argument in Junqi's QUALITATIVE_RIGIDITY.md; it does not require biregularity. The new weak-weak estimate and nonuniform hole penalty are proved below. All asymptotic quantities can be obtained by taking limits of the finite normalized counts, uniformly in suffix states by compactness. Equivalently use the finite proportions in each step and an O(1/n) clique-growth approximation, with limits of the integrals justified by bounded Riemann integrands for fixed K>0.

At a suffix state call a vertex inactive if its current internal degree is zero, weak if positive and at most K times its own side size, strong otherwise. On each side let u,v,w be their fractions, a=v+w=1-u. A strong vertex has no live original cross neighbor: its internal neighbors would all have to belong to that opposite vertex's original missing set. A weak vertex has at most a K fraction of live neighbors on the opposite side: all would have to be missing original neighbors of any chosen internal neighbor. The fraction of holes in the inactive-by-inactive rectangle is at least [kappa-K(a_A+a_B)]_+, by subtracting the incident holes of the two active sets. Thus with ell denoting live cross fraction,

    ell <= u_A u_B - [kappa-K(a_A+a_B)]_+
         + v_A min(K,u_B)+v_B min(K,u_A)+K min(v_A,v_B).             (2)

Let x_i=sqrt(2 I_i), where I_i is current internal edge count divided by its own side size squared. Then x_i<=a_i and x_i^2<=w_i^2+v_i(K+min(w_i,K))<=w_i^2+2Kv_i. The first counts only active endpoints; the second bounds strong-strong pairs by w_i^2 and uses the weak degree sum plus weak-strong edges. Put t_i=a_i-x_i>=0, r_i=(x_i-w_i)_+. Then v_i<=t_i+r_i, r_i<=sqrt(2Kv_i)<=sqrt(2K), and r_i<=2K/x_i for x_i>0. AM-GM gives sqrt(2Kv_i)<=v_i/2+K, hence t_i>=(v_i/2-K)_+ and v_i<=2t_i+2K.

Write P=(1-x_A)(1-x_B)=(u_A+t_A)(u_B+t_B). Each weak-inactive term in (2) is <=t_i u_j+K r_i. Improve the earlier 8 K^2 weak-weak error to 3 K^2: with v=min(v_A,v_B),

    K v - t_A t_B <= K v - (v/2-K)_+^2 <= 3 K^2.

For v<=2K this is immediate, and otherwise the difference equals 3 K^2-(v/2-2K)^2. Dropping the hole penalty gives ell-P<=3K^2+K(r_A+r_B). On the early region x_A+x_B<=1-6K, keep the hole penalty. Put t=t_A+t_B. Since P-u_Au_B>=t(1-x_A-x_B)/2 and all weak terms together are <=K(v_A+v_B) (bound by counting all live edges incident to weak vertices),

    ell-P <= -[kappa-K(x_A+x_B)]_+ +4K^2
               +[3K-(1-x_A-x_B)/2]t
            <= -[kappa-K(x_A+x_B)]_+ +4K^2.

Here the positive-part map is 1-Lipschitz, and a_A+a_B=x_A+x_B+t. In the complementary region [kappa-K(x_A+x_B)]_+<=6K^2 because kappa<=K. Combining both regions,

    ell-P <= -[kappa-K(x_A+x_B)]_+ +9K^2
             +K(r_A+r_B) 1_{x_A+x_B>1-6K}.                          (3)

To integrate, compare to a biclique order on the same parts, reproducing the internal side labels but expanding a clique within each side. At the same internal counts its live fraction equals P+O(1/n), uniformly (the minimum number of activated vertices supporting i edges is the least t with binom(t,2)>=i, with zero for i=0). Original-prefix plus missing-cross insertions in H earn at most h(h+1)/2+h D_raw, where h=|E(H)| and D_raw is the raw hole count. The complete prefix earns (h+D_raw)(h+D_raw+1)/2; their difference is at least D_raw(D_raw+1)/2. This gives the first explicit quadratic penalty in (1). The biclique comparison order's leading score is at most F(alpha), by the established restricted theorem and lifetime-to-Betti leading comparison.

Normalize internal-event time by n^2. Each side's marginal clock is alpha_i^2 x_i dx_i. Total clock is A/2 in the limit. For 0<=z<=1, time before x_A+x_B first crosses z is at least mu*z^2/2, since alpha^2 x_A^2+beta^2 x_B^2>=mu(x_A+x_B)^2. Integrating this bound over levels from 0 to kappa/K yields

    integral [kappa-K(x_A+x_B)]_+ dt >= mu*kappa^3/(6K^2).

For the r terms in (3), let b=sqrt(2K), c=1-6K; c>b for K<=1/16. During a side's own events, integral x_i r_i dx_i<=2K. On late events of that side, x_j>c-x_i; bound r_j<=2K/(c-x_i) for x_i<c-b and r_j<=b otherwise. Its marginal integral is at most

    2K log(c/b)+b(1-c+b) <= K log(1/(2K))+2K+6K*b.

Summing both sides and multiplying by K yields A K^2[4+log(1/(2K))+6b]. The 9K^2 term contributes (9/2)A K^2. Multiply the internal-clock bound by alpha beta and add the prefix penalty to obtain (1).

## 2. Exact threshold corollaries
If K<=c*kappa for a fixed c>=1, the bracket of (1) is bounded below by

    kappa [ mu/(6c^2) - A c^2 kappa (17/2+log(1/(2c*kappa))+6 sqrt(2c*kappa)) ].

The function K^2(17/2+log(1/(2K))+6 sqrt(2K)) increases on (0,1/16]; so does kappa times the displayed parentheses at K=c*kappa. On alpha in [alpha_min,1/2], use mu>=alpha_min^2(1-alpha_min)^2/[alpha_min^2+(1-alpha_min)^2], A<=alpha_min^2+(1-alpha_min)^2, alpha beta>=alpha_min(1-alpha_min). Hence checking only the upper kappa endpoint proves a strictly positive linear loss throughout each interval. The rational log bounds use the atanh series with a geometric tail, after binary range reduction to [1,2], and square roots are rounded upward via integer square root. Actual exact tests in verify_thresholds.py:

| c | alpha_min=1/4 | alpha_min=2/5 |
|---|---:|---:|
| 1 | .001 | .00249 |
| 5/4 | .00039 | .00098 |
| 3/2 | .00018 | .00045 |
| 2 | .000055 | .000137 |
| 3 | .00001 | .000025 |

Each cell is an upper endpoint on 0<kappa<=endpoint; the script prints a positive rational coefficient for the linear loss. In particular c=1 extends the previous .0008 biregular interval, and the other rows cover non-biregular distributions. This does not cover highly concentrated holes.

Connection to the one-edge-triple defect: let D=alpha beta*kappa and let m_H(v) be original missing cross degree normalized by n. For a bipartite H, E f^2=alpha beta-2D+E m_H^2, so sigma=h-E f^2=D-E m_H^2 exactly in finite graph units. Since E_A m_H=D=E_B m_H (integrals over the whole vertex measure restricted to each side), E m_H^2<=K beta D+K alpha D=K D. Thus (1-K)D<=sigma<=D. On each certified region a linear loss gamma*kappa implies loss at least 4 gamma*sigma, for positive limiting sigma. This is not an unrestricted lower defect threshold. The results also hold after deleting o(n) exceptional vertices to reach the stated regime, because the lost original-event pairs are o(n^4) and surviving pairs remain credited in the projected order.

## 3. Exact support-family extension
Keep LXII's support notation and root, with h>=.2447, I<=.000833, L>=.057, x>=y, both k_R,k_S unrestricted in [0,1]. Incorporate the separately valid, independently audited LII capacity inequality (Junqi GLOBAL_CERTIFICATE_AUDIT.md): for tau in [0,1],

    T<=base-K0 L+sum_i C_i d_i-d1^2/(2y^2),
    C0=K0-1,
    C1=max(K0/2+x/y-1-tau B0,K0-1),
    C2=K0+y/x-1+tau B0*r/x,
    C3=3K0/2-1,
    K0=r/y+s/x, B0=s/(2x), base=(1-x^2-y^2)/2.

Dropping the other nonpositive square is valid. For eta,theta>=0 add eta times (xy-L-d0+d1+d2+2d3)>=0, and use -d1^2/(2y^2)<=-theta d1+theta^2 y^2/2. Maximize the resulting affine expression over the missing budgets by exact fractional knapsack. At fixed d the total K0 slope is <=-L+(3/2)D<0; hence use the same lower K0 throughout, and upper all other positive coefficients, lower B0 only for the negative term. Use upper xy and y^2 in the added terms. The implementation takes the minimum with the old LXII dual, and tries tau=0,1/2,1, eta=0,1/2,1,2 and theta=0,min(100,D/Y^2) where Y is the box upper endpoint. All bounds are rational and valid for every point of the box. This combines a subset of the 52-variable rows with an independently valid graph inequality; it is not a claim of optimizing the full 52-variable relaxation or retaining every moment constraint.

Actual complete covers and independent tree replay:

| Current D cap | Nodes | Nonempty leaves | Largest certified upper |
|---|---:|---:|---:|
| .0015 | 8327 | 4164 | .3449346713035203 |
| .002 | 13405 | 6703 | .3449348137776208 |

Both are strictly below .344935<T(2.3)=.3449351811364343. The latter doubles the previous LXII D=.001 budget and covers the full support box and both omission parameters without restricting sigma,V. D=.0025 was attempted but timed out; not certified. As in LXII the same conditional interval [T(2.3),T(2.304)] gives loss >=1.927694541426703e-8 whenever the qualifying cut's current omission cap holds at its start. No unconditional all-prefix integration follows from this conditional result.

## 4. Executed checks and reproduction
- `python3 -S verify_thresholds.py`: all ten rational endpoints pass.
- `g++ -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=undefined verify.cpp -o verify && ./verify`: 1,271,700 exhaustive states for bipartitions 2+2,2+3,3+3, plus 4,000 seeded nonuniform-hole 60+60 examples. Every integer assertion passes; 3,465 tested early states have positive holes. The finite checks validate component inequalities and safely rounded square-root bounds, not exact optimum scores. The small-size positive-hole cases do not themselves meet the tiny certified thresholds.
- `python3 -S replay_support.py`: both fixed covers fully replayed, checking all leaf bounds, tree coverage, usage, and conditional area. No numerical optimizer. `prior/support_cover.py` and `prior/integrate.py` are the inherited LXII modules.

No full small-positive-defect exclusion, no full outer parameter coverage, no new unrestricted constant, no Lean kernel verification. The previous general cut-independent exclusion sigma>=.041074 remains unchanged. The new small-hole theorem excludes an additional restricted structural class, not the entire sigma interval near zero. Next: handle concentrated holes and internal exceptional classes; extend global support queries to larger omission caps and integrate them with a proof that a qualifying cut exists at the credited times.