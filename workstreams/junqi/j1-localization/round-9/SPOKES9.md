# H45 · Paying for the actual spoke deadlines

This proves the auxiliary bound used in [the completion theorem](COMPLETION9.md)
under $J+L_0\le eh_0$. Use its notation and the **order-only** deductions
in its common budget proof. In particular $X\le.0001$ through $Y=.85$,
$Y\ge\min(s-.0001,.85)$ and $\int_{s\ge.20} B'\,ds\le e/.05$.
Consequently
$$
 K_B/h_0\le b(.85^2/2+.85\cdot.0001+.15)<.291 .
$$

**Lemma.** For almost every exterior root $z$,
$$
 K_B-K_z+R_z+.002|N_z\cap B|\le b h_0 X(.85)+\int M\,dt,\qquad
 M=\begin{cases}2A'&s\le.70,\\
 A'+B'+(\beta-\alpha)_+&s>.70.\end{cases}                    \tag{7}
$$

Set $P_i=p^0_{zi}$, with zero on original spokes. On $A\times B$
we have $\max(P_i,P_j)\ge v_{ij}$. Also on every vertex of the side
opposite $N_z$ we have $P_i\ge h_0w_z$ a.e. since every such
vertex is originally joined to almost all of $N_z$. These statements
use Fubini on the two different kinds of original edges in the rank
constraints. No pointwise maximizing neighbor is needed.

Write $a_t=\alpha+A',\ b_t=\beta+B'$ and
$$
 g=|\{i\in A:P_i>t\}|,\qquad k=|\{i\in B:P_i>t\}|,\qquad
 f=|\{j\in B:P_j\le t<T_j\}|.
$$
We use arguments $s$ for these functions, with $t=h_0s$.
The saving density is $\beta-k-g\le f-g-B'$. There may be
additional negative terms since we do **not** clip $P$ to $T$.
The rank rectangle above $t$ inside the two $T$-tails has mass
$\alpha\beta$. Its complement contains all pairs of cheap endpoints,
so
$$
 (a_t-g)_+ f\le d:=a_t b_t-\alpha\beta=a_t B'+\beta A'.       \tag{8}
$$
When $f\le a_t$, $a_t(f-g)\le d$ and the saving is at most
$(\beta/a_t)A'$. This is at most $2A'$ for $s\le.70$, and always
at most $A'+(\beta-\alpha)_+$ since $A'\le a_t$.
If $f>a_t$, then $f-g\le f-a_t+d/f\le b_t-\alpha\beta/b_t$.
Indeed the intervening function is convex on $[a_t,b_t]$ and
$d\le a_t b_t$ makes the right endpoint dominant. Subtracting
$B'$ bounds the saving by $(\beta-\alpha)_++B'$ since $\alpha<b_t$.
Thus the only level condition still needed to use $M$ is
$f\le a_t$ for $s\le.70$.

## A test on the same column clock

Either $g(.20)\le.42$ or $K_z\ge.345h_0$. To see this assume
$g(.20)>.42$ and let $l=\sup\{s:g(s)>.42\}\ge.20$.
If $l\ge.83$, the row prices alone suffice since $.42\cdot.83>.345$.
Otherwise on $(l,.85)$, (8) gives
$$
 f\le \frac{.568\cdot.433\cdot.0001+.433 B'}{.4319-.42}
     \le .0021+37 B'
$$
since $\alpha\ge.432(1-.0001)>.4319$ and $A'\le .433\cdot.0001$.
There exists $s'\in(l,l+.005)$ with $f(s')<.0024$ by averaging.
Thus $k\ge b(1-s')-.0024$ up to $s'$ by monotonicity, and
$k\ge b(1-s)-f$ after $s'$ through $.85$ by $Y\le s$.
The total error is at most
$.0024s'+.0021(.85-s')+37e/.05<.0024$. Therefore
$$
 K_z/h_0\ge .42l+b(.85-.85^2/2-(l+.005)^2/2)-.0024>.345 .
$$
The last bound follows at the two endpoints $.20,.83$ by concavity.

When $g(.20)>.42$, zero price on originals implies
$|N_z\cap A|\le u-.42<.05$, hence $d_z\le.05$ in either orientation.
Then $K_z-K_B\ge.054 h_0>(.256+.002)\cdot.05$ proves (7) directly.
In the other case apply the same averaged estimate for $f$ on each
of $(.20,.205)$ and $(.70,.705)$. At a good point $s'$ the **total**
mass of columns with $P_j\le h_0 s'$ is at most $b s'+.0024$,
using $|\{T_j\le h_0s'\}|\le bY(s')$. By nesting,
$$
 f\le .12\ \ (s\le.20),\qquad f\le.41<a_t\ \ (s\le.70).
$$
Hence the saving is bounded by $M$ throughout. This reasoning uses
one price vector across all levels. It would fail for separate
single-cut optimizers.

## Spoke payments on disjoint types of roots

For attachment to $A$, on $s<w_z$ the saving is at most $-bY(s)$
since $k=b$. For $s\le.85$, $Y(s)\ge s-X(.85)$, and for
$s>.85$, $Y(s)\ge .8499$. The saving on this interval is at most
$$
 -b h_0\cdot.84 w_z^2/2+b h_0 X(.85).
$$
Use $.84 b h_0/2>.20 S_0$ and charge the remaining levels to $M$.

For attachment to $B$ with $d_z>0$, $w_z\le.20$ since otherwise
$g(.20)=u$. In addition all rows of price at most $t$ have
$v_{ij}\le t$ to the entire original neighborhood of $z$ a.e.,
so $(u-g)d_z\le t$. On $0<t<.15d_z<.20h_0$, $g\ge u-.15$
and $f\le.12$. Hence saving there is at most $-.162$ per unit
time. Since $.162\cdot.15>.256\cdot.20^2+.002$, this pays both
$R_z$ and $.002d_z$. Use $M$ elsewhere. For empty attachments
$R_z=0$ and the bound by $M$ alone suffices. This proves (7),
including cases where $w_z=0$ under compression.

The cost $b h_0 X(.85)$ is shared via the *integrated* multiplier
$e$ in (5). Neither the level estimates nor the spoke deadlines
consume a separate copy of an inversion or a core delay per root.
