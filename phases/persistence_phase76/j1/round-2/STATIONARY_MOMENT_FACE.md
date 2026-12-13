# J1: near-global optimizers cannot sit on the exact edit-moment face

Combine MOMENT_FACE_STABILITY.md with the quartic reweighting obstruction below. Here \(C_*\) is the unrestricted designated-original lifetime supremum, not assumed equal to the biclique benchmark \(B_*\). The conclusion is a gap to \(C_*\), not a gap to \(B_*\).

**Theorem.** At edge density \(h=h_*\), let \(0<\sigma\le.0015\), \(s=D_*>0\), and \(E_a=2a(b-Y_+)\) be the exact moment upper envelope, where \(a=\alpha_*, b=1-a\) and \(Y_+\) is as in MOMENT_FACE_STABILITY. If \(E_a-D_*\le10^{-6}D_*\), then every admissible completion satisfies
\[
q<C_*-10^{-5}D_*^2.
\]
Thus the first structurally characterized saturation face of the sharp moment upper bound is also incompatible with global near-optimality. This does not classify shapes far from that face.

## Reweighting a deleted set of vertices

Suppose that deleting a set of mass \(e\le .36s\) leaves a bipartite retained core whose normalized smaller side has mass \(p\ge.42\) and whose maximum relative original omission on either side is at most 2%. Put \(c=1-e\), \(d\) its normalized missing cross mass, \(x=|p-a|\). Then \(q<C_*-10^{-5}s^2\), as follows.

Always \(s\le1/4\), by averaging a prescribed cut: the expected existing crossing mass is \(2ab h\), and the expected edit \(ab+(1-4ab)h\) is at most .25 by Mantel. Hence \(e\le.09\). Grade all successful pairs of events and originals by the number of distinct exceptional endpoints. Their nonnegative densities are \(c_j\) for \(0\le j\le4\) (overlap terms vanish). The 2% score comparison and global split curvature give
\[
c_0\le c^4(B_*-x^2/5-d^2/2).
\]
Deleting witnesses cannot lower retained-only score. Distribute the exceptional mass to extend the retained split, at total incident edit cost at most \(e\), then adjust that split by moving \(x\) vertex mass, so \(s\le c^2d+x+e\le d+x+e\).

For \(\lambda=.01\) increase the exceptional vertex weight by factor \(1+\lambda\), leaving the ordinary weights unchanged, then renormalize. The marked order restricts to the same feasible chronology; only vertex sampling probabilities and the ranked time marginal change. Thus
\[
\sum_j c_j(1+\lambda)^j\le C_*(1+\lambda e)^4,\qquad
\sum_j c_j(1+\lambda)^j\ge(1+\lambda)q-\lambda c_0 .
\]
The second inequality drops only nonnegative terms \(j\ge2\). Under the contrary \(q\ge C_*-\varepsilon\), \(\varepsilon=10^{-5}s^2\), it follows after expansion that
\[
 c^4(C_*-B_*+x^2/5+d^2/2)\le C_*A(e)+101\varepsilon ,
\quad
 A(e)=(6+6\lambda)e^2+4(\lambda^2-1)e^3+(1+\lambda^3)e^4 .
\]
We may ignore \(C_*-B_*\ge0\). Using the known global upper \(C_*<.046\) (already follows from the static bound \(1/48+\pi/128\)) gives \(C_*A(e)\le .046\cdot6.08e^2\) for \(e\le.09\). But \(x^2/5+d^2/2\ge(x+d)^2/7\), hence the left is at least \(.91^4(.64s)^2/7\), strictly larger than \([.046\cdot6.08(.36)^2+.00101]s^2\). All constants are checked rationally. This proves the deletion obstruction.

## Entering the deleted-core regime from the moment face

The stability theorem gives a core comparator \(K_{h_*/Y_+,Y_+}\) plus a true class of isolates in that comparator, with edit \(\eta\le34(E_a-D_*)\). Its isolate mass is \(e_0=\sigma/h_*\). By the exact envelope identity \(\sigma=h_*(b-Y_+)(1-a/Y_+)\),
\[
 e_0/E_a=(1-a/Y_+)/(2a)\le(b-a)/(2ab)<.28 .
\]
Remove the comparator isolates. Within the two retained comparator parts, additionally remove every vertex whose old cross missing degree exceeds 1% of its opposite comparator part. Both parts have mass at least \(a>.432\), so counting hole incidences shows the additionally removed mass is at most \(2\eta/(.01\cdot.432)<16000(E_a-D_*)\). Therefore the total removed mass is at most \(.28(1+10^{-6})s+.016s<.36s\).

The remaining ordinary parts each retain a common original neighbor for every possible same-side pair, by their original high opposite degrees; triangle-freeness makes both parts independent. At most \(.004\) of either comparator part was trimmed, so the remaining normalized smaller part is \(>.428\), and the opposite fractions missing after deletion are at most \(.01/(1-.004/.432)<.02\). The core hypotheses above now apply.

**Scope:** this yields a genuine necessary condition for near-\(C_*\) sequences at fixed optimum density. Other density levels or intermediate edit-to-moment ratios remain open.
