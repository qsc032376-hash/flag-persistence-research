# M15 · Seven simultaneous stocks, three independent integration variables

## Chronology and accounting

Use the five classes of [M11](FIVE_CLASS_CORE_BUDGET.md). Partition the
suffix into internal insertions on $A_0\cup U$, internal insertions on
$V$, all internal $A$ insertions touching $X$, all internal $B$
insertions touching $Y$, and fills on $XV,UY,UV$. The third and fourth
classes include $XX,YY$ respectively. All $XY$ pairs are originals.
This is exhaustive and disjoint. In particular an $XV$ insertion is
only a fill. For more general cuts retain all actual crossing holes.

For each of the first four regions keep the increasing kernel of installed
pairs. For the other three keep the decreasing kernels of unfilled pairs
and their masses $M_{XV},M_{UY},M_{UV}$, divided by $z=ab$. At a shared
endpoint use the sum of its remaining degrees into the disjoint blocks,
not a separate fresh degree budget for each block. With side labels
fixed, the active sets are the unions of endpoints of internal pairs.
They are nested. An idle side has a fixed internal kernel and endpoint
set almost everywhere by monotonicity. Each surviving original sees
the same actual missing pairs on all incident strips. The bounds below
eliminate these stocks **after** imposing the pointwise inequalities of
[M14](BILATERAL_CONCENTRATION.md). No exchangeability within a class
and no gluing of maximizing cell states is required.

Sum the first and third masses in whole units to $a^2x^2/2$, the
second and fourth to $b^2y^2/2$. Sum the remaining relative holes
to $M$. Use $u=1-M/\kappa$, $\kappa=D/z>0$. Put
$U'=1-x,V'=1-y$ (written $U,V$ below, separate from the class names),
$\ell$ for live originals in cross units, $W_d=1-\kappa-\ell$,
$E=\ell-UV$. In finite graphs with $N$ vertices use $q=q_N-h/(2N^2)$
where $q_N$ counts post-insertion credits divided by $N^4$.
Interpolate the changing clock on each slot and use the post-state
for counts. This only increases the available internal masses and
decreases $M$ relative to the interpolated values. Append zero-credit
internal increments to finish at unit radii with $\ell=0$.

**Continuum comparison.** The upper is
$$
 F(a)-D^2/2+z\int\big[
 (a^2x E-H_b(y)-J_A)\,dx+
 (b^2y E-H_a(x)-J_B)\,dy-z\kappa W_d\,du\big].                 \tag{5}
$$
Here $H_b(y)=b^2y(3/4-y)_+^2/3$, $\pi_a(x)=a^2w(1-w)$ with
$w=\max(x,3/4)$ and $J_A=\int_y^1(\pi_b(v)-\pi_a(x))_+\,dv$.
Transpose for $H_a,J_B$. Indeed the prefix and provisional full
fill credits give $h^2/2+hD=z^2/2-D^2/2$. Subtract actual dead
incidence once at fills. In the internal reference with live fraction
$UV$, each pair of opposite ranks contributes the earlier rank's
raw priority $a^2x(1-x)$ or its transpose. Pooling earlier opposite
ranks to $\pi$ adds their primitive difference $H$ against each clock.
Replacing the earlier pooled value by the larger adds $J$. Merging
the nonincreasing priorities with each plateau intact attains this
reference optimum. This is [CONTACT (2)–(3)](../contacts/CONTACT.md)
with the **whole** priority integral.

