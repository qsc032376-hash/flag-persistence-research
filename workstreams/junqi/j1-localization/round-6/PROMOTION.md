# H30, M35, M36, M40 · Promotions with a common delay budget

This comparison changes both the original graph and the temporal
order. It applies to any **binary** triangle-free prefix with a
deterministic attaining order, in unordered suffix units as in
[the time identities](SIGNED_TIME.md). No global optimality is
assumed until explicitly stated. The [marked reduction](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
provides such an order for bounding $V_W$ and [Round V §1](../round-5/ZERO_DEFECT.md)
gives atomless death measure $\mu$ there. The argument itself works
for any deterministic input with atomless $\mu$.

## One competitor for each promotion

Choose a symmetric set $F$ of suffix pairs such that $W\cup F$ is
triangle-free. Write $p=|F|$. Call the other suffix pairs external
events in this proof. For each original $g$ choose a measurable
retained deadline $0\le c_g\le D_g$. For each external $xy$ put
$$
 b'_{xy}=\max\left\{b_{xy},
   \operatorname{ess\,sup}_{w:xw\in W,yw\in F} c_{xw},
   \operatorname{ess\,sup}_{w:yw\in W,xw\in F} c_{yw}\right\},        \tag{1}
$$
with empty supremum zero. Promote $F$ to the prefix, then sort by
$b'$ with ties split by independent private vertex keys. Define
$\Delta_F(t;c)$ as the mass of external pairs with $b\le t<b'$.
It counts the **union** of their obstructions, no matter how many
promoted pairs or old spokes are involved. More explicitly it tests
whether the union of the two fibers in (1) with $c>t$ has positive
measure. These tests are measurable by Tonelli and rational sublevels.

Let $N_F(c)$ be the measure of old successful disjoint comparisons
between an original $g$ and an external event $e$ for which
$c_g\le b_e<D_g$. For $c_g\in\{0,D_g\}$ almost everywhere we obtain
$$
 \boxed{\displaystyle
 V_{W\cup F}-q\ \ge\ \frac{p^2}{2}+\int_F d(b_f)
          - N_F(c) - \int\Delta_F(t;c)\,d\mu(t).}               \tag{2}
$$
For general deadlines with atoms use the correction below. Without
additional hypotheses take the default $c=D$ or cap on designated
spokes at zero, in which cases (2) holds as written.

**Proof and atom convention.** A witness for an original through a
promoted pair needs an external event of new time at least $c_g$ by
(1). Other witnesses satisfy the old constraint since times were
only delayed. Thus a comparison at $b'_e<c_g$ is guaranteed. The
prefix gains $hp+p^2/2$ and loses the old events of $F$ worth
$\int_F\ell(b_f)$, leaving the two positive terms of (2). Ignore
all further sources on $F$. Among old successes at external events,
first charge all with $c_g\le b_e$. In the rest the loss can occur
only for $b_e<c_g\le b'_e$. Thus in (2) the general correction is
to integrate $\Delta_F$ against the distribution of $c$ on originals
of positive deadline, with the endpoint convention
$b_e<t\le b'_e$ in place of $b_e\le t<b'_e$. This is a direct
product integral, including simultaneous new priorities, since a
disjoint original and event are independent. For $c=D$ this equals
the displayed term by atomlessness. For a mix of $D$ and zero it is
at most that term. The definition of $N_F$ gives
$N_F(c)\le\int_W(D_g-c_g)$ by uniform old births. The two loss
roles are disjoint. Sampling vertices keeps the forbidden triples
absent almost surely and preserves strict successes, even with
incident ties. Concentration of disjoint comparisons gives the
limiting competitor. No new vertex neighborhood is chosen at a later
cut. For $c=D$ every new priority is the earliest allowed by the
individual old deadlines in the old clock with no event advanced,
since all constraints involving $F$ have the form in (1).

### Chronological incidence and the necessary tests

