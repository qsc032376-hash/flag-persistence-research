# M02 · Pair interactions and an unavoidable joint discount

## Static bound for any original graph

For a four-set $U$ let $m$ count its perfect matchings containing
at least one designated original and put
$$
 G_4(U)=\min(2,m)-{\bf1}_{H[U]=K_{1,3}} .
$$
Each matching permits at most one success, since the earlier edge is
the only possible tested edge. For three successes, select one
tested original from each matching. They intersect pairwise and
hence make a triangle or a star. A triangle is forbidden. In the
star case the first pair inserted among the leaves kills both
corresponding spokes before either can earn at its complementary
leaf pair. This proves the cap, also for an induced star.

Thus for external labels $z,w$ and retained $i,j$ one can use
$$
 m={\bf1}_{ij\lor zw}+{\bf1}_{zi\lor wj}+{\bf1}_{zj\lor wi},
$$
where edges in the indicators signify originals. In a weighted
binary two-type construction, sum this cap $G_4$ over unordered
retained pairs with the actual joint neighborhoods. Weight the
result by $e_1e_2$ for different types, $e_i^2/2$ within a type.
Use the same four-set formula on triples and quadruples of outside
labels with the corresponding unordered measures. This applies
to any relative orientation. In particular if $zw$ is original then
the two retained neighborhoods must be disjoint. For two retained
neighbors of $z$ in one side the induced star then has cap one.
For opposite-side attachments use the actual crossing indicator $ij$.
No product assumption on neighborhood overlaps is needed.

## An additional discount for two independent types with overlap

Take a retained complete biclique with masses $a,b$, two independent
outside types of masses $e_1,e_2>0$ and no cross-type originals.
Each type has a fixed original neighborhood in side $A$ only.
Let $D$ be their common neighborhood of mass $d>0$.
Start from the bound using **only** $W$ in
[H16 §2](JOINT_ATTACHMENT.md) for each root and $G_4$ for two
or more roots. One may decrease that bound by at least
$$
 \boxed{\min\{e_1 d^3/12,\ e_2 d^3/12,\ e_1e_2 b d/2\}.}
$$
This strict improvement holds for all suffixes when $b>0$.
It need not improve an unrelated minimum of separate bounds.

To prove it, stop a root $z$ just before its first suffix contact to
$B$ or to any other root of the two types. Let $T_z\subset D$ consist of the endpoints of pairs
already inserted **inside $D$**, and $t_z=|T_z|$ in mass units.
At that first contact all its original spokes to $D$ are dead.
In the four-set of $z$ and three members of $D$, the star credit
requires inserting a pair of those members before the stop.
Thus triples with fewer than two in $T_z$ lose their whole one-credit
allowance in $W$. The loss per root is at least
$$
 G_d(t_z)=d^3/6-dt_z^2/2+t_z^3/3 .
$$
Now consider $z,w$ of different types, $i\in T_z\cap T_w$ and
$k\in B$. Their four-set is a star centered at $i$. At the earlier of the two stops, $i$
has already been an endpoint inside $D$. At that activation both
original spokes and $ik$ die. All three complementary events
$zk,wk,zw$ occur after the earlier stop. Including root-to-root
contacts in the stop was essential for $zw$.
Now every such four-set loses its full
$G_4$ allowance. The sets $T_z$ are nested by actual time, so the
additional loss per pair is at least $b\min(t_z,t_w)$. The triple
and pair losses have disjoint comparison supports.

Average over one independent uniform root of each type. The combined
discount is at least the expectation of
$$
 e_1G_d(t_z)+e_2G_d(t_w)+e_1e_2 b\min(t_z,t_w).
$$
If either mass is at most $d/2$ use $G_d(d/2)=d^3/12$ and monotonicity.
Otherwise use the last term. All counts here are limiting unordered
masses, or finite counts up to $O(1/n)$ after normalization, by
discarding repeated labels. In particular one cannot sum this
discount over all type pairs without subdividing the triple budget.
The same-type version is in [M01](SINGLE_ATTACHMENT.md).
