# A gap for all biregular bipartite prefixes and a neighborhood of them

Let $H$ be a designated bipartite prefix on parts $A,B$ of proportions
$a\le b=1-a$, both positive. A missing fraction at a vertex means the number
of missing original neighbors divided by the **size of the opposite part**.
Write $d$ for the fraction of all cross pairs missing and $\kappa$ for any
common upper bound on the missing fractions on both sides. Thus each side
has mean $d$. Write $Q$ for the sum over edge insertions of the number of
originals already present and still in no triangle, counted after the event.
The suffix can be arbitrary.

**Theorem.** If $0<\kappa\le1$ and $49\kappa/50\le d\le\kappa$, then
$$
                 Q/n^4\le B_*-d/20000+1/(8n^2).                  \tag{1}
$$
For $\kappa\le 1/50$ it suffices to assume $d\ge 37\kappa/40$, and the
loss in (1) can be replaced by $\kappa/8000$. In this small range it improves
to $\kappa/1250$ for $d\ge49\kappa/50$ and to $\kappa/1000$ for $d=\kappa$.

The leading-order assertions allow $o(n)$ exceptional vertices, $o(n^2)$
originals inside the parts and $o(1)$ errors in limiting fractions. In
particular **every asymptotically biregular bipartite sequence with fixed
positive limiting hole fraction has a strict gap**, closing the open interval
from the [previous partial ranges](../global-structural-theory/QUALITATIVE_RIGIDITY.md).
The theorem imposes a maximum relative to the mean, with no assumption of
a minimum missing fraction or a particular arrangement of holes. It leaves
open general irregular and nonbipartite prefixes. Its objective is the
designated-original score.

## 1. Comparison and state bounds

First prove leading-order bounds for sequences, taking subsequences so all
input fractions converge. The parameters below denote their limits. Vanishing
part proportions give vanishing score directly. A zero limiting $d$ gives
the complete-cut upper by the [vanishing-edit estimate](../asymptotic-rigidity/ASYMPTOTIC_RIGIDITY.md).
For positive limits measure rows and columns in units of their respective
part sizes. Use the internal edge masses divided by the corresponding part
size squared, written $x^2/2,y^2/2$. The internal event clock in units $n^2$
has increments $dt=a^2x\,dx+b^2y\,dy$. Write $p=1-x,q=1-y$ and let
$\ell$ be the live original count divided by $|A||B|$.

The prefix plus all missing-cross insertions earn at most
$(ab)^2(1-d^2)/2$ in units $n^4$ in the limit. This follows by paying
all fills the prefix size. On the complete cross graph, nested cliques
on both parts in the same interleaving earn $ab\,pq$ per unit internal
clock, up to a uniform vanishing error. Indeed the unattached fractions are
$p,q$ up to rounding. Thus the excess above the restricted optimum $F(a)$
is at most
$$
                ab\left(\int(\ell-pq)\,dt-abd^2/2\right).          \tag{2}
$$
Here and below score bounds concern limsups. See the [restricted theorem](../BIPARTITE_OPTIMUM.md)
for $F$, its maximum $B_*$ and the optimal interleaving. Clock estimates
can equivalently be taken in the finite orders with their own parameters.
On $A$ events, $x^2$ takes the successive values $2i/|A|^2$, hence bounds
by piecewise continuous functions of $x$ pass to integrals against
$a^2 x\,dx$. The same holds on $B$. No convergence of the interleavings
themselves is required.

On $A$ let $x+g$ be the fraction active, meaning positive internal degree.
Write this as $v+w$ where $v$ is the weak fraction of positive internal
degree at most $\kappa|A|$ and $w$ is the strong fraction of higher degree.
Use the actual finite cap before passing to limits. Strong vertices cannot
have live originals, as an opposite live neighbor would have to miss every
internal neighbor. A weak vertex has live fraction at most $\kappa$ by
choosing any one internal neighbor. We have
$$
  0\le g\le p,\qquad x^2\le w^2+v(\kappa+\min(\kappa,w)).       \tag{3}
$$
All internal edges use active vertices. In their doubled count the strong
square contributes at most $w^2$. The weak degree sum contributes at most
$\kappa v$. Counting the second copy of edges between weak and strong
vertices costs at most $v\min(\kappa,w)$.

