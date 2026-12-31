# M14 · Pricing several missing-degree thresholds at once

**Setting.** Use an actual triangle-free designated graph, finite or
marked. Normalize each side of a test cut separately to probability one.
Suppose the maximum relative omissions are $k,l<1/2$, respectively.
The sides are independent since every same-side pair has positive
opposite common neighborhood. Use a smaller pair of thresholds $k_0,l_0>0$.
Call rows and columns above those thresholds exceptional, of relative
masses at most $e_A,e_B$. There is no restriction on overlap of their
missing sets. All quantities in this note use these probability units.

Keep the installed pairs and the original labels. Let $x,y$ be the
internal radii, $U=1-x,V=1-y$ as in [the clock proof](SEVEN_REGION_CLOCKS.md).
If the active rows have mass $\alpha=x+t$, then $0\le t\le U$ by
capacity. An active row has positive installed internal degree $d$.
Let $j$ be its live original degree into any column set of mass at most $v$.

**Two tail constraints on a single label.** Each installed row neighbor
must still miss every column live at this row. In particular
$$
 j\le\min(k,v),\qquad
 d>l_0\Rightarrow j\le e_B,\qquad
 d>e_A\Rightarrow j\le k_0,\qquad
 d>l\Rightarrow j=0.                                           \tag{1}
$$
The first implication allows only exceptional columns. For the second
there must be a nonexceptional row among the neighbors, even for a
fractional installed kernel, since its weights are at most one. For the
last, no column has enough omissions. In the marked formulation these
are almost-everywhere statements by Tonelli applied to the zero
probability of a live original and two present witnesses, conditioning
on the three vertex marks. In particular no common witness is counted
as creating two losses. The argument concerns **surviving** incidence.

List as $0<d_1<\cdots<d_m=l$ the distinct values of
$\min(l,l_0),\min(l,e_A),l$ (omit zeros). On $(d_{i-1},d_i]$, starting
at zero, let $h_i$ be the smallest applicable cap from (1) with $v=1$.
Set $h_{m+1}=0$ and
$\Delta_i(v)=\min(h_i,v)-\min(h_{i+1},v)$. These numbers are nonnegative.
On active rows,
$$
 j\le\sum_i\Delta_i(v)1_{\{d\le d_i\}}.                         \tag{2}
$$
Exceedance tests are strict. Thus a row of degree exactly $d_i$ gets
the earlier, potentially larger cap. The same construction accepts
any finite list of exceptional-degree thresholds on either side.

## Selection and the price for excess activity

For $0<r<1$ let $w$ be the row mass at internal degree $>r$.
Counting its square, the low-degree active incidences and the extra
low-to-high incidences gives
$$
 x^2\le w^2+(r+\min(r,w))(\alpha-w).
$$
Replacing $\alpha$ by one yields a right side at most $r+(1-r)w$
(the difference for $w\ge r$ is $(1-w)(w-r)$). When $x^2>2r-r^2$ it
forces $w>r$, giving the second branch below. Select the highest
$x$ fraction of degrees, splitting ties. These are active. The selected
mass at degree $\le r$ is $(x-w)_+$, at most
$$
 R_r(x)=
 \begin{cases}
 x-(x^2-r)_+/(1-r), & x^2\le2r-r^2,\\
 x-r-\sqrt{x^2-2r+r^2}, & x^2>2r-r^2.
 \end{cases}                                                  \tag{3}
$$
Both expressions are nonnegative on their indicated intervals.
Put $A(v)=\sum\Delta_i(v)R_{d_i}(x)$. This bounds **selected** lives
into the indicated columns. Use $B(u)$ for the transpose.

For the entire active strip the low mass is at most $t+R_r(x)$.
If $x>r$ it is also at most $t(x+r)/(x-r)$. Indeed if $w<x$ the
count bounds $(x-w)/(\alpha-w)$ by
$(r+\min(r,w))/(x+w)\le 2r/(x+r)$, and $w\ge x$ is immediate.
Consequently for a chosen price $s$, start with slope $k$ and
intercept $A(1)$. One can remove the intercept term
$\Delta_i(1)R_{d_i}(x)$ by spending another $2d_i\Delta_i(1)/(x-d_i)$
of slope when $x>d_i$. For **any** set of such trades with total slope
at most $s$, the remaining intercept $T_A(s)$ gives
$L_A\le st+T_A(s)$ on all active rows. Omit the option when $s<k$.
This is a joint bound on one strip. The same excess activity is
multiplied by the **sum** of the slopes.

## State upper

Let $\ell$ be live cross mass, $\kappa$ the initial relative mean
omission, $W_d=1-\kappa-\ell$ dead mass, and $E=\ell-UV$.
Writing $w'$ for excess column activity, use the following together
with [the earlier bounds](../round-3/CONSISTENT_CLOCKS.md).
$$
\begin{aligned}
 W_d&\ge x-\kappa-A(1),\qquad W_d\ge y-\kappa-B(1),\\
 E&\le\min\{ A(V)+B(1), B(U)+A(1),\\
 &\qquad A(V)+T_B(U), B(U)+T_A(V), T_A(V/2)+T_B(U/2)\}.          \tag{4}
\end{aligned}
$$
For the first line selected rows have at least $x-\kappa$ original
incidence. For the next line separate selected columns, selected rows
against the remaining columns, and the unselected rectangle. For the
last line count all active columns first. Their price $Uw'$ cancels
the reduction from $UV$ to $U(V-w')$ on remaining columns against
unselected rows. Transpose both counts. Finally the inactive rectangle
has mass $(U-t)(V-w')$ and $2tw'\le Vt+Uw'$. This proves the last bound.
A cheaper valid selected-strip upper may replace $A(V)$ or $B(U)$
wherever used. Bounds on the same incidence enter through minima only.

[The exact application](FIVE_CLASS_THEOREM.md) controls simultaneous
concentration on two exceptional sets with total whole mass below .05.
It uses profile bounds in addition to concentration. To see why a
percentage alone loses information, a missing rectangle of sides
$.01$ and $.3$ may put **all** holes in .01 exceptional mass
and still have larger maximum relative degree than the certified range.
The construction is a limitation of this sufficient test.
No general 70%, 80% or 90% threshold is asserted.
