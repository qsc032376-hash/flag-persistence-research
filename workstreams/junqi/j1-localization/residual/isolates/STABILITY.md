# The concentrated benchmark and perturbations of its original edges

Keep $a=\alpha_*$ and $k=.2116$. As in [Theorem 1](README.md), write
$x\le y$, $e=1-x-y$, $c=x+y$, $h=xy$ for a three-part **template**.
The actual triangle-free prefix may have arbitrary edges. For a fixed
partition into parts $A,B,E$ of these masses let

* $D$ be the missing mass on $A\times B$,
* $\mu$ the original mass off that rectangle (including originals on $E$),
* $h_H=h-D+\mu$ and $s=D_*(H)$ its actual density and prescribed edit.

The template edit $s_0$ in Theorem 1 and the true edit satisfy
$|s-s_0|\le D+\mu$ by comparing the costs of **every** prescribed cut.
The bounds below hold for every chronological completion. Add $h/(2n^2)$
to the score upper bounds in finite graphs with an integral template
partition, and use the fractional prescribed edit of the blown-up graph.
To use nearest-integer prescribed edit in a lower bound on $s$, first
subtract $1/(2n)$ and clip at zero, by [pair rounding](../../LOCALIZATION.md).

## 1. A uniform modulus for the whole family

We have
$$
 q \le B_*-\frac{(s-D-\mu)_+^2}{50}
       +\frac{\mu}{2}+\sqrt{2hD}-\frac{D^2}{2}.                 \tag{13}
$$
In particular if $s\ge\rho>0$, $D+\mu\le\rho/2$ and
$\mu/2+\sqrt{2hD}\le\rho^2/400$, then $q\le B_*-\rho^2/400$
in the limit. These are structural **sufficient** conditions, requiring
only one suitable partition.

Reorder the original triangle-free prefix with its $A,B$ edges first.
The total prefix credit is unchanged and the suffix starts in the same
state. Forget the other designations, leaving those edges in position.
Each forgotten original costs at most $1/2$ per unit of mass over the
whole order. In this reduced problem, the surviving designated prefix
and the $D$ cross fills together contribute at most
$$
 (h-D)^2/2+(h-D)D+(h-D)/(2n^2)
 \le h^2/2-D^2/2+h/(2n^2).
$$
Pairs within $E$ earn at most $he^2/2$. Select the single star of greatest
total contact credit in the reduced order, as in Theorem 1. The other
contacts can be omitted from the upper accounting after multiplying the
selected credit by $en$. Keep the actual core and star contacts in their
relative order, including the newly demoted events. When $e=0$ no star is
needed.

At each slot trim mass $X$ of highest current internal degrees on $A$
and $Y$ on $B$, allowing fractional ties, using the internal radii in
Theorem 1. Outside both trims, the selected star makes at least
$(P-X)_+(Q-Y)_+$ unavailable in the remaining rectangle. A contacted
pair there is either absent from the designations or in a triangle.
Thus (3) still bounds this outside mass. The mass of live edges meeting
the first trim is at most
$$
 \min\{Xy,\,2xD/X\}\le\sqrt{2hD}
$$
by the one-side estimate in [the proof of (2)](../../ranks/README.md),
since the current omissions are at most $D$. At $X=0$ the trim is empty.
The other trim gives the same bound. They need not be disjoint for this
upper estimate. This use of the post-state is valid throughout a slot
because the post-event internal edge masses are at least the interpolated
radius masses and contacts dominate the interpolated contacts.

The total weight of internal and star slots is at most
$(x^2+y^2)/2+ec\le1/2$. The total extra cost is at most $\sqrt{2hD}$.
Append the missing terminal radii at zero actual reward. The remaining
upper expression is exactly the path bound (4) of Theorem 1, less
$D^2/2$. Both proofs of its bound are valid for this expression.
For the contact-only proof use $\mathcal L\le (x-X)(y-Y)$ on internal
events and $\mathcal L\le h-PQ$ at contacts. This proves (13), including
zero-size parts by the direct empty-core bound.

## 2. A linear estimate for fixed positive isolate mass

For smaller perturbation costs in a fixed box one may use
$$
 \begin{aligned}
 q\le{}&c^4 F(x/c)+eh(1+y)/2+\mu/2\\
       &+4.165(x^2+y^2)D-D^2/2-D(h-3D/2)_+.                    \tag{14}
 \end{aligned}
