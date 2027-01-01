# H63. Four families in the prior structural intersection

**Partial for Focus 2.** The **indexed structural** intersection
through Round XI is nonempty in each of L0L, L1L, H0L and H1L.
We exhibit continuous parameter families, with 16 proper and
eight genuinely nonbipartite rational centers. Each family lies
outside [the R11 chart tests](../round-11/focus11_domains.csv)
including the previous retained-cut criterion even on arbitrary
alternative cuts. They have different behavior under the new
[time tests](PASSAGE12.md) and the [overlap criterion](FOCUS12_RETENTION.md).

| Family | R11 structural screens | H62 U | H62 V | H63 overlap |
|---|---|---|---|---|
| I | survives | applies | applies | applies |
| II | survives | applies | applies | applies |
| III | survives | fails on every cut | applies | applies |
| IV | survives | fails on every cut | fails on every cut | applies |

U gives a strict upper below $B_*$ on all orders. V and H63
each bound $C-V_W$ below by a positive constant. The table compares
the original H62 profiles with the overlap test. Additionally
[U+ and W](EXTENDED12.md) give **all-order** bounds for III and IV,
respectively. The tests are alternatives. No gain is summed across
columns.

## Inputs and realization

The basic construction adds a **second** low column class
to the cyclic realization of [H58](../round-11/FOCUS11.md).
Use whole masses and unordered edge measure. Set
$h=.2401$, $r=.010$, $m_2=.240$ and choose
$p=.4999$ or $.5001$. Put $b=p+\delta$, $a=1-b$.
For each row and each $p$, take the three variants

* $\delta=0$ with displayed internal mass $I=0$,
* $\delta=.0002$ with $I=0$,
* $\delta=0$ with $I=t^2/40$.

| | $x$ | $t$ | $w$ | $y$ | $m_1$ | $n_0$ | $n_1$ |
|---|---|---|---|---|---|---|---|
| I | .016 | .0035 | .010 | .0295 | .390 | .190 | .141 |
| II | .016 | .0030 | .010 | .0295 | .398 | .198 | .141 |
| III | .017 | .0025 | .010 | .0285 | .398 | .198 | .142 |
| IV | .016 | .0025 | .010 | .0295 | .390 | .211 | .141 |

All assertions below hold throughout the following **closed**
boxes. Independently vary $h,r,m_2,p$ and each tabulated entry
by at most $10^{-7}$. Vary the nonzero $\delta$ by the same
amount, keeping exact zeros at zero. The relation $I=t^2/40$
is maintained in the odd variants. These are parameter boxes
in the displayed family, with no claim of a ball in cut distance.

Take row masses $r,t,z=x-t,u=a-r-x$, calling the second and
third groups $X_1,X_2$, and put $X=X_1\cup X_2$. On the other side
take column masses $w,y,c=b-w-y$, with first two groups $Y_0,Y_1$.
Use
$$
 d_i=b-m_i,\qquad s=r\delta/b,\qquad
 G=ab-h+I-r\delta-tm_1-zm_2-w(n_0-x-s)-y(n_1-x-s).
$$
The three column classes have respective crossing degrees
$u_0=a-n_0,\ u_1=a-n_1,\ g_3=(h-I-wu_0-yu_1)/c$.
Use the matrix of biregular densities
$$
 \begin{pmatrix}
 p/b&p/b&p/b\\
 0&0&d_1/c\\
 0&0&d_2/c\\
 1-(n_0-x-s)/u&1-(n_1-x-s)/u&1-G/(uc)
 \end{pmatrix}.
$$
This charges the entire missing rectangle between $X$ and
$Y_0\cup Y_1$ in the two row terms, so the column terms omit it.
The last crossing row degree is $d_3=(h-I-rp-td_1-zd_2)/u$.

Use local uniform coordinates modulo one on each class. For a
matrix entry $\beta$ connect at oriented column-minus-row
difference in $[0,\beta)$. In the odd variants add internal
originals between labels of $X_1$ whose circular distance is
at least $19/40$ and strictly below $1/2$. This adds degree
$t/20$ on those labels. Three cyclic gaps of size at least
$19/40$ cannot sum to one. Since $d_1/c<19/40$, internal
neighbors have disjoint original column neighborhoods, proving
triangle-freeness. At each rational center one can instead use
$N$ equal bins per class for the common multiple in the
[receipt](certificates/focus12.log), connecting $\beta N$
consecutive bins cyclically and using internal differences
$\pm j$, $19N/40\le j<N/2$. This gives rational binary step
inputs and finite blow-ups on common multiples. Neither model
assumes a suffix order.