Use $y+l=v'+w'$ on $B$. At most $\kappa(x+y+g+l)$ original missing
fraction is incident with the union of the active sets. Therefore
$$
 \ell\le (p-g)(q-l)+\kappa(v+v')-
                 [d-\kappa(x+y+g+l)]_+.                          \tag{4}
$$
Two further bounds follow by first counting originals on inactive rows
and then on weak rows. Inactive rows can use at most their full mass or the
total original mass less the originals on active rows. This gives
$$
 \ell\le \min(1-x-g,\ 1-d-(1-\kappa)(x+g))+\kappa v,             \tag{5}
$$
and its transpose. The statements so far are elementary versions of the
[activity bounds](../global-structural-theory/QUALITATIVE_RIGIDITY.md)
with mean and maximum separated.

## 2. An integrated estimate for arbitrary missing patterns

For $0<\kappa\le1/50$, put $S=a^2+b^2$ and $\mu=a^2 b^2/S$. We prove
$$
 \limsup Q/n^4\le F(a)+ab\left(
   \frac{159}{100}S\kappa^2-\frac{\mu d^3}{6\kappa^2}
                          -\frac{ab d^2}2\right).                \tag{6}
$$
This inequality itself has **no lower bound** on $d/\kappa$.

### Weak vertices and the cost of trimming them

Set $r=(x-w)_+$, so $v\le g+r$. We have
$$
 r\le\kappa+g,\qquad
 v\le c_x g+\kappa\mathbf1_{x<4\kappa},\qquad
 c_x=\begin{cases}2&x<4\kappa,\\x/(x-2\kappa)&x\ge4\kappa.\end{cases}    \tag{7}
$$
If $r>\kappa+g$ then $v=r+g<2r$. By (3),
$r^2+2wr\le \kappa v+wv$, so $r^2\le\kappa(r+g)$, impossible since
$r(r-\kappa)>rg\ge\kappa g$. This proves the first inequality. Also
$xr\le 2\kappa v$ by (3), yielding the other branch of the second one.

Let $z=\sqrt{2\kappa-\kappa^2}$. We will need the sharper integral
$$
 r\le R(x):=\begin{cases}
 x &x\le z,\\
 x-\kappa-\sqrt{x^2-z^2} &x>z,
 \end{cases}
 \qquad
 \int_0^1 xR(x)\,dx=\frac{\kappa}{2}-\frac{\kappa^3}{6}.          \tag{8}
$$
Indeed $x^2\le w^2+2\kappa(1-w)=(w-\kappa)^2+z^2$. To exclude a
smaller root $w<\kappa$ when $x>z$, use the sharper bound in (3),
$x^2\le w^2+(1-w)(\kappa+w)=\kappa+(1-\kappa)w\le z^2$ in that case.
The upper branch $x-\kappa-\sqrt{x^2-z^2}$ is nonnegative and decreasing
for $z<x\le1$. Integrating gives
$1/3-\kappa(1-\kappa)^2/2-(1-\kappa)^3/3$, proving (8). In particular
$r\le z\le\sqrt{2\kappa}$.

Write $r'=(y-w')_+$. Discard all strong rows and columns, then $r$ weak
rows and $r'$ weak columns. There are enough by $x\le v+w$ and its
transpose, and fractional vertices may be used for these counts. The
remaining rectangle has capacity at most $pq$. Consequently
$$
                         \ell-pq\le\kappa(r+r').                  \tag{9}
$$

### Combining the two estimates

Put $t_0=11/5$, $s_0=13/4$. In the region $p,q\ge t_0\kappa$,
$$
                c_x\kappa/q+c_y\kappa/p\le1 .
$$
If one width is at least $1/2$ the sum is at most $2/t_0+4\kappa$.
Otherwise both $c$'s are at most $1/(1-4\kappa)$, giving at most
$2/[t_0(1-4\kappa)]$. The product difference
$pq-(p-g)(q-l)$ dominates $\max(qg,pl)$, paying both linear terms
in (7) in the single comparison (4). If $d>\kappa(x+y)$ and
$p,q\ge s_0\kappa$, the same is true with $c_x+1,c_y+1$ since
$p+q>1$ and
$$
 3\kappa(1/p+1/q)\le 3/s_0+3\kappa/(1-s_0\kappa)<1 .
$$
For this last maximum reduce $p+q$ to one and use convexity. Thus
in the region $p,q\ge t_0\kappa$,
$$
 \ell-pq\le \kappa^2(\mathbf1_{x<4\kappa}+\mathbf1_{y<4\kappa})
   -[d-\kappa(x+y)]_+\mathbf1_{\min(p,q)\ge s_0\kappa}.          \tag{10}
$$
Use (9) in the complementary region. The following bounds concern the
same path throughout.

* The positive terms in (10) integrate to at most
  $S\kappa^2(1/2+8\kappa^2)$. On $A$ events use
  $\int_0^{4\kappa}x\,dx=8\kappa^2$ for the first indicator and
  $1/2$ for the second. Exchange sides on $B$ events.
* The contribution of (9) on $\min(p,q)<t_0\kappa$ is at most
  $$
  S\kappa^2\left(\frac12+t_0\sqrt{2\kappa}
      +\frac{t_0\kappa}{2-2(t_0+1)\kappa-\sqrt{2\kappa}}\right).
  $$
  For $r$ on $A$ events use (8). On $B$ events with $q<t_0\kappa$,
  use $r\le\sqrt{2\kappa}$ on at most $t_0\kappa$ of the $y$ interval.
  When $p<t_0\kappa$ and $r>0$, (3) yields
  $r(2x-r)\le 2\kappa v\le 2\kappa(p+r)$, giving
  $r\le2t_0\kappa^2/[2-2(t_0+1)\kappa-\sqrt{2\kappa}]$.
  Apply this bound on a $y\,dy$ interval of mass at most $1/2$.
  The terms for $r'$ follow by exchange.
* The full integral of $[d-\kappa(x+y)]_+$ is at least
  $\mu d^3/(6\kappa^2)$. Before $x+y$ reaches $u\in[0,d/\kappa]$
  the elapsed time is at least $\mu u^2/2$ by Cauchy–Schwarz on
  $a^2x^2+b^2y^2$. Integrate this bound against $\kappa\,du$.
  The missing penalty in $\min(p,q)<s_0\kappa$ costs at most
  $S s_0^2\kappa^3(1+s_0\kappa)/2$. For $A$ events with
  $x>1-s_0\kappa$, integrate $\kappa(1-x)x\,dx$.
  If $y>1-s_0\kappa$, a positive penalty requires $x<s_0\kappa$
  and is at most $s_0\kappa^2$. Exchange sides for $B$.

The sum of the three error coefficients in units $S\kappa^2$ increases
with $\kappa$ and at $1/50$ is at most $9618599/6080000<159/100$.
Equation (2) proves (6). All indicator bounds used only one-dimensional
sums on the side being advanced. The first crossing argument has vanishing
mesh error. If finite caps tend to $1/50$ from above, the strict slack
tests remain valid in a neighborhood and the same limit follows.

For $a\le .41$, monotonicity up to the optimal split gives
$F(a)\le F(.41)<.043606$. Also $abS\le1/8$, so even the positive
term of (6) alone leaves loss at least $\kappa/1000$ from $B_*$.
For $a\ge .41$, use $ab\ge.2419$, $S\le .5162$. If $d\ge c\kappa$
the gain per $\kappa$ over $F(a)$ is at least
$$
 ab\left[\mu c^3/6-\left(1.59S-ab c^2/2\right)/50\right].
$$
Substitution of the indicated endpoints gives the three claimed small-cap
losses. The [rational checks](verify_bounds.py) use the positive series
from the restricted theorem to verify $F(.41)<.043606$ and
$B_*\ge F(.43258)>.0437272$.

## 3. Middle range by an integer grid

Assume $1/50\le\kappa\le .23$, $d\ge49\kappa/50$ and
$1/4\le a\le1/2$. The [integer checker](verify_middle.cpp) verifies
$$
                    \limsup Q/n^4 < 559553/12800000
                             < B_*-.23/20000.                     \tag{11}
$$
It adapts the [earlier grid](../global-structural-theory/qualitative_bipartite.cpp)
with (4) and (5) for nonuniform degrees and a second derivative estimate
in the aspect parameter. Here are the full verification rules.

Split internal events on each side into $T$ consecutive blocks of equal
sizes up to rounding. Sort the $2T$ blocks by their first event. At the
start of the block taking the counts of started blocks to $(i,j)$, at least
$(i-1)_+,(j-1)_+$ blocks have finished on the respective sides. Thus the
limiting squared radii at this cut are at least
$(i-1)_+/T,(j-1)_+/T$. Take a subsequence fixing the block path and all
state fractions at the finitely many cuts. The live count at a block's
start bounds its entire reward, even for overlapping blocks, by monotonicity.

For a cap interval $[L,U]/12000$, take $k=U/12000$ and
$m=\lfloor49L/50\rfloor/12000$. Use $\kappa\le k,d\ge m$ in (3)–(5).
For each side form closed mesh cells of active and strong fractions
$\alpha,w$ from zero through one, with a singleton at one. Require the
lower endpoint of $w$ to be no larger than that of $\alpha$.
The cells with this requirement cover all possibilities since $w\le\alpha$.
Write $v^+=\alpha^+-w^-$ and $u^\pm=1-\alpha^\mp$ for the upper weak
and two inactive endpoints. The capacity index and side upper are
$$
 \left\lfloor T\min\{(\alpha^+)^2,
       (w^+)^2+v^+(k+\min(k,w^+))\}\right\rfloor,\qquad
 L_A=\min\{u^+,1-m-(1-k)\alpha^-\}+kv^+ .
$$
For each pair of cells take the minimum of $1-m,L_A,L_B$ and
$$
 u_A^+u_B^+ - [m-k(2-u_A^--u_B^-)]_+ + k(v_A^++v_B^+).
$$
The table $L_{ij}$ maximizes these bounds over pairs whose capacity
indices dominate $(i,j)$. The program stores maxima at the capacity
indices, reflects by symmetry and takes upper-tail maxima on both axes.
Integer units for live fractions are $12000^{-2}$.

Use a longest path from $(0,0)$ to $(T,T)$ with right and up steps.
A step into $(i,j)$ earns $L_{(i-1)_+,(j-1)_+}$ times $a^3 b$ for
a right step or $ab^3$ for an up step. Divide the path sum by $2T$ and
add $(ab)^2(1-m^2)/2$ for prefix and fills. This bounds the score
by the block comparison. For each fixed path the unrounded expression
as a function of $a$ has second derivative at least $-13/8$. Indeed
$(a^2b^2)'', (a^3 b)'', (ab^3)''$ are at least $-1,0,-9/4$
respectively on this interval, and each coefficient lies in $[0,1/2]$.
Its value between adjacent grid points of spacing $1/200$ is bounded
by the larger endpoint plus $(13/8)(1/200)^2/8$, by convexity after
adding $13a^2/16$. The estimate applies to each individual path before
taking the maximum.

At the grid points round each monomial up to units $10^{-6}$. Every
computed upper is strictly below $.043710$ in the [replay](replay.log).
Adding the interpolation error proves (11). The five cap ranges meet
at their endpoints, with meshes and block counts reported in the log.
The live and capacity products fit in signed 64-bit arithmetic.
The full path numerator and denominator are bounded by
$4\cdot650\cdot12000^2\cdot10^6<2^{63}$, and the monomial numerator
before division is at most $1000^4+10^6$.

## 4. Sparse inputs and passage to finite orders

If $a\le1/4$, or if $\kappa\ge.23$ and $d\ge49\kappa/50$,
the original density per $n^2$ satisfies $h=ab(1-d)\le31/160$.
Use the static nontriangular-edge envelope $E$ of
[Phase VI §3](../../../phases/persistence_phase6/README.md), based on
Gruslys and Letzter, *Minimising the number of triangular edges*,
[Theorem 3](https://arxiv.org/abs/1605.00528). The live fraction per
$n^2$ is bounded by both $h$ and $E(t)+o(1)$ at total edge density $t$.
The score is therefore at most $\int_0^{1/2}\min(31/160,E(t))\,dt$.
Its upper is $<.043676<B_*-1/20000$ by the [scalar checker](verify_bounds.py).
Following [Phase X §4](../../../phases/persistence_phase10/README.md),
it takes $1/48+355/(113\cdot128)$ as an upper on $\int E$, subtracts
$(1/4-31/160)^2/2$ for the increasing branch and a lower right sum
of $(E-31/160)_+$ for the decreasing branch. It uses
$t(u)=(u^4-u^2+2u)/(2(1+u^2)^2)$ and $E(t(u))=u/(1+u^2)^2$
on the grid $1,1.001,\ldots,1.230$. This argument allows all suffixes.

For the exceptional-vertex formulation, project the order away from
$o(n)$ vertices, losing at most $o(n^4)$ credits. Among remaining
originals, sort all crosses before the internal originals and designate
only the crosses. Sorting is legal since the original graph is triangle-free,
and the crossing-original score cannot decrease. Removing the designation
of $o(n^2)$ internal originals loses at most $o(n^4)$ additional credits.
Keep their insertions as suffix events and triangle witnesses. The surviving
cross parameters have the same limits when both sides have positive
limiting proportions. Thus the preceding bounds cover the stated errors.

Finally take a fixed finite bipartite instance with $h_n$ original edges.
Replace each vertex by $s$ independent clones, expand every pair in order
as a complete $s\times s$ block and append the within-class pairs last.
The aspect, mean and cap are preserved. Every successful credit with
distinct original and event edges lifts to $s^4$ credits, even when the
two edges share an endpoint. A witnessing triangle before the end of
an event block would project to a triangle in the old order by the end
of the old event. A credit at an original's own insertion lifts to at
least $s^2(s^2+1)/2$ credits within that block. Sending $s$ to infinity
transfers the upper to the original graph with additive correction
$h_n/(2n^4)\le1/(8n^2)$. This proves (1) and the small-cap assertions.

## Reproduction

Run from this directory with Python 3 and a C++17 compiler, assertions
enabled. The scalar checks and the integer grid have separate scopes.
No Lean verification is claimed.

~~~sh
binary=$(mktemp)
g++ -std=c++17 -O3 -Wall -Wextra -Werror verify_middle.cpp -o "$binary"
(python3 -BS verify_bounds.py && "$binary") | diff - replay.log
rm "$binary"
~~~
