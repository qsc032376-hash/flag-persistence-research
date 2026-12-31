# H40 · Positive deficiency at every optimizing rank

This is a boundary of the [enhanced comparison](../round-6/DEATH_RANK_DUAL.md)
on incomplete bipartite prefixes. All orders and scores refer to
designated originals. The [Round VII example](../round-7/HOLES7.md)
used near-minimizing trial ranks under small omission caps. Here the
extreme rows miss almost an entire side, and the failure persists at
**every minimizing rank**. In particular choosing a better rank among
the optimizers cannot in general repair that comparison.

## Theorem

Put $a=\alpha_*$, $b=1-a$, $0<e\le10^{-32}$. On the smaller side
use sets $A,E$ of masses $u=a-e,e$. On the larger side $B$ of mass
$b$ mark $Z$ of mass $w=e^2$. Take precisely
$$
              W=(A\times B)\cup(E\times Z)
$$
as originals, understood symmetrically. This is connected, and its
proper split is essentially unique up to exchange. Indeed the complete
core forces both colors a.e. by Fubini, then $Z$ forces the color of
$E$. These facts also hold on common pullbacks. We have $D=e(b-w)$,
and actual prescribed edit equals $D$ by the edge mass difference
and this cut.

For every minimizing death rank $r$ in the binary rank representation,
with arbitrary private tie resolution in the induced vertex order,
$$
 \boxed{\delta(r)-[D^2/2+H_r+L_r+B_*-F(a)]>.002e.}
$$
Thus positive deficiency can start linearly at arbitrarily small $D$,
even at the best split. The optimal score still subtracts the
difference $F(a)-Q^+_r$ of the two *complete* comparators in Round VI
(6). Dropping that difference loses essential information. This gives
no counterexample to global rigidity. Indeed the [alternative completion](HOLES8_REPAIR.md)
gives $V_W\le B_*-.01 e^2$ on the full example range, independently
of this failure.

## Restriction and extension of ranks

Use unordered masses. Write $h_0=ub$, $h=h_0+ew$. Thus $.24<h_0\le h\le.25$,
$.432<u<.433$, $.567<b<.568$. Let $p$ be minimizing event prices for
$r$, extended by zero on originals. Use [Round VI §§1–4](../round-6/DEATH_RANK_DUAL.md)
for joint attainment and
$$
 K_{\rm full}=\int p=\int_{\rm internal}\max(T_i,T_j)-\delta(r),
 \qquad T_i=\operatorname*{ess\,sup}_{ij\in W}r_{ij}.
$$
Compress the rank on $A\times B$ by deleting $E\times Z$ from its
distribution. This gives a uniform rank $v$ on $[0,h_0]$, with
$v\le r\le v+ew$ there. Use $T^0$ for the core endpoint suprema of $v$.
For any core rank $v$ put
$$
 K_0(v)=\int_{AA+BB}\max(T_i^0,T_j^0),\qquad
 K(v)=\inf\left\{\int_{A\cup B}P_i\colon\quad
 0\le P_i\le h_0,\quad \max(P_i,P_j)\ge v_{ij}\text{ a.e. on }A\times B\right\}.
$$
Here $AA+BB$ denotes the two internal core pair sets. The core
forces every one of their cap prices by its common neighbors.
Each $l\in E$ has total contact cost $C_l=\int_{A\cup B}p_{li}$.
These contacts clipped at $h_0$ satisfy the constraints for $K(v)$
a.e. by the triple test for core originals. Thus for **every**
comparison rank $v'$,
$$
 K_0(v)+eK(v)\le K_0(v)+\int_E C_l
 \le K_{\rm full}\le K_0(v')+eK(v')+w/2.                       \tag{1}
