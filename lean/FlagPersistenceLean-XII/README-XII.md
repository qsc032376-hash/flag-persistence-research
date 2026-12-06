# Lean-XII — live support and a unified missing-cross-edge budget

Research draft, not peer reviewed or Lean certified. We use the previously established normal-form and asymptotic Q-to-Betti transfer, the published static envelope as summarized in `dependencies/phase-6.md`, and the elementary two-sided cut repair in `dependencies/README-XI.md`. These dependencies are not newly formally verified. The new state inequality below holds for **every graph and every cut**, with no near-Mantel assumption. Near-Mantel repair is only used to turn it into a global area certificate.

## 1. Independent live support

Use vertex masses in units of n, degrees in units of n and edge masses in units of n². Let A,B be a cut of any graph G. Define l(u) as the degree in cross edges lying in no triangle of G, m(u) as the missing cross degree. For an internal edge uv, every live cross neighbor of u must be missing from v, and conversely; hence l(u)<=m(v), l(v)<=m(u). Let X={u in A:l(u)>m(u)}, Y={v in B:l(v)>m(v)}. Each is independent by the two inequalities. Write R=A\X, S=B\Y, a,b,x,y for A,B,X,Y masses. Let Lc denote all live cross edge mass, L' the live mass between X,Y. Let D_gg,D_bg,D_gb,D_bb be missing cross masses in X×Y,R×Y,X×S,R×S. Their sum is D. Summing l(v)<=m(v) over R and S shows

L' >= Lc - D_bg - D_gb - 2D_bb.

Indeed live edges touching R or S are counted at least once, while missing edges R×S are counted twice. This is valid even if X or Y is empty.

## 2. Internal-edge bound

Assume x,y>0. For v in R, let k be the mass of neighbors in X and mY its missing degree into Y. Every live edge from an internal neighbor of v in X to Y must end at a missing neighbor of v. Thus L' <= k*mY+(x-k)*y. Since k<=x, rearranging gives k<=x-L'/y+x*mY/y. Summing over R and using independence of X gives

e(G[A])/n² <= (a-x)^2/2 + (a-x)(x-L'/y) + (x/y) D_bg.

The other side satisfies the symmetric bound with (b,y,x,D_gb). The diagonal correction from finite vertex counts only strengthens the bound. Therefore, writing K=(a-x)/y+(b-y)/x>=0, the total edge density t satisfies

t <= 1/2-(x²+y²)/2 - L' K + (x/y)D_bg + (y/x)D_gb - D.

Here ab+(a²+b²)/2=1/2. Substitution of the lower bound for L' yields the chain-independent master inequality

t <= 1/2-(x²+y²)/2 - Lc K + D max{-1,K+x/y-1,K+y/x-1,2K-1}.

Unlike a bound using two independent copies of D, each missing rectangle is charged only once with its correct coefficient. This inequality does not rely on the prefix being triangle-free or the cut being close to bipartite. It is valid for any nonempty X,Y. By swapping the sides suppose x>=y. Then max simplifies to max(K+x/y-1,2K-1), which is nonnegative. If D<=e, and Lc>=c>2e, the master inequality implies both a bound by the maximum of the following two branches and xy>=c-2e>0:

B1=1/2-(x²+y²)/2 -(c-e)K + e(x/y-1),
B2=1/2-(x²+y²)/2 -(c-2e)K -e.

The positivity of c-2e also excludes empty support without dividing by zero.

## 3. Exact rational area certificate

Take delta=11/5000. For h>=1/4-delta, use the XI cut repair with four iterations, I<=46623673/125000000000, e=delta+I. At every normal suffix state the missing cross mass D<=e and a,b in [p,q], where q=1/2+sqrt_hi(e), p=1-q. Internal live edge mass is at most I (all live edges belong to the prefix). If total live density >=target, then Lc>=c=target-I. In the certified bins c>2e.

For given x>=y, K=(1-x-y)/x+(a-x)(1/y-1/x) >= (1-x-y)/x+max(0,p-x)(1/y-1/x). The latter function is coordinatewise nonincreasing on 0<y<=x<=q: for x<=p it is (p-x)/y+(1-p-y)/x, and for x>=p it is (1-x-y)/x. For y<=q, each piece has nonpositive partial derivatives; the pieces coincide at x=p. On a box [xl,xu]×[yl,yu] with yu<=xu, K is bounded below by the value at xu,yu, clipped to zero. The monotonicity comparison stays within y<=x by increasing x first. The box is discarded if xu*yu<c-2e, xl+yl>1, or yu<yl. Otherwise B1 and B2 have rigorous upper bounds obtained by replacing x²+y² by xl²+yl², K by this lower bound, x/y by xu/yl. If both are strictly below t0 the box cannot contain a state with total live density >=target and t>=t0. Every unresolved box is bisected; reaching the depth limit counts as failure. All operations are fractions or integer square roots with outward rounding. No floating point search is used in the certificate.

For u in the selected disjoint intervals [u0,u1], use t0=t(u0), target=E(t(u1))-1/10000 with the Phase VI rational envelope parameterization. E is decreasing and t increasing. Thus each certified interval contributes a deficit of at least (t(u1)-t(u0))/10000. `certificate.py .0022` verifies 40 disjoint bins and a total area >2.46569e-6 > delta²/2=121/50000000=2.42e-6. If h<1/4-delta, the earlier prefix cap gives at least delta²/2 loss on [1/4-delta,1/4] instead. Integrating the prior uniform static envelope yields, conditional on the prior asymptotic reduction and envelope,

C <= 1/48 + pi/128 - 121/50000000 = .04537460593950359... .

This improves the XI subtraction by factor 100/9, but the remaining gap to the numerical bipartite benchmark .04372729422 is still approximately .00164731. We do not prove the conjecture. The former certified strict lower bound .0437272 is unchanged. For .0023 the selected constant-gap bins did not yield sufficient area; this is not a proof of impossibility. No claim is made that these estimates cover all candidate prefix densities with a bound below the bipartite benchmark.

## 4. Reproduction and limits

Run `python certificate.py .0022` and `python verify.py`. The latter checks the new graph inequalities with exact integer and fraction arithmetic for all 1024 graphs on 5 labeled vertices, 15 cut representatives each, and 3000 seeded random graph/cut instances (18360 total; 1994 with both supports nonempty). These checks are supporting tests, not a proof of the general theorem. `FlagPersistence/LiveSupport.lean` adds four algebraic proof drafts, not a graph-theoretic formalization. The current environment has no `lake` and build returned 127. All Lean code is uncompiled; no kernel certification or external review. Prior modules are copied, including their existing limitations. No GitHub changes.
