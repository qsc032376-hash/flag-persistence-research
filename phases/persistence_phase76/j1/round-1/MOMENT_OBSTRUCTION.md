# J1: identical degree laws with different near-benchmark edit profiles

This is an obstruction to using *degree moments alone* to reconstruct edit distance or bipartiteness. It is not a counterexample to local rigidity, and does not show a macroscopic positive-defect graph attaining the benchmark.

Let \(a=\alpha_*\), \(b=1-a\), \(0<e\le .01\). Build a complete bipartite ordinary component with masses \(u=a-e/2\), \(v=b-e/2\). On the remaining mass \(e\), disconnected from the ordinary component, use one of two triangle-free components, described in their own mass-one units:

* \(G_{\rm bip}\) is \(K_{5,5}\) minus a perfect matching, with ten classes of mass \(1/10\).
* \(G_{\rm odd}\) is a 5-cycle with five classes of mass \(1/5\).

Edges between adjacent classes are complete and classes are internally independent. Both extra components are .4-regular and have unordered edge mass .2. The two whole prefixes therefore have literally the same normalized degree distribution: masses \(u,v,e\) at degrees \(v,u,.4e\), respectively. In particular every degree moment agrees, as do \(h,Q,V,\sigma=h-Q\).

## Exact optimal-aspect edit distance

For a prescribed \(a\)-cut, minimizing edit mass is equivalent to maximizing existing cross mass. Write \(x,y,z\) for the ordinary-small, ordinary-large, and gadget mass assigned to its \(a\)-side, so \(x+y+z=a\). The optimum places all the ordinary-small component on that side, and none of the ordinary-large component there: \(x=u,y=0,z=e/2\).

Here are details excluding other choices. The ordinary cross credit is \(xv+yu-2xy\). For \(x\ge3u/4\), its loss from \(uv\) is \(v(u-x)+(2x-u)y\ge\min(v,u/2)(u-x+y)\). The gadget cross optimum as a function of \(z\) is \(e\)-Lipschitz by moving the appropriate vertex mass: only incident pairs change. As \(|z-e/2|\le u-x+y\), the ordinary loss exceeds any improvement in gadget credit unless \(x=u,y=0\). For \(u/2\le x\le3u/4\), ordinary cross credit is at most \(xv\le3uv/4\). For \(0\le x\le u/2\), plug the upper bound \(y\le a-x\) into the ordinary credit (its coefficient in \(y\) is nonnegative), getting a convex polynomial in \(x\), bounded above by its endpoint maximum \(\max(au,uv/2)\). The ordinary loss on all these other cases is therefore at least \(\min(uv/4,u(v-a))>.05\) using the certified split interval, whereas any gadget improvement is at most \(e^2/2\).

It remains to optimize a half-cut of the gadget. The first gadget places all existing edges across its bipartition, giving .2. The second gadget gives .16. To see the latter, let \(z_i\in[0,.2]\) be its cut masses on the five classes. With sum .5 its cross mass equals \(.4\cdot.5-2\sum_{i\sim j}z_i z_j\), using unordered adjacent class pairs. Moving mass between any two fractional coordinates while holding their sum fixed makes the sum of products a concave or affine function, so a minimum occurs with at most one fractional coordinate. Thus two classes have .2 and a third has .1. If the full classes are adjacent, their product is already .04. If they are nonadjacent, every remaining class sees at least one of them, and a remaining class seeing exactly one exists. Hence the minimum product is .02, giving .16 cross mass.

The whole edge mass \(uv+e^2/5\) is the same in both examples. Since the target area is \(ab\), the exact distances are
\[
D_{*,{\rm bip}}=\frac e2-\frac9{20}e^2,\qquad
D_{*,{\rm odd}}=\frac e2-\frac{37}{100}e^2.
\]
In particular, their gap \(2e^2/25\) persists no matter how many degree moments are supplied. One prefix is bipartite; the other is not.

## Both are near the benchmark at the same quadratic scale

The ordinary core is complete and its normalized smaller side \(u/(1-e)\) tends to \(a\). All exceptional roots have zero original core degree, so in the prior uniform C comparison the fill–kill loss \(\Lambda^*\) vanishes (there are no root-to-ordinary originals to kill). Both are covered by the same C formula:
\[
q_{\max}=F(a-e/2)-\frac{a^2}{2}e^2+o(e^2)
=B_*-\left(\frac{-F''(a)}8+\frac{a^2}{2}\right)e^2+o(e^2).
\]
For the weaker near-benchmark lower bound no C theorem is needed: add the missing root–A rectangle first, complete the root clique, and copy the optimal expanded-biclique order with the roots first on the larger side. Until completion of the root clique no core original dies. Root–root originals only affect higher-order terms because their own mass is \(O(e^2)\), and they are dead after the root clique and root–A contacts are in place. The squared loss from delaying the missing root–A rectangle is \(u^2 e^2/2\). The upper uses the complete-core, arbitrary-all-A-profile C theorem, not a general arbitrary-core score claim.

The score agrees to order \(e^2\) while degree moments agree exactly, but local-entry edit and graph type differ. At scales much larger than the effective local radius, a proof must retain at least some incidence information beyond the degree law if it needs to distinguish the two mechanisms. The example does not prevent a degree-moment *bound* proving both below the benchmark.

The exact rational replay enumerates extreme cut assignments for both finite weighted templates at several rational aspects and exceptional masses, independently checking the algebraic distances and degree distributions. The proof itself covers the exact, possibly irrational optimum split.
