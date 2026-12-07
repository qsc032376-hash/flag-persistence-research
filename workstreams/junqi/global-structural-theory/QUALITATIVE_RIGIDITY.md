# A strict lifetime gap for every asymptotically regular triangle-free prefix

## Statement

Let \(H\) be a triangle-free graph on \(n\) vertices. For an order of the pairs beginning with the edges of \(H\), credit an original edge at each insertion after which it is present and lies in no triangle. Let \(Q^*(H)\) maximize the number of credits. The suffix may interleave internal edges and missing cross edges in any order. Write
\[
 d=2e(H)/n^2,\qquad V(H)=n^{-3}\sum_v(\deg_H(v)-dn)^2.
\]

**Theorem.** If \(n\to\infty\) and \(V(H_n)\to0\), then
\[
 \limsup Q^*(H_n)/n^4\le U=
 \frac{13984847628569851}{320000000000000000}<0.043703.
\]
In particular the restricted benchmark \(B_*>0.0437272\) is separated from all regular limiting degree distributions. This includes approximately regular bipartite graphs with arbitrary patterns of missing cross edges. The conclusion concerns all edge orders through the designated prefix and uses no field assumption. The benchmark comparison uses the [restricted constant certificate](../BIPARTITE_RESULTS.md).

For any fixed \(s\in(U,B_*)\), there are \(v_s>0\) and \(n_s\) such that \(Q^*(H)\ge s n^4\) and \(n\ge n_s\) imply \(V(H)\ge v_s\). Otherwise a diagonal sequence would contradict the theorem. Indeed at least \(v_s n/4\) vertices each have normalized degree at least \(d+v_s/4\), and at least that many have normalized degree at most \(d-v_s/4\). For the centered normalized degree \(Y\) of a uniform vertex, \(|Y|\le1\) gives \(\mathbb E Y_+=\mathbb E Y_-=\mathbb E|Y|/2\ge v_s/2\). Each sign then has the stated tail bound. Equivalently any regular graphon is excluded as the cut limit of benchmark attainments, since the first two moments of normalized degree are edge and two-edge star densities.

## Removing exceptional vertices

Pass to a subsequence attaining the limsup on which \(d\to\delta\in[0,1/2]\) (Mantel). All but \(o(n)\) vertices have degree \((\delta+o(1))n\), uniformly outside the exception set, by Chebyshev with a vanishing threshold, for instance \(V(H)^{1/4}+n^{-1/4}\) centered at \(d\). Delete the exceptions. The remaining degrees still satisfy a uniform bound of this form. Of the original credited pairs (original edge, insertion event), only \(o(n^4)\) use a deleted endpoint. Every other credited pair remains credited in the projected order because vertex deletion preserves absence of a triangle. Thus it suffices to work with a sequence of cores of uniform degrees \((\delta+o(1))n\), writing \(n\) for their new order.

We use three regions. For \(\delta\le .16\), the elementary bound \(Q^*\le e(H)\binom n2\) gives at most \(.04n^4+o(n^4)\). For \(.16\le\delta\le .388\) a cut-independent horizon bound suffices. Above \(.388\) there are two alternatives, according as the core is bipartite or nonbipartite, passing to a subsequence if necessary.

## Missing edges at a prescribed number of survivors

This section supplies the horizon estimate of archived XXIV, XXVI and XXIX in the normalization needed here. Let \(h=e(H)\), \(C=\operatorname{MaxCut}(H)\le(c+o(1))h\), and take any \(k>0\) surviving original edges \(S\) at any state \(J\supseteq H\). Put \(x=k/h\), \(U_S=V(S)\) for the incident vertices, \(z=|U_S|/n\), \(X_w=n-1-\deg_J(w)\) and \(M=\tfrac12\sum X_w\). The following asymptotic estimates have uniform additive errors over all such states when \(\delta\ge.16\).

