# Phase XXIV: linear missing-edge stability via degree layers and corner-path exclusion

Status: analytic proof of a linear-error comparison for nondegenerate cuts, plus a strictly larger certified near-Mantel replacement interval. NOT a proof of strict improvement for every incomplete high-density prefix, or of the global conjecture. All scores use the prefix-only lifetime objective Q of XVIII–XXIII. The complete-bipartite profile F and its uniform O(1/n) approximation are the results of junqi/bipartite-optimum/BIPARTITE_OPTIMUM.md.

## 1. Notation and degree-layer lemma

Normalize vertex mass by n and edge counts by n^2. Fix an arbitrary cut with masses a,b, a+b=1, original triangle-free prefix density h, internal prefix mass i, and missing cross mass D=ab-h+i. For each vertex v let m(v) be its original missing cross degree divided by n. On each side the integral of m is D. Let l(v) be the current live OLD cross degree divided by n; it is nonincreasing during the suffix. Let k_A,k_B count only internal SUFFIX insertions on each side so far, normalized by n^2, and r_A=sqrt(2k_A), r_B=sqrt(2k_B). These are at most a,b respectively.

For a side of mass a with k>0 and r=sqrt(2k), let U(lambda) be vertices of live degree <=lambda and Z(lambda) vertices of original missing degree >lambda. If a current internal edge uv has l(u)>lambda then m(v)>=l(u)>lambda: every live old cross neighbor of u must be a missing original cross neighbor of v, or the current triangle would kill that edge. Hence the k inserted internal edges lie either inside U or incident to Z. Therefore k<=|U|^2/2+a|Z|, and (r-|U|)_+<=2a|Z|/r. Select the lowest-live-degree vertex mass r, permitting fractional selection of the last vertex (all vertex integrals use uniform mass 1/n). Its live-degree integral E is exactly the integral over lambda>=0 of (r-|U(lambda)|)_+. Layer cake yields E<=2aD/r. For r=0 take the empty set with E=0. The same argument applies to B. This estimate does not count a lost edge once per witness.

## 2. Two path bounds

Fix r0,eta>0 with eta<min(a,b). Write c=max(a,b) and kappa=2c/eta. A corner is any suffix state where r_A<r0 and b-r_B<eta, or the symmetric condition. A path avoiding corners has the following comparison:
Q(H,pi)/n^4 <= F(a)+i/2+[2h*kappa+(1/2-h)*4c/r0]D+O(1/n). (G)

