# J1: restart at every snapshot, and a universal lower bound on early deaths

Use the unrestricted designated-original score: any triangle-free original prefix and arbitrary suffix, post-event survival through the first triangle. The competitor may change the designated prefix. This is **not** a fixed-prefix optimization or the requirement that each suffix insertion close a triangle. For a limit score \(q\), write \(\epsilon=C_*-q\), where \(C_*\) is the unrestricted asymptotic supremum. No assumption \(C_*=B_*\) is made.

With original mass \(h\), at suffix elapsed mass \(t\in[0,1/2-h]\) let

* \(w(t)\) be the original mass already dead;
* \(r(t)\) be the mass of inserted suffix pairs in no triangle of the snapshot;
* \(u(t)=t+w(t)-r(t)\) be the total mass of present pairs in triangles.

Use actual survival. If conservative tags are supplied, extend to actual survival and use the resulting (no larger) gap. The results hold along limits of finite snapshots; values at jumps may be retained from the same approximating snapshots.

**Theorem.** For any \(0<c\le C_*\) with \(8c<1\), put \(a=1-8c\), \(t_0=\sqrt{\epsilon/(4c)}\). Then
\[
 a u(t)^2\ \ge\ t^2+2\int_0^t w(v)\,dv-2\epsilon, \tag{1}
\]
\[
 w(t)-r(t)\ \ge\ \frac{8c}{1-8c}(t-t_0)\qquad(t\ge t_0). \tag{2}
\]
Thus \(w(t)\ge[8c/(1-8c)](t-t_0)_+\) at every cut; the positive part is **not** asserted for \(w-r\) before the threshold. Taking \(c=.0437272942214410<B_*\le C_*\) gives slope greater than .53803172667 and threshold below \(2.392\sqrt\epsilon\) for positive gaps. At exact attainment **all** present nontriangular pairs combined have mass at most \(h-.53803172667t\), including the undistinguished ones. This is a necessary chronological condition, not an exclusion below the biclique benchmark.

## Exact finite surgery

At the chosen cut let \(T,W,R,U\) be the corresponding counts in place of \(t,w,r,u\). Write \(W_i\) for deaths by suffix event \(i\). Sort the original prefix to put its still-live originals first. They earn on all events from then to the cut (including their own births in the prefix). The rest of the old reward through this cut is exactly
\[
 A=\binom{W+1}{2}+TW-\sum_{i=1}^T W_i .
\]
Promote the \(R\) nontriangular suffix pairs to immediately after those live originals. Let \(J\) be the graph of the remaining \(U=T+W-R\) pairs. **No triangle anywhere in the snapshot uses a promoted or a still-live pair.** Consequently these first two groups protect all their credits to the cut and cannot be a new witness on the remaining block. Replay any full template order by retaining only pairs of \(J\), preserving order and designating its retained originals. Its designated prefix together with the two first groups is triangle-free. Restore the old suffix after the cut. Its old designated survivors have identical physical histories from the cut on, and already dead originals had no more credits.

For a finite graph \(J\), the number of ordered disjoint edge pairs is
\[
 d_4(J)=U(U+1)-\sum_v \deg_J(v)^2.
\]
Restrict a template on \(N\ge n\) labels by a uniformly random injection of the \(n\) vertices. Each ordered disjoint pair in \(J\) has probability \(P_N/[6\binom N4]\) of being credited by the template, where \(P_N\) counts its successful ordered disjoint comparisons. All such successes survive restriction: a witnessing triangle before the event would already occur in the template. The restored block alone therefore earns at least this ratio times \(d_4(J)\) for some injection. Along an asymptotically optimal template sequence the ratio tends to \(4C_*\), since only \(O(N^3)\) comparisons share a label. This passage is valid even at a fixed finite cut, by taking the maximum over the finitely many possible induced orders. Thus if \(M_n\) is the unrestricted finite optimum and \(Q\) the old score,
\[
 M_n-Q \ \ge\ \binom{R+1}{2}+RU+4c\,d_4(J)-A. \tag{3}
\]
The proof also works with the exact finite template ratio in place of \(4c\). It does not need optimality of the old order.