For each protected edge \(uv\), its two open neighborhoods in \(J\) are disjoint. The number of vertices adjacent to neither endpoint is \(X_u+X_v-(n-2)\). Each \(N_J(w)\) is independent in \(S\), and the cut it induces crosses at most \(C\) edges of \(S\). Double counting gives
\[
 \sum_v d_S(v)X_v=(n-2)k+\sum_w e_S(V\setminus N_J(w))
 \ge (n-2)k+n(k-C)_+.
\]
On \(U_S\), disjointness from a protected neighbor's neighborhood gives \(X_v\ge (\delta-o(1))n-1\). Taking \(D=\max\deg_H=(\delta+o(1))n\), use
\(D\sum_{U_S} X_v=\sum d_S(v)X_v+\sum_{U_S}(D-d_S(v))X_v\).
Outside \(U_S\), every vertex misses a vertex cover of \(S\), of size at least \(k/D\). Adding and dividing by \(2n^2\) yields
\[
 M/n^2\ge \tfrac12[(1-\delta)x+(x-c)_+/2+(\delta-x/2)z]-o(1).
 \tag{1}
\]
Also \(V\setminus N_J(w)\) has \(S\)-degree sum at least \(2k-C\). Its size is \(X_w+1\); summing \(D(X_w+1)\ge 2k-C\) over \(w\) gives \(M/n^2\ge (x-c/2)/2-o(1)\).

Mantel on the support gives \(z^2\ge 2\delta x-o(1)\); the degree bound gives \(z\ge x-o(1)\). For a third bound write \(s=|U_S|\), \(e=e_H(U_S)\). An independent neighborhood in \(H[U_S]\) yields a cut of size at least \(4e^2/s^2\), by averaging the sum of neighbors' degrees and using Cauchy–Schwarz. Extend this cut by independent fair signs on the other vertices. Each edge outside the induced graph crosses with probability \(1/2\), so \(C\ge h/2+\max(0,4e^2/s^2-e/2)\), using also the uniform random cut. The maximum term is nondecreasing in \(e\ge 0\) and \(e\ge k\). Consequently we may use \(z\ge Z-o(1)\) where
\[
 Z=\min\{1,\max(x,\sqrt{2\delta x},
       \sqrt{2\delta}\,x/\sqrt{c-1/2+x/2})\}.
\]
All cut bounds used below have \(c\ge .8\). Set \(v=Z\) if \(2\delta\ge x\), and \(v=1\) otherwise. Let \(f(\delta,c,x)\) be the maximum of zero, \((x-c/2)/2\), and the right side of (1) with \(z=v\) and the error omitted. Since only original edges are designated, their live count is nonincreasing after the prefix. The number of suffix steps retaining at least \(k\) edges is at most \(\binom n2-h-n^2 f(\delta,c,x)+o(n^2)\) for each achievable \(k\); every \(1\le k\le h\) is achievable at least at the prefix. Sum over \(k\) and add the prefix reward \(h(h+1)/2\). The integrand is continuous, including at \(x=2\delta\). This proves
\[
 \limsup Q^*/n^4\le \delta/4-\delta^2/8-
     (\delta/2)\int_0^1 f(\delta,c,x)\,dx.                 \tag{2}
\]

## Dense nonbipartite cores

If \(\delta\ge.388\), the core has minimum degree exceeding \(3n/8\) for large \(n\). Häggkvist's homomorphism theorem maps it into the pentagon. In the nonbipartite case all five classes are occupied. Write \(w_i\) for their normalized sizes and take limits. The following argument bounds the maximum size of any cut; no cut is designated for repair. [Häggkvist, *Odd cycles of specified length in non-bipartite graphs*, North-Holland Math. Stud. 62 (1982), 89–99](https://www.sciencedirect.com/science/chapter/bookseries/pii/S0304020808735527). [Wang, Yang and Zhao, *Triangle-free Graphs with Large Minimum Common Degree*, Theorem 1.3](https://arxiv.org/abs/2408.05547)