Proof: discard all original missing cross insertion slots and the first ceil(kappa D n^2) internal insertion slots on EACH side (or all if fewer). Replay the remaining side labels on the complete cut J, using canonical nested clique expansion. At a retained slot put k'_A=max(0,k_A-ceil(kappa D n^2)/n^2), and similarly B; write r'_A=sqrt(2k'_A). The canonical activated mass is at most r'_A+2/n (with zero if no insertion); analogous B. Select the lowest-live-degree sets of mass r_A,r_B, except omit a set when its r' is zero. The cross-live count is bounded by the product of the complement masses plus the sum of live-degree integrals of the selected sets, by charging each live pair touching either set at most to this sum. If a selected set has r>=r0 its error is <=2cD/r0. For a selected A-set of r_A<r0 the opposite complement mass is at least eta by the no-corner hypothesis, and r_A-r'_A=2 ceil(kappa D n^2)/[n^2(r_A+r'_A)]>=kappa D/r_A. The enlargement of the A complement therefore pays its entire E_A<=2aD/r_A. The symmetric statement pays E_B; when both are small the product enlargement includes both linear terms and a nonnegative cross term. When D=0 the errors are zero. Thus at each matched slot the original cross-live density is bounded by the canonical density plus 4cD/r0+O(1/n), and the old internal live mass is at most i. Discarded slots number at most (D+2kappa D)n^2+2 and reward at most h n^2 each; unmatched completion slots of J have nonnegative reward. The prefix difference plus hD is hi-(D-i)^2/2+O(1/n^2); the i contribution over internal slots is at most (1/2-h)i. Drop the nonpositive square. Using the uniform F approximation proves (G).

For a path entering the A-small/B-nearly-complete corner, let t* be a corner state and put T=(1/2-h)-(b-eta)^2/2. Then
Q(H,pi)/n^4 <= (ab)^2/2 + a b^3/6 + h r0^2/2 + T a eta + i/2 + [2b^2+2bT/(b-eta)]D+O(1/n). (C)
The symmetric inequality exchanges a,b.

Proof: all original cross insertion rewards are bounded by hD. Before and through t*, the A-internal slots have mass at most r0^2/2, each cross-live reward <=h. On B-internal slots, the degree-layer lemma on B alone gives cross-live density <=a(b-r_B)+2bD/r_B. Right Riemann sums, or the decreasing integrand bound on intervals of width 1/n^2, bound their total by the integral over k in (0,b^2/2] of a(b-sqrt(2k))+2bD/sqrt(2k), equal to a b^3/6+2b^2D. At t* the cross-live density is at most a eta+2bD/(b-eta); it cannot increase. The remaining internal slots have mass at most T since k_B(t*)>=(b-eta)^2/2. Add at most i per internal suffix slot. Again the prefix difference plus hD is hi-(D-i)^2/2+O(1/n^2), so the internal-prefix penalties sum to at most i/2. This proves (C). No fixed-side order of original events was assumed.

## 3. Uniform linear-error theorem

Fix 0<epsilon<=1/2 and restrict to cuts with min(a,b)>=epsilon. Put p=min(a,b), q=max(a,b). The best one-side-first complete-cut score is (ab)^2/2+p q^3/6. The optimal F(a) exceeds this by at least p^5/(72q): use a clique expansion on q until size q-k, then all of p, where k=p^2/(6q), and finish. Compared to the one-side-first construction its gain is k p^3/6-p(q k^2/2-k^3/3)>=k p^3/12. Hence the uniform gap is at least epsilon^5/72. Choose eta<epsilon/2 and r0>0 so r0^2/8+eta/2<epsilon^5/72. Since h<=1/4 and T<=1/2, every corner-path constant term in (C) is <=F(a), and its D coefficient is uniformly bounded. The no-corner bound (G) likewise has uniformly bounded coefficient. Thus for some C_epsilon depending only on epsilon,
Q(H,pi)/n^4 <= F(a)+i/2+C_epsilon D+O(1/n).
The finite rounding constants can be chosen uniformly over the cut and suffix. This proves the improvement from square-root error to linear missing-edge error for the global complete-cut comparison. It does not prove that the error is nonpositive.

A sufficient strict replacement criterion follows: for a family of cuts in this compact range, if F(a)+i/2+C_epsilon D lies strictly below an attainable complete-bipartite score by a fixed margin, then for all sufficiently large n the original Q is strictly improved by a complete-bipartite replacement. A similar criterion follows directly from the sharper maximum of (G) and (C). A zero-gap family, especially one approaching the maximizing split, is not settled.

## 4. Exact near-Mantel extension

Use the improved cut lemma from XXIII: for delta=1/4-h, an arbitrary triangle-free prefix admits a cut with i<=I(delta), where I(delta)=z sqrt(2delta)+z^2/4, z=4delta/(1/2-sqrt(delta)). Recall D=delta+i-(a-1/2)^2.

Take d=24/10^6, s0=51/10000, c0=1/2+s0, a0=1-c0, z0=4d/a0, I0=z0*(7/1000)+z0^2/4, e=d+I0. Exact rational checks show (7/1000)^2>2d and s0^2>e. Consequently whenever delta<=d, the chosen cut satisfies i<=I0, |a-1/2|=s<=s0, D<=e-s^2. Put A0=1/4+d, r0=1/20, eta=21/1000, kappa0=2c0/eta, C0=kappa0/2+4c0 A0/r0, and T0=A0-(a0-eta)^2/2. From XXIII, J0=283/1536, Fbal=1/32+J0/16, and F(a)<=Fbal+K s for K=J0(1+s0)/4. Complete the square in (G):
Ugood=Fbal+I0/2+C0 e+K^2/(4C0)=0.043648098764553944...
Bound both orientations of (C) by
Ubad=1/32+c0^2/24+r0^2/8+T0 c0 eta+I0/2+[2c0^2+2c0 T0/(a0-eta)]e
=0.043674777526185295...
The known explicit replacement with p=7/16,q=9/16 and initial q-clique size 1/2 has score B0=2863/65536=0.0436859130859375. Exact arithmetic gives B0-max(Ugood,Ubad)>11/10^6. Thus for sufficiently large n, all prefixes with h>=0.249976 admit strict replacement gain (uniform normalized asymptotic gap >=0.000011135559752...). This widens the previous XXIII band by factor four and XXII by factor 48. The low-density exclusion of XXIII is unchanged.

## 5. Remaining scope

The positive-gain criterion is conditional away from the certified near-Mantel interval. In particular neither a universal same-cut repair nor strict improvement of every nonextremal high-density prefix has been shown. The remaining candidate density interval is (0.1935,0.249976), still including the benchmark optimizing split near density 0.245455. The O(D) comparison is one-sided; a signed defect penalty or a stronger joint structural inequality is still needed. Verification consists of exact rational certificate arithmetic and finite checks of the degree-layer inequality; no Lean kernel verification or improvement of the repository's global C* upper bound is claimed.
