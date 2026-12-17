# E6.5: Closing the remaining biregular bipartite interval

Take the designated-original lifetime in whole-graph units. Consider any sequence of bipartite prefixes with limiting side proportions $0<a\le 1/2$, $b=1-a$. Let $\kappa$ be the limiting fraction of missing pairs in the cross rectangle. On each side the missing degree of a vertex is normalized by the size of the opposite side. Suppose both maximum normalized missing degrees are at most $K+o(1)$, $0<K\le 1/50$. One can discard $o(n)$ exceptional vertices before imposing these hypotheses: at most $o(n^4)$ credits use one as an endpoint of the event or original, and projecting can only preserve surviving credits. Neither the original nor the projected suffix has any interleaving restriction.

**Theorem.** Put $S=a^2+b^2$, $\mu=a^2b^2/S$, $c=(\kappa/K-13K/4)_+$. For every order the limiting upper bound is
$$
\limsup q\le F(a)-ab\left[\frac{K\mu c^3}{6}+\frac{\kappa^2 ab}{2}
                           -\frac{1203}{1000}K^2 S\right]. \tag{1}
$$
In particular **every asymptotically biregular bipartite prefix with $0<\kappa\le1/50$ has limiting score at most $B_*-\kappa/5000$**, at every split. Together with the previously certified moderate-hole and static-density estimates this excludes all asymptotically biregular incomplete bipartite maximizers with any fixed $\kappa>0$. Formula (1) also gives a test for nonuniform degrees; its bracket need not be positive for concentrated holes.

## State inequality