In a marked law the cumulative birth masses are absolutely continuous
by the uniform time marginal. The square root of an increasing
absolutely continuous mass is absolutely continuous by integration
away from zero followed by monotone convergence. The zero probability
witness constraints apply by conditional independence of pair marks
and Fubini, including if there is unused lifetime. Equivalently
the terminal bound transfers to any sequence with that limiting
prefix by [marked compactness](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
on a common pullback retaining the cut. One may first raise tags
to the prefix end by triangle-freeness. The finite correction tends
to zero. The artificial finite terminal slots have $E=-UV$, so every
unsigned upper below holds and the dead lower bounds are at most
$1-\kappa$.

## Enclosures used by the verifier

The earlier [trim and strip proof](../round-3/CONSISTENT_CLOCKS.md)
gives the following additional state bounds. Write $C_l(x)$ for its
trim price, $r=\min(x,l C_l(x))$, $s$ its transpose, and $p_A(c)$
for the price above $ct$ at rate $c$ on active rows. Specifically
use zero for $x>l$ and $c(x-l)\ge k(x+l)$, otherwise
$[1-x(1-2k/c)/l]_+$ for $c\ge 2k$, or
$(\lambda+\lambda^{-1})/2$ for $k<c<2k$, $\lambda=c/k-1$.
Discard unavailable options. Put
$P=\min(r\min(k,V),A(V))$ and $Q$ its transpose.
Bounds used in addition to M14 are
$$
\begin{aligned}
 E&\le fM,\ P+p_B(U)M,\ Q+p_A(V)M,\ Us+Vr+rs,\\
 f&=\min(C_l+C_k,\ C_k+p_A(V),\ C_l+p_B(U),\
                    p_A(V/2)+p_B(U/2)),\\
 E&\le r\min(k,V)+ls+(l-U)_+V,\quad
       s\min(l,U)+kr+(k-V)_+U,\\
 W_d&\ge(1-2k)x,\ (1-k)x-kr,\ x-\kappa-kr
       \quad\text{and transposes}.
\end{aligned}                                                  \tag{6}
$$
The first two lines use selected strips or active strips against
their complements as in M14. The third and fourth use the
[three-clock bounds](../refinement/THREE_CLOCK.md) unchanged.
For instance active columns of mass $y+w$ cost at most $l(s+w)$
and leave inactive width $V-w$. Keep also the signed upper
$E=1-\kappa-UV-W_d$ from every dead lower and, for fills,
the converse lower on $W_d$ from an upper on $E$. These are
alternative inequalities on **one state**.

In [five_class_certificate.py](five_class_certificate.py) the input
tuple is $(n,F_0,nk,nl,Ga_-,Ga_+,G\kappa_-,G\kappa_+,nk_0,nl_0,
ne_A,ne_B)$ with $G=10^4$, $S=10^7$. The radius grid has $n$ steps,
divisible by four. The fill grid is $u_t=1-(F_0-t)^2/F_0^2$.
Use the [H17 signed rounding](../round-3/FOCUS2_CLOSURE.md)
and [H19 details 1–5](../round-3/MOMENT_POTENTIAL.md). In particular
all cells are closed. Upper $M$ is $\kappa_+(F_0-t)^2/F_0^2$,
all live uppers are rounded up at scale $n^2S$, dead lowers down.
The following points specify all the additional operations.

1. In (3) of M14, sret uses the upper endpoint for the initial $x$
   and lower for the subtracted term on branch one. The bound from
   $w\ge (x^2-r)/(1-r)$ holds on both branches, so a cell straddling
   the transition is safe. On branch two the expression decreases.
   Round the radical down by integer square root. Use scale $nS$.
   In data, the differences of successive retreats are just a
   telescoping evaluation of $\sum\Delta_i(v)R_{d_i}$. Round each
   retreat upward against **nonnegative** $\Delta_i(v)$. No claim
   on individual differences is needed. Take the larger width.
2. In bill, prices use lower widths and lower radii, and the slope
   increments are rounded up in units $1/(n\,\mathrm{den})$ with
   denominator multiplier 1 or 2. The code makes only affordable
   trades and drops the corresponding intercepts. For a dead bound
   $x-\kappa-A(1)$ freeze upper $A(1),\kappa$ and minimize $UV+x$
   with upper $y$ then lower $x$. Transpose as needed.
3. Keep the earlier plateau debit. For the remainder of $J_A$
   sum over $m=\max(3n/4,j+1)+1,\ldots,n$, where $j$ is the lower
   $y$ index. Each complete interval contributes at least
   $[(1-a_+)^2m(n-m)-a_+^2 w(n-w)]_+/n^3$,
   $w=\max(3n/4,i)$ for lower $x$ index $i$. This is the right
   endpoint on a descending tail against the largest earlier
   priority. The omitted $m=n$ term is zero. Multiply by $48SG^2$
   when using side masses in real units. Transpose for $J_B$.
4. Multiply a nonnegative upper on $E$ by upper $a^2x$ and a negative
   upper by lower $a^2x$, and similarly on the other side. Multiply
   the dead lower by $-a_-(1-a_-)\kappa_-$. Multiply by the actual
   positive step widths. All increments use integer denominator
   $48n^4G^3SF_0^2$.

For each directed grid edge take the maximum over the incident cells
in the two transverse axes, even if all four increments are negative.
Start at zero. At each node take the largest predecessor value plus
its signed increment, with no zero floor. Interpolate the values
trilinearly in **actual** $x,y,u$. Inside each cell a partial derivative
is a convex combination of four parallel edge slopes, hence dominates
that cell's rate. The interpolant is Lipschitz on this finite mesh.
On the finitely many faces use the tangential derivatives since an
absolutely continuous coordinate has derivative zero almost everywhere
on each level set. Integration along the actual history now proves
(5) with the terminal node replacing the integral, for simultaneous
advances, corners and idle intervals. No unknown window, rounding
or path discretization error remains.
