# J1: a single degree-polynomial test for a concentrated obstruction

All masses are whole-graph units; pairs are unordered. The score $q$ is the asymptotic designated-original lifetime for any legal continuation of a triangle-free prefix. Put $a=\alpha_*$, $b=1-a$, $g=b-a$, $f=$ original normalized degree, $h=\mathbb E f/2$, and $s=D_*$, the infimum of the edit cost to a spanning complete bipartite graph of split $a,b$. Thus $0\le s\le1/2$. Use $.432<a<.433$. Statements concern the limiting score, or subsequential limits of finite orders. Finite thresholds are applied before taking limits, with degrees divided by the original vertex count.

## Result

With $t=(f-a)/g$, $u=1-t$, let
$$
 P(f)= t^4(4t-3)\left[b+(8b-g)u+(42b-8g)u^2+(188b-42g)u^3\right],
 \qquad L=h-\mathbb E P(f).
$$
This is a linear combination of ordinary degree moments through order eight, hence computable with stars on at most nine labels. No edge-conditioned moments or choice of cut are required.

**Dichotomy.** If $s>0$ and $q\ge B_*-.13s^2$, then
$$
  L\ge s^2/11{,}000{,}000.
$$
More precisely at least $.01s^2$ of the vertices must either have distance at least $.0025$ from $\{a,b\}$ in degree, or have $t\le3/4$ and at least $.2$ whole units of original neighbors also satisfying $t\le3/4$. The latter condition detects concentrated faults that can be invisible to an ordinary two-well degree polynomial. This is a **necessary** condition, not a claim of existence or of global optimality.

## Algebra and bad mass

Write $H=\{t>3/4\}$ and $J=H^c$. The threshold $a+3g/4>1/2$, so $H$ is independent: the normalized degrees of adjacent vertices add to at most one by triangle-freeness. If $i_J$ is the mass of original edges within $J$, then
$$
 L=i_J+\mathbb E R(f),\qquad R(f)=f\mathbf 1_H-P(f).
$$
For $t\le3/4$, all coefficients inside the brackets are positive and $u\ge1/4$, hence $R\ge0$. For $t\le1/4$,
$$
 R\ge 2(3/4)^3(188b-42g)t^4\ge84t^4 .
$$
For $t>3/4$ the exact identity
$$
 f-P(f)=u^4\left[a+(4a+g)t+(10a+4g)t^2+(20a+10g)t^3+4(188b-42g)t^4\right]
 \ge120u^4
$$
follows by expansion. Thus $L\ge0$. The polynomial comes from truncating $(b-gu)/[(1-u)^4(1-4u)]$ at $u^3$, then multiplying by $(1-u)^4(1-4u)$.

Delete the union of the two exceptional sets in the result and denote its mass by $e$. Within $J$, the mass with at least $.2$ neighbors in $J$ is at most $10i_J$ by double counting. If $1/4<t\le3/4$, no neighbor can belong to $H$ (the degrees would sum to more than one), so all such vertices already lie in that deleted set. At either remaining end, a degree at distance at least $.0025$ from both targets contributes at least $84(.0025/.136)^4$ to $R$. Consequently
$$
 e\le10i_J+\frac{(.136/.0025)^4}{84}\mathbb E R\ \le\ 110000L.
$$
In a finite sequence, one may take a subsequence along which all masses used here converge. No continuity of a thresholded graphon statistic is needed.

## Retained core and the score

Suppose $s>0$ and $e<.01s^2\le.0025$. The retained parts $A\subset H$, $B\subset J$ have degrees within $\rho=.0025$ of $b,a$, respectively, measured **before deletion**. If $A$ were empty, every remaining low vertex would have more than $a-\rho-.2-e>0$ neighbors in $A$, a contradiction. If $B$ were empty, independence of $H$ contradicts the retained high degrees. We have $|B|\ge b-\rho-e$ by independence, hence $|A|\le a+\rho$. Each low vertex sees at least $a-\rho-.2-e$ of $A$, and
$$
 2(a-\rho-.2-e)>.454>.4355\ge |A|.
$$
Thus two retained low vertices have a common high neighbor, so $B$ too is independent. Now $|A|\ge a-\rho-e$ and $|B|\le b+\rho$. On both sides each retained vertex misses at most $2\rho+e$ whole units of the opposite part, a fraction at most $.0075/.427<.02$. The smaller-side proportion $p=|A|/(1-e)$ satisfies $.42<p<.5$.

Let $c=1-e$, $d$ be the omitted cross mass in **core units** (whole omitted mass divided by $c^2$), and $x=|p-a|$. The two inputs below give
$$
 q_{\rm core}\le F(p)-d^2/2\le B_*-x^2/5-d^2/2.
$$
Project the order onto retained vertices. Deleting witnesses cannot shorten the lives of retained originals. For each pair of disjoint unordered edges at most one orientation contributes, so the total lost credits touching deleted labels are at most $(1-c^4)/8$ in the limit. This follows also from the three matchings on every four distinct labels; shared-label terms are $O(1/n)$. Hence
$$
 q\le c^4(B_*-x^2/5-d^2/2)+(1-c^4)/8.