$$
For the last inequality rank originals meeting $Z$ first on an interval
of length $aw$, in any uniform order. Rank the rest by $v'$ compressed
to their remaining mass, shifted by $aw$. Start with the core caps
and a common feasible contact function for $K(v')$ at all $E$ vertices,
with zero prices on $EE$. On every nonoriginal increase by $aw$,
clipping at $h$. The first block is protected by triangle-freeness,
and all later ranks increase by at most $aw$. For a later core
original both legs to an exterior vertex are nonoriginal. The
core-only constraints use the unchanged complete core. Thus this is
feasible, and the extra event cost is at most $w/2$. Take the infimum.
In particular $\int_E(C_l-K(v))\le w/2$.

## A near-pooled core and a contact repair

Order the core by $T^0$ and write $X,Y$ for the cumulative fractions
of $A,B$ in that order. Choose ties to respect the full order on the
unmarked vertices $A\cup(B\setminus Z)$. This is possible since
compression is continuous nondecreasing and hence commutes with
nonempty essential suprema. On any tied level order unmarked vertices
by their full ranks and then the marked ones by fresh private keys on
a common extension. Write
$$
 U_i=h_0(X+Y-XY)
$$
at the position of $i$. It is the mass of core originals whose first
endpoint comes by $i$. All of them have $v$ at most $T_i^0$, so
$\eta_i=T_i^0-U_i\ge0$ a.e. The first-endpoint rank
$v'_{ij}=\min(U_i,U_j)$ is uniform since the first-endpoint
distribution has no atoms. Its endpoint caps are at most $U$. Therefore
$$
 K_0(v')\le K_0(v)-L_0,\qquad
 L_0=\int_A uX\eta+\int_B bY\eta .
$$
The core complete activation score is
$h_0^2/2+h_0(u^2+b^2)/2-[K_0(v)-L_0]$ by integrating over internal
pairs at their later endpoint. The optimum complete core score uses
$\inf K_0$ in place of the bracket, by Round VI under rescaling.
Taking the infimum over comparison ranks in (1) with $K\le h_0$
shows that both $L_0$ and the activation shortfall
from optimality are at most $eh_0+w/2\le2eh_0$.
Discard the first $10^{-16}$ whole mass of each side and use $L_0$
on the rest to get
$$
 \int_{A\cup B}\eta\le 4\cdot10^{-16}h_0.                      \tag{2}
$$

At $Y_0=.74$ one must have $X\le X_0=.0001$. Otherwise all
$X$-ranks through $X_0$ precede all $Y$-ranks from $.74$ to $.75$,
costing at least $h_0[3(b^2-u^2)/16]\cdot.01X_0>2eh_0$ by the
rescaled [pooled inversion identity (3)](../contacts/CONTACT.md).
This argument covers a horizontal segment at $Y_0$ too. Hence
$$
 \begin{aligned}
 \int_A T^0&\ge h_0 u(1-X_0)Y_0,\\
 K(v)&\le\int_B T^0
 \le h_0[b(Y_0^2/2+Y_0 X_0+1-Y_0)+4\cdot10^{-16}].
 \end{aligned}                                                 \tag{3}
$$
Use the prices on $B$ alone for the second inequality, integrating
$U/h_0\le Y+X_0$ up to $Y_0$ and $U/h_0\le1$ afterwards.
The internal full caps sum to at least $K_0(v)+e\int_A T^0$.
By (1) with $v'=v$ and (3), $\delta(r)>.0039e$.
They also sum to at most $K_0(v)+ew/2+h(w+ea)$ by the cap shift
on unmarked pairs and the total mass of the rest. This verifies
the linear upper order too.

To sharpen $L_0$, repair **any** feasible $P$ for $v$ to feasible
prices for the first-endpoint $v'$, without decreasing its coordinates.
Since the ranks are uniform,
$$
 \int(v'-v)_+=\int(v-v')_+\le\int\eta\le4\cdot10^{-16}h_0.
$$
For the middle inequality use the first endpoint and integrate its
opposite mass, at most one. For each $t$ let $A_t,B_t$ be the two
sets where $P_i<t<U_i$. On their product $v<t<v'$ a.e. Thus
$\int_0^{h_0}|A_t||B_t|\,dt\le4\cdot10^{-16}h_0$.
Use a grid of spacing $s=10^{-4}$ with uniform shift in $(0,s)$.
Some shift has sum of products at most $4\cdot10^{-16}h_0/s$.
Mark the smaller set for each grid point. Their union has mass at most
$\sqrt{2501\cdot4\cdot10^{-16}h_0/s}$ by Cauchy. Raise marked prices
to $h_0$, the others by $s$ capped at $h_0$. Any remaining violation
would leave a grid point strictly between the old maximum price and
$v'$, impossible. This costs at most $.0002$. Thus $K(v')\le K(v)+.0002$. Applying (1) to this first-endpoint
rank with $K_0(v')\le K_0(v)-L_0$ gives
$$
                     L_0\le .0002 e+w/2.                       \tag{4}
$$

## Late attachments are costly

If $T_l\ge d h_0$, $d=.11$, at $l\in E$, then the shared original
neighbors in $Z$ force $p_{li}\ge d h_0$ for a.e. $i\in A$.
Clip and repair these contacts as above. In units of $h_0$ let $s$
be the essential infimum of the repaired prices on $X>X_0$ in $A$,
capped at $Y_0$. Thus $d\le s\le Y_0$. If $s<Y_0$, almost every
column with $Y>s$ must pay at least $\min(Y,Y_0)$ in these units,
by testing against rows approaching the infimum and
$U_i/h_0\ge Y_0$ on those rows. The repaired total divided by $h_0$
is at least
$$
 u(1-X_0)s+b[(Y_0^2-s^2)/2+(1-Y_0)Y_0].
$$
Use its concavity to test $d,Y_0$. For $s=Y_0$ use just
$u(1-X_0)Y_0$. In all cases, even subtracting $.0002$ in actual
cost, (3) gives $C_l-K(v)>.0005$. By (1) the late exceptional mass
is at most $1000w$.

## Actual comparison losses

For a vertex $i$ in the full order by $T$ let $U_i^+$ count originals
whose first endpoint comes by $i$. By integrating both indicators
in Round VI (6), $L_r$ is the integral over internal pairs of
$T_i-U_i^+$ at their **later** endpoint $i$. On an unmarked core vertex
this difference is at most $\eta_i+w$, since $T_i\le T_i^0+ew$
and at most $uw$ of the original core comparison mass could be lost
by reordering $Z$. Internal core pairs therefore cost at most
$L_0+2w$, counting pairs meeting $Z$ trivially. An $EA$ pair with
$X>X_0$ and a nonlate $E$ vertex always has its $A$ vertex later,
by (3)'s pointwise bound $U_i\ge Y_0 h_0$. Together this gives
$$
 L_r\le L_0+2w+e(\int\eta+w)+h(e X_0+1000w+e^2/2)<.0003 e.
$$
For a nonlate $E$ vertex, the preceding unmarked columns have
$Y\le d$ and the preceding rows in $A$ have $X\le X_0$. Thus the
mass of internal pairs preceding it is at most
$[(db+w)^2+(e+X_0)^2]/2$. Every hole touches $E$, giving
$$
 H_r\le eb[(db+w)^2+(e+X_0)^2]/2+1000wb/2<.0012 e .
$$
These bounds prove the theorem since $F(a)=B_*$ and $D\le eb$.
All strict numerical steps are replayed by
[holes8_boundary.py](holes8_boundary.py). The argument uses the
binary continuum representation on common extensions. It makes no
claim of exact finite attainment or about Betti continuations.
