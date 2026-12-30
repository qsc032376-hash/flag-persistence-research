# H14 and L08 · Subregions selected by chart coordinates alone

Use the [canonical domain](../../e6-final/domain/README.md)
and the first three rows of the [original ledger](../../e6-chain/ledger.csv).
Let $p$ be the limiting maximum degree, $x=\min(p,1-p)$, $y=1-x$.
One side of the cut is the independent neighborhood of a maximizing
pivot. It has mass $p$. Write $z=p(1-p)$, $I$ for unordered internal
mass in its complement and $D=z-h+I$ for unordered cross holes.
The original coordinates $P,\kappa$ are both zero. In particular
the chart's $\kappa$ is unrelated to the relative hole fraction $D/z$.

| ID | Indices after the common zero coordinates are suppressed | $x$ | $y$ | $D$ | Gate | Upper inside |
|---|---|---|---|---|---|---:|
| 1 | 14 17 0 | [7/16,15/32] | [17/32,9/16] | [0,1/64] | G1 | .043712 |
| 2 | 15 16 0 | [15/32,1/2] | [1/2,17/32] | [0,1/64] | G23 | .043708 |
| 3 | 15 16 1 | [15/32,1/2] | [1/2,17/32] | [1/64,1/32] | G23 | .043708 |

Every interval is closed, including $h\in[L,U]=[.24007,.24013]$
and $\sigma\in[d,e]=[.007576368,.007636368]$. Keep all original
graph constraints, including $2h\le p$, $0\le I=h+D-z\le D/2$,
$I\le(1-p)D$, $I\le(1-p)^2/4$, $\int f^2\le2ph$ and the
joint tests in §3 of the domain proof. For row 1 this forces $p=y$.
Allow either orientation elsewhere. The calculations relax unused
constraints in the upper-bound direction.

For a limit, retain the pivot colors by joint subsequential convergence.
Star densities preserve the degree law and give $f\le p$ almost
everywhere. Color-restricted edges preserve independence of the first
side, $I$ and $D$. These are facts about the original graph. On any
weakly isomorphic version use a common pullback with these colors,
including for a different marked order over the same kernel.
An extra vertex coordinate does not change the order law. The pivot
itself need not be sampled with positive probability. All score uppers
apply to $V_W$, the supremum of limiting designated credit over
all admissible histories, with post-insertion accounting.

## Common localization

* Without any score hypothesis, the fixed $4/11$ deletion leaves
  a bipartite core of mass above $.924315963$ in the limit. Indeed
  the nonbipartite terminal density is at most $25/121$ by
  [the template bound](CORE_OPTIMIZATION.md), so even after adding
  the peeling allowance the total would be below $L$. Mantel then
  gives $r^2\ge(L-2/11)/(1/4-2/11)$. The staged rule never reaches
  its first change. The minimum-degree cutoff in this argument is
  too small to guarantee the contact caps.
* $V=h-4h^2-\sigma$ lies in $[.0018439644,.0019592124]$ and the
  actual prescribed edit satisfies
  $$.0262035<s<.0667613.$$
  Put $a_0=.432584$, $A=.432585$, $g(x)=x(1-x)$.
  We have $U<g(a_0)$ and $U(g(A)-L)/g(A)<d$, so
  [case 3](../slopes/README.md) gives
  $s\ge g(a_0)-U+2((1-2A)L-\sqrt{g(A)\cdot.0019592124})$.
  Since $(1-d/U)^2<4L$, [low-S](../low-S/README.md) gives
  $s\le U+g(A)-a_0(1-e/L)$. Neither moving the pivot nor
  replacing $s$ by this cut's discrepancy is needed.
  In particular even $\sigma\le s^2/4$ would miss all these rows.

## G1 · Row 1 from both missing-degree moments

Impose
$$
 .5448\le p\le.5457,\quad D\ge.0078,\quad D/z\le.032,\quad
 J=D+I-\sigma-D^2/z\le .0000006 .
$$
Write $j$ for internal original degree on the pivot cut and $d_v$
for missing cross degree. The centered moment on that cut is
$$
 E=\int d_v^2-D^2/z=J-2\int fj+\int j^2\le J .
$$
Indeed $\int(f-j)^2=z-2D+\int d_v^2$ and $0\le j\le f$.
Charge this centered moment once over both sides as in
[H13](NONUNIFORM_CONTACT.md). Remove every label missing more than
$.0998$ of the opposite side. Their mass is at most
$$
 \frac{.0000006}{(1-.5457)^2(.0998-.032)^2}<e_0=.00068.
