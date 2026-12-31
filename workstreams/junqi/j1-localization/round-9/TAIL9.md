# H47 · One column clock and seven disjoint omission bands

Use asymptotic **designated** lifetime. Let $C$ be the unrestricted
supremum and $V_W$ the envelope over all legal suffixes at a fixed
triangle-free original kernel. Use the [certified](../../e6-final/BENCHMARK.md)
$B_-=.04372729422144104836<B_*\le C$.
The split in the following theorem is a **proper** cut of the
originals. It need not be the canonical pivot cut.

## Theorem

Let row and column masses be $a,b=1-a$. Write $h$ for original
unordered edge mass, $f$ for original degree and $w=1-f/b$ on rows.
Assume
$$
 .4996\le a\le.5004,\qquad h\ge.24007,\qquad
 1-f/a\le.045\ \text{a.e. on columns}.
 \tag{1}
$$

* **CLOSED-GLOBAL.** $C-V_W>5\cdot10^{-9}$. There is no restriction
  on the extreme row mass, individual row omissions or defect
  $\sigma$. In particular this includes rows of degree zero.
* **CLOSED-ALL** with $h\le.24013$ additionally. If $w\le.75$ a.e.,
  then $V_W\le.043648180582711$. Alternatively if
  $e=|\{i\in A:w_i>.45\}|\le.015$, then $V_W\le.043726257347490$
  with no individual row cap. The part $e\le.012$ of this latter
  claim uses [R8](../round-8/ROWTAIL8.md).

All row masses such as $e$ are whole-space masses. Both statements
are uniform in overlap, including disjoint, identical and mixed
neighborhoods. The first is a comparison to $C$ only. No Betti
extension or finite exact assertion is made.

## A shared strip price

Use side probability measures for the clock calculation. In a
proper pair of masses $\alpha,\beta=1-\alpha$ put
$z=\alpha\beta$, let $\kappa$ be the relative mean omission and
$k,l$ the two relative omission caps, respectively. Use the real
installed graphs of internal radii $x,y$, of masses
$\alpha^2 x^2/2,\beta^2 y^2/2$. Write $U=1-x,V=1-y$,
$M$ for the current **relative** residual crossing omission,
$\ell$ for current live mass divided by $z$ and $E=\ell-UV$.
Let $P$ bound lives on the $x$ highest internal degree rows
against any column set of mass at most $V$. We use the
[trim](../round-3/CONSISTENT_CLOCKS.md) $P=\min(k,V)r_l(x)$.
Then
$$
                 E\le P+\frac{l}{U-l}M\qquad(U>2l).
 \tag{2}
$$
The transpose is available if $V>2k$.

Indeed the active column set has mass $\gamma=y+s$, $0\le s\le V$.
For each row write $p$ for its live mass there and $m$ for its
still missing mass there. Thus $p\le\gamma-m$.
If a row is live at an active column, all its internal column
neighbors must still be missing in that row. With $d_j$ the
column internal degree, $d_j\le m$ on such incidences. Each
active column has live mass at most $l$ since any internal
neighbor misses every live row there. These assertions hold
for weighted conditional kernels by the absence of witnesses on
surviving originals, as in [R3](../round-3/CONSISTENT_CLOCKS.md).
Integrate first over **all** rows together, then over columns.
$$
 \int p(\gamma-m)
 \le\int_{\mathrm{active}}\ell_j(\gamma-d_j)
 \le l(\gamma^2-y^2).
$$
Here $\ell_j$ is the column live degree and the internal support
has degree integral at least $y^2$. In the nonempty case put
$r=l(\gamma+y)/U$ and $t=\gamma-r>0$, with $l>0$.
Division by $r$ gives
$$
 \int p \le Us+
 \int\frac{(\gamma-m)(m-t)_+}{\gamma-t}.
$$
The second integrand divided by $m>0$ is at most
$(\sqrt\gamma-\sqrt t)/(\sqrt\gamma+\sqrt t)$ by
$m+\gamma t/m\ge2\sqrt{\gamma t}$. This is at most
$(\gamma-t)/(\gamma+t)\le l/(U-l)$ since
$r/\gamma\le2l/U$. Now $\int m\le M$. Inactive columns
against unselected rows contribute at most $U(V-s)$ and
against selected rows at most $P$. This gives (2), including
the empty active case by inspection. If $l=0$ the active
strip is empty of lives. No cohort separately receives the
column nonincidence allowance $l(\gamma^2-y^2)$. Transposed
and earlier bounds on the same role enter by a minimum.

## Exact enclosure with a common absolute fill budget