Let \(A\) be pentagon adjacency, \(b=Aw\), \(s=b-\delta\mathbf1\). All coordinates of \(s\) are nonnegative by the minimum degree, and their sum is \(2-5\delta\). In particular \(\delta\le .4\). The inverse matrix has entries \(+1/2\) on the diagonal and cyclic neighbors, \(-1/2\) elsewhere, as multiplication verifies. Thus \(w_i\ge \delta/2-(2-5\delta)/2=3\delta-1\). The complete five-class blow-up has normalized edge count
\[
 h_J=\tfrac12 b^TA^{-1}b\le
  5\delta^2/4+\delta(2-5\delta)/2+(2-5\delta)^2/4
  =1-4\delta+5\delta^2 .
\]
For any two-coloring sample a uniform vertex in each class independently. The five chosen vertices have a monochromatic consecutive pair. Its expected total count across the five potential pairs is at least one, so the total monochromatic edge mass in the completion is at least \(\min_i w_iw_{i+1}\ge(3\delta-1)^2\). Passing from the completion to \(H\) drops at most \(h_J-\delta/2+o(1)\) edge mass. Every cut in \(H\) leaves monochromatic mass at least
\[
 (3\delta-1)^2-(1-4\delta+5\delta^2)+\delta/2-o(1)
 =4\delta^2-3\delta/2-o(1).
\]
Therefore (2) applies with \(c=4-8\delta\). The assumptions allow incomplete pentagon blow-ups and arbitrary refinements of their part classes.

## Dense bipartite cores and chronology

Take a bipartition \(A,B\). The equality between the two degree sums and uniform degrees \((\delta+o(1))n\) give \(|A|,|B|=(1+o(1))m\), \(m=n/2\). Every vertex misses \((\kappa+o(1))m\) original cross neighbors, uniformly, where \(\kappa=1-2\delta\in[0,.224]\). Write \(K\) for the maximum such missing degree. The prefix reward and all missing-cross insertion rewards together are at most
\[
 h(h+1)/2+h(|A||B|-h)=[(1-\kappa^2)/2+o(1)]m^4.       \tag{3}
\]
It remains to bound the live original edges during internal insertions. At any given state call a vertex inactive, weak or strong according as its present internal degree is zero, between one and \(K\), or greater than \(K\). Write \(u,v,w\) for their counts on a side divided by \(m\), and \(a=v+w\). In limits \(u+a=1\). A strong vertex has no live neighbor because its internal neighborhood cannot fit in any opposite vertex's original missing neighborhood. A weak vertex has at most \(K\) live neighbors because all of them originally missed any one of its internal neighbors. All live neighbors of an inactive vertex are original neighbors. Thus if \(\ell\) is the live count divided by \(m^2\), its subsequential limiting value satisfies
\[
 \ell\le\min\{1-\kappa,\ (1-\kappa)u_A+\kappa v_A,\
 (1-\kappa)u_B+\kappa v_B,\
 u_Au_B-\kappa(u_A+u_B-1)_+ +\kappa(v_A+v_B)\}.       \tag{4}
\]
For the last bound, the original missing mass in the inactive-by-inactive rectangle is at least \(\kappa-\kappa(a_A+a_B)\), since the complementary pairs touch an active endpoint. All live edges outside that rectangle touch a weak vertex.

If \(I\) is the present number of internal edges on a side divided by \(m^2\), then
\[
 2I\le\min\{a^2,\ w^2+v(\kappa+\min(w,\kappa))\}.    \tag{5}
\]
Indeed internal edges use active endpoints. Twice the number of strong–strong edges is at most \(w^2m^2\); the remaining doubled count equals the weak degree sum plus the weak–strong edge count. These are at most \(v\kappa m^2+o(m^2)\) and \(v\min(w,\kappa)m^2+o(m^2)\).

