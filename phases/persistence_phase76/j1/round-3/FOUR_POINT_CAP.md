# J1: exact four-point score cap for variance and reweighting

For any fixed legal completion of a triangle-free designated prefix, each set of four distinct labels contributes at most **two successful disjoint comparisons**. This improves the general cap of three used in earlier four-endpoint error estimates. The cap of two is attained, for example on a four-cycle original prefix: its two opposite-edge matchings each give exactly one credit during the prefix.

There are three matchings of the four labels. On a given matching at most one direction can earn a credit (only the earlier edge can be the original). If at most two matchings contain an original, the claim follows. Otherwise choose one original edge from each matching. These three chosen edges are either a triangle or a star: they are pairwise intersecting, since disjoint edges here would be in the same matching. Triangles are forbidden. A fourth original among the leaves of the star would create a triangle, so the induced original prefix is the star itself. The first inserted leaf–leaf edge kills the two spokes at its endpoints. Only the opposite spoke can earn at that event; on each later leaf–leaf event its opposite spoke is already dead. Thus in this case there is at most one credit, even before allowing witnesses outside the four labels.

Consequences in limiting unordered units:

* The symmetrized four-point success kernel is bounded by \(1/12\), not \(1/8\). If a block of mass \(e\) is chosen, its endpoint grade \(j\) has upper \(\binom4j e^j(1-e)^{4-j}/12\).
* Deleting a vertex set of mass \(e\) costs at most \([1-(1-e)^4]/12\le e/3\) in the ordinary projection inequality. Surviving comparisons on retained endpoints cannot be lost. This gives improved constants in any proof that bounded these same lost comparisons by \(1/8\).
* For a centered reweighting direction \(g\) with \(\int|g|=r\), the total negative contribution of the quadratic terms is at most \(3(tr)^2/12\), with cubic and quartic absolute errors \(4(tr)^3/12+(tr)^4/12\). The quadratic bound uses the fact that the negative part of \(g(x)g(y)\) integrates to \(r^2/2\). This improves the certified margins in fixed-order variational tests, not their logical scope.

An exhaustive six-edge replay is included. This observation does not contradict the stronger special four-cohort bounds in prior work; it is a pointwise cap valid with no chosen cut and arbitrary witnesses. All statements use four **distinct** endpoints, so near finite bounds still have the ordinary overlap correction.
