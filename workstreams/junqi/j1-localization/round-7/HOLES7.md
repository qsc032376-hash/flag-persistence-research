# H35 · Exact settlement of concentrated holes by the larger-side profile

**Scope.** Arbitrary chronological suffixes of triangle-free designated
prefixes. All masses are limits, with unordered pairs in whole-space units
unless indicated. The bounds use the actual cross omissions, including the
weighted part of a kernel. The matching statements use a binary prefix and
the [Round VI death-rank theorem](../round-6/DEATH_RANK_DUAL.md).
They concern the optimized designated score, without a claim about an
arbitrary Betti continuation.

## 1. Theorem

Fix a proper bipartition $A,B$ with $|A|=a$, $|B|=b=1-a$, $z=ab$.
Write $F(a)$ for the optimum for the full split, $B_*=\max F$,
$D$ for the missing cross mass, $h=z-D$, $\kappa=D/z$. Missing degrees
$m_A,m_B$ are fractions of the opposite side. Use the decreasing
rearrangement $m=m_B^\downarrow$ in **relative** column mass, so
$\int_0^1 m=\kappa$. Let
$$
 G(y)=\int_y^1 m(u)\,du,\qquad
 J_0=b^2\int_0^{2/5} y G(y)\,dy
   =\frac{b^2}2\int_0^1 \min(u,2/5)^2 m(u)\,du.
$$
Put $g=3(b^2-a^2)/16$ and $J=\min(J_0,.06\cdot.35g)$.
Use either of the following closed domains.

| $a$ | $m_A\le k$ a.e. | $m_B\le l$ a.e. |
|---|---:|---:|
| $[.42,.45]$ | .10 | .10 |
| $[.43,.44]$ | .015 | .225 |

Let $d_f$ be the whole-space mass of dead originals when crossing
hole $f$ is filled. The integral over fills uses their actual event
mass $df$. For every suffix,
$$
 \boxed{q\le F(a)-D^2/2-zJ-.003\int_{\rm fills} d_f\,df.}      \tag{1}
$$
In particular $D>0$ gives **CLOSED-ALL**. When $m=0$ a.e. on
$(2/5,1]$, there is an additional exact conclusion
$$
 \boxed{V_W=F(a)-D^2/2-\frac{zb^2}{2}\int_0^1 u^2m(u)\,du.}  \tag{2}
$$
Every optimizing order then fills the entire crossing rectangle before
either internal clock starts, modulo null sets. For every joint
minimizer of the death-rank problem its internal Hall deficiency is zero.

This allows arbitrary overlapping, irregular holes. For example at
$a=\alpha_*$ a single deleted rectangle of relative dimensions
$.225$ on $A$ and $.015$ on $B$ satisfies the second line. Its
exact profile loss $zJ$ is $zb^2\cdot .225\cdot .015^3/6$. Its
column omission degree exceeds the symmetric ten percent restriction.
The conclusion also applies if several column groups have different
positive omission degrees and their affected rows overlap, provided
the caps and total column support still hold.

## 2. Chronological comparison

Use the common history conventions of
[CONTACT §1](../contacts/CONTACT.md). Conditional pair kernels at a
marked limit retain the nested installed supports. An original
surviving past a time and two installed witnessing legs have zero
joint triangle density, by the marked triple constraint and conditional
independence. Thus every incident live edge forces absence of all its
current witnessing neighbors on the other leg, a.e. No reordering of
the holes, their endpoints or live originals is used in the bound.

In relative side units use radii $x,y$ for installed internal pair
masses $a^2x^2/2,b^2y^2/2$, $U=1-x$, $V=1-y$, $P=UV$ and
$dT=a^2x\,dx+b^2y\,dy$. Normalize live originals $\ell$, unfilled
holes $M$ and dead originals $W_d=1-\kappa-\ell$ in cross units
(divide by $z$). In particular $d_f=zW_d$ at a fill. Then
$$
 q\le F(a)-D^2/2+z\left[\int (\ell-P)\,dT-I-z\int W_d\,d(-M)\right].
                                                              \tag{3}
