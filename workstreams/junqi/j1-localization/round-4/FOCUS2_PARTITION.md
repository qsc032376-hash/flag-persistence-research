# H22 · Domain, signs and residual structural information

Use focused ID 2 from [the source ledger](../../e6-chain/ledger.csv),
indices $(15,16,0,0,0,0,0)$, and impose the **entire** canonical
[domain §3](../../e6-final/domain/README.md) including the joint
inequalities C, J and E. Keep a fixed independent pivot neighborhood
of limiting maximum degree $p$ on a common pullback. In particular
$$
\begin{gathered}
 x=\min(p,1-p)\in[15/32,1/2],\qquad y=1-x\in[1/2,17/32],\\
 h\in[.24007,.24013],\quad\sigma\in[.007576368,.007636368],\\
 D\in[0,1/64],\quad P=\kappa_{\rm chart}=0,\quad
 0\le I=h+D-p(1-p)\le\min(D/2,(1-p)D,(1-p)^2/4),\\
 2h\le p,\quad f\le p\text{ a.e.},\qquad h-\sigma\le 2ph.
\end{gathered}
$$
Include both $p=x$ and $p=y$, assigning the equal case once. A
retained coloring for scoring does not change these conditions on
the original pivot. For the inherited [H17 tests](../round-3/FOCUS2_CLOSURE.md)
write $z_*=\alpha_*(1-\alpha_*)$,
$$
 R=V-\frac{[(1-4\alpha_*)h+z_*-D_*]_+^2}{4z_*},\quad
 A_f=\frac12\int f|f-(h-\sigma)/(2h)|,\quad \Delta=2ph-h+\sigma.
$$
Use $e(r)=\mu\{f<r\}$, and in test 8 use $\nu$ for original mass
between this discarded set and the retained set. The relative
omission caps of tests 4 and 5 are on the fixed pivot. All these
quantities precede the choice of chronological order.

**First-match partition.** Use [focus2_domains.csv](focus2_domains.csv)
from top to bottom. For test $i$ take its predicate and negate every
earlier predicate. This is disjoint and exhaustive by the first
true index or the final complement. Weak inequalities include equality,
including the endpoints of allowable deletions. A deletion predicate
uses existence on a common atomless extension, not the assertion
that an infimum is attained. Its negation therefore excludes every
qualifying cut, even if an infimum of masses were approached only
from above. The residual definition can omit 1, 6 and 7 once 3, 9
and 10 are imposed, since $\Delta=\int f(p-f)\ge A_f$ and the
two later tail tests contain the earlier tests. No extra inequality
on a second copy of the pivot is required.

**A further decomposition of the remainder.** Each residual input
admits a marked retained bipartition of mass $c\ge.953$ with minimum
degree at least $.278c$ by [M05](../round-3/CORE_HOLE_BRIDGE.md).
For any such choice, write $e=1-c$, $a\le b$ for normalized sides,
$H$ for retained original mass and $D_C=c^2ab-H$. Keep $I$ on the
original pivot separate from internal edges of the outside. A more
detailed disjoint indexing of the marked residual uses the following
yes/no tests, with the weak branch including equality.

1. Does $I=0$? Is the full original mass $h-H$ involving the outside
   at most $.01$?
2. Is $D_C/(c^2ab)\le.01$? On each retained side does the set of
   relative omission $>.20$ have positive mass? These two bits
   distinguish no tail, either unilateral tail, and two tails.
3. For the two high sets take the average codegree of a pair of
   their vertices, one from each, into the **outside**, in whole
   units. Split at $\le e/2$, setting the statistic to zero on a
   null product. Opposite colors have no common neighbor in the
   retained proper graph. For shared retained witnesses within
   each nonnull high set one may additionally split its mean
   within-set pair codegree into the opposite retained side at
   half the mass of that side.
4. Compare the two ordinary caps, exceptional fractions and mean
   to N, B, T and S using the actual normalized partition. Only
   where all the restrictions of a proved profile and its deletion
   allowance hold can that profile give an exclusion.

These bits refine the projected complement without a uniqueness
assumption on the extraction. Overlapping projections of marked
cases do not create additional boxes in the ledger. In all signatures
the shared budget $2(.278c)D_C\le\sigma$ and the stronger inequality
with the actual outside neighborhoods in M05 apply. In particular
$D_C\le .007636368/(.556\cdot.953)$. This controls a total mass,
leaving no individual .10 cap. The remaining task includes larger
exteriors, sides with near-empty rows, and histories across several
tails. The second example in [H22](FOCUS2_COMPLETE.md) shows the
problem already within proper bipartitions.