Divide the subsequence of internal events on each side into \(T=260\) consecutive blocks whose lengths differ by at most one. The blocks on different sides may overlap in time. Sort all blocks by the insertion index of their first event. At the beginning of the block leading to lattice point \((i,j)\), precisely \(i\) blocks of \(A\) and \(j\) blocks of \(B\) have begun, counting the current one. At least \((i-1)_+\) and \((j-1)_+\), respectively, have finished. Each finished block contains \((1/(2T)+o(1))m^2\) events. The live count at the current block's beginning bounds all its event rewards because the score tracks only originals. This remains true if other blocks contribute events during the current block. A subsequence fixes the lattice path and gives limits of all activity fractions at its finitely many block beginnings. Thus (4)–(5) apply there with \(2I_A\ge(i-1)_+/T\), \(2I_B\ge(j-1)_+/T\).

Let \(L_{pq}\) be any upper bound from (4) under (5) for \(2I_A\ge p/T, 2I_B\ge q/T\). Initialize \(D_{00}=0\) and set
\[
 D_{ij}=L_{(i-1)_+,(j-1)_+}+\max\{D_{i-1,j},D_{i,j-1}\},
\]
omitting unavailable predecessors. By (3), the normalized score is at most
\[
  \frac1{16}\left(\frac{1-\kappa^2}{2}+\frac{D_{TT}}{2T}\right).
                                                               \tag{6}
\]
This chronological estimate uses two varying internal insertion counts. Requiring that *both* previously started blocks be complete would invalidate the bound.

## Rational certificates and scope

For (2), use degree cells \([a,b]/R\) of width \(10/R\) and survivor intervals \([j,j+25]/R\), \(R=100000\). Set the scaled cut cap \(c_0=R\) through degree .388 and \(c_0=4R-8a\) for the nonbipartite region. A lower support endpoint, in grid units, is
\[
 l=\min(R,\max(j,\lfloor\sqrt{2aj}\rfloor,
             \lfloor\sqrt{4aj^2/(2c_0-R+j)}\rfloor)).
\]
Both radicals increase with \(j\) and \(a\) at fixed \(c_0\). Set \(t=2a-j-25\) and choose \(v=l\) if \(t\ge0\), otherwise \(v=R\). A valid lower bound on \(4R^2 f\) on the entire cell is
\[
 P_j=\max(0,\ R(2j-c_0),\ 2(R-b)j+R(j-c_0)_++t v).
\]
The signed term uses the minimizing endpoint for the sign of the lower coefficient. Formula (2) is bounded above by \(b/(4R)-b^2/(8R^2)-25a\sum_j P_j/(8R^4)\), since its baseline is increasing and its integral penalty nonnegative. The largest upper bounds are as follows.

| Degree region | Cut input | Maximum rational upper |
|---|---|---|
| \([.16,.388]\) | \(1\) | \(13984847628569851/320000000000000000\) |
| \([.388,.4]\), nonbipartite core | \(4-8\delta\) | \(347573866907899/8000000000000000\) |

For (6), use \(S=12000\), \(\kappa\)-cells of width at most \(30/S\) on \([0,2688/S]\), and a mesh of \(1/120\) on each of \(a,w\), including the endpoint 1. For each box use upper endpoints in (5), with \(v^+=a^+-w^-\), and record \(p=\lfloor T\min((a^+)^2,(w^+)^2+v^+(\kappa^++\min(w^+,\kappa^+)))\rfloor\). For each pair of boxes evaluate (4) upwards using \(u^+=1-a^-,u^-=1-a^+\), lower endpoints in the subtracted hole term, and upper endpoints in every other nonnegative factor. Take the largest such value for each pair of capacity indices, then the upper-tail maximum on the two indices to get \(L\). These calculations use integers in units \(S^{-2}\); all products fit signed 64-bit integers (the largest final comparison is below \(10^{16}\)). The maximum upper in (6) is \(52171688000/1198080000000<0.043547\) in the hole interval \([2670,2688]/12000\). This establishes the theorem.

Reproduce the two certificates from this directory with

