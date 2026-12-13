# J1: sharp small-defect scale of the maximum cut's internal originals

Let \(H\) be a triangle-free original prefix. Let \(h\) be unordered original edge mass, \(\sigma=h-\int f^2\) its one-edge-triple mass, and \(I\) the internal original mass of a maximum cut. Write \(h_*=\alpha_*(1-\alpha_*)\). Along arbitrary sequences with \(h\to h_*\), \(0<\sigma\to0\),
\[
 I\le\left(\frac{2}{3\sqrt3\,h_*}+o(1)\right)\sigma^{3/2}.
\]
The coefficient is sharp even at exactly \(h=h_*\), attained asymptotically by a weighted pentagon family. This is a structural theorem, not a closure of the entire benchmark score problem. In particular a score proof cannot assume a smaller order of same-side original edges merely from smallness of \(\sigma\).

## Upper bound

Use the elementary maximum-cut repair facts in [PR #9, maximum cuts](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7b14b8a871d38a402dc5da35abd0d16cc6/workstreams/junqi/e5-cut/README.md#1-choosing-the-cut-and-finding-a-bipartite-core). In a maximum cut \(A,B\) of masses \(a,b\), \(I\le\sigma\) by averaging neighborhood cuts. The original missing mass \(D_0\) satisfies \((h-I)D_0\le b(\sigma+bI)\) after orienting \(a\le b\); hence \(D_0=O(\sigma)\). Also \(ab=h-I+D_0\to h_*>0\), so both sides stay bounded from zero.

Mark vertices with at most half their possible original cross neighbors. They have total mass \(e=O(\sigma)\) by counting missing incidences. The retained sides \(X,Y\) are independent and have respective masses \(x,y\); their original cross mass is \(c_g=xy-D\to h_*\) and \(D\le D_0=O(\sigma)\). A root has original degrees \(P,Q\) into \(X,Y\), with \(p=\min(P,Q), q=\max(P,Q)\). Triangle-freeness gives a missing \(P\times Q\) rectangle, hence \(pq\le D\). Reassignment of each root to its less connected side in a cut argument gives \(I\le\int_E p+e^2/4\).

Put \(\sigma_C\) for one-edge triples entirely in the retained core. The roots with \(p<\sigma^{2/3}\) contribute \(O(\sigma^{5/3})=o(\sigma^{3/2})\) to \(\int_E p\). For every other root, \(q\le D/\sigma^{2/3}=O(\sigma^{1/3})\) uniformly. The mass \(K\) of core pairs inducing one edge with this root satisfies, writing \(z=P-Q\),
\[
K\ge c_g+(x-y)z-z^2=h_*-o(1).
\]
Indeed core pairs within each part count \(P(x-P)+Q(y-Q)\), while the surviving cross originals for this triple count at least \(c_g-P(y-Q)-Q(x-P)\), since the neighbor rectangle is missing. Different root choices count disjoint one-root triples in the integral, hence the total mass of the big-\(p\) roots is at most \((\sigma-\sigma_C)/(h_*-o(1))\).

For any such root, \(\sigma_C\) counts for each missing cross pair the sum of the two retained endpoint degrees (its one possible missing opposite pair specifies the triple uniquely). Inside this root's missing rectangle that total is at least \((1-e)pq-(p+q)D\). Elsewhere each missing pair contributes at least \(1/2-2e\), since the retained vertices were unmarked. Thus
\[
\sigma_C\ \ge\ pq(1-e-p-q).
\]
For this rearrangement we use \(p+q\le 1/2-2e\), which is uniform for the big-\(p\) roots at sufficiently small \(\sigma\). Therefore \(p\le (1+o(1))\sqrt{\sigma_C}\). Combining with the root mass bound and maximizing over \(0\le\sigma_C\le\sigma\) gives the result by \(\max\sqrt{\sigma_C}(\sigma-\sigma_C)=2\sigma^{3/2}/(3\sqrt3)\). The \(e^2/4\) edge term is negligible here. All comparisons hold in limiting normalized masses or by the finite counts with no coincident-role contribution to a one-edge triple.

## Sharp family at fixed density

Take a 5-cycle blow-up with cyclic masses \((r,t,y-t,x-t,t)\), where \(r=2t^2/h_*\) and \(x+y=1-r,\ xy=h_*+t^2-2rt\), using the real solution near \((\alpha_*,1-\alpha_*)\). The solution exists and both \(x,y\) exceed \(t\) for all sufficiently small \(t>0\), because \(h_*<1/4\). The ordinary \(x,y\) core misses exactly the \(t\times t\) rectangle. Each root of mass \(r\) sees its two \(t\) sets, making the whole original density exactly \(h_*\).

An optimum free cut can keep each blow-up class whole because its cut objective is separately affine in that class's split. Every two-coloring misses at least one cycle edge, and can miss just a prescribed one. The smallest neighboring class product is \(rt\) for sufficiently small \(t\), so \(I=rt\).

The missing core rectangle contributes \(t^2(1-r-2t)\) to \(\sigma_C\). One root's one-edge-triple contribution with two core vertices is exactly \(xy-t^2\) (its two contact sizes are equal); two root vertices cannot give exactly one edge since they have the same adjacency and are independent. Hence
\[
 \sigma=t^2(1-r-2t)+r(xy-t^2)=3t^2+o(t^2),
 \qquad \frac{I}{\sigma^{3/2}}\longrightarrow \frac{2}{3\sqrt3\,h_*}.
\]
This saturates the two budgets \(\sigma_C\) and \(\sigma-\sigma_C\) at ratio \(1:2\). A high-score statement about these prefixes would require a separate chronological argument.
