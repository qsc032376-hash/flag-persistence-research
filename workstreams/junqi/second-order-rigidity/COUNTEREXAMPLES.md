# Counterexamples to delayed-fill comparisons

All scores here count **designated original** edge lifetimes after each insertion, including prefix steps. Lower-case continuous masses use division by $n^2$ for pair counts and $n^4$ for integrated scores. Each finite example specifies the original graph, the fill set, and a realizable order. None exceeds the unrestricted biclique benchmark.

## The projected comparison fails even at the optimal aspect and vanishing width

**DISPROVED — ANALYTICAL.** Fix $0<s<a\le b=1-a$ and write $A=X\sqcup C$, $B=Y\sqcup U$, with masses $s,c=a-s,e,v=b-e$. Delete $X\times Y$ from the bipartite prefix. There are suffix orders for which
$$
 \lim_{e\downarrow0}\lim_{n\to\infty}
 \frac{\sum_jG_j-\sum_f(h-T_f)}{n^4}
 =\frac{s b(a-s)^2}{2}>0 .
$$
Here $G_j$ is the live-original count at internal insertion $j$ minus its count after pushing all fills to the start, and $T_f$ is the live-original count at the actual fill. The vertex counts may use any integer rounding tending to the stated proportions. In particular no upper of order $o(1)$ for this difference holds without the internal-order regret, even at $a=\alpha_*$ and $s=1/8$.

*Proof.* Keep the entire hole unfilled, insert all $Y\times U$ pairs (internal to $B$), and make $C$ a clique. Now fill $X\times Y$ and append every remaining pair. As soon as $Y\times U$ is complete, precisely $X\times U$ survives. Indeed an edge from $C$ has an internal $B$ witness since $C$ sees both $Y$ and $U$, while no internal neighbor of a $U$ endpoint sees $X$. Growing $C$ preserves every $X\times U$ original. In the projected fill-first order *no* original survives during the $C$ clique, since the full cross is present and every $B$ vertex is internally active. Thus that run contributes $svc^2/2$ to the normalized difference in the large-graph limit. The first internal run occupies only $ev$ event mass, and the fill penalties are at most $se(ab-se)$. After the last fill no original survives in either order. These bounds prove the asserted limit.

The constructed score tends to $(ab)^2/2+sbc^2/2$. Growing the entire larger-side clique in the full biclique attains at least $(ab)^2/2+ab^3/6$. The former is strictly smaller: $3s(a-s)^2\le4a^3/9<ab^2$. Hence a positive projected gain of constant order can occur in a very suboptimal chronology. Both the sign and the scale change when its regret $R$ is put back. The signed upper at the requested thin optimal-aspect rectangle is proved separately. [Delayed-fill theorem](DELAYED_FILL_CHARGING.md)

## A closed three-parameter family with strict gain over optimal fill-first

**PROVED — COMPUTER-ASSISTED, RESTRICTED CLASS.** On every single rectangle in the closed box
$$
 0.11537\le a\le0.11540,\quad 0.07691\le s\le0.07694,\quad
 0.30768\le e\le0.30771
$$
a realizable delayed-fill order exceeds the **optimum** over every fill-first order by more than $0.0007663$ in leading score. An upper bound on the unrestricted suffix score throughout the same box is $0.03247<B_*$. The skew aspect and macroscopic width matter. The archived $13$-vertex and $26r$-vertex constructions already refuted universal fill-first optimality; the present certificate quantifies an entire open neighborhood using an explicit closed box. [Earlier witnesses](../asymptotic-rigidity/COUNTEREXAMPLES.md)

*Proof.* In the same notation, grow a $Y$ clique, then insert $U\times Y$ one $U$ row at a time. Grow a $C$ clique and then a $U$ clique, before exhausting the suffix. With $h=(s+c)v+ce$ the limiting score is at least
$$
 h^2/2+(s+c)ve^2/2+ce^3/6+ev^2(s+c/2)+svc^2/2+sv^3/6 .
$$
During the first clique, all originals to $U$ and the remaining originals to inactive $Y$ survive. During the row insertions all $X\times U$ survive, and each newly started row loses its $C$ originals. The $C$ clique leaves all $X\times U$ intact, and the $U$ clique keeps precisely the inactive fraction of them. This gives the displayed nonnegative polynomial, valid also for unnormalized type masses. Evaluate it on the componentwise lower mass corner. For the competing optimum evaluate the certified upper fill-path grid on the componentwise upper corner; the proof of that grid and corner comparison is given in the certificate note. Their difference is
$$
 \frac{3254284104380270964796843}{4246732800000000000000000000}.
$$
The independent backwards integer-grid replay also checks the unrestricted upper by the disjoint-slot hierarchy. [Certificate](CERTIFICATES.md) · [Independent replay](four_class_independent.log)

## Small finite obstructions to charging and completion-first

**PROVED — COMPUTER-ASSISTED, FINITE.** Take $K_{4,6}$ with bipartition $0123\mid456789$ and missing pair $04$. The best fill-first and arbitrary suffix scores are both $383$, but some order has $\sum G_j=40$ and $\sum(h-T_f)=23$. Its suffix is
~~~
49 48 47 46 45 23 13 12 89 79 78 69 68 67 59 58 57 56 04 03 02
~~~
Its actual score is $356$ and its projection scores $339$. Thus $R=44$, while the maximal possible net gain over an order's *own* projection is $17$. This example gives an integer version of the preceding distinction.

When several missing sets interact, the optimum itself can exceed the best fill-first score. Among **all** connected incomplete $3$-by-$4$ supports up to permutations preserving the two named sides, exactly two have a strict gain. Number the sides $012\mid3456$. Install every crossing pair except the listed omissions.

| Omitted pairs | Arbitrary optimum | Fill-first optimum | One optimal suffix |
|---|---:|---:|---|
| $06,15,16,23,24$ | 73 | 72 | $46,36,15,24,23,56,16,12,45,35,34,06,02,01$ |
| $06,14,15,23,25,26$ | 67 | 66 | $56,26,25,23,14,15,46,36,12,45,35,34,06,02,01$ |

Prefix order is immaterial for these scores and can be lexicographic. Both displayed orders have a net gain of $4$ over their own fill-first projections, of which $3$ pays for the projected internal-order regret. The masks, full optimality recurrences, and checks of the actual post-insertion live counts are archived. The exhaustive scope is the indicated seven-vertex bipartition, with 33 isomorphism classes. This uses no reported sparse-tree counterexamples. [Finite certificates](rectangle_certificates.json) · [Independent common-neighbor replay](rectangle_independent.log)