Divide by \(n^4\). The degree-square correction is uniformly \(O(1/n)\); the first three terms of (3) tend to \((t+w)^2/2-a u^2/2\). For the sum of deaths use the monotone step functions \(W_i/n^2\), passing to a subsequence convergent at their continuity points. Their integrals converge even at moving cut endpoints. This yields (1), since the normalized limsup of \(M_n\) is \(C_*\). Arbitrary choices of cut at a jump are covered by taking a further subsequence with its endpoint counts convergent. For integration in the next step the almost-everywhere version suffices.

## Solving the resulting inequality

Set \(F(t)=t^2+2\int_0^t w(v)\,dv\). If \(t_0\) exceeds the available clock there is nothing to prove. For \(t\ge t_0\) we have \(F(t)-2\epsilon\ge t^2-2\epsilon\ge0\). Wherever this is strictly positive,
\[
 (\sqrt{F-2\epsilon})'=\frac{t+w}{\sqrt{F-2\epsilon}}
 \ge \frac{u}{\sqrt{F-2\epsilon}}\ge1/\sqrt a
\]
almost everywhere. For \(\epsilon=0\) integrate from a positive lower endpoint and send it to zero. Otherwise use \(F(t_0)-2\epsilon\ge a t_0^2\). Applying (1) at the final cut gives
\[
 t+w-r\ge \sqrt{(F(t)-2\epsilon)/a}\ge t_0+(t-t_0)/a,
\]
which proves (2). Equivalently, at a fixed cut with total nontriangular mass \(L=h-w+r\), one obtains the explicit separator
\[
 \epsilon\ \ge\ 4c\left[t-\frac{1-8c}{8c}(h-L)_+\right]_+^2.
\]
Indeed for \(t<t_0\) the right side is at most \(4ct^2\); otherwise apply (2). Independently (1) gives \(2\epsilon\ge t^2-a u^2\). This last bound detects pure triangle-free delays such as the immediate within-isolate block.

## Replay

Run `python3 verify_snapshot_restart.py`. It exhausts all labeled four-vertex triangle-free prefixes, all suffix permutations and cuts, testing all relabelings of a fixed template. It also checks all five-vertex snapshot masks with a deterministic suffix and relabeling, and the numerical substitutions by rational arithmetic. This is a finite check of the surgery, not a formalization of the limiting argument. The lower benchmark is from Junqi's BIPARTITE_RESULTS.md at repository commit 7c808e7.

## Concrete density exclusion

Combining the restart with the classical static envelope gives two certified implications:
\[
 \begin{array}{c|c|c}
 \epsilon\le & \text{necessary original density} & \text{upper on }q\text{ if the density fails}\\ \hline
 10^{-9} & h>.2069 & .043726877\\
 10^{-12}& h>.20693 & .043727184
 \end{array}
\]
The last column includes the indicated gap hypothesis. In particular the conclusion is not claimed for every order scoring at least \(B_*\) when \(C_*>B_*\).

Write \(z\) for total edge time. Suppose \(h\le H\), and choose \(s\le8c/(1-8c)\), \(d\ge t_0\). At every time the **original** live mass is at most
\[
 \min\{z,H-s(z-H-d)_+\}.
\]
This follows from (2) for \(z\ge h\) and from the trivial bound \(z\) in the prefix. Integrating up to \(T>H+d\) gives at most \(HT-H^2/2-s(T-H-d)^2/2\). Subsequently use the static bound of [Gruslys–Letzter](https://arxiv.org/abs/1605.00528), in the parameterization of [Junqi's audit, §1](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7/workstreams/junqi/global-structural-theory/GLOBAL_CERTIFICATE_AUDIT.md):
\[
 T=T(u)=\frac{u^4-u^2+2u}{2(1+u^2)^2},\qquad
 E(T(u))=\frac{u}{(1+u^2)^2},\quad u>1.
\]
The remaining integral, by differentiation and the limit at infinity, is
\[
 \int_{T(u)}^{1/2} E(z)\,dz=
 \frac{\arctan(1/u)}{32}-
 \frac{3u^7+11u^5-43u^3+48u^2-3u}{96(1+u^2)^4}.
\]
Take \(u=1.308\) and \((s,d)=(.538,.000076)\) or \((.53803172,.0000024)\), respectively. The checker uses the first 41 terms of the alternating arctangent series, an upper bound. Each total is strictly below \(c-\epsilon\), a contradiction.