### Reproducing the checks

[The interval reader](focus12.py) first evaluates all 24 centers
as rational points, recomputing the degrees and mass from the
entries. It then takes natural interval extensions of the formulas
on all 24 closed boxes, with rational endpoints, products by
four endpoint choices and positive-denominator division.
All entries are in $[0,1]$, with $G>0$. The full degrees are
$$
 \big(p,\ f_1=d_1+2I/t,\ d_2,\ d_3\big),\qquad
 (u_0,u_1,g_3),\qquad
 .10\le d_1\le f_1<.111<d_2<u_0<u_1<.416,
 \qquad .485<d_3,g_3<p .
$$
In fact $d_1>.10$. Interval endpoints for $\sigma$ in the
log are rounded down and up on scale $10^{12}$. The tests
themselves precede this final display rounding.

## Earlier structural conditions

Use [the R11 convention](../round-11/J1_FRONTIER_ROUND11.md)
and [its structural audit](../round-11/FOCUS11.md) for which
screens are indexed. This concerns the specified cut, density,
degree, ball and deletion tests. It does not assert compatibility
of the ordering, matching, exchange or root stationarity conditions,
or failure of every generic inequality at arbitrary parameters.

**Pivot.** A first-class row is a true maximum-degree pivot.
It takes fraction $p/b$ of each column class and therefore sees
crossing original mass $(h-I)p/b$ in the pivot split. Its canonical
values are
$$
 I_{\rm chart}=(h\delta+p I)/b,\qquad
 D_{\rm chart}=I_{\rm chart}-h+p(1-p).
$$
The [original chart](../round-5/FOCUS2_CLOSURE.md) conditions
hold, including $15/32<\min(p,1-p)$, $2h<p$,
$0<D_{\rm chart}<1/64$ and
$0\le I_{\rm chart}<\min(D_{\rm chart}/2,(1-p)D_{\rm chart},(1-p)^2/4)$.
The actual pivot in a triangle-free graph supplies the joint
constraints of [focused ID 2](../../e6-final/domain/README.md)
with $P_{\rm chart}=\kappa_{\rm chart}=0$. For
$s_2=\int f^2$ the reader verifies
$$
 .007576368<h-s_2<.007636368,\qquad
 \Delta=2ph-s_2>.000048,\qquad A_f>.000112.
$$
By [the R7 crossing bound](../round-7/FOCUS7_WITNESSES.md) the
prescribed residual is at least
$s_2-4h^2-[.432585(p-2h)]^2/(.432584(1-.432584))>.001$.
$X_2$ misses fraction at least $1-d_2/p>.36$ at the pivot.
Every threshold from .416 to .441 has the same low population
$x+w+y>.055$, with no degree atoms in this interval. These facts
imply all indexed small-tail failures in H58's audit. The leading
letter is L or H according to the chosen pivot interval, the bit
records positivity of $I_{\rm chart}$, and the final letter is L.

**Arbitrary cuts and deletions.** Here is the extension of the
six steps in [H58](../round-11/FOCUS11.md) to both low column
groups, including all variants allowed by fractional deletions.

1. After up to .060 deletion every pair of typical surviving
   columns still shares positive row mass since $2u_0-a>.060$.
   Each surviving row still meets a column. Proper colorings must
   agree with the displayed one up to reversal by Fubini. This
   proves genuine nonbipartiteness before deletion if $I>0$.
   Both caps strictly below .5 force propriety by common neighbors.
   Up to .0011 deletion the smaller normalized side exceeds .48,
   eliminating R5 gates 11–13 and oriented bands, R6 bilateral and
   proper H24 tests by aspect. Neither original side reaches .53.
   The H27 A density obstruction and the R8 proper obstruction
   of H58 apply unchanged. H56 requires at least
   $.98\cdot.432\cdot.567999>h$ original mass, by the joint
   $u+b$ constraint of [its domain](../round-11/COMPLETION11.md)
   in that theorem's own notation.
2. At .20 caps through .050 deletion all of $X,Y_0,Y_1$ must
   go by $u_1<.80(\min(a,b)-.050)$. Their mass exceeds .055.
   The same holds at .12 caps through .055 by the corresponding
   inequality. This blocks R5 gate 8 since there is no .10 tail,
   the .10 deletion tests, H27 C, R6 and R7 Mixed, and the full
   [H49](../round-10/BILATERAL10.md) table.
3. At .445 caps through .027 deletion all $X$ must go since
   $d_2<.555(b-.027)$, defeating R7 Sparse. Now
   $b-(.027-x)>a-x$ forces the larger retained side to contain
   surviving low columns of degree at most $u_1<.96(a-.027)$.
   Hence the oriented R4, R7 directional and R8 OneCohort tests
   also fail.