```sh
python3 qualitative_horizons.py
c++ -O3 -std=c++17 qualitative_bipartite.cpp -o /tmp/qual-bip
/tmp/qual-bip
```

Outputs are recorded in [qualitative_horizons.log](qualitative_horizons.log) and [qualitative_bipartite.log](qualitative_bipartite.log). The nonbipartite completion mass estimate was derived in [Phase LXXXIII](../../../phases/persistence_phase83/README.md); the support and omission inputs come from [XXIV](../../../lean/FlagPersistenceLean-XXIV/README-XXIV.md), [XXVI](../../../lean/FlagPersistenceLean-XXVI/README-XXVI.md), and [XXIX](../../../lean/FlagPersistenceLean-XXIX/README-XXIX.md).

Full qualitative rigidity still requires excluding high-variance prefixes at every fixed positive normalized edit defect from the family of complete bipartite graphs. A complete bipartite graph with unequal positive side proportions itself has positive degree variance. Thus the necessary spread established here is compatible with the restricted candidate. It supplies a strict gap on an unrestricted structural class, without proving the desired defect implication for all prefixes.

## Biregular holes of positive density, for unequal sides

Say a sequence is *asymptotically biregular* with missing fraction \(\kappa\) if it is bipartite with side sizes \(p/n\to\alpha, q/n\to\beta=1-\alpha\), \(0<\alpha\le1/2\), and every vertex on either side misses a fraction \(\kappa+o(1)\) of the opposite side, uniformly. The same statements hold with \(o(n)\) exceptional vertices by the deletion argument. The following two exclusions address macroscopically incomplete bipartite hosts with unequal degrees between sides.

**Moderate-hole theorem.** For every aspect ratio and \(.02\le\kappa\le.224\),
\[
 \limsup Q^*/n^4\le 7550680656244400/172800000000000000<.043697.
\]
To see this, measure each of \(u,v,w,a\) as a fraction of its own side and \(\ell\) as a fraction of the cross rectangle. A strong vertex on a side now means internal degree exceeding the maximum number of original missing neighbors *on that side of any vertex on the other side*. Its threshold divided by its side size tends to \(\kappa\). Equation (4) then holds exactly in the limit, with the same proof; equation (5) holds with \(I\) normalized by the square of that side size. The prefix and missing-cross upper is \((\alpha\beta)^2(1-\kappa^2)/2\). For a step leading to \((i,j)\), the block's score divided by \(n^4\) is bounded by \(L_{(i-1)_+,(j-1)_+}/(2T)\) times \(\alpha^3\beta\) on an A step and \(\alpha\beta^3\) on a B step. This follows by multiplying the fractions of internal events and live cross pairs. Take a longest path with these direction-dependent weights. The same live tables apply for all proportions.

In the C++ certificate the proportion cells have width \(1/1000\). On each cell maximize the prefix coefficient \((\alpha\beta)^2\) and \(\alpha^3\beta\) at the right endpoint; maximize \(\alpha\beta^3\) at the point closest to \(1/4\). Round each up to the next multiple of \(10^{-6}\), including equality. On \([.04,.224]\), the upper is \(3267180597551000/74880000000000000<.043633\), reached by the enclosure at \(\alpha\in[434,435]/1000,\kappa\in[480,510]/12000\). On \([.02,.04]\) the same procedure uses the finer activity mesh \(1/240\), \(T=600\) temporal blocks and hole step \(12/12000\). Its largest upper, displayed in the theorem, is reached by the enclosure at \(\alpha\in[434,435]/1000\), \(\kappa\in[240,252]/12000\). Integers in the program, including the final comparison, fit signed 64-bit arithmetic. The previous \(10^{16}\) bound on the largest comparison refers to the equal-side certificate.

