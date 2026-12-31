# H34 · Combining triangle prices, death losses and rank exchanges

Take a binary triangle-free designation of unordered original
mass $h>0$ and suffix set $E$ as in [the rank theorem](../round-6/DEATH_RANK_DUAL.md).
First fix **any** uniform death ranking $r$ and use the essential
last ranks $T_i$, caps $t_e=\max_{i\in e}T_i$ and common-neighbor
floors $a_e$. For uniform vertex ranks ordered by $T$ with any
measurable ties, write $n_g$ for the minimum vertex rank of an
original and $m_e$ for the maximum on an event. Set
$$
 H(x)=|\{g:n_g\le x\}|,\qquad B_e=H(m_e)\le t_e .
$$
Indeed the rank of an original with such an endpoint is at most
$t_e$. For feasible prices clipped at $t$ the exact identity is
$$
 \int_E(t_e-p_e)-L_r^{\rm all}=\int_E(B_e-p_e),                 \tag{1}
$$
since the debit is $\int_E(t_e-B_e)$. Its supremum at this rank
is $\Gamma-L_r^{\rm all}$. Use the [ranked loss](../round-6/SHARP_RANKED.md)
$$
 J(s)=\min_{0\le z\le1}
 [.000272z(2-z)+k(s-.284z)_+^2],\qquad
 k=-F''(\alpha_*)/2,\quad s=D_*(W).
$$
A uniform strict bound below $J(s)$ at an attaining rank gives
CLOSED-ALL. A contradiction using global stationarity alone
gives CLOSED-GLOBAL.

## 1. Pricing shared obligations without a candidate chronology

Choose $U\subset E$ outside which $a_e=t_e$. For instance take
the non-twin nonedges. On twins every original incident to
either endpoint forces the pair to at least its rank via the
other original leg, including vacuously at cap zero.