4. For R8 Odd the .025 caps force $Y_1$ out through .060
   deletion. Each deleted label there retains at least
   $u_1-.060>.269$, violating the exterior cap. The H24 ball
   distance test uses $(x+w+y-.015)(.44-.416)>.0005$
   against the whole integration space. On $X_2$ all R8
   Correlated centers differ in degree by more than .011.
   One sign has mass at least $z/2$ on any coupling, giving
   discrepancy above $5\cdot10^{-8}$.
5. After up to .0004 removal, in any cut with both normalized
   masses at least .497 the columns with at most .05 relative
   omissions have degree above $.95\cdot.497(1-.0004)>.471$
   into the new rows. They cannot belong to $X,Y_0,Y_1$.
   Other labels have originals only into the opposite displayed
   part. Such good columns cannot come from both displayed parts,
   since $2\cdot.471>.503$. Their mass is at most
   $\max(a-x,b-w-y)<.497(1-.0004)-.0004$, eliminating the R8
   narrow, broad, extended and extreme-tail profiles, the
   [R9 index](../round-9/focus9_domains.csv) and R10 J and K.
6. R10 A–C need every degree at least $.25\cdot.4996$,
   contradicted on $X_1$. The same restriction on the R10 centers
   gives cut distance at least $t(.25\cdot.4996-.111)>2\cdot10^{-8}$
   by testing against the whole space. This eliminates the R10 balls.

**R11 obstructions.** The extra column group $Y_0$ makes the
following arguments insensitive to the choice of test cut.

* Every retained vertex in [H57](../round-11/LAYERS11.md)
  would need original degree at least $.486\cdot.975(1-.3425)$.
  All labels in $X\cup Y_0$ have lower degree, yet $x+w>.025$.
  Thus even the general retained test fails. Both the tagged
  and observed-tail inputs would imply such a retained cut.
* In [H58 D, E, F, G or T](../round-11/FOCUS11_CLOCK.md),
  $X\cup Y_0$ cannot lie on the column side since
  $u_0<.70\cdot.4996$. They would all be exceptional rows
  by the ordinary caps. Their total mass exceeds
  $.035\cdot.5004$. P fails since $f_1<.575\cdot.4996$.

## Round XII comparison

On I and II the displayed splits satisfy [H62 U](PASSAGE12.md).
The nested row and column populations above relative omissions
.49 and .285 fit within probabilities .0075 and .0225. On III
the more permissive V applies. U fails on every cut since all
of $X$ must be exceptional rows by $d_2<.60\cdot.4996$, yet
$x>.0325\cdot.5004$. On IV even V fails. All of $X\cup Y_0$
would need to be exceptional rows since $u_0<.58\cdot.4996$.

For the all-order extensions, III satisfies U+ since $x<.035a$
and every other U condition holds on the displayed split.
On IV the [interval reader](focus12.py) checks the following two
vectors componentwise against their upper vectors throughout
the six boxes.
$$
\begin{aligned}
640(1-d_1/b,\ \max(1-p/b,1-d_3/b),\ x/a,\ 1-d_2/b,\ t/a)
   &\le(500,16,21,308,4),\\
640(1-u_0/a,\ 1-g_3/a,\ (w+y)/b,\ 1-u_1/a,\ w/b)
   &\le(271,11,51,181,13).
\end{aligned}
$$
These are sufficient for W, with the actual internal edges kept
in its incidence allowance. Thus on the 24 boxes together every
order scores at most $.043724496281227$.

Independently on all four families $L=X$, $M=Y_0\cup Y_1$ in
[the overlap theorem](FOCUS12_RETENTION.md). The low labels
have mean degree below .24 including the internal incidence.
The two column groups have pairwise positive overlap in the
high rows because $2(u_0-x)>a-x$. Use $R=\varnothing$.
This excludes a global maximizer on IV even though it escapes
both H62 tests. For the other families take the strongest
applicable bound without summing the savings.

These examples establish nonemptiness of the earlier indexed
structural complement and failure of joint temporal feasibility
at global attainment **on these inputs**. For each signature
keep [the earlier residual](../round-11/J1_FRONTIER_ROUND11.md)
and additionally remove U, U+ and W for benchmark competition, and V
and the overlap theorem for global attainment. Keep all rank
and pressure conditions of the current round on the same
history. We do not know whether this remaining system has
a realization. A split of the medium labels between the two
orientations with too much mass to discard on either side is
one limitation of the overlap proof.