$$
The retained relative cap is at most $.0998/(1-e_0/.4543)<.10$.
There are no retained internal originals by triangle-freeness.
With $c_0=1-e_0$, the normalized smaller side is at least
$(1-.5457-e_0)/c_0>.4539$, and retained holes in whole-graph
units are at least $.0078-.5457e_0$. The
[10% theorem](asymmetric_caps.md), [split bound](../../effective-local-radius/SPLIT_CURVATURE.md)
and the four-label inequality (3) of H13 give
$$
 V_W\le c_0^4[B_+-.2116(.4539-A)^2]+(1-c_0^4)/12
                   -(.0078-.5457e_0)^2/2 <.043712 .
$$
Here $B_+=.04372729422144104837$. Decreasing retained mass to $c_0$
raises the upper because the square bracket is below $1/12$.
This proof uses a different removal rule from terminal peeling.
Neither lost mass nor slack from that separate test is added here.

A closed box in G1 is
$$
\begin{array}{c|c}
p &[.54519995,.54520005]\\
h &[.24009999,.24010001]\\
D &[.00785699,.00785701]\\
\sigma &[.00760786,.00760790]
\end{array}
$$
Use the monotonicity of $z$ in this interval to bound $J$
term by term. For an interior witness take true column mass
$b=.5452001$, $p=.5452$, $h=.2401$. Isolate row mass
$v=.0000004$, join row mass $j_0=.000001$ exactly to a fixed
column subset of mass $p$, and use probability
$w=(h-j_0p)/[(1-b-j_0-v)b]$ on the remaining rows to all columns.
The special rows alone maximize degree. With $y_0=w(1-b-j_0-v)$
the column degrees are $y_0+j_0,y_0$ and $I=(b-p)y_0>0$.
The isolated rows prevent a direct uniform cap on any spanning
cut. Uniform concentration of degrees and block counts in finite
samples realizes these coordinates by the argument below for G23.

## G23 · Both remaining rows from degree strata

Impose $0\le2ph-h+\sigma\le.000048$. The
[degree and contact proof](FOCUS_INTRINSIC.md) gives $.043708$
without needing any other cut data. A nested closed box uses
$p\in[.4841599,.4841601]$, $h\in[.2400999,.2401001]$,
$\sigma\in[.007606168,.007606568]$ and each row's entire $D$
interval. Here $2ph-h+\sigma$ decreases in $h$, increases in
$p,\sigma$ and is nonnegative on valid inputs. The two explicit
nonbipartite witnesses in that proof lie strictly inside their boxes.

## Second projection using actual edit

Let $R$ be the minimized residual in [the projection proof](FOCUS_TILT.md).
In each of rows 1 and 2 the closed strip $R\le 2\cdot10^{-8}$ has
all-order upper $.043724$ by the [third clock](THREE_CLOCK.md).
It has nonbipartite interior examples in both rows. Row 3 requires
$R>10^{-5}$ by a structural inequality with no timing hypothesis.
These are additional tests using $s$, which is not a chart coordinate.

## Coverage and limits

[Subregions](focus_subregions.csv) splits each original row into
the union of its chart gate and its projection test, and the exact
relative complement of that union. Use the sharper bound on overlaps. The nested box
is an additional check contained in the gate. A star in a box
column retains all original-coordinate restrictions. Endpoint
overlaps of the underlying chart do not require disjoint witnesses.
All three complements are **open research cases**. Their inherited
upper $.044946420793777187$ covers them even where other tests
give sharper pointwise bounds. For the gates the smallest margin
against $B_-=.04372729422144104836$ is $.00001529422144104836$.
Including the edit-dependent projection the minimum becomes
$.00000329422144104836$. The bounds already include upward rounding, with no time windows
or further numerical allowance. Each history uses its actual
labelled graph and both nested internal endpoint unions throughout.

[Obstacle matrix](focus_obstacle_matrix.csv) uses PARTIAL for
a subregion result or a necessary restriction, FAILED for a test
that misses the given intervals, and UNKNOWN for insufficient
input. The specific [transport test](../continuation/TRANSPORT.md)
is inapplicable. Its column-side centered product bound gives
$\int_A(\int_B R)^2\le10^{-7}$, so Cauchy would force
$h\le.21\cdot.58(.82+.86)+\sqrt{.42\cdot10^{-7}}<L$.
No assertion is made about a recalibrated transport argument.
The original all-aspect high-omission tests also cannot apply
directly since a proper bipartition has mean omission at most
$1-4L<.04$. The newer caps concern individual degrees.