$$
Complete the core at cost $c^2d$ and assign the deleted vertices to extend its split to $p,1-p$ at cost at most $e$. Move $x$ mass to obtain the prescribed split at additional cost $x(1-x)\le x$. In particular $s\le e+c^2d+x\le2e+d+x$. The last, deliberately weaker, inequality suffices:
$$
 B_*-q\ \ge\ c^4\frac{(s-2e)_+^2}{7}-(1-c^4)(1/8-B_*).
$$
Indeed $(x+d)^2\le7(x^2/5+d^2/2)$. Now $c\ge.9975$, $s-2e\ge.99s$, $1-c^4\le4e$ and $B_*\ge0$, so the loss is at least
$$
 \left[.9975^4\,.99^2/7-.005\right]s^2>.13s^2 .
$$
This proves the contrapositive. More generally for $110000L\le.0025$, substituting $110000L$ for $e$ on the right of the loss bound gives a valid explicit bound (with $c=1-110000L$). No exchange of vanishing finite-size error with the $s^2$ scale is asserted.

**Inputs.** (i) The two-sided 2% cap theorem for $p\ge.42$ in the E6 note `MAX_HOLE_2_PERCENT.md` (this is an external hypothesis of the score conclusion, not of the polynomial or structural estimates). (ii) [Global split curvature, Theorem 1](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7/workstreams/junqi/effective-local-radius/SPLIT_CURVATURE.md). No stationarity or local-radius assumption is needed.

## Which exponents can the test see?

For $r\downarrow0$ compare graphons supported across the prescribed split. In both cases $s=gr$ exactly: the missing mass is an upper bound by completion and a lower bound by edge density.

* **Diffuse:** keep every cross pair with probability $1-gr/(ab)$. The two degrees are $b-gr/a$ and $a-gr/b$. There are no $J$–$J$ edges, and the two factors above show $L=\Theta(s^4)$.
* **Concentrated but degree-camouflaged:** choose a block of mass $r$ on the small side, keep its cross pairs with probability $a/b$, and keep all other cross pairs. The degrees are $a,b,a-gr/b$ on the modified block, unmodified small side and large side. The low-low mass is exactly $ar$, so $L=ar+O(s^4)=\Theta(s)$. Yet $\mathbb E[((f-a)(f-b))^4]=\Theta(s^4)$ in **both** examples.

The two orders $s^4$ and $s$ are sharp for $L$ as a distance detector: the upper bound $L=O(s)$ follows from $L=0$ at the target, polynomial Lipschitz continuity and $\int|f-f_{\rm target}|\le2s$ for an optimal aligned target (or take an approximating sequence). For a lower bound, put $z=\min(|f-a|,|f-b|)$. If $e\le.0025$, the same core argument gives $d c^2\le \int_{A\cup B} z+2e$. To see this, put $m_A=|A|,m_B=|B|$: the whole missing mass $D$ has expressions $D=m_A(m_B-b)+E_A=m_B(m_A-a)+E_B$, where $E_A\le\int_A z+e m_A$, $E_B\le\int_B z+e m_B$. Since $m_A+m_B=1-e$, one of $m_B-b,m_A-a$ is nonpositive. Also $m_A-a\ge -E_B/m_B$ and $m_B-b\ge-E_A/m_A$, so $|m_A-a|\le(\int z+e)/.427$. Extending the core cut with all deletions placed in $B$ then adjusting it yields $s\le e+D+|m_A-a|\le5(\int z+e)$. On the retained ends $z^4\le g^4R/84$; on deleted vertices $z\le1$. Thus $s=O(L^{1/4})$ as $L\downarrow0$. For $e>.0025$ the same asymptotic assertion is vacuous since $L$ is bounded below by a fixed positive constant.

These are structural examples, not counterexamples to the score conjecture. In particular the necessary $s^2$ tail scale above is not claimed sharp among near optimizers.

## Why degree eight?

Among polynomial minorants of $f\mathbf1_{f>\theta}$ with $a<\theta<b$ having fourth-order contact at both targets, degree eight is minimal. Indeed a polynomial of degree at most seven would be fixed by its endpoint jets: its difference from any other interpolant would be divisible by $t^4(1-t)^4$. The unique degree-at-most-seven interpolant is
$$
 t^4[b+(4b-g)u+(10b-4g)u^2+(20b-10g)u^3].
$$
This is strictly positive arbitrarily close to $a$ off that point, contradicting the minorant property. This minimality statement is only for the specified minorant method, not all nonlinear statistics.

In fact $L$ is comparable, up to fixed constants, to $i_J+\mathbb E z^4$. The upper bound follows since $R/z^4$ is bounded near each target by the factorizations and elsewhere by compactness on the two closed pieces with separate one-sided limits. For the reverse bound use $z^4\le g^4 R/84$ on the two ends, while the mass of the middle interval is at most $10i_J$. Thus the detector simultaneously records quartic displacement and the otherwise missed low-low edge mass, using only stars.

Run `python3 verify_degree_detector.py` to check the polynomial identity, rational margins and example evaluations. This replay does not certify the external score theorems.
