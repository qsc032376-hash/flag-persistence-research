# J1: a cubic witness debit in the three-exception score grade

Fix any triangle-free designated original prefix, any admissible suffix, an exceptional set \(E\) of mass \(e\), and ordinary complement \(C\) of mass \(c=1-e\). All edge counts are unordered. Write \(P\) for original \(E\)–\(C\) edge mass, \(R\) for original \(E\)–\(E\) edge mass, and \(d(v)\) for the original \(E\)-degree of an ordinary vertex \(v\). Use a marked ordered limit or pass from finite graphs. No ordinary bipartition, root-type restriction, or within-exception independence is required.

Let \(Q_3\) be the density of successful pairs (original edge, event edge) with **exactly three distinct** exceptional endpoints out of four distinct endpoints. Then
\[
Q_3\le \frac{e^2P}{2}+R(ec-P)-\frac13\int_C d(v)^3\,dv .
\tag{1}
\]
In particular, when \(e,c>0\),
\[
Q_3\le e^3c\left[u+(\tfrac12-u)k-\tfrac13 k^3\right],
\qquad
u=R/e^2,\quad k=P/(ec).
\tag{2}
\]
This improves the earlier B6 endpoint-only cap by a genuine witness-dependent term. It bounds one score grade, not the whole score, and may be intersected with the previous disjoint-endpoint caps. The bound (1) is sharp for suitable independent roots.

## Proof

A grade-three pair always consists of an exceptional pair and a cross pair. First sort cross originals before exceptional originals within the triangle-free prefix. Reordering the prefix changes neither of the grade-three totals when taken together: for every unordered pair of disjoint originals the earlier one earns exactly one comparison on the later one regardless of which comes first. Suffix states are unaffected.

An exceptional original can then earn on only the **missing** cross events, costing at most \(R(ec-P)\). To control the other direction, fix one ordinary vertex \(v\) and let \(U_v\) be its original exceptional neighbor set, of mass \(d=d(v)\). Before accounting for witnesses outside \(U_v\), all exceptional events not wholly in \(U_v\) have total mass \((e^2-d^2)/2\); their live original mass at \(v\) is at most \(d\). At the internal clock \(z\) consisting of exceptional events within \(U_v\), any touched vertex of \(U_v\) can no longer credit its original incidence to \(v\). An event inside the original neighbor set completes that triangle at both touched endpoints. The touched mass is at least \(\sqrt{2z}\), by pair capacity, so the internal events contribute at most
\[
\int_0^{d^2/2} (d-\sqrt{2z})\,dz = d^3/6.
\]
Consequently all exceptional events credit at most \(de^2/2-d^3/3\) original mass at \(v\). This remains an upper after imposing the distinct-endpoint requirement. Integrating in \(v\) proves (1); Jensen gives (2). The argument may be made entirely in finite graphs with sums on the two clocks and an \(O(1/n)\) normalized diagonal correction. The ordered-limit version follows by sampling.

For sharpness take \(E\) independent and all its vertices to have the identical ordinary original neighborhood \(S\). Start the suffix with the \(E\) internal edges in nested clique order before any other suffix moves. Each \(v\in S\) has \(d=e\), and its \(E\)-incidences die precisely at the activation of their exceptional endpoints. The integral is attained up to the vanishing finite collision error. Edges in the rest of the ordinary graph can be chosen to keep the original prefix triangle-free.

## Relation to stationarity

The degree-three term is an independent obstruction to putting excessive weight on one block of vertices. For any fixed \(E\), the exact one-block quartic test in QUARTIC_REWEIGHT.md can intersect (1) with the necessary stability of the normalized score under reweighting \(E\). A global certificate still needs the other grades and the common legal insertion history; (1) alone does not imply \(C_*=B_*\).