With $c=D$, for an external event already installed at $t$ a
qualifying $yw\in F$ must still be uninstalled at $t$ by the old
triple constraint. Its opposite $xw$ is live. The set counted in
$\Delta_F$ is precisely the union of the corresponding events.
As $\int_F d(b_f)=\int M_F(t)\,d\mu(t)$ with
$M_F(t)=|\{f\in F:b_f>t\}|$, (2) gives
$$
 V_{W\cup F}-q\ \ge\ p^2/2-
           \int[\Delta_F(t;D)-M_F(t)]\,d\mu(t).                \tag{3}
$$
In particular a globally maximizing history requires this integrated
excess to be at least $p^2/2$ for **every** addable $F$.
For $F'\subset F$ apply the test with $F'$ instead. The shadow can
only shrink. A pair in $F\setminus F'$ cannot itself be in a shadow
since $W\cup F$ is triangle-free. Taking a union of sets of fills
requires paying only for a union of shadows. A second family of tests
at the same optimum allows arbitrary deleted original deadlines
$c=0$ on a set $Z$, keeping $D$ elsewhere. The demand
$p^2/2+\int_F d(b)$ must then fit into
$$
 \int_Z |\{e\notin F:\ e\text{ suffix},\ b_e<D_g\}|\,dg
      +\int\Delta_F(t;c)\,d\mu_{W\setminus Z}(t).
$$
Here the last measure uses only the other originals. These are
alternative competitors and their improvements must not be added.

## A live-neighborhood criterion on any proper split

Take the entire hole set $F$ of an actual bipartition $A,B$ of
masses $a,b_0$. Put $H_t$ equal to the *live* original graph and
$U_A,U_B$ its positive-degree supports, all in whole units. The
external pairs are exactly the internal pairs. In (3)
$\Delta_F(t;D)$ counts **all** internal pairs already installed with
at least one endpoint in $U=U_A\cup U_B$. Indeed at such an endpoint
every live neighbor is an uninstalled crossing neighbor of the other
endpoint, a hole. This holds for every $t$ modulo null sets by the
simultaneous triple inequalities. It uses no overlap-independence
assumption. This argument also gives (1) with priority
$\max(b_{xy},T_x,T_y)$ on internal pairs. When $b\le\max(T_x,T_y)$
choose the secondary priority to be the maximum of the two
lexicographic endpoint keys $(T_x,u_x)$ and $(T_y,u_y)$, with
$u$ fresh independent vertex uniforms. Then the new chronology
is the complete bipartite vertex schedule even at atoms of $T$.

Here is a check involving only the expansion of particular sets in
$H_t$. For any vertex $y$ let $B_y(t)$ be the set of live-support
vertices on its own side already joined to $y$ by internal pairs.
For a measurable set $X$ write $N_t(X)$ for the vertices with
positive live degree into $X$. Let $w_y=1$ outside $U$, $1/2$ on $U$.
Define
$$
 H(t)=\int w_y\big(|B_y(t)|-|N_t(B_y(t))|\big)_+\,dy.
$$
Then
$$
 \Delta_F(t;D)-M_F(t)\le H(t),\qquad
 q\le F_{\rm biclique}(a)-p^2/2+\int H(t)\,d\mu(t).           \tag{4}
$$
Use the smaller-side convention for the profile. In fact
$\int w_y|B_y|=\Delta_F(t;D)$. The whole neighborhood
$N_t(B_y)$ consists of uninstalled crossing neighbors of $y$ in
the live support. A missing pair with just one live endpoint can
be used only at the retired endpoint, at weight one. A pair with
two live endpoints is charged at most half at each endpoint.
All other missing pairs have zero charge. This proves (4) by
integrating on the **same** time axis. All profiles used here are
measurable by the positive-integral definitions.

