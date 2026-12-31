# H28. Death times and reconstruction at every cut of an extremal history

**PARTIAL.** The global zero-defect implication remains open. The results
below constrain all times of one extremal history. In particular there
are no atoms and no constant intervals of its aggregate survival curve.
At almost every suffix pair its time equals a specific obstruction from
the old original edges. A further test reconstructs the entire already
installed graph while fixing the future. It applies even if the
original graph is nonbipartite.

## Setup and scope

By the [marked reduction](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
every prefix attaining the unrestricted designated optimum $C$ is binary
up to equivalence and admits an attaining deterministic symmetric order,
on an atomless extension if necessary. Use such a presentation. The
window comparisons in §1 apply more generally to a fixed **binary**
prefix with its own optimal deterministic suffix. No assertion is made
that every attaining decoration is deterministic.

Pair masses below are unordered, using $dx\,dy/2$ for symmetric
relations. Write $W$ for the original relation of mass $h$, and use
the **suffix mass clock** $0\le z\le S=1/2-h$. Set $b_{xy}=0$ on
originals and use birth rank in suffix units elsewhere. Thus the
original ordered clock rank off $W$ is $2(h+b_{xy})$. Let
$$
 D_{xy}=\mathop{\rm ess\,inf}_{w}\max(b_{xw},b_{yw})
 \quad (xy\in W),\qquad
 d(z)=\int_W 1_{\{D\le z\}}\,\frac{dx\,dy}{2},\qquad
 \ell(z)=h-d(z).
$$
Here $d$ is cumulative original death mass, not vertex degree. In this
clock the score is $h^2/2+\int_0^S\ell(z)\,dz$. Death tags are maximal.
The triple inequalities give $D_{xy}\le\max(b_{xw},b_{yw})$ almost
everywhere on the indicated triples, including when both other pairs
are suffix events. In particular no triangle of the graph installed
at $z$ uses an original with $D>z$, modulo null triples.

All modifications below are admissible by the following convention.
Use fresh independent uniform coordinates on each vertex. For each
comparison choose a **single** modified order and a single graph on
this extension. Sort consecutive blocks by the indicated priorities and
rerank by their marginal distribution. A continuous private priority
such as the sum of two fresh coordinates resolves ties if needed.
One can equivalently sample a finite vertex set and sort all its pairs
by this rule. The null forbidden triangles remain absent almost surely
by Fubini, including potential witnesses at either event endpoint.
A promised survival up to an independent disjoint event is tested by
these same inequalities on the sample. Atomlessness of the event rank
removes boundary ties in comparisons between disjoint pairs. The
normalized expected disjoint counts converge to their integrals by
the four-label normalization, and concentrate by counting overlapping
tuples. Thus the constructed lower scores are valid in the asymptotic
problem. No finite optimizer or freedom to replace endpoint sets at
intermediate times is required.

## 1. A regularity theorem for the death curve

**Window inequality.** For $r\ge0$, $v>0$, $r+v\le S$, put
$H(s)=d(r+s)-d(r-)$, with $d(0-)=0$. At an optimal order for the given
prefix,
$$
 \int_0^v H(s)\,ds\ \le\ \tfrac56 v H(v).                   \tag{1}
$$
In particular $d$ is continuous. For $0<w\le v/2$,
$$
 H(w)\le \tfrac53(2w/v)^{1/5}H(v).                         \tag{2}
$$

To prove (1), reorder only the events of $(r,r+v]$ by increasing
maximum of the two private vertex uniforms. Before and after this
window the installed graphs are unchanged. Originals with $D>r+v$
keep all their window credits. Consider those with $D\in[r,r+v]$.
Almost every such original has no witness in the graph just before
this window. Indeed two witness births strictly below $r$ would force
$D<r$, any suffix birth exactly $r$ is null, and at $r=0$ the initial
graph is triangle-free. For a disjoint window event of priority $p$,
if both endpoints of the original have private uniforms larger than
$p$, neither endpoint has received a window insertion yet. Thus the
original survives. The conditional event priority has density $2p$,
independent of these endpoint colors and of all the old data. The
guaranteed fraction is $\int_0^1 2p(1-p)^2\,dp=1/6$.
Consequently the old subtotal $vH(v)-\int_0^v H$ on these originals
must be at least $vH(v)/6$. This proves (1).

Taking $v\downarrow0$ at any fixed $r<S$ shows $d(r)=d(r-)$ by
right continuity. At $S$, almost every pair of witness births is
strictly below $S$ by Fubini, so there is no terminal death atom.
For $G(v)=\int_0^v H(s)\,ds$, (1) gives $vG'(v)\ge6G(v)/5$ almost
everywhere. Hence $G(v)/v^{6/5}$ is nondecreasing on positive lengths.
Use $wH(w)\le G(2w)$ and (1) at $v$ to obtain (2), also when $G$
vanishes. This bound is local from the right up to the terminal time.

**Adjacent windows.** For consecutive windows of positive lengths
$\alpha,\beta$ and death increments $\Delta_A,\Delta_B$,
$$
 (\beta/16-\alpha)\Delta_A\ \le\ (\alpha+\beta)\Delta_B .  \tag{3}
$$
Give every vertex an independent fair color. Move the second-window
events with both endpoints red to the start of the first window,
preserving the orders within that selection and within its complement.
A disjoint original due to die in the first window earns the selected
events if its endpoints are blue. It previously earned none of the
second window. This gives gain at least $\beta\Delta_A/16$. Its possible
loss on first-window events costs at most $\alpha\Delta_A$ in total.
All originals dying in the second window cost at most
$(\alpha+\beta)\Delta_B$. Survivors through both windows stay safe,
and earlier deaths need no credit. This proves (3) directly, with no
charge from (1). In particular $\beta=32\alpha$ gives
$\Delta_B\ge\Delta_A/33$. Any positive-length plateau forces a plateau
back to zero, by successively extending to its left by at most
$\beta/32$ while using a fixed length $\beta$ of the plateau on the
right. A fixed prefix can have an initial interval of free fills.
The next result excludes that possibility at a global maximum.

**Localized form.** This comparison can keep the actual vertex
distributions of the two losses. Choose any measurable coloring
probability $p(x)\in[0,1]$, made independent conditional on the old
types. Write $b_R$ for the unordered mass of second-window events
weighted by $p(x)p(y)$, and $a_0,b_0$ for the unordered masses of
originals dying in the respective windows, weighted by
$(1-p(x))(1-p(y))$. Then
$$
 b_R a_0\le
 \alpha(\Delta_A-a_0)+(\alpha+\beta-b_R)(\Delta_B-b_0).     \tag{3a}
$$
Indeed the selected events can only have fewer earlier events after
the advance and therefore keep every old success at those events.
Unselected events can lose credit only on originals with at least
one red endpoint. A first-window death can lose only during the first
window. A second-window death can lose over the two windows outside
the selection. These product bounds use independent disjoint pairs,
without assuming that colors of incident endpoints are independent
of their own degrees or histories. For $p=1/2$ and $\beta=32\alpha$
this strengthens the conclusion to $\Delta_B\ge\Delta_A/15$.
Indicator choices test the incidence of losses against a specified
support of advanced pairs.

## 2. Reconstructing the installed pairs at a cut

**Residual inequality.** At a global maximum, for every $0<z\le S$ set
$d=d(z)$, $m=d+z$ and let $F_z$ consist of the dead originals and all
suffix pairs installed by $z$. Then
$$
 R(z):=d^2/2+dz-\int_0^z d(s)\,ds\ \ge\ 4C m^2.           \tag{4}
$$
In particular, throughout the suffix
$$
 d(z)\ge \frac{8C}{1-8C}\,z > .538031726673\,z
 \qquad (z>0).                                           \tag{5}
$$
Together (1), (3), (5) imply that $\ell$ is continuous and strictly
decreasing on $[0,S]$.

**Proof.** Let $L$ be the remaining live original relation of mass
$l=h-d$. In the installed graph $J=L\cup F_z$ no triangle involves
any edge of $L$, up to a null set. This is stronger than absence of
triangles in $L$ alone. The prefix and first $z$ of suffix have subtotal
$$
 h^2/2+hz-\int_0^z d(s)\,ds
 = l^2/2+l m+R(z).
$$
One may therefore keep $L$ original, choose **any** triangle-free
designated subrelation of $F_z$, complete just the remaining pairs of
$F_z$ in any order, and resume the old future. Every past credit on
$L$ counted by $l^2/2+l m$ is retained in that subtotal. For the
$lm$ term, two original pairs earn one comparison, and $L$ survives
all installed suffix pairs. Future credits on $L$ remain unchanged
because the installed set is exactly $J$ again. Old originals outside
$L$ had no future credits. Triangles destroying a new designated pair
before that cut must lie entirely in $F_z$. These statements check
simultaneously both the new prefix and the chronology through the cut.

On an independent copy of the vertex space run an unrestricted attaining
history and keep its order and designation only on pairs in $F_z$.
This uses independent vertex labels for the copy, shared consistently
by all incident edges. Restriction can only remove witnesses within
$F_z$. Every successful disjoint comparison in the copy survives when
both pairs are kept, an event of probability $(2m)^2$ independent of
the copy comparison. This yields the lower competitor $4Cm^2$ and
proves (4). The unknown optimum can be replaced by $B_-$ throughout
the lower test via the explicit biclique construction. At $z=S$ the
reconstruction just recovers the input maximum. The content is the
whole family of earlier inequalities, independent of any supposition
that $C=B_*$.

Let $a=\inf_{z>0}d(z)/z$. Divide (4) by $z^2$, use
$\int_0^z d(s)\,ds\ge a z^2/2$, and take a sequence approaching
the infimum. This gives $a(a+1)/2\ge4C(1+a)^2$.
The trivial upper $C\le h^2/2+h(1/2-h)\le3/32$ follows from
$h\le1/4$ and bounds the denominator away from zero. Hence (5)
follows using $C\ge B_-$. It forbids the initial plateau in §1.

### A test using the actual incidence of the dead edges

Take any cut of $F_z$, with crossing mass $X$, internal masses $Y,Z$,
so $m=X+Y+Z$. Then also
$$
 R(z)\ \ge\ X^2/2+\frac{283}{1536}X(Y+Z).                \tag{6}
$$
Use the same reconstruction, designating the crossing pairs. Give
the vertices of each side independent private ranks uniform on
$[0,1]$. Within each side use increasing maximum rank of the two
endpoints, interleaved by a balanced complete-biclique optimal schedule
in the two relative radii $u,v$. At a current event, a disjoint
crossing pair survives whenever both its endpoints are still untouched.
The success fraction is at least $(1-u)(1-v)$, conditional on the old
labels and on the event ranks. Hence the suffix lower bound is
$$
 X\int (1-u)(1-v)(2Y u\,du+2Z v\,dv).
$$
Here the radii of event endpoints have maximum density $2u$ or $2v$
regardless of the underlying internal masks. Empty internal sides can
use the same formal schedule with zero events. Average the schedules
with the two clock roles interchanged. Each side then has the same
integral coefficient, exactly
$16(F(1/2)-1/32)=283/1536$ by the
[balanced profile](../../BIPARTITE_OPTIMUM.md) and
[endpoint value](../../effective-local-radius/SPLIT_CURVATURE.md).
Indeed in the complete balanced model $X=Y+Z=1/4$ and both endpoints
untouched is the exact survival criterion. Equivalently take a sequence
of interleavings approaching its supremum. At least one of the two
schedules realizes the averaged lower bound in the limit. This proves
(6) for the chosen cut. Equations (4) and (6) are alternative competitors,
so take the maximum, never the sum.

For a bipartite original prefix take its actual split and let $u$
now denote the mass of cross holes filled by $z$. In (6) we then have
$X=d(z)+u$, $Y+Z=z-u$. With $\kappa=283/1536$ this gives
$$
 \int_0^z d(s)\,ds
 \le (1-\kappa)d(z)(z-u)-\kappa u(z-u)-u^2/2.            \tag{7}
$$
In particular a specified early fill history can fail (7) even when
the ultimate split and the final graph are feasible. All the deaths
refer to the same history as the fills.

## 3. A local obstruction determines every suffix time

Let $xy$ be a suffix pair and define
$$
 Z_{x|y}=\mathop{\rm ess\,sup}_{w:\ W_{xw}=1,\ b_{yw}<D_{xw}}
 D_{xw},\qquad
 Z_{xy}=\max(Z_{x|y},Z_{y|x}),
$$
using zero for an empty essential range. Measurability follows by
integrating rational superlevel tests. At a global maximum,
$$
 b_{xy}= Z_{xy}\quad\text{for almost every suffix pair}.    \tag{8}
$$
The strict inequality in the support test retains the case of a
simultaneous witness at death without declaring it an obstruction.

The triple condition gives $Z_{xy}\le b_{xy}$. Suppose a positive
mass instead satisfies $Z_{xy}<s<b_{xy}$ for one fixed rational $s$.
We can restrict to a positive-mass selection between disjoint
independent sets. Indeed a countable collection of neighborhoods of
independent random vertices covers almost all vertices of positive
degree almost surely, by Fubini. Each such neighborhood is independent
by triangle-freeness. Add the zero-degree set, disjointify the cover,
and split any same-cell pairs by the countably many dyadic cuts of
an atomless interval.

Advance exactly these selected pairs to just after $s$ and before the
old later events, preserving all other relative order. A triangle
involving an old original can use at most one moved pair, since the
two endpoint classes are independent. If this pair is $xy$ and the
original is $xw$, then either $b_{yw}\ge D_{xw}$ or $D_{xw}\le s$.
Thus no old successful comparison at an unmoved event is lost.
At a moved event every original with $D>s$ still survives by the
same argument, including across the whole advanced block. Consequently
the increase is at least the integral of
$\ell(s)-\ell(b_{xy})>0$ over the moved unordered pairs, contradicting
optimality. This proves (8).

Write $T(x)=\operatorname{ess\,sup}_{w:W_{xw}=1}D_{xw}$ with the same
zero convention. Among the consequences are the following.

* Every suffix pair has $b_{xy}\le\max(T(x),T(y))$ almost everywhere.
  Thus for every cut $z$ the vertices with $T\le z$ induce an installed
  clique up to null sets. This includes inactive vertices with distinct
  past contacts. For $z=0$ it rules out any positive mass of isolates.
* Every nonedge of zero original codegree has a positive-measure
  obstruction through an **earlier suffix** and a still surviving
  original at one endpoint. Indeed the essential supremum is positive,
  and the other witness pair cannot be original on positive mass.
  In particular every missing crossing pair of a proper bipartition
  has such a dependency. A common neighbor is allowed for same-side
  suffix pairs.
* A quantitative isolate test also works without optimality. If the
  prefix has an isolated set of mass $a$, split it into equal halves
  and promote the cross pairs of mass $f=a^2/4$ to originals. The
  new prefix is triangle-free and these pairs can never be in a
  triangle involving an old original. Every old credit at their
  former events is covered by the prefix increment $hf$, and the
  additional prefix term is $f^2/2$. Thus $C-V_W\ge a^4/32$.

**Twin classes.** For a positive-mass class $A$ with a common
original neighborhood modulo null sets, almost every pair in $A^2$
is a nonedge by symmetry and triangle-freeness. More generally if
$N(x)\subseteq N(y)$ modulo null sets then $Z_{x|y}=T(x)$ at almost
every such suffix pair. This follows by Fubini and $D>0$ on almost
all originals, since $b_{yw}=0$ on that neighborhood. For twins (8)
therefore gives exactly
$$
 b_{xy}=\max(T(x),T(y)).
$$
Consequently $T$ has atomless conditional distribution in $A$, since
an atom would give an atom in the birth marginal on a positive
rectangle. The within-class events installed by $z$ are precisely
the clique on $A\cap\{T\le z\}$ modulo null sets. This is forced at
global optimality without assuming block exchangeability of other
events. It applies on an atomless extension of any binary step prefix.
It gives no reduction to a finite number of classes for general
prefixes.

## 4. How this combines with the vertex tests

At a global maximum one can still use arbitrary bounded centered
vertex directions on a common pullback. If $T_4$ is the symmetric
four-linear comparison form in score units, then for any such
directions $f_j$ the weighted polynomial at $1+\sum t_j f_j$ is
bounded by $C$ near zero. This gives zero linear term and the single
positive semidefinite matrix
$(-6T_4(f_i,f_j,1,1))_{ij}$. This includes degree tails, high-degree
sets, uncovered endpoint sets and common-hole sets, with or without
overlaps. For binary histories the
[pair formula](../round-4/ROOT_STATIONARITY.md) now uses
$\ell(Z_{xy})$ on suffix pairs by (8), and $D_{xy}$ in suffix mass
units on originals. In particular for almost every pair, writing
$f_x$ for the original degree and
$R_{xy}=\int W_{xv}(1-W_{yw})1_{\{D_{xv}>b_{yw}\}}\,dv\,dw$,
the normalized pair marginal is
$$
 12C P_{xy}= f_x f_y +W_{xy}(h+D_{xy})
            +(1-W_{xy})\ell(Z_{xy})+R_{xy}+R_{yx}.
$$
One uses the $W$ and $1-W$ terms only on their indicated domains.
The integral kernel $1-P$ must be positive semidefinite, by testing
the centered directions and the constant root marginal. This is a
joint constraint, with no separate charges for correlated directions.
[Optimized deletion](UNIFORM_DELETION.md) controls an additional
finite-amplitude perturbation when the retained cap and loss are known.

### A diagonal bound depending on the last surviving spoke

A sharper local form of the Hessian test now follows from (8). Define
$$
 r_x=1-\frac{f_x^2+\ell(T(x))+2R_{xx}}{12C},\qquad
 R_{xx}=\int W_{xv}(1-W_{xw})1_{\{D_{xv}>b_{xw}\}}\,dv\,dw.
$$
The two other labels $v,w$ are independent. This definition uses
the two incident measures at a genuine root and needs no value of
a pair kernel on its diagonal. Then
$$
 r_x\ge0,\qquad |1-P_{xy}|^2\le r_x r_y                   \tag{9}
$$
almost everywhere. Thus even a small set of high-degree vertices
must satisfy a lower bound on the amount of aggregate death before
its last spokes can disappear, namely
$d(T(x))\ge h+f_x^2+2R_{xx}-12C$ pointwise.

For a proof, take an increasing sequence of finite partitions generating
the standard vertex sigma field. Average $1-P$ on the square of the cell
of $x$. This average is nonnegative. In $12C P$ the degree product
averages to a quantity tending to $f_x^2$. The own-pair term is at least
$\min(\ell(T(u)),\ell(T(v)))$ for endpoints $u,v$ by (8), also on
originals. Its lower bound has cell-square average tending to
$\ell(T(x))$ since the cell means and second moments of that bounded
function converge almost everywhere. For the $R$ terms approximate
the strict region $D>b$ from below by the increasing unions of the
first finitely many rational rectangles $D>q>b$. Each finite union
gives a finite sum of products of bounded vertex functions by
inclusion-exclusion. The cell-square averages tend to their diagonal
values on a common full-measure set, by convergence of conditional
expectations. Increasing the number of rectangles gives a limit
inferior at least $2R_{xx}$, retaining ties on the excluded side.
Thus the limit superior of the diagonal cell average of $1-P$ is
at most $r_x$. Apply positive semidefinite Cauchy–Schwarz between
two cell indicators and take limits using almost-everywhere
convergence of the rectangular averages of $P$. This proves (9).

For instance, call a vertex clean if almost no incident suffix pair
occurs strictly before $T(x)$. For almost every clean nonedge pair
$x,y$ with $T(x)\ge T(y)$, meaning both endpoints are clean, one has
$b_{xy}=T(x)$, $R_{xx}=R_{yy}=R_{yx}=0$. Equation (9) and
$\sqrt{r_x r_y}\le(r_x+r_y)/2$ imply
$$
 2R_{xy}\ \ge\ (f_x-f_y)^2+\ell(T(y))-\ell(T(x)).
$$
Consequently different death horizons on such pairs require a
strictly positive contact contribution at the earlier root before
the later horizon. No cleanliness assumption is made in (9).

These tests do not force equality in the split or contact inequalities.
At a global maximum (4) is tight at the terminal cut but can be strict
at intermediate cuts. A positive mass of one-edge triples does not
supply either a zero-codegree nonedge or a singular Hessian direction.
For example an equal pentagon blow-up has positive defect and every
nonedge has a common neighbor. Thus using (8) solely to forbid
unblocked holes cannot treat all nonbipartite prefixes. What remains
is a contradiction to optimality for positive defect even when all
suffix pairs are blocked as in (8), the window and reconstruction
inequalities hold and the deletion tests have no positive gap.
No fixed-prefix score upper below $B_*$ follows from these variational
conditions alone.

[Scalar checks](deletion5.py) verify constants and polynomial identities
with [receipt](certificates/deletion5.log). The continuous modifications,
Fubini arguments and optimality comparisons are analytical proofs.

## 5. A complete characterization without premature contacts

**Theorem.** Call a suffix pair premature when
$b_{xy}<\max(T(x),T(y))$. If a globally maximizing deterministic order
has zero mass of premature pairs, its prefix is a spanning complete
biclique of smaller side $\alpha_*$. Thus every positive-defect
maximizing prefix must have a positive mass of premature contacts in
every attaining deterministic presentation. The following quantitative
version separates the obstruction into two cases.

Write
$$
 \begin{split}
 R&=\int_{W^c}1_{\{b_{xy}<\max(T(x),T(y))\}}\,dx\,dy/2,\\
 j(x)&=\int (1-W_{xy})[\ell(b_{xy})-\ell(\max(T(x),T(y)))]\,dy .
 \end{split}
$$
Here $R$ is local to this section, distinct from any degree residual.
By (8) the integrand is nonnegative. If
$$
 .365 R+j(x)\ \le\ .000109\quad\text{almost everywhere}, \tag{10}
$$
then a global optimizer is **bipartite**. For any bipartite optimizer
take any proper split $A,B$ with smaller side $a$ and hole mass
$D=|A||B|-h$. Its **internal** advance gain must satisfy
$$
 \begin{split}
 E_{\rm int}
 &:=\int_{A^2\cup B^2}[\ell(b_{xy})-\ell(\max(T(x),T(y)))]\,dx\,dy/2\\
 &\ge B_*-F(a)+\frac{D^2}{2(1-8C)}
          +\int_{\rm holes} z_{\rm int}(\min(s_x,s_y))\,dx\,dy/2.
                                                               \tag{11}
 \end{split}
$$
In this formula the symmetric holes are the missing crossing pairs,
$s_x$ is the vertex quantile of $T(x)$ with ties split by an independent
uniform, and $z_{\rm int}(s)$ is the unordered mass of same-side pairs
with both quantiles at most $s$. In particular $E_{\rm int}=0$ forces
a complete optimal biclique in the bipartite case. The absence of
premature pairs gives both (10) and $E_{\rm int}=0$.

### Proof of the minimum-degree test

The vertex stationarity formula, in suffix mass units, is
$$
 4C=\int W_{xy}(h+D_{xy})\,dy
        +\int (1-W_{xy})\ell(b_{xy})\,dy\quad\text{a.e. in }x.   \tag{12}
$$
Indeed the prefix contributes $h^2/2$, giving derivative $h f_x$,
and at a suffix comparison the root is either on the original or on
the event. The derivative is constant by signed bounded vertex
reweighting, with mean $4C$ by homogeneity. This uses only disjoint
comparisons. We have $D_{xy}\le\min(T(x),T(y))$ on originals by Fubini.

Fix $x$ and let $t=s_x$ and $u=1-t$. Split the vertices at quantile
$t$, calling the first $t$ early. At time $T(x)$ all live originals
are entirely within the remaining mass $u$. Put
$L=\ell(T(x))$, $M=h+T(x)$. Let $L'$ be the **entire original mass induced on the remaining
vertices**, including dead pairs there. For some $p\in[u/2,u]$,
$$
 L\le L'=p(u-p),\qquad M\le t^2/2+p(1-p)+R.                \tag{13}
$$
To check this, the original graph on $u$ is triangle-free, so Mantel
supplies $p$ using the larger root. Every independent set of that
induced original graph has mass at most $p$. For an independent set of
mass $v>u/2$, write $D'$ for the missing mass across it. Each internal
original of the complement requires at least $v$ missing incidence into
the set, so its internal mass is at most $(u-v)D'/v$. Hence
$L'\le v(u-v)$, proving the assertion. Almost every early vertex has
an independent original neighborhood in the remaining original graph.
All originals outside the early square thus cost at most $tp+L'$.
Any installed suffix pair outside that square must be premature,
except for pairs with birth exactly $T(x)$, which for each fixed cut
have zero pair mass. Thus $M\le t^2/2+tp+L'+R$, proving (13) even at
atoms of $T$. A late pair can already be dead. Bounding the installed
mass by counting only surviving late originals would be insufficient.

Write $L(t),M(t)$ for these functions on quantiles. The former
decreases weakly and the latter increases weakly. With
$m=t^2/2+p(1-p)$, (13) gives $M(t)\le m+R$ and
$L(t)\le (1-t)^2/4$. For $t\ge1/2$, $p\le1-t\le1/2$ gives
$M(t)\le 1/2-(1-t)^2/2+R$, and always $M(t)\le1/2$.
In (12) replace the suffix term by $L(\max(s_x,s_y))$ plus the
integrated error $j(x)$. Bound the original term by
$M(\min(s_x,s_y))$. The difference between the original and suffix
rate bounds is nonnegative and nondecreasing in $s_y$, since
$M\ge h\ge L$. Thus for any vertex with $f_x\le f=.365$ one can
assign the original upper rate to the last $f$ quantiles and the
suffix upper rate to the rest. In reverse quantile $v=1-s_y$ this gives
$$
 4C\ \le\ fR+j(x)
 +\int_0^f\min(m,1/2-v^2/2)\,dv
 +\int_f^1\min(L,v^2/4)\,dv .                             \tag{14}
$$
The two integrals sum to at most $.1748$ **uniformly**. Here is
the rational certificate in [root_envelope](deletion5.py). Start
with the whole unit square $(t,p)$ and quarter any unproved
rectangle along both midpoints. On $[l,r]\times[i,j]$ discard only
$i>1-l$ or $2j<1-r$. For $c\ge0$ let $A(c)$ be the maximum of
$p(c-p)$ on $[i,j]$, attained by clamping $c/2$ to this interval.
Use $m_+=\min(1/2,r^2/2+A(1))$, $L_+=A(1-l)$. For any rational
$0\le x'\le f\le y'\le1$ the sum in (14) is bounded by
$$
 m_+x'+(f-x')/2-(f^3-x'^3)/6
 +(y'^3-f^3)/12+L_+(1-y').
$$
This integrates one valid upper branch on each piece. Use the clamped
six-place square-root floors of $1-2m_+$ and $4L_+$ for the two trial
switches. Their accuracy is immaterial for validity. There are 332
certified leaves and 11 strictly exterior leaves at depth at most 8.
Thus (10) would give $4C\le.174909<4B_-$ at any such typical vertex.
The essential minimum degree is at least $.365>4/11$.

Now use the [terminal core theorem](../contacts/CORE.md) at $4/11$.
In a marked sample the degrees exceed $4n/11$ simultaneously with
probability tending to one by conditional concentration and a union
bound. The disjoint credits give a sequence with limiting score $C$
and the prescribed cut limit. There is no deletion on these samples,
so the theorem forces the entire graphs to be bipartite eventually.
Bipartiteness passes on a common extension, for example by retaining
the two colors in the compact sample law. It also holds on the given
order representation after a pullback. No stability of a chosen
peeling procedure is needed. This proves (10)'s consequence.

### Proof of the internal advance requirement

On the same vertex quantiles consider the complete biclique with
that split. Order its internal pairs by increasing maximum quantile.
At each internal event every crossing pair with both quantiles
strictly larger is still alive, since neither endpoint has received
any internal insertion. Their mass dominates $\ell(\max(T(x),T(y)))$
at the corresponding event $xy$ of the old graph, plus the mass
of crossing holes with both quantiles strictly larger. Indeed an
original live strictly after that horizon has both endpoint horizons
strictly larger, even if the horizon distribution has atoms. Integrating
the hole contribution over internal events gives the last term in
(11) by Fubini. This comparator earns at most $F(a)$ by the
[restricted theorem](../../BIPARTITE_OPTIMUM.md).

In the old history crossing fills earn $hD-\int_{\rm holes}d(b)$,
where the integral uses unordered mass. The new prefix increment
is $hD+D^2/2$. The remaining difference on internal events is bounded
by $E_{\rm int}$ as above. Consequently
$$
 C\le F(a)+E_{\rm int}-D^2/2
       -\int_{\rm holes}\!\big[d(b_{xy})+
        z_{\rm int}(\min(s_x,s_y))\big]\,dx\,dy/2.
$$
Since hole events occupy mass $D$ of the uniform suffix clock,
$\int_{\rm holes} d(b)\ge [8C/(1-8C)]D^2/2$ by (5) and moving the
set of event times to the earliest possible interval in this scalar
integral. This proves (11), using $C\ge B_*$. In particular the
perturbation capable of offsetting the loss must occur on internal
pairs. Early fills alone cannot do so. At $D=0$ the restricted
uniqueness theorem forces $a=\alpha_*$ for a global optimizer.

### Remaining obstruction

It would suffice to rule out both a nonbipartite extremizer violating
(10) and a genuinely incomplete bipartite extremizer meeting (11).
An especially useful stronger lemma would prove that every globally
maximizing binary prefix admits an attaining presentation with no
premature contacts. It would directly yield zero defect by this
section. The condition is a restriction on chronology, independently
testable from the birth ranks and last surviving spokes. Neither
stationarity nor the absence of jumps proves it here. The result is
a structural reduction for global maximality and leaves arbitrary
positive-defect histories outside its stated scope.

## 6. A sharp unconditional theorem for orders with vertex horizons

The global assumption in §5 can be removed for the entire clean
class by optimizing a different compact problem. This also works
for fractional triangle-free kernels.

**Theorem.** Suppose an admissible marked history has measurable vertex
horizons $T_x\in[0,S]$ in suffix units satisfying
$$
 D_{xy}\le\min(T_x,T_y)\ \text{on original pairs},\qquad
 b_{xy}\ge\max(T_x,T_y)\ \text{on suffix pairs}.             \tag{15}
$$
Use conditional pair marks and credited deaths here, raising original
tags to at least the end of the prefix. Then the designated score is
at most $B_*$. Equality requires the original graphon to be the
complete biclique of optimal split. For every $\rho>0$ there is a
strict uniform gap below $B_*$ for such histories with prescribed
edit $D_*\ge\rho$. This theorem bounds every history satisfying
(15). An arbitrary order of a given prefix need not satisfy (15).

**An ordered-vertex functional.** Give the vertices a rank $s_x$
uniform on $[0,1]$, with arbitrary dependence on vertex type. Put
$$
 \begin{split}
 Z(t)&=\tfrac12\int(1-W_{xy})1_{\{s_x,s_y\le t\}}\,dx\,dy,\\
 L(t)&=\tfrac12\int W_{xy}1_{\{s_x,s_y>t\}}\,dx\,dy,\\
 Q_{\rm v}(W,s)&=h^2/2+
 \tfrac12\int(1-W_{xy})L(\max(s_x,s_y))\,dx\,dy.
 \end{split}
$$
For (15), use the rank of $T$, splitting atoms by private uniforms.
At a credited disjoint suffix event both original endpoints then
have larger ranks than either event endpoint. Thus $q\le Q_{\rm v}$.
Conversely the functional itself is feasible. Sample originals with
probabilities $W$ and order suffix pairs by maximum endpoint rank.
Credit an original until the suffix clock reaches
$Z(\min(s_x,s_y))$. A triangle containing it needs a suffix pair
incident to at least one of its endpoints, so its completion time
is at least this value. This works also when several suffix births
sharing a vertex tie in the sample. The maximum rank has atomless
pair marginal even after restriction to suffix pairs, so sorting by
its cumulative mass gives a uniform suffix clock. Constant intervals
of $Z$ cost zero event mass. The horizon $Z(s_x)$ witnesses (15)
and the promised credits give $Q_{\rm v}$. Equivalently, at each
disjoint event the original survives if both its endpoints have larger
rank. Complete-biclique optimal clique expansions merging the two sides
admit these ranks by the activation order of the vertices. In the
finite constructions, the internal edges of a new vertex are consecutive
and the rank tie within that block costs at most $O(n^3)$ comparisons
over all blocks. Alternatively the continuous interleavings in the
[restricted optimization](../../BIPARTITE_OPTIMUM.md) directly give
the same lower value.

**Optimization.** Maximize $Q_{\rm v}$ over all such ranked triangle-free
prefixes and write $C_{\rm v}$ for this maximum. To see attainment use
the same compact sample argument as in the
[marked reduction](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md),
keeping only binary originality on pairs and one uniform rank mark on
each vertex. The triangle prohibition, uniform marginal and disjoint
independence are closed. Dissociated exchangeable representation gives
a vertex space with its rank coordinate and conditional pair original
probabilities $W$. The four-label integral is continuous in these laws
because different vertex ranks are independent and ties null. This
also proves compact attainment after a closed prescribed-edit
constraint, by cut continuity as in
[the Round IV audit](../round-4/ZERO_DEFECT_THEOREM.md).

At an **unconstrained** maximum, reweight vertices by
$1+\epsilon g$ for bounded centered $g$ and either sufficiently
small sign. Reranking by the new distribution preserves all strict
comparisons almost surely by absolute continuity. Triangle-freeness
is preserved as well. Differentiating the four-label integral gives,
for almost every root $x$,
$$
 4C_{\rm v}=
 \int W_{xy}[h+Z(\min(s_x,s_y))]\,dy+
 \int(1-W_{xy})L(\max(s_x,s_y))\,dy.                       \tag{16}
$$
Indeed the prefix gives $hf_x$, each original spoke is credited
against mass $Z(\min)$, and each incident suffix event sees $L(\max)$.
The root derivative is constant by the two signs and its mean is
$4C_{\rm v}$. This argument does not require the ranked optimizer
to be an unrestricted maximizing order.

Suppose $C_{\rm v}\ge B_*$. Apply the uniform envelope of (13)–(14)
to (16) with $M(t)=h+Z(t)$, $R=j=0$, and $L=L'$ the induced
tail mass. The proof works with weighted kernels. The original
neighbor support of almost every early point is independent, and a
positive edge weight in the complement of an independent set requires
combined missing incidence at least its mass, by triangle-freeness.
Thus $f_x\le.365$ on positive mass contradicts
$4C_{\rm v}\ge4B_*>.1748$. The same minimum-degree sampling and
terminal-core argument gives a proper split for the optimizer.

For that split use the complete-biclique order with the same vertex
ranks. The prefix increases by $hD+D^2/2$ where $D$ is total missing
cross mass. The lost hole events had credit at most $hD$. Every
internal event sees at least its former live mass, since the tail
crossing relation can only increase. Therefore
$C_{\rm v}\le F(a)-D^2/2\le B_*$. This proves the sharp bound, and
equality requires $D=0,a=\alpha_*$. A history reaching $B_*$ under
(15) therefore induces a maximizer of this ranked problem. Compact
attainment of the ranked maximum on each nonempty closed annulus
$D_*\ge\rho$ gives the claimed uniform strict gap. The use of
stationarity is only at the unconstrained maximum.

**A remaining signed term.** For any globally maximizing deterministic
history use $s$ from §5, allowing premature pairs. There is an exact
decomposition
$$
 C=Q_{\rm v}(W,s)+\tfrac12\int j(x)\,dx
  -\tfrac12\int_{W^c}
    [L(\max(s_x,s_y))-\ell(\max(T(x),T(y)))]\,dx\,dy .
$$
Both displayed correction terms are nonnegative before their signs.
The last term counts the shortfall in live originals relative to the
induced tail at the two endpoint horizons. A positive-defect extremizer
must have a **strictly positive net correction**, since the ranked
problem has the equality classification just proved. There is no
general comparison of these two corrections here. An upper on the
first term alone cannot be subtracted again as a loss. A proof that
one attaining presentation for every maximizing prefix satisfies
(15), or a sufficient signed bound for those presentations, would
finish the zero-defect implication.

## 7. Explicit uniform stability throughout the ranked problem

In fact the separation in §6 is effective. Let $s=D_*(W)$ be the
unordered edit distance to the prescribed optimal split, distinct
from the vertex coordinates $s_x$. Set $\gamma=.148$,
$\theta=.000025$, and
$$
 G(s)=
 \begin{cases}
 \gamma s^2,&0\le s\le\theta/\gamma,\\
 2\theta s-\theta^2/\gamma,&s\ge\theta/\gamma .
 \end{cases}
$$
For every triangle-free ranked prefix,
$$
 \boxed{\quad B_*-Q_{\rm v}(W,s_{\bullet})
          \ \ge\ \min\{.000002,G(s)\}\ \ge\ .000008\,s^2.\quad} \tag{17}
$$
It applies to the score of every history satisfying (15). In particular
the improvement of the actual chronology over the ranked score that
a general positive-defect maximizer would need in §6 is at least
$\min\{.000002,G(s)\}$. This quantifies a necessary correction without
assuming that it has a favorable sign.

**Proof.** Start above $B_*-.000002$, since otherwise the first bound
is immediate. In any current normalized retained space of score $q$
at least this large, the right side of (16) defines a nonnegative
root score $g_x$, even without stationarity. Its integral is $4q$.
Every vertex of degree at most $.365$ has $g_x\le.1748$ by (14)
with $R=j=0$, since (13) used only triangle-freeness and quantiles.
Choose an arbitrary subset of these vertices of relative mass
$$
 e=\min(10^{-6},\ \text{current mass of vertices of degree at most } .365).
$$
If $e=0$ stop. The score of the remaining ranked graph after
renormalization and conditional reranking, denoted by $q'$, satisfies
$$
 q\le (1-e)^4q'+.1748e.
$$
Indeed all four-label terms are nonnegative. Dropping terms touching
the chosen set loses at most its integrated root score, counting each
such term with its actual multiplicity of deleted endpoints. The
conditional rank has no atoms and reranking preserves comparisons.
Consequently
$$
 q'-q\ \ge\ e\frac{(4-6e)q-.1748}{(1-e)^4}\ \ge\ .0001e .
$$
The last inequality uses $q>B_--.000002$. Iterating gives
$\sum_i e_i\le(B_*-q_{\rm initial})/.0001<.02$ by the sharp ranked
upper already proved. Thus the intersection of all retained sets has
mass $c=1-E\ge1-\sum_i e_i>.98$. In an infinite run, the normalized
degrees there converge almost everywhere by dominated convergence
and $e_i\to0$. Any positive mass of limiting degrees strictly below
$.365$ would force a positive lower bound on the mass of eligible
vertices eventually by Fatou, a contradiction. The limiting normalized
score $q_K$ is the limit of the scores by dominated convergence of the
four-label comparison with the original ranks and normalization by
the fourth power of retained mass. For finite or infinite peeling,
$$
 q_K-q_{\rm initial}\ge.0001 E,\qquad
 q_K\ge q_{\rm initial}> B_--.000002>.043725083654649687 .
$$
The [terminal core theorem](../contacts/CORE.md) therefore gives a
proper split of the limiting retained graph by the same marked
sampling argument as in §5. In particular the strict gap above the
finite theorem's asymptotic ceiling absorbs its $1/n$ error. Passage
to the intersection did not require continuity of a peeling map
in cut distance.

Let $a\le1/2$ and $D$ be the normalized retained split and hole mass,
and $x=|a-\alpha_*|$. By the last comparison in §6 and
[split curvature](../../effective-local-radius/SPLIT_CURVATURE.md),
$$
 B_*-q_{\rm initial}
 \ge .0001E+.2116x^2+D^2/2
 \ge .0001E+\gamma(x+D)^2.
$$
The retained cut with all removed vertices placed on the larger side
costs at most $c^2D+E$ in whole-space edit. Adjusting the smaller
side from $ca$ to $\alpha_*$ changes unordered cut pairs by at most
$|ca-\alpha_*|\le x+E$ on an atomless extension. Taking the actual
minimum gives $s\le x+D+2E$. Minimizing
$.0001 E+\gamma(s-2E)_+^2$ over $E\ge0$ yields exactly $G(s)$, with
the two branches agreeing at their common endpoint. Finally
$G(s)/s^2$ is nonincreasing for positive $s$ and $s\le1/2$, proving
the weaker uniform quadratic bound. This proof uses the score increase
on successive nested restrictions only once.

## 8. A stronger global test at the Focus densities

**Corollary.** Let $h\ge.24007$ and suppose a binary deterministic
presentation attains the unrestricted maximum. Using the whole-space
premature pair mass $R$ and the root gains $j(x)$ of §5, suppose
$$
                   .34 R+j(x)\le.009\quad\text{a.e.}       \tag{18}
$$
Then the original graph is bipartite, and (11) applies. Equivalently
every nonbipartite maximizer at these densities violates (18) on a
positive-measure set of vertices. This conclusion uses no assumption
on a proposed split and no homomorphism theorem. It leaves open
whether large advances or the bipartite alternative are realizable
at the optimum.

### A direct envelope calculation

Apply (14) with $f=.34$ in place of $.365$, assuming $f_x\le f$.
The same monotone replacement works since $f<1/2$. Let $U$ denote
its two integrals. For $t\in[0,1]$, $u=1-t$, $p\in[u/2,u]$ we have
$m=t^2/2+p(1-p)$ and $L\le p(u-p)$ by (13). Increasing $L$ to
$p(u-p)$ can only help the upper bound. The following four closed
ranges cover the whole interval. All comparisons use exact decimals.

1. For $t\le.48$ use $m\le t^2/2+1/4$ and $L\le u^2/4$. As
   $f\le u$, split the second integral at $u$. This gives
   $$
   U\le f/4+(1-f^3)/12+t^2(f/2-1/4+t/6)
       \le .085+.960696/12=.165058 .
   $$
2. For $.48\le t\le.80$ drop both integral truncations. Completing
   the square in $p$ gives
   $$
   U\le fm+(1-f)p(u-p)
      \le ft^2/2+[1-(1-f)t]^2/4 .
   $$
   The last expression is convex, with endpoint values
   $.039168+.6832^2/4=.15585856$ and
   $.1088+.472^2/4=.164496$.
3. For $.80\le t\le.83$ use the middle bound in case 2. Its
   derivative in $p$ is $1-.66t-2p\ge1.34t-1\ge.072$.
   At $p=u$ its value is $f(1-u^2)/2\le.34(1-.17^2)/2=.165087$.
4. For $t\ge.83$ we have $u\le.17<f$, so the second integral at
   the upper $L$ is $(1-f)p(u-p)$. The first integral has derivative
   $\chi=\min(f,\sqrt{1-2m})$ with respect to $m$, by the length
   on which its constant branch is active. At the endpoints use
   one-sided derivatives. Since $m\le(1-u^2)/2$, $\chi\ge u$.
   The derivative of the resulting sum in $p$ is at least
   $$
      \chi(1-2p)+(1-f)(u-2p)
      \ \ge\ u(1-2u)-(1-f)u=u(f-2u)\ge0 .
   $$
   At $p=u$ the second integral vanishes and integrating the quadratic
   upper on the first gives $f/2-f^3/6=.17-.039304/6<.16345$.

In all cases $U\le.1651$. Thus (18) gives
$4C\le.1741<4B_-$ for any such typical low-degree vertex, impossible.
The essential minimum degree is at least $.34$.

### Elementary high-density pivot lemma

For a finite triangle-free graph, normalize degrees by $n$ and edges
by $n^2$. Suppose $h\ge.24$ and every degree is at least $d=.339$.
Take the neighborhood $A$ of a maximum-degree vertex, put $p=|A|/n$
and let $B=A^c$. Then $p\ge2h\ge.48$ and $A$ is independent. Let
$D$ be the missing crossing mass and $I$ the internal mass on $B$.
Each $B$ vertex has internal degree at most its missing degree into
$A$ by maximality of the pivot degree. Hence $2I\le D$ and
$$
 D\le 2p(1-p)-2h\le 2p(1-p)-.48,\qquad p\le.60 .
$$

If a vertex in $B$ sees mass $0<v\le p/2$ in $A$, it has at least
$d-v$ neighbors in $B$ in the same units. Each of its neighbors in
$A$ misses all these vertices and has degree at least $d$ into $B$.
Therefore $d-v\le1-p-d$, so $p+2d-1\le v\le p/2$.
The missing rectangle gives $D\ge v(d-v)$. But
$v(d-v)-2p(1-p)+.48$ is concave in $v$ and strictly positive at both
endpoints. At $p/2$ it is
$(7/4)p^2-(2-d/2)p+.48$, and
$(2-d/2)^2=1.8305^2=3.35073025<7\cdot.48=3.36$.
At $p+2d-1$ it is
$p^2-3dp+.48-(1-2d)(1-d)$, and
$(3d)^2=1.034289<4(.48-.322\cdot.661)=1.068632$.
Both quadratics have positive leading coefficient and negative
discriminant. This contradicts the bound on $D$.

Thus each $B$ vertex has either more than half of $A$ as neighbors
or none. The former class is independent by overlap in $A$.
The latter is independent by overlap in $B$ since
$2d=.678>1-p$. Moving the latter class into $A$ gives a proper split.
For the graphon in the corollary, the strict slacks
$.24007>.24$ and $.34>.339$ give these finite hypotheses in a
uniform sample with probability tending to one by pair-density
concentration and a union bound on conditional vertex degrees.
Passing to a subsequential colored limit gives the asserted split
on a common extension. This proves (18)'s implication without any
time discretization.