$$
Use zero for the first term if $c=0$. Demote as above. For core events
project onto the core alone, deleting all events meeting $E$, which
can only raise rewards. Apply [the rank theorem (1)](../../ranks/README.md)
to this projected order with its own units. Its parameters are
$x/c,y/c$, internal original mass zero, omitted mass $D/c^2$, and
original mass $(h-D)/c^2$. Multiply by $c^4$, so the finite error is
$(h-D)/(2n^2)$. For $E$ events use the cost of within-$E$ pairs and the
same contact-only estimate as in (5), since $PQ$ is unavailable even
when some of these pairs were originally missing. This proves (14).
The estimates (13) and (14) are alternatives. Their debits cannot be
added together.

## 3. Explicit benchmark and an open neighborhood

For $x=.48,y=.50,e=.02$, $h=.24$ and $\sigma=V=.0048$.
The exact prescribed edit is $s_0=h-a^2$ by §1 of Theorem 1. In fact
this attains the [sharp upper endpoint of J1.2](../../envelope/DENSE.md).
Here $S=.98$, the real roots are $.48,.50$, $p_0=3/7$ and
$(1-a)Sp_0>ay$. At the same moments the [lower endpoint](../../slopes/README.md)
is $a(1-a)-h$ since $\sigma_1<\sigma<\sigma_2$. The two endpoints
lie respectively in $(.05287104,.05287105)$ and $(.00545508,.00545509)$.
The example has $\sigma>s_0^2/5$. By (5) and the split curvature,
$$
 B_*-q\ge B_*(1-c^4)+k c^2(x-ac)^2-eh(1+y)/2>.00043347,
 \qquad q<.043294 .
$$

More generally, suppose some template satisfies
$$
 .479\le x\le.481,\qquad .499\le y\le.501,\qquad
 D+\mu\le.0001 .                                                 \tag{15}
$$
Then **$q\le B_*-.00022$**. This conclusion covers nonbipartite
perturbations. For instance one may put a sufficiently small five-cycle
blow-up within the isolate part without changing the core. The entire
box also satisfies
$$
 h_H>.1945,\quad .05<s<.056,\quad s^2/5<\sigma_H,\quad
 .004<\sigma_H<.0056,\quad V_H>.002 .
$$
Indeed $|\sigma_H-he|\le D+\mu$ since a changed pair affects at most one
unit of third-vertex mass in the unordered one-edge triples. Equivalently,
apply the union bound to three pairs of independent labels and divide
by six. Use $s_0=h+a(1-a)-2ay$, $|s-s_0|\le D+\mu$ and
$V_H=h_H-4h_H^2-\sigma_H$.

Here are the exact score-check details for [benchmark.py](benchmark.py).
Subdivide each size interval into eight closed pieces. On a box with
lower endpoints $x_-,y_-$ and upper endpoints $x_+,y_+$ write
$c_\pm=x_\pm+y_\pm$, $d=.0001$, $a_+=.43258404247010$.
Use $B_0=.04372729422144$ and put
$$
 \begin{aligned}
 J&=B_0(1+c_-+c_-^2+c_-^3)-x_+y_+(1+y_+)/2,\\
 T&=4.165(x_+^2+y_+^2)-x_-y_-+3d/2 .
 \end{aligned}
$$
We have $T\ge1/2$, $x_-y_->3d/2$ and $x_->a_+c_+$. Thus (14) bounds
the loss below by
$$
 \min\{(1-c_+)J,(1-c_-)J\}+k c_-^2(x_--a_+c_+)^2-Td
$$
by using $T(D+\mu)$ for the single perturbation budget. The minimum
lower bound on 64 boxes, rounded down in units of $10^{-12}$, is
$224047152$. The [log](benchmark.log) also checks the edit and moment
ranges and the benchmark using $B_*<.04372729422145$.

## 4. Limit and interpretation

These inequalities pass to limits of arbitrary finite ordered prefixes.
For a fixed triangle-free kernel and a measurable template on its
atomless extension, align cut-convergent prefixes on a common space.
Integrals over the fixed rectangles converge, giving the desired
$D,\mu$ and part sizes on fractional templates. To use finite integral
templates, assign vertices independently according to their fractional
memberships. Part sizes and all required off-diagonal pair sums have
variance $O(1/n)$ by counting intersecting pairs. The missing diagonal
blocks affect pair masses by at most $1/n$. Hence one integral assignment
approximates all the quantities to vanishing error. Relabel the two
core parts if necessary. Prescribed edit is continuous under this alignment
because every fixed-size cut has crossing difference bounded by the cut
norm, uniformly in the cut. Pass to the continuous inequalities (13) and
(14) **before** imposing the closed box. In particular Theorem 1 applies
at the template limit, including sequences that are not exact templates
at any finite size. The convention here concerns the designated score.
For Betti applications the [bridge](../../../BETTI_BRIDGE.md) requires
the full free graph.