$$
The prefix and the provisional full credit $h$ at every fill give
$h^2/2+hD=z^2/2-D^2/2$. Here $I=(F(a)-z^2/2)/z-\int P\,dT$
is the sum of the split costs
$H_a(x)\,dy+H_b(y)\,dx$, where
$H_a(x)=a^2x(3/4-x)_+^2/3$, and the inversion costs in
[CONTACT (3)](../contacts/CONTACT.md). In particular an $x$ rank
preceding a $y$ rank, both below $3/4$, costs the fixed gap
$g=3(b^2-a^2)/16$ per unit product area.

### Existing budget used, before the cubic reservation

We use the rate allocation in
[Directional contact caps](../refinement/asymmetric_caps.md)
through its section on continuous paths, stopping **before** its final
cubic argument. Here are the exact parts required.

* Nonnegative directional prices $f_x,f_y$ charge $M$ per unit $dT$,
  plus split and inversion costs from $I$. Their integrated payments
  cover the excess $\int(\ell-P)\,dT$. Each split charge is local to
  its increment. No inversion with both coordinates below $3/4$ is
  used. The reserved rectangles against a lagging clock all have a
  coordinate above $3/4$, even when the other clock started early.
* Before any fill, integrating these directional prices along the
  path to that fill costs at most $\gamma z W_d$, with $\gamma=.984093$
  on the first domain and $.969592$ on the second. Thus an unfilled
  pair pays at most this amount until its own fill. This interpretation
  follows by integrating the rate times $M$ in either order.
* Put $X_0=.06$, $Y_0=.40$. On $x\le X_0,y\le Y_0$ one has
  $f_x\ge1$ and, for $y\le v_0$, also $f_y\ge1$.
  Use $(v_0,v_1)=(.12,.1271)$ in the first domain and
  $(.02,.029)$ in the second. Boundary prices on a face may use the
  cell on the inside, with the adjacent maximum for the potential.

For clarity on the extension beyond ten percent, the unreserved
rate proof uses $0<k,l<1/2$, the strip tests, the two reserve tests
and the certified potential comparison. None of its pre-cubic
estimates requires $k,l\le.10$. In particular the strong-degree
count uses threshold $l$ on rows, the live cap is $k$, and the
[trim bound](../../e6-chain/tail/README.md) holds through cap $<1$.
The proof of the interpolated strip estimate rescales to the
active set, where it already permits any normalized missing
degree through one. For lagging ranks the reserve test requires
a nonnegative priority difference, an integrated price exceeding the
lag cost and the indicated zero strip test throughout the reserved
cells. All three are checked anew. The final small-$\kappa$ cubic
reservation and its numerical hypotheses play no role here.

Run [holes7.py](holes7.py) to reproduce these bounds. It imports
the scalar trim, strip, reserve and directional price formulas of
[asymmetric.py](../refinement/asymmetric.py). In the same $1/200$
units, the additional reserve triples for $A,B$ are respectively
$(196,120,176)$ and $(154,43,150)$. The checker regenerates both
price arrays with fees rounded up in millionths and square roots
in subtractions rounded down. It bounds the potential by dynamic
programming on vertices in $(x^2,y^2)$, with each incoming edge
requiring the larger adjacent directional price times its clock
length. Bilinear interpolation bounds the integral along every
monotone path since either directional derivative interpolates two
edge slopes. It uses the upper corner for the cost and lower
bounds on $zW_d$ throughout the cell as in the cited proof.
In the initial cell both fees are at most two, so the cost is
at most $(a^2+b^2)Z^2$ for $Z=\max(x,y)\le1/200$, compared to
$z(1-2\max(k,l))Z$. This includes $Z=0$. Simultaneous increments
and intervals lying on a face are included. See the
[exact receipts](certificates/holes7.log).

### Replacing the early part of the path

Stop at the first $y=Y_0$ and denote the other radius there by $x_*$.
First suppose $x_*\ge X_0$. All $x$ ranks through $X_0$ precede all
$y$ ranks in $[Y_0,3/4]$. Their unused inversion area alone pays $gX_0(3/4-Y_0)\ge J$.
Keep the pre-cubic price allocation unchanged. The fraction
$1-\gamma$ of each fill debit still available exceeds $.003$.