For \(\kappa\ge.224\) or \(\alpha\le1/4\), the limiting prefix density is at most \(\max((1-.224)/4,3/16)<.1945\). The separate static cap in [Phase X, §4](../../../phases/persistence_phase10/README.md) bounds the score by \(.043722194\) in this range. Its cap \(\min(h,E(t))\) applies to the designated-edge objective for arbitrary suffixes because the number of credited edges is at most both its prefix size and the static number of nontriangular edges. Thus these ranges also miss the restricted benchmark.

**Small-hole theorem.** If \(1/4\le\alpha\le1/2\) and \(0<\kappa\le1/1250\), then
\[
                       \limsup Q^*/n^4\le F(\alpha)-\kappa/25000 .
                                                               \tag{7}
\]
Here \(F\) is the exact restricted leading coefficient at aspect \(\alpha\). In particular these defective hosts admit an asymptotic *linear* loss relative to their own partition, including when the aspect equals the restricted maximizer.

**Proof.** At a pair of internal insertion counts put \(x=\sqrt{2I_A}\), \(y=\sqrt{2I_B}\), with each normalized using its own side. Write \(x_A=x,x_B=y\), \(t_i=a_i-x_i\ge0\) by (5), and \(P=(1-x)(1-y)=(u_A+t_A)(u_B+t_B)\). All calculations below are limiting inequalities. They hold uniformly up to \(o(1)\) along each fixed input sequence by subsequential compactness of the fractions, including for states chosen to maximize any alleged error.

Split the live cross pairs into inactive–inactive, weak–inactive in the two directions, and weak–weak. Their sum is bounded by
\[
 u_Au_B-\kappa(u_A+u_B-1)_+
 +v_A\min(\kappa,u_B)+v_B\min(\kappa,u_A)
 +\kappa\min(v_A,v_B).
\]
Indeed a weak vertex can see at most a \(\kappa\) fraction of the opposite side in live originals. Define \(r_i=(x_i-w_i)_+\) and \(b=\sqrt{2\kappa}\). Capacity (5) gives \(r_i\le\sqrt{2\kappa v_i}\le b\) and, for \(x_i>0\), \(r_i\le2\kappa v_i/(x_i+w_i)\le2\kappa/x_i\). Also \(v_i\le t_i+r_i\). Each weak–inactive contribution is at most \(t_i u_j+\kappa r_i\). If either weak fraction is at most \(8\kappa\), the weak–weak term is at most \(8\kappa^2\). Otherwise \(t_i\ge v_i-\sqrt{2\kappa v_i}\ge v_i/2\) on both sides, giving \(t_A t_B\ge v_Av_B/4\ge\kappa\min(v_A,v_B)\). Consequently \(\ell-P\le 8\kappa^2+\kappa(r_A+r_B)\).

When \(x+y\le1-6\kappa\) the inactive-hole penalty can be kept. We have \(v_i\le t_i+\sqrt{2\kappa v_i}\le t_i+v_i/2+\kappa\), hence \(v_i\le2t_i+2\kappa\). Expanding the product \(P\) gives
\[
 P-u_Au_B\ge[t_A(1-y)+t_B(1-x)]/2.
\]
Write \(t=t_A+t_B\). Equation (4), and \((u_A+u_B-1)_+\ge1-x-y-t\), give
\[
 \ell-P\le-\kappa(1-x-y)+4\kappa^2+
       [3\kappa-(1-x-y)/2]t
 \le -\kappa(1-x-y)+4\kappa^2 .
\]
In the complementary region \((1-x-y)_+\le6\kappa\). Together these estimates give
\[
 \ell-P\le -\kappa(1-x-y)_++14\kappa^2+
     \kappa(r_A+r_B)\,\mathbf1_{x+y>1-6\kappa}.                \tag{8}
\]