We sharpen the activity estimates (4)–(5) in [Junqi's qualitative rigidity note](https://github.com/qsc032376-hash/flag-persistence-research/blob/a8a9e86855b1ac9dbb28fabc0ff59a4345a64297/workstreams/junqi/global-structural-theory/QUALITATIVE_RIGIDITY.md). Work at limiting internal event radii $x=\sqrt{2I_A},y=\sqrt{2I_B}$, with internal counts divided by the squares of their respective side sizes. Write $U=1-x,V=1-y,P=UV$ and let $\ell$ be live original mass divided by $ab$. On each side use inactive, weak and strong fractions $u_i,v_i,w_i$: internal degree zero, positive up to the maximum opposing missing degree on that side, or above it. A strong vertex has no live original, and a weak one has at most $K$ opposite live fraction by choosing any one internal neighbour. Put $t=U-u_A\ge0,s=V-u_B\ge0$.

Counting internal pairs by strength gives
$$
x^2\le w_A^2+p v_A,\qquad p=K+\min(w_A,K).
$$
Indeed the doubled count outside strong–strong is the sum of weak degrees plus weak–strong edges. For $w_A<x$ this yields $v_A-2t=2(x-w_A)-v_A\le2(x-w_A)-(x^2-w_A^2)/p\le (p-w_A)_+^2/p\le K$. It is nonpositive if $x\ge3K$ because $x+w_A\ge2p$ there. For $w_A\ge x$ nonpositivity is automatic. Finally for $x\ge1/2$, $x-w_A\le2Kv_A/x\le.08v_A$, hence $v_A\le1.1t$. The same holds on side B.

**Central region** $U,V\ge9K/4$. By counting holes left inside the inactive rectangle,
$$
\ell\le (U-t)(V-s)+K(v_A+v_B)-(\kappa-K(x+y+t+s))_+.
$$
Consequently
$$
\ell\le P-K(c-x-y)_+ +K^2(\mathbf1_{x<3K}+\mathbf1_{y<3K}). \tag{2}
$$
Indeed on $x+y<c$ retain the hole penalty and bound $v_A\le2t+K\mathbf1_{x<3K}$, and analogously for B. The remaining bilinear expression $-Vt-Us+ts+dK(t+s)$ with $d=3$ is nonpositive on $[0,U]\times[0,V]$ by checking corners whenever $dK(1/U+1/V)\le1$. Here $U+V\ge1+13K/4$ so the latter is at most $12/13+3K<1$ (maximize at one coordinate 1). Outside that subregion drop the penalty. If $\max(U,V)\ge1/2$, take $d=2$, giving at most $8/9+4K<1$; otherwise both weak bounds use $1.1$ so $d=1.1$ works.

**Tail.** For $V<9K/4$ and $U\ge9K/4$ the penalty in (2) vanishes. Set $r_A=(x-w_A)_+$. Since $v_A\le t+r_A$ and $v_B\le1.1s$,
$$
\ell\le u_Au_B+v_A\min(K,u_B)+Kv_B\le UV+Kr_A.
$$
Swap sides for the other tail. If both $U,V<9K/4$, then $(x-2K)r_A\le2KU$ from the internal degree bound, so $r_A\le.1K$ and similarly $r_B\le.1K$. Hence $\ell\le(U+r_A)(V+r_B)\le P+.46K^2$.

## Integrated comparison

Always $r_A\le\sqrt{2K}$, and $r_A\le R(x)$ where
$$
R(x)=\begin{cases}x,&x\le\sqrt{2K},\\ x-K-\sqrt{x^2-2K+K^2},&x>\sqrt{2K}.\end{cases}
$$
This follows by solving $x^2\le w_A^2+2K(1-w_A)$. The direct integrals satisfy
$$
\int_0^1 xR(x)\,dx=K/2+2K^3/3,\qquad
\int_0^1 x\min(K,R(x))\,dx\ge K(1/4-K^2/2).
$$
For the second inequality use $R\ge K$ on $[K,1/2]$ and $R\ge K(1-x)/x$ on $[1/2,1]$, since the quadratic root $w=x-R$ satisfies $R=2K(1-w)/(x+w)$ above the breakpoint.

Thus on A events the excess of $\ell$ over $P-K(c-x-y)_+$ is at most
$$
\max(K^2,KR(x))+K^2\mathbf1_{x<3K}+K\sqrt{2K}\,\mathbf1_{x>1-9K/4}.
$$
Its integral against $x\,dx$ is at most
$$
K^2[3/4+17K^2/3+(9/4)\sqrt{2K}]\le1.203K^2.
$$
The same holds on B events. The actual internal clock $dT=a^2x\,dx+b^2y\,dy$ satisfies
$\int(c-x-y)_+dT\ge\mu c^3/6$: at the first crossing of $x+y=z$, elapsed mass $(a^2x^2+b^2y^2)/2\ge\mu z^2/2$ by Cauchy–Schwarz; integrate in $z\in[0,c]$. The state bounds transfer to arbitrary finite sequences by subsequences at individual states, then Riemann sums on each side; the finitely many breakpoints have zero marginal mass.

The prefix and all missing-cross events together earn at most $(ab)^2(1-\kappa^2)/2$. The complete biclique following the same internal side sequence by nested cliques earns $(ab)^2/2+ab\int P\,dT$ in the limit, at most $F(a)$. Subtraction gives (1).

## Exact margins

For $a\ge1/3$ set $z=ab/S$ and $r=\kappa/K$. The loss in (1), divided by $abSK$, is
$$
 z^2(r-13K/4)_+^3/6+Kr^2z/2-1.203 K .
$$
It increases with $z,r$ and decreases with $K$ since $z\le1/2$. Also $z\ge2/5$, $abS\ge10/81$. At $K=1/50,z=2/5$, multiplying by $10/81$ gives the lower endpoints
$$
 r=1:\quad \frac{521203}{2430000000}>1/5000,\qquad
 r=49/50:\quad \frac{20989}{810000000}>1/40000.
$$
Thus even $\kappa\ge49K/50$ implies a loss of at least $K/40000$.

If $a\le1/3$, monotonicity of the restricted optimum gives $F(a)\le F(1/3)$. In [the restricted series](https://github.com/qsc032376-hash/flag-persistence-research/blob/a8a9e86855b1ac9dbb28fabc0ff59a4345a64297/workstreams/junqi/exceptional-vertex-rigidity/CONSTANT_CERTIFICATE.md), put $r_0=1/2$ and use $c_j\le(3/4)^{j+1}/16$ for $j\ge1$. Then
$$
F(1/3)\le(2/3)^4[r_0/6+r_0^2/2+9r_0^5/(256(1-3r_0^2/4))]
=4187/101088<.042.
$$
Adding even $1.203K^2/4$ gives less than $B_*-K/5000$. A vanishing smaller side gives score zero by density.

For $K=\kappa$ this treats the whole previously open interval $(1/1250,1/50)$. Junqi's existing moderate-hole certificate gives $q<.043697$ on $[.02,.224]$; at $\kappa\ge.224$, the original density is at most $.194<.1945$, covered by the static $.043722194$ cap in that note. These last two estimates need not give the same linear rate. Neither (1) nor these prior certificates assert exclusion for all nonuniform bipartite or nonbipartite hosts.

## Positive exceptional mass: a nonbipartite extension

If deleting an exceptional part of mass \(e\) leaves one of the cores above with an internal-unit bound \(B_*-L\), deleting witnesses can only preserve the credits whose endpoints stay in the core. For each unordered disjoint pair of edges at most one orientation can earn a credit, because the earlier edge must be the original. Therefore the normalized contribution touching the exceptional part is at most \([1-(1-e)^4]/8\) (the finite collision correction vanishes). In whole-graph units
\[
q\le (1-e)^4(B_*-L)+[1-(1-e)^4]/8.
\]
If \(0<e\le L\le .001\), then \(1-(1-e)^4\le4e\) and \(4(1/8-B_*+L)<1/2\), so \(q\le B_*-L/2\). The original prefix need not be bipartite; for instance the exceptional part may carry a triangle-free odd cycle. This covers a positive mass of exceptional vertices, not just \(o(n)\) edits.

## Prefix-moment slab without a maximum-degree hypothesis

For any bipartite prefix with \(a\in[1/3,1/2]\) and \(0<\kappa\le .019\), use the same split in the original degree second moment \(Q\). Both sides have total degree \(h\), so the within-side variance is
\[
R=Q-h^2/(ab)=V-h^2(1-2a)^2/(ab).
\]
If \(R\le\kappa^3/(5\cdot10^9)\), delete the vertices missing more than \(1.01\kappa\) of the opposite side. Each deleted vertex has original degree smaller than its own block mean by at least \(a(.01\kappa)\); Chebyshev gives \(e\le .000018\kappa<\kappa/50000\). The remaining relative maximum omission is at most \(1.01\kappa/(1-3e)\le K=1.011\kappa<1/50\). Deletion reduces original missing cross mass by at most \(be\le3ab e\), and the cross capacity does not increase. The remaining mean hole fraction is therefore at least \(\kappa-3e\ge .98K\). The core has loss \(L=K/40000\), and since \(e\le L\), the preceding positive-exception comparison gives \(q\le B_*-\kappa/80000\). This is a genuine moment slab on the \((a,h,Q,V)\) projection, not a restriction to exactly constant within-side degrees.

The same test works for arbitrary triangle-free prefixes on that cut. Let \(i\) be the internal original edge mass and \(c=h-i\) the cross original mass. Define \(\kappa=1-c/(ab)\) and \(R_0=Q-c^2/(ab)\). Delete just the internal originals to get a bipartite prefix \(J\). Nonnegative degrees give \(Q-Q_J\ge\mathbb E f_{\rm internal}^2\ge4i^2\), and \(Q_J\ge c^2/(ab)\) by Jensen. Thus \(R_0\le\kappa^3/(5\cdot10^9)\) implies \(Q_J-c^2/(ab)\le\kappa^3/(5\cdot10^9)\) and \(i\le\sqrt{R_0}/2\le\kappa/80000\) for \(0<\kappa\le.019\). To compare schedules, replay the deleted internal originals at the start of the \(J\)-suffix, then replay the actual suffix. The inserted block remains triangle-free. The original prefix-square difference after accounting for these events is \(i^2/2\), and at most \(i(1/2-h)\) reward is lost later by not designating the removed originals. Together this is at most \(i/2\). It follows that
\[
q_H\le B_*-\kappa/160000
\]
on this entire prefix-moment slab, including nonbipartite hosts satisfying the stated cut budget. This is not a covering theorem for all cuts.