Now suppose $x_*\le X_0$. Replace the payments before the stop.
Write the actual active row and column fractions as $x+t,y+s$,
with $0\le t\le U,0\le s\le V$ from internal pair capacity.
Every active row has live fraction at most $k$, since any internal
neighbor must miss all its live columns. The transpose holds with
$l$. Let $L_B$ be the live mass on active columns in cross units.
Inside the inactive rectangle the **original** omissions have
mass at least $G(y)-ls-k(x+t)$. Indeed removing $y+s$ columns
leaves at least $G(y+s)\ge G(y)-ls$, and removing the active rows
costs at most $k(x+t)$. Summing the inactive rectangle and two
active strips gives
$$
 \ell-P+G(y)\le 2kx-(V-s-2k)t-(U-l)s+L_B.                     \tag{4}
$$
If $s>V-2k$, the bound $\ell\le V-s+l(y+s)$ and
$G(y)\le lV$ give $\ell-P+G(y)\le xV+l-(1-l)s<0$.
Here $X_0+l<(1-l)(1-Y_0-2k)$. Otherwise discard the nonpositive
$t$ term. For all $y$, the active strip bound
$L_B\le2ls+M$ follows from [CONTACT (6)](../contacts/CONTACT.md)
on columns. Indeed the internal nonincidences times live degree
cost at most $l((y+s)^2-y^2)$, while the internal incidences
times live degree cost at most $(y+s)M$, before dividing by
$y+s$. We have $U\ge3l$. For $y\ge v_1$ the strong-degree
bound instead gives
$$
 L_B\le l\frac{y+k}{y-k}s\le (U-l)s,
$$
since $(1-X_0)(v_1-k)\ge 2lv_1$. To see the first inequality,
if $w$ columns in relative mass have internal degree $>k$, they
have no lives and $y^2\le w^2+(k+\min(w,k))(y+s-w)$.
For $w<y$ use $(k+\min(w,k))/(y+w)\le2k/(y+k)$ and solve for
$y+s-w$. For $w\ge y$ use $y+s-w\le s$.

Consequently the whole early path satisfies
$$
 \ell-P\le -G(y)+2kx+ M\,1_{y<v_1}.                            \tag{5}
$$
The vertical integral of $G(y)$ earns $J_0\ge J$. Drop its
nonnegative horizontal integral. The vertical cost $2kxb^2 y$
is paid by $H_a(x)$, since $2kb^2Y_0\le a^2(3/4-X_0)^2/3$.
The horizontal cost $2ka^2x^2$ is paid by the unused inversions
of this $x$ rank against $[Y_0,3/4]$ on the other side, since
$2ka^2 X_0^2\le g(3/4-Y_0)$. Both tests use closed endpoints.

The replacement charges at most the old directional prices except
possibly on vertical increments $v_0<y<v_1$. For a hole still
unfilled on any of this interval, the additional cost is at most
$b^2(v_1^2-v_0^2)/2$, and at its actual fill $W_d\ge(1-2l)v_0$
from the active column fraction. Thus per hole the total charge is
at most
$$
 \left[\gamma+\frac{b^2(v_1^2-v_0^2)}{2z(1-2l)v_0}\right]zW_d
 \le .997zW_d.
$$
All inequalities with numerical endpoints are verified by
[holes7.py](holes7.py). We made a replacement on the early
segment, so no split cost on that segment pays a second charge.
The old tail charges, including reserved rectangles, still fit.
Using Tonelli over the actual fills in (3) proves (1).