Thus in particular the internal advances are insufficient for any
incomplete bipartite optimizer whenever the Hall inequalities
$|N_t(B_y)|\ge |B_y|$ hold for almost every $y$ and $\mu$-almost
every $t$. No condition is needed on sets that never occur.
A sufficient condition is that on each side, the live support
vertices with **some** internal contact admit a fractional matching
into opposite live vertices, with unit source density and target
density at most one. A matching here can be any coupling absolutely
continuous with respect to the live edge measure, so it cannot
use null edges. The two matchings are tests of expansion only.
Missing-pair payment still uses the weights above. With unmatched
source masses $\delta_A,\delta_B$, (4) holds replacing $H(t)$ by
$a\delta_A+b_0\delta_B$. Indeed restriction of the matching to
any $B_y$ matches all but at most the unmatched mass on its side.
Only pointwise existence at each cut is needed when using measurable
upper bounds for these masses. This does not prescribe a new graph
at each time.

This is a strict exclusion for **histories satisfying the tests**.
For an all-order prefix conclusion one must verify them for an
attaining presentation of that prefix. Even for an optimal order
the deficient sets need not be empty by the constraints used here.
For example a large set of rows can keep just a small common live
column set. The [connected-rectangle regression](COUNTEREXAMPLES.md)
prevents unconditional use of the $p^2/2$ penalty at a planted cut.

### A fixed activation comparison at every stopping time

Suppose $F$ consists of holes filled by old time $z$. In (1) a
strict delay has new priority at most $z$, since the old triple
bound gives $D_{xw}\le\max(b_{xy},b_{yw})$. Thus (3) sees only
the interval through $z$. For any $F$ and any $t$ its shadow
is contained in the already installed suffix, so $\Delta_F(t;D)\le t$.
For the initial subset of fills (3) therefore forces
$$
 |F|^2/2+\int_F d(b)\ \le\ z d(z)-\int_0^z d(v)\,dv
$$
at a maximizer. A lower bound for the left side uses [the surplus
correction](SIGNED_TIME.md) on $[0,|F|]$. This test works also on
nonbipartite graphs for any triangle-free enlargement. It is
independent of the cut reconstruction test of Round V.


### Simultaneous price allocation for arbitrary overlaps

Here is a finite-dimensional consequence on an **arbitrary atomless**
history, with no discretization of time. Partition any one addable set
$F$ into finitely many measurable classes $F_i$ of masses $p_i$.
Make a demand of size
$$
 q_i=\int_{F_i}d(b)+p_i^2/2
 \quad\text{and a joint demand}\quad q_{ij}=p_i p_j\quad(i<j).
$$
Supply slots are external events paired with a time $t$, of measure
$de\,d\mu(t)$. An index sees exactly the slots in its shadow in (3).
A joint demand may draw from the union of the two indicated shadows.
At a global maximum **all** these demands can be met simultaneously,
each slot paying at most one unit per unit mass. This is equivalent
to the no-improvement tests from (3) on every union of classes.

In fact group the slots by their subsets of seeing indices. Given
any collection of demands let $I$ be the union of the indices used.
Its available supply is the shadow of $\bigcup_{i\in I}F_i$ since the
fiber test is a finite union and no promotions within $F$ obstruct
each other. Its demand is at most $\sum_{i\in I}q_i+
\sum_{i<j\in I}q_{ij}$. By (3) the latter fits. Apply the finite
capacitated bipartite flow criterion and divide every slot type in
the prescribed proportions. Conversely test all demands within $I$.
This proves equivalence, including zero cells. A strict flow shortfall
certifies an improving single competitor by the cut attaining it.
It does not assert a matching supported on a null limit relation.

For a **uniform quantitative** version, let $D_{\rm flow}$ be the
sum of the demands minus maximum flow. By the same cut argument
$$
 C-q\ \ge\ D_{\rm flow}.
$$
At a proper bipartition a bound on the *full* promotion instead gives
the sharper target $F_{\rm biclique}(a)$ in (4). One cannot
substitute that target for $C$ on arbitrary subunions.