Place nonnegative measurable density $q(g,z)$ on unordered
originals $g=ij$ and third labels $z$. Use zero whenever either
non-original leg lies outside $U$. Let $m(e)$ be the density
on $de$ of the pushforwards of $q(g,z)\,dg\,dz$ to the suffix
legs **added together**. Require $m\le1$. Write
$$
 \psi(g)=\int q(g,z)\,dz,\qquad M(q)=\tfrac12\int_W\int_W
                             \min(\psi(g),\psi(g'))\,dg\,dg'.
$$
For any feasible prices,
$$
 \int_U m(e)p_e\,de\ge\int_W\psi(g)r_g\,dg\ge M(q).            \tag{2}
$$
The first bound integrates the triangle constraint using
$\max(p_1,p_2)\le p_1+p_2$. For the second integrate the
superlevels of $\psi$. A set of mass $u$ has rank integral
at least $u^2/2$. All these prices use one uniform ranking.
The remaining capacity can use its floor, yielding
$$
 \boxed{\displaystyle
 \Gamma-L_r^{\rm all}
 \le\int_U[B_e-(1-m(e))a_e]\,de-M(q)
        -\int_{E\setminus U}(t_e-B_e)\,de
 \le h|U|-M(q).}                                               \tag{3}
$$
One cannot add the price in (2) to a slot matching spending
the same capacity.

## 2. Two twin classes with arbitrary exterior originals

Take twin classes $A,B$ of masses $a\le b$ with all crossings
original, and exterior mass $e=1-a-b$. Twins have identical
neighborhoods in the **whole** graph. Each exterior vertex may
touch a whole side or neither. Allow arbitrary compatible
exterior originals. Put $h_c=ab$, let $P$ be original mass
touching the exterior, and take $U$ to be the nonedges meeting
it. Give density $1/b$ precisely to $g\in A\times B$ against
exterior third labels. Loads on exterior contacts to $A,B$ are
at most $1,a/b$. Then $M=e h_c^2/(2b)$ and (3) gives
$$
 \Gamma-L_r^{\rm all}\le h[e-e^2/2-P]-e a h_c/2.               \tag{4}
$$
The complete split of smaller side $a$ assigning the exterior
to the larger side differs on at most $e$ unordered mass.
Its exact prescribed edit gives $s\ge x(1-x)-e$ where
$x=|a-\alpha_*|$. The function $J$ is nondecreasing. Hence
the requested comparison holds when (4) is strictly below
$J((x(1-x)-e)_+)$. This test depends only on the original graph.

The [exact reader](capacity7.py) verifies these closed examples
using $k>.23489$, $h\le a(1-a)+e+e^2/4$ and dropping $-hP$.

| Range of $a$ | Exterior mass | Strict margin below $J(s)$ |
|---|---|---:|
| $[.42999,.43000]$ | $[0,.000008]$ | $10^{-8}$ |
| $[.384,.385]$ | $[0,.000365]$ | $.000006$ |

For either band with $e>0$ split the exterior into positive
classes $X,Y,Z$. Join $X$ to $A$, $Y$ to $B$, and $Z$ to
both $X,Y$, with no other exterior incidence. This gives a
connected nonbipartite example with a pentagon on positive
populations. The new conclusion compares the signed gain
itself at every rank. Other score exclusions may overlap.

### Sharpness of a refinement for an isolated exterior

When the exterior consists of isolates, their last ranks are
zero and all core last ranks are positive almost everywhere.
Isolate-isolate slots vanish. All isolate contacts together give
$$
 \int B_e\,de=e\left[h(a+b)-\int A'B'\,d\tau\right],
$$
where $A',B'$ are remaining side masses after length $\tau$ of
the ordered core. The potential
$\min(A',B')^2\max(A',B')/2$ decreases by at most $A'B'$ per
unit mass removed, by the two derivatives and absolute continuity
also along the diagonal. Thus the integral is at least $ah/2$.
With (2) this gives $\Gamma-L_r^{\rm all}\le ehb$.

Equality is possible at a trial rank. Give $A$ coordinates in
$[0,a]$, set $r_{ij}=b x_i$ for $i\in A,j\in B$, price core
internal events at their caps, isolate contacts to $A$ at $bx_i$
and all remaining isolate contacts at zero. These prices satisfy
every constraint and attain the lower price in (2). Here
$B_e=t_e$ for internal events and $A$ retires first, giving
the claimed gain. This trial need not optimize the score.

## 3. Using the rank-exchange capacities without double charging

Here fix a joint optimum at this $W$. On $\{p>0\}$ one can
allocate event costs to original deaths using [H38 (8)](RANK7.md).
Write $w_g=w(h-r_g)$ for its full-chain price. Define
$$
 L(g)=|\{e:m_e<n_g,\ t_e\ge r_g\}|.
$$
This integrates to $L_r^{\rm all}$ by the rank theorem. Choose
bounded nonnegative $\chi_e,\eta_g$. A sufficient local test is
that in almost every original triangle constraint at least one
eligible leg $e$ (so $p_e\ge r_g$) satisfies
$$
       t_e-\max(a_e,r_g)\le\chi_e+\eta_g .                     \tag{5}
$$
Choose that leg measurably. The resulting matching allocations
give
$$
 \Gamma-L_r^{\rm all}
 \le\int_{p=0,\ e\in E}t_e\,de+
   \int_{p>0}\chi_e\,de+\int_W(w_g\eta_g-L(g))\,dg .           \tag{6}
$$
Indeed the left side of (5) bounds $t_e-p_e$ on the assigned
relation. Integrate against the approximating matchings and
pass to the limit using total variation convergence of the
marginals. The zero-price mass needs its own term. The full
chain has $w_g\ge1/2$ almost everywhere. Thus the choice
$\eta_g=(L(g)+u_g)/w_g$ for a bounded nonnegative excess $u_g$
leaves only $\int u_g$ as the original charge in (6).
At a global maximizer one may replace $w_g$ in this choice by
$(1-8B_-)/(8B_-)$ by (10) of H38, with
$B_-=.04372729422144104836$. The first term vanishes there.
One can demand (5) on every leg capable of bearing the obligation
if the true prices are unknown. A strict total below $J(s)$
suffices. No assertion that every optimizer admits those
small prices is made.

There is a simultaneous version with (2). Set $m=0$ off $U$.
Use $(1-m(e))[t_e-\max(a_e,r_g)]$ instead of the left side
of (5) and multiply the zero-price term of (6) by $1-m(e)$
inside the integral. Add just
$$
                     \int_E m(e)t_e\,de-M(q)
$$
to that right side. This follows by applying (2) to the
$m$ fraction and the matching to the complementary advance.
The original debit $L(g)$ is subtracted once. One may likewise
use disjoint windows of the decreasing-rank chain, taking the
new event sets and weights of the corresponding windows in H38.
The event sets are disjoint by (4) there. An arbitrary full-chain
weight cannot be charged afresh in each window.

### A geometric restriction on the advance supply

At unrestricted attainment, let $X\subseteq E$ be a measurable
family such that no triangle on an original has both other legs
in $X$ almost everywhere. A subset of the pairs between disjoint
independent classes works. Let $X_\delta$ be the part not covered
by any essentially empty rectangle of vertex masses both greater
than $\delta>0$. Use the essential union, which is realized by
a countable subfamily by maximizing the mass of a countable union.
Then
$$
              |X_\delta|\le\frac{1-8C}{8C}\,\delta .           \tag{7}
$$
For a forced original $ij$ in $F(X_\delta)$ of H38 one other
leg $jk\in X_\delta$ is eligible and $p_{ik}<r_{ij}$, or the
symmetric case. Given $i$ and rational $t$ between these two
values, the rectangle
$$
 \{j':ij'\in W,\ r_{ij'}>t\}\ \times\ \{k':p_{ik'}<t\}
$$
is empty by (1) of H38. The second factor contains the whole
original neighborhood of $i$. If the mass of $ij'$ with
$r_{ij'}\ge r_{ij}$ is greater than $\delta$, both factors are
larger than $\delta$, a contradiction for almost every qualifying
triple. Indeed for each typical $i$ and rational $t$ the large
rectangle misses $X_\delta$ up to pair measure zero and Fubini
suffices. Thus forced originals have at least one endpoint in
whose last $\delta$ of incident mass they lie, including the
**whole tied level** when testing the size. The integral of
these oriented incidences is at most $\delta$, giving the same
upper on unordered forced mass. Apply (10) of H38 to prove (7).
This condition on the input mask is independent of any supplied
ranking. The [block comparison](BLOCK7.md) also prices actual
subrectangles inside specified sets.

## 4. Why the smaller target cannot work for every fixed prefix

On a proper split of smaller size $a$ with minimum degree
$m\ge.36$ and $0<D\le .004$ holes, [Round VI](../round-6/COUNTEREXAMPLES.md)
proves for **every** vertex ranking
$$
 V_W-Q_{\rm v}\ge (4m/3)D^{3/2}-D^2/2 .
$$
If $|a-\alpha_*|\le D^{3/4}$, then $s\le D^{3/4}+D$ and
$J(s)\le .235(1+D^{1/4})^2D^{3/2}$. The displayed lower bound
is strictly larger throughout, as checked in the reader.
Consequently **every minimizing rank** violates the proposed
strict comparison here. This holds arbitrarily close to the
target and even where [H35](HOLES7.md) gives zero internal Hall
deficiency and an exact optimal score. The extra term is largely
the benefit of crossing fills over a vertex ranking that still
treats the missing pairs as ordinary suffix events.

This does not refute the comparison with the global-maximizer
hypothesis. It rules out proving it by a local-in-edit theorem
on arbitrary fixed designations. On proper splits the stronger
comparator includes the hole loss. In particular, even perfect
reconstruction of an optimal death rank cannot in general
replace that term by $J(s)$.