These arguments use absolutely continuous fill and internal
clocks and their monotone square roots as in CONTACT. For finite
sequences converging to a marked limit with this cut, the same
limiting upper follows by retaining cut labels along with the
order in the [marked reduction](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
Finite self-pair corrections vanish. No finite graph is asserted
to realize an exact integral profile or exact optimum.

## 3. Equality and the signed Hall target

If $m$ is supported on $[0,Y_0]$, then
$J_0\le b^2\min(lY_0^3/6,kY_0^2/2)<gX_0(3/4-Y_0)$, so $J=J_0$.
Fill all holes first. Then run the full optimal split order from
[CONTACT (3)](../contacts/CONTACT.md), activating columns in
decreasing original missing degree. The pooled priority on $B$
is higher, so all columns through rank $Y_0$ activate before
any row. A new original counted in the complete split at column
rank $u\le Y_0$ would survive $b^2u^2/2$ internal time units.
Indeed internal insertions grow nested cliques on each side, and
after filling there is a complete opposite side to witness its death
at first endpoint activation. The old originals have identical
internal lifetimes in the two histories. The omitted credits sum to
$zJ_0$ by rearrangement, with the prefix and fills already costing
$D^2/2$. Splitting ties by private keys and sampling the order
realizes the limiting comparison. This proves (2). At equality
$\int d_f=0$ by (1) and
$d_f\ge z\max((1-2k)x,(1-2l)y)$ at each fill. This forces fill-first
up to null sets. The case $D=0$ is automatic.

For binary prefixes, use the notation of
[Round VI §§1–4](../round-6/DEATH_RANK_DUAL.md). For every feasible
rank and price pair $r,p$ define the guaranteed score
$Q(r,p)=h^2/2+hS-\int_E p$, $S=1/2-h$. Sorting by $p$ gives
rate at least $h-p_e$ at each event, including every fill. Thus
$p_f\ge d_f$ and $q_{\rm sorted}-Q(r,p)\ge\int_{\rm fills}(p_f-d_f)$.
It follows from (1) that
$$
 Q(r,p)\le F(a)-D^2/2-zJ-.003\int_{\rm fills}p_f\,df.           \tag{6}
$$
In the exact domain (2), every joint minimizing pair has
$p_f=0$ a.e. Every internal pair incident to a row $i$ then
requires price at least $T_i$ by the triple constraints against
all original spokes at $i$, since the other crossing leg is free.
Likewise on columns. The endpoint cap price on internal pairs with
free fills is feasible. Hence $K(r)=\int_{\rm internal} t_e$ and
$\delta(r)=0$. For every optimizing rank the price minimum is
attained by the compact fractional cover and its threshold rounding
in Round VI §4. Thus for $D>0$ the strict target
$$
 \delta(r)<D^2/2+H_r+L_r+B_*-F(a)                              \tag{7}
$$
holds at all such ranks. More quantitatively, in the same exact
domain an $\varepsilon$-optimal rank-price pair satisfies
$\int_{\rm fills}p_f\,df\le\varepsilon/.003$.
The all-rank version of (7) fails, even there, as shown
[below](#5-the-bare-hall-test-fails-at-near-minimizers).

## 4. Rectangle tests without degree caps

Take any proper binary split with $0<a\le b$ and $h>0$. Write
$F$ for the set of holes, $I$ for internal pairs and $S=|I|+D$.
An empty rectangle is a product of two positive-measure sets
$U\subseteq A,V\subseteq B$ with $U\times V\subseteq F$ a.e.
The following tests hold on arbitrary common pullbacks. Indeed the
positive supports of the conditional expectations of two lifted
indicators give an empty rectangle downstairs, with each side at
least as large. Positive intersection with any lifted fixed set of
holes also descends.

### A test at all ranks

Let $P$ be the essential union of all empty rectangles. One can
take a countable union realizing the supremal measure over countable
unions. Let $\lambda_A$ be the essential supremum of column
degrees **in $P$** in whole-space units, and $\lambda_B$ the
transpose. At every rank
$$
  \delta(r)\le |\mathcal I|\le h(a\lambda_A+b\lambda_B).        \tag{8}
$$
Indeed at a row $x$ with $T_x>u$, the original columns of ranks
above $u$ have positive mass. Their product with the rows $i$
for which $a_{xi}<u$ (the compulsory floor) is empty of originals,
by the common-neighbor definition. Its row projection therefore has
mass at most $\lambda_A$, even if the projection is null. This
holds for almost every $(x,u)$ by Fubini. Orient each internal
slot toward an endpoint with $T_x>u$ and integrate, adding the
transposed contribution. This proves (8), and (7) follows at
every rank if the right side of (8) is less than
$D^2/2+B_*-F(a)$.

For an explicit example with both missing-degree caps above
$75\%$, use $(a,b)=(.43,.57)$, small sets $X\subset A$,
$Y\subset B$ each of mass $.01$, and uniform circle coordinates
on each of the four pieces. On $X\times (B\setminus Y)$ and
$(A\setminus X)\times Y$ omit precisely the pairs whose coordinate
sum modulo one lies in a closed nowhere dense set of measure $.8$.
Such a set results by the fat Cantor construction, removing open
middle intervals of total length $.2/2^j$ at stage $j\ge1$ spread
equally over the current intervals. A positive product inside
either omitted region would give a convolution of two positive-mass
indicator functions supported there in the sum coordinate. This
convolution is continuous by translation continuity in $L^2$,
nonnegative and positive on some open interval, impossible for the
given closed set. Now also omit one rectangle with both dimensions
$10^{-5}$ inside $(A\setminus X)\times(B\setminus Y)$. Projecting
an empty rectangle to each of the four blocks shows that its mass
is supported on this last rectangle. Thus $\lambda_A=\lambda_B=10^{-5}$,
$D=.8\cdot.01\cdot.98+10^{-10}$ and (8) is strictly smaller
than $D^2/2$. No aspect loss is needed.

### Two thresholds for promotion of a subset

Take a measurable $H\subseteq F$ of mass $m_0$. Suppose every
empty rectangle meeting $H$ in positive mass has
$|U|\le\alpha$ **or** $|V|\le\beta$. Put
$$
  u=\min(|I|,a\alpha+b\beta),\qquad
  w=\min(h,a\beta+b\alpha).
$$
Every feasible $r,p$ satisfies
$$
 Q(r,p)\le V_{W\cup H}-m_0^2/2-\int_H p
      +hu+(S-m_0-u)w.                                        \tag{9}
$$
For a row center $x$, set
$K_x(t)=\{i\in A:p_{xi}<t\}$ and
$J_x(t)=\{j\in B:xj\in W,\ r_{xj}>t\}$. For rational $t$
their product is an empty rectangle when both have positive
mass. This uses the triple constraints with the third leg
original. Mark an internal contact $xi$ at $x$ if
$|\{k\in A:p_{xk}\le p_{xi}\}|\le\alpha$, and mark an original
$xj$ there if $|\{j'\in B:xj'\in W,\ r_{xj'}\ge r_{xj}\}|\le\beta$.
These marks have masses at most $\alpha,\beta$ at each row, including
ties. Whenever $ij\in H$ and $p_{xi}<r_{xj}$, choose a rational
$t$ strictly between. Except on a null set of triples, the product
meets $H$ in positive mass by Fubini and countability, so one of
the two marks applies. Do the same at columns with thresholds
interchanged. Take unions of the marks, of actual masses
$u'\le u$ on internal pairs and $w'\le w$ on originals.

To verify (9), promote $H$ to originals, keeping the proper split.
Rank $H$ and marked originals first on $[0,m_0+w']$ using any
uniform ranking. For the remaining originals replace a rank $v$ by
$$
 R(v)=m_0+w'+|\{g\in W\text{ unmarked}:r_g\le v\}|.
$$
The resulting ranks are uniform by atomlessness. Price each
remaining event at $R(p_e)$, except marked internal events at
$h+m_0$. The new triple constraints hold for the first block by
triangle-freeness and the minimum event price. They hold for
later originals by monotonicity, since a promoted leg that formerly
enforced a deadline alone forces a mark on the internal event or
the original. Hence at unmarked events the old guaranteed credit
drops by at most $w'$, at marked events by at most $h$. The prefix
gain is $hm_0+m_0^2/2$, while the removed fill credits are
$hm_0-\int_H p$. This proves (9) since
$hu'+(S-m_0-u')w'$ is increasing in both actual masses in this range.

For $H=F$, $V_{W\cup H}=F(a)$. Taking $\alpha=\beta=D^2/2$
gives $V_W\le F(a)-D^2/4$ whenever the rectangle test holds,
since $h+|I|\le1/2$. This yields a robust test without either
degree cap. For example, for fixed thresholds strictly smaller
than $D^2/2$, positivity of
$\inf_{|U|\ge\alpha,|V|\ge\beta}\int_{U\times V}W$
is open under labelled cut-norm perturbations preserving the split.
The pure circle-sum example before adding the small rectangle satisfies
it for all positive thresholds. Otherwise weak-star limits of the two
indicator functions along a minimizing sequence have positive integrals
and give zero cross integral, by approximation of $W$ in $L^1$ by
finite sums of product functions. Their positive supports would give
an empty rectangle. In particular sufficiently fine binary step
approximations of this example also meet the test.

## 5. The bare Hall test fails at near-minimizers

There is a reason to impose optimality on the rank in (7).
Here is a family with a positive violation even though (2) holds,
the split is optimal and the trial cost is within $100s^3$ of optimal.

Here $s$ denotes a row mass, unrelated to prescribed edit.
Take $a=\alpha_*\in(.432,.433)$, $0<s\le.01$,
$v=s^2/10$, $e=s^6$. Delete disjoint rectangles
$X\times Y$ and $Z\times Y'$ with $X,Z\subset A$ disjoint of
mass $s$ each and $Y,Y'\subset B$ disjoint of mass $e$ each.
Thus $D=2s^7$ and both caps and the column support bound of (2)
hold.

Follow the complete optimal vertex activation path until the
remaining $A$ mass is $4s$. The remaining $B$ mass $m'$ satisfies
$$
 m'(b-m')=4s(a-4s),\qquad m'\le b/4,
$$
by merging the two strictly decreasing terminal priorities from
[CONTACT (3)](../contacts/CONTACT.md). In fact $4s<a/4$,
so both ranks are beyond their initial pools. Hence $2s<m'<5s$.
Keep $X,Z$ and a set $C$ of mass $2s$ on $A$. On $B$ keep
$Y,Y'$ and another set $R$ of mass $v$ among those $m'$ vertices.
Continue activating only $B$ until precisely $Y,Y',R$ remain there.

Rank original edges touching any activated vertex by the position of
their first activated endpoint. Next rank $(X\cup Z)\times R$ in any
continuous order, then $C\times R$ by column coordinate on $R$.
Finally rank all remaining originals, those to $Y,Y'$ from the
remaining $A$, in any continuous order. Convert the concatenation
to $r$ by cumulative original mass. The ranking is measurable and
uniform. Every activated vertex has essential last rank $T$ equal
to its activation rank because it sees positive remaining opposite
mass. Columns in $R$ have their last rank at their column position
in the $C\times R$ block. All of $X,Z,C$ have last rank at least
the start of the final block because each has positive original
mass there. A private tie rule for $T$ therefore preserves the
order through the retirement of $R$ up to null ties.

Every internal pair $XZ$ has only already activated columns and
$R$ as common neighbors. Its floor is at most the start of
$C\times R$ and its cap at least the end. Taking those slots and
subtracting even the entire possible hole capacity gives
$$
 \delta(r)\ge s^2(2sv)-Dh.
$$
To bound $H_r+L_r$, the first-endpoint comparison on activated
originals and on $C\times R$ is exact. For each such original
its first endpoint has $T=r_g$, with a null tie class, so
$1_{m_i<n_g}=1_{t_i<r_g}$ a.e. on internal events $i$.
For $(X\cup Z)\times R$, the difference is bounded per original
by $bv$. Only internal $B$ pairs involving $R$ can be newly
credited between the trial original rank and its first endpoint.
Internal $A$ pairs already before the endpoint involve activated
vertices only. All remaining originals and holes lie over $Y,Y'$,
so their total comparison cost is at most $2ae\cdot(1/2)$.
Thus
$$
 \delta(r)-H_r-L_r-D^2/2
 \ge 2s^3v-Dh-2bsv^2-ae-D^2/2>.17s^5.
$$
This violates (7), with $B_*-F(a)=0$. On the other hand $Q^+_r$
agrees with the optimal full path up to residual masses $4s,m'$.
Its possible shortfall is at most the complete optimum's subsequent
credit. This is bounded by the residual rectangle mass $4s\cdot5s$
times the remaining internal event mass, which is at most
$(a\cdot4s+b\cdot5s)$. In particular the ranking tends to optimality.
Indeed the tail costs at most $100s^3$ and
[Round VI (6)](../round-6/DEATH_RANK_DUAL.md) gives
$h^2/2+hS-K(r)>Q^+_r$ by the strict violation above. By (2)
the optimum is at most $F(a)$, hence
$0\le K(r)-\inf K\le100s^3$. The example concerns trial ranks,
without asserting that the displayed ranks arise as actual death
times. The obstruction is to extending the sufficient test from
joint optimizers to every rank, even with vanishing additive
suboptimality across prefixes.

## 6. Remaining problem

The cap certificate gives a signed reserve against late fills for
all column profiles in its domain. Exact saturation here uses small
column support. For broader profiles the order optimizing the full
split can lose extra credit after the first row starts. For large
empty rectangles and unbounded omission degrees the two-threshold
estimate may also exceed the available structural gain. It remains
open here to bound the actual deficiency at a minimizing rank on
such arbitrary proper splits. A natural intermediate test is to
charge a block of late column ranks jointly with the first row pool,
preserving the measured cost of the fills in (6).