Compare to an order through the complete bipartite graph on the same parts. After its complete cross prefix, reproduce the original order's sequence of internal side labels with each side's internal edges in clique expansion order (fill one incident vertex at a time). At its normalized internal counts \(I_A,I_B\) the untouched fractions are \(1-x+O(1/p),1-y+O(1/q)\), since the minimal number supporting \(j\) edges is the smallest \(r\) with \(\binom r2\ge j\), and clique expansion realizes it. Consequently this order earns \(pq(P+o(1))\) per internal event uniformly. The complete prefix's reward already covers the other order's prefix plus all its missing-cross rewards by the analogue of (3). For complete cross prefixes, the designated-edge score and first Betti sum have the same restricted leading coefficient: in clique expansion states the join formula gives \((c_A-1)(c_B-1)\), differing from the untouched-vertex product by \(O(n)\) uniformly, and the prefix incidence rank is at most \(n-1\) per insertion. The comparison order therefore has normalized score at most \(F(\alpha)+o(1)\). [Restricted optimum, §§2–4](../BIPARTITE_OPTIMUM.md)

Normalize the number of internal events by \(n^2\), giving a clock of total mass \((\alpha^2+\beta^2)/2\). On A events the marginal clock is \(\alpha^2 x\,dx\) in the limit, and on B events it is \(\beta^2 y\,dy\). Indeed each event increases its own squared coordinate by exactly twice the reciprocal of its side size squared. We estimate the three terms of (8) independently, uniformly over interleavings.

* For \(0<s<1\) the clock spent with \(x+y<s\) is at least \(\mu s^2/2-o(1)\), where \(\mu=\alpha^2\beta^2/(\alpha^2+\beta^2)\). At the first crossing of \(s\), Cauchy–Schwarz gives \(\alpha^2x^2+\beta^2 y^2\ge\mu(x+y)^2\); the event crossing itself costs only \(1/n^2\). Finite part proportions give the same bound with their finite \(\mu\). Layer cake therefore gives a penalty of at least \(\kappa\mu/6-o(1)\).
* During A events the own coordinate contributes \(\int_0^1x r_A\,dx\le2\kappa\), before multiplication by \(\alpha^2\). For the opposite coordinate in the region \(x+y>1-6\kappa\), put \(c=1-6\kappa\). As \(y>c-x\), we may bound its contribution for \(x<c-b\) by \(2\kappa/(c-x)\), and for \(x\ge c-b\) by \(b\). Using \(x\le1\), the marginal integral is at most \(2\kappa\log(c/b)+b(1-c+b)\le2\kappa\log(1/b)+2\kappa+6\kappa b\). Here \(c>b\) for the stated range. The same estimates apply on B events. These one-variable upper functions are bounded and piecewise continuous for fixed \(\kappa>0\), so ordinary Riemann sums justify the bounds for discrete orders. At the boundary \(x+y=c\), the late-region estimate with a non-strict inequality also holds, which accommodates finite rounding and degree errors.
* The constant term integrates to \(7\kappa^2(\alpha^2+\beta^2)\). Thus the total positive error after extracting the penalty is at most \((\alpha^2+\beta^2)\kappa^2[11+\log(1/(2\kappa))+6b]\).

Each unit of live fraction multiplies the clock by \(\alpha\beta\). For \(\alpha\in[1/4,1/2]\) we have \(\mu\ge9/160\), \(\alpha^2+\beta^2\le5/8\), and \(\alpha\beta\ge3/16\). The function \(\kappa[11+\log(1/(2\kappa))+6\sqrt{2\kappa}]\) increases here by differentiation. At \(\kappa=1/1250\), \(b=1/25\) and \(\log 625<7\) (use \(e>8/3\)). Hence the comparison order gains at least
\[
 \kappa\frac3{16}\left[\frac3{320}-
       \frac5{8\cdot1250}\left(18+\frac6{25}\right)\right]-o(1)
 >\kappa/25000-o(1)
\]
in normalized score. This proves (7) for each fixed positive limiting missing fraction. Together the two theorems leave \(1/1250<\kappa<.02\) as an unresolved range for a biregular bipartite benchmark attainer with positive limiting hole density. Neither the regularity assumption within each side nor the restriction to bipartite hosts is justified for general extremizing sequences.