Use [R7's continuous proof](../round-7/FOCUS7_CLOCK.md) with
[R8's signed large-cap check](../round-8/CORRELATED8.md).
Here are the changes and their justification. Suppose
$d\le\kappa\le D$, $D>0$. The old fill clock $u$ is fraction
filled. Instead use
$$
       v=1-\kappa(1-u)/D .
$$
Prepend the interval $[0,1-\kappa/D]$ of $v$ at $x=y=0$
with **zero** score increment. This interval is an integration
device only. It installs no pair and gives no score.
On the actual history $M\le D(1-v)$, and the fill term after
factoring out $z$ in [R4 (5)](../round-4/SEVEN_REGION_CLOCKS.md)
is exactly
$$
           -z\kappa W_d\,du=-zD W_d\,dv,\qquad W_d=1-\kappa-\ell.
$$
Consequently use the **upper** endpoint $D$ in the fill
multiplier on this rescaled clock. Changing just the multiplier
on the unscaled physical fraction would be unjustified.
On the preliminary interval the dead lower is zero.
Indeed at $x=y=0$ the actual state $\ell=1-\kappa$ has
$E=-\kappa$ and satisfies all live uppers using
$D(1-v)\ge\kappa$ and $d\le\kappa$, so the joint dead lower
and the direct dead lower are both at most zero. The grid
includes the zero lower. If $\kappa=0$ use the entire
preliminary interval and then run at $v=1$. The
other two rates and the baseline are unchanged.

The modified [reader](tail9.py) constructs a temporary copy
of the R7 integer checker with only three changes.

1. Admit $0<k,l\le3/4$. Properness is supplied. The R8
   large-cap proof uses $k,l<1$ and $|1-2k|,|1-2l|\le1$,
   including negative dead slopes. These bounds still hold.
2. Use $D$ in the fill multiplier as proved above.
3. At lower width $U>2l$ include (2) using that lower width,
   the upper remaining mass and the upper $P$. Likewise for
   the transpose. With widths and caps in units of $1/n$,
   the extra term in units $1/(n^2 S)$ is the ceiling of
   $l_{\rm int} S M_{\rm int}/[(U_{\rm int}-l_{\rm int})G F_0^2]$,
   where $M_{\rm int}=D_{\rm int}n^2(F_0-j)^2$ in fill cell $j$,
   $G=10^4,S=10^7$ and $F_0$ is the number of fill cells.
   Its ratio multiplier is below one. The numerator fits signed
   128 bits by $n\le512,D_{\rm int}\le400,F_0\le126$.
   Other [R7 integer bounds](../round-7/FOCUS7_CLOCK.md#integer-bounds)
   are unchanged.

For aspect interval $[a_0,A_0]\subset(.4326,1/2]$ let
$z_0=a_0(1-a_0)$ and $Z_0=A_0(1-A_0)$.
Take $n$ equal steps per radius and $v_j=1-(1-j/F_0)^2$.
Use maxima over **all** incident cells per edge, signed
propagation from the origin and terminal value $\Psi$.
The resulting normalized upper is
$$
 U_K=F_{\rm up}(a_0)-(z_0d)^2/2+\max(z_0\Psi,Z_0\Psi)
 \tag{3}
$$
rounded upward at $10^{-15}$. The R7 interpolation argument
applies since every upper rate bounds the same path in its
cell. The trilinear partial derivatives dominate each rate,
including negative rates, and tangential derivatives suffice
at faces. The interpolant integrates along absolutely continuous
clocks, also when coordinates advance simultaneously.
No per-window state substitutions or extra discretization
errors occur. At idle clocks the underlying contact sets are
unchanged up to null sets by monotonicity. In marked limits
the actual internal cumulative kernels and the residual omission
kernel give these clocks by their masses. Use the
[R4 marked-law argument](../round-4/SEVEN_REGION_CLOCKS.md)
and the R8 conditional live inequalities. This compares the
limiting objective directly, with the usual vanishing
repeated-label errors of finite sampling.

## Seven ranks suffice for global exclusion

Sort rows by decreasing $w$, breaking ties on an atomless
pullback. The following list uses whole deleted mass $e_j$
and retained row omission cap $k_j$. The last column gives the
normalized retained upper (3) in the successful case.

| $e_j$ | $k_j$ | $U_K$ |
|---:|---:|---:|
| .012 | .65 | .043681122841944 |
| .018 | .60 | .043613041160545 |
| .023 | .55 | .043552826980561 |
| .027 | .50 | .043496199065059 |
| .030 | .45 | .043437715748302 |
| .033 | .40 | .043398195841232 |
| .037 | .30 | .043309048403351 |

At least one index satisfies $|\{w>k_j\}|\le e_j$.
Otherwise on each disjoint rank interval $(e_{j-1},e_j)$,
starting at zero, the decreasing rearrangement exceeds $k_j$.
But
$$
 .01990=\sum_j (e_j-e_{j-1})k_j
   < \int_A w = a(1-h/(ab))
   \le .5004(1-4\cdot.24007)=.019875888 .
$$
This contradiction counts each omission once. For a successful
index delete **exactly** the first $e=e_j$, including enough of
a degree atom if needed. Set $c=1-e$. Then
$$
 \alpha=(a-e)/c<1/2,\qquad k=k_j,\qquad
 l\le.045\frac{.4996}{.4996-e},\qquad 0\le\kappa\le.04 .
$$
The column bound follows even if deletion removes no hole on
that column. The mean of the rows left behind cannot increase.
Apply (3) with $n=480,F_0=120$, caps rounded up to the next grid
multiple if necessary and aspect endpoints rounded out on $G$.

For clarity the reweighting only uses **one** successful rank.
In the four-label credit polynomial write $q_i$ for contribution
with exactly $i$ labels deleted. Then $q_0\le c^4 U_K$, since
ignoring exterior witnesses can only increase retained lives.
Multiplying deleted vertex weights by $v=1.001$ preserves
triangle freeness and the order after renormalization, so by
[R5](../round-5/UNIFORM_DELETION.md)
$$
 (1+(v-1)e)^4 C\ge\sum_i v^i q_i\ge vq-(v-1)c^4U_K .
$$
All coefficients $q_i$ are nonnegative. In particular the
argument needs no model for the deleted roots' separate paths.
The coefficient $v-(1+(v-1)e)^4$ is positive at every rank.
Thus uniformly over histories
$$
 C-q\ge
 \frac{[v-(1+(v-1)e)^4]B_--(v-1)c^4 U_K}{v}
 >5\cdot10^{-9}.
$$
The exact minimum of these seven lower bounds, recorded in the
[receipt](certificates/tail9.log), strictly exceeds the displayed
constant. Taking the supremum over suffixes is valid.

## Two all-order subdomains

Now require the additional upper $h\le.24013$.
For $w\le.75$, $\kappa\in[.0394,.0398]$ by (1).
Use (3) with the smaller side as first coordinate, both
orientations covered. At $n=504,F_0=126$ the two ceilings are
$.043648180582711$ and $.043644251498897$.

For the second subdomain it suffices by R8 to take
$.012\le e\le.015$. Delete precisely the rows of degree
strictly below $.55b$. Then $c=1-e$ and the retained smaller
mass $\alpha=(a-e)/c$ lies in $[.4919,.4944]$.
In retained units use
$$
 k=.45,\quad l=.0464,\qquad
 m=.0094\le\kappa\le M_0=.040,\qquad
 d_{\max}=.27942
$$
where the last is an upper on any deleted root's initial
spoke degree $d_i$ after dividing by $c$.
Indeed $l\ge.045\cdot.4996/(.4996-.015)$ and
$d_{\max}\ge.55\cdot.5004/.985$. The remaining whole omission
is at least $.4996\cdot.5004-.24013-.5004 e$, and its
denominator $(a-e)b$ is at most $1/4$. Sorting gives the
upper mean again. Use (3) at the same resolution to get
$U_K=.043287091157475$.

Here are the actual debits in the one-deleted-label role.
Use [R7's stopping proof](../round-7/STOP7.md) with the
[R8 one-sided improvement](../round-8/ROWTAIL8.md), retaining
the **same** column path for every deleted root.
At contact rank $s$ in core units (originals first) the
core originals available for contact credit have mass at most
$\min(z(1-\kappa),z-\beta(s-\beta)_+)$ for $\beta=1-\alpha$.
Indeed the contacted rectangle has area at least
$\beta(s-\beta)_+$ and its originals are dead.
Integrating costs at most
$T=(1-a_0/2)/4-a_0(1-a_0)m/2$, $a_0=.4919$.
Stop at first strict crossing of $s=\beta+l\alpha$, using
the right limit at a plateau. All original spokes to columns
are dead there since the contacted row mass exceeds $l\alpha$.
The root starts below this rank. At internal radii $x,y$ then,
the live fraction is at most
$$
 L=(1-x)(1-y)+kR_l(x)+lR_k(y),
$$
by selecting highest internal degree fractions $x,y$ and
bounding their low-degree masses by the
[R4 retreat](../round-4/BILATERAL_CONCENTRATION.md).
Future lives cannot increase. The remaining contact envelope
is $\beta(1-s)$ as $l\ge M_0$. Thus truncating it at $zL$
saves at least $a_0^2(1-l-L)_+^2/4$.

During earlier column steps a live mass $j$ of spokes
forbids all internal pairs between these and the original
$d_i$ neighbors. At column radius $v$ this implies
$\beta^2v^2\le\beta^2-2d_i j+j^2$. Integrating the smaller
root bound as in R8 against $\beta^2v\,dv$ up to $y$
gives $d_i\beta^2 y^2/2-[d_i^2-\beta^2(1-y^2)]_+^{3/2}/3$.
It increases in $\beta$, and in $d_i$ since
$3d_{\max}^2<1/4\le\beta^2$. With $b_0=1-a_0$ and
$d=d_{\max}$ the total excess over $T$ is therefore at most
$$
 d\left[\frac{M_0}{4}+\frac{x^2/4+b_0^2y^2}{2}\right]
 -\frac{[d^2-b_0^2(1-y^2)]_+^{3/2}}{3}
 -\frac{a_0^2}{4}(1-l-L)_+^2
 \le .01275 .
$$
The first term includes all earlier fills and row steps.
The [reader](tail9.py) proves the last inequality on 109 closed
dyadic leaves covering the full square. It rounds square roots
down in subtracted radicals and uses the R5 outward retirement
bound on each coordinate. Hence $W=T+.01275=.200087808367$
bounds the normalized one-root role. This role averages over
the normalized deleted population. Redemption of retained
credits at distinct contact events is counted by the contacting
root, with no per-root subtraction from the four-core budget.
By [R4's two-credit cap](../round-4/FOUR_LABEL.md) on at least
two deleted labels,
$$
 q\le c^4 U_K+ec^3 W+(1-c^4-4ec^3)/12.
$$
The derivative in $e$ is $c^3(W-4U_K)+3ec^2(1/3-W)>0$.
Substitute $.015$ and round upward, giving the claimed bound.

## Focus 2 applications and limitations

On each signature **L0L, L1L, H0L, H1L** remove (1) for global
maxima and the two all-order subdomains for competition with $B_*$.
This quantifies over any witnessing proper cut. A positive
internal bit on the pivot cut does not preclude another proper
cut. All retained chart constraints remain in force.

For explicit tests use the [R7 cyclic construction](../round-7/FOCUS7_WITNESSES.md)
with either of the following replacements for the two low groups.

| $x$ | $d$ | $y$ | $u$ |
|---:|---:|---:|---:|
| .014 | .19 | .022 | .325 |
| .024 | .24 | .012 | .314 |

Take $p=.4999$ or $.5001$, $b=p$ or $p+.0002$, $a=1-b$,
$h=.2401$, $q_0=.4405$, $w_0=.065$, $j=.002$.
The other row masses are
$r=((a-x-y)p+xd+yu-h)/(p-q_0)-j$,
$j$ and $a-x-y-r-j$, of degrees $q_0,q_0,p$.
Each row group is regular on both column classes of masses
$w_0,b-w_0$ at fraction equal to its degree divided by $b$,
except the $j$ group concentrates its omissions on the first
class at fraction $(b-q_0)/w_0$. Realize each rational fraction
by consecutive cyclic bins with a common even multiple of all
denominators. The reader checks all positive masses, column
degrees, density, defect, pivot direction, pivot deficit and
internal bit. The pivot originals meet proportion $p/b$ of
each column class, hence the pivot internal mass is $h(1-p/b)$.
These are examples of the chart signatures. They are not
claimed to pass every earlier exclusion.

The extreme mass is $x>.012$ and the two R8 degree tails at
$.416,.430$ both have mass $.036$. Both families obey the
new $.75$ cap. The second exceeds even the new $.015$ tail
threshold. For a direct overlap check split $x$ into twins
of equal masses, using the cyclic rule separately in each.
Matching row bins may have identical neighborhoods or,
by a half-turn on the second class, disjoint ones since
$2d<b$. Splitting a second time realizes both choices in
a single prefix. All column degrees are unchanged. These
examples test the estimates, while (2) itself imposes no
pattern on overlap.

One cannot independently debit shared core mortality to
each cohort. For example let two positive row groups both see
only the same proper column subset $N$, and let all remaining
rows see every column. Install contacts from both groups to
the same positive block of full rows before touching columns
internally. The core originals from those rows into $N$ die
upon the first witnessing contact at each row. Both groups
separately would explain the entire same loss. Neither (2) nor
the one-root comparison makes this double subtraction.

**Open.** This does not yield an all-order bound for arbitrary
large masses with individual omissions above $.75$. Nor is
there an implication from general Focus 2 data to (1).
The global argument would extend to wider cuts given
a disjoint-band sum exceeding the available row omission
and positive reweighting margins at every retained rank.
That requires new bounds on the retained histories if the
column cap is lost.

## Reproduction

Run **python3 -BS tail9.py** and compare stdout with
[the log](certificates/tail9.log) from this directory.
Requires the sibling rounds and their profile data plus GNU
C++17. The temporary checker verifies all ten grids. The
separate arbitrary-integer R8 propagation, with (2) and the
absolute fill budget inserted, cross-checks six small signed
grids. Option **--full** additionally compares every large
grid in Python. The arithmetic replay checks the constants,
not the continuous arguments.
