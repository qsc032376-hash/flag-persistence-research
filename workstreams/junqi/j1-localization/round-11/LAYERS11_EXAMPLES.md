# H57 · What the layers add to the moments

## A matched pair with different retention behavior

The two examples below agree exactly on $h,\sigma$, side masses,
maximum pivot degree, full-row mass, pivot internal mass, and even
the first and second degree moments **separately on each side**.
One has the [H57](LAYERS11.md) retained core. The other cannot have
either this core or any of the retained cuts in the [H49 table](../round-10/BILATERAL10.md).
The obstruction concerns the information needed for those tests.

Take a proper bipartition into halves. On one side use full rows
of mass $r=.01$, rows $X$ of mass $x$ and rows of mass
$u=.49-x$. On the other side take $Y$ of mass $y$ and a
remainder of mass $w=.5-y$. Give $X,Y$ degrees $d,t$.
Fix $h=.2401$. Use the successive relative edge densities
$$
 \begin{pmatrix}
 1&1\\
 0&d/w\\
 (t-r)/u&(h-r/2-xd-y(t-r))/(uw)
 \end{pmatrix}.
$$
All entries are in $[0,1]$ by the [rational checks](layers11.py).
Each block can be realized as binary biregular by equal subdivision
of both parts into $N$ pieces and using a cyclic band of width
$N$ times the indicated rational density, with $N$ a common
denominator. A full row has the opposite half as independent
pivot neighborhood, hence canonical crossing deficit $.0099$
and zero internal cost.

1. Use $(x,d,y,t)=(.015,.20,.042,.358)$. The two unnormalized
   second moments and the defect are
   $$
   s_A=\frac{5534291}{47500000},\qquad
   s_B=\frac{132797917}{1145000000},\qquad
   \sigma=\frac{165509799}{21755000000}.
   $$
   Use $X,Y$ as the two tags at their indicated degrees.
   The two left sides of H57 (2) are bounded above by
   $.018105567557905$ and $.000006654787625$, respectively.
   Thus the H57 global exclusion applies.
2. Set $d=.291$, $t=.290$. Put
   $\mu_A=(h-r/2)/.49$, $\mu_B=h/.5$,
   $v_A=(s_A-r/4)/.49-\mu_A^2$, $v_B=s_B/.5-\mu_B^2$.
   The two-point variance identity gives
   $$
   x=\frac{.49v_A}{v_A+(\mu_A-d)^2}=\frac{5638923}{177430355},
   \qquad
   y=\frac{.5v_B}{v_B+(\mu_B-t)^2}=\frac{2613247}{143298380}.
   $$
   Indeed, for a two-point law of mean $\mu$ with lower value $d$
   of probability $p$, the other value is $(\mu-pd)/(1-p)$
   and the variance is $p(\mu-d)^2/(1-p)$.
   Every retained vertex would need original degree at least
   $$
   \min\{.475\cdot.95\cdot.80,\ .486\cdot.975\cdot(1-.3425)\}>.291.
   $$
   This holds for every cut on the retained set, even after
   relabeling and splitting atoms. All of $X\cup Y$ must therefore
   be deleted. But
   $x+y=50868714950297/1017019297372996>.050$.
   Also no vertex has degree at most $.28$.

Both examples lie inside the Focus 2 density and defect intervals.
The second one has relative maximum caps $.425,.425$, exceptional
part probabilities below $.065,.038$ and relative ordinary
omissions $24993/1757690<.015$ and $228673/9074125<.026$. It
admits the alternative H58 clock [profile P](FOCUS11_CLOCK.md).
In particular the counterexample to a moments-only retention
implication gives no evidence for a score violation.

## Applying H57 to twelve controls on the pivot cut

Use the [H58 D and E constructions](FOCUS11.md), including the
two odd cases of each family. The following computation uses the
canonical pivot and full degrees. Denote the displayed column mass
by $b_d=p+\delta$, $a_d=1-b_d$, with pivot degree $p=.4999$
or $.5001$ and $\delta=0$ or $.0002$. Put
$h=.2401$, $y=.042$, $r=.01$. Use the parameters

| Family | $t$ | $x$ | $m$ | $m_1$ | Odd internal mass $I_d$ |
|---|---:|---:|---:|---:|---:|
| D | .00175 | .015 | .300 | .390 | $(x-t)^2/40$ |
| E | .0053 | .0138 | .303 | .398 | $t^2/40$ |

The proper versions have $I_d=0$, and odd versions use only
$\delta=0$. Crossing degrees of the first and second low-row
groups are $d_1=b_d-m_1$ and
$d_2=[x(b_d-m)-td_1]/(x-t)$. The low-column degree is
$u=a_d-.142$. Add $2I_d/(x-t)$ to $d_2$ in D and $2I_d/t$
to $d_1$ in E for the full degrees.

The pivot meets fraction $p/b_d$ of each column group with
constant column degrees within groups. Its independent side
has mass $p$. The internal mass on the complement is therefore
$I=h-(h-I_d)p/b_d$. Use tags on the two low-row groups of
masses $t,x-t$ and on the pivot's low columns of mass $yp/b_d$,
rounding each of the three full degree thresholds **up** to a
multiple of $.0001$. Reconstruct $\sigma$ from the actual degrees,
including the two untagged groups of crossing degrees
$$
 \frac{h-I_d-rp-td_1-(x-t)d_2}{a_d-r-x},
 \qquad
 \frac{h-I_d-yu}{b_d-y}
$$
with $d_1,d_2$ here in crossing units. The [exact log](certificates/layers11.log)
checks H57 (1) and gives the following upper bounds on the
two left sides of (2), maximized separately.

| Family | Removal bound | Internal and shortfall bound |
|---|---:|---:|
| D | .018798651452622 | .000260288939451 |
| E | .018836273111347 | .000624523156304 |

This certifies (3) for all twelve prefixes independently of
the H58 all-order clocks. The same conclusion holds under
variations retaining the nested inequalities and aggregate tests.
This check does not establish coverage of a whole signature.
The remaining question for this method is whether other joint
constraints force an admissible tagging or another good retained
cut when the low groups are smaller, more diffuse, or hidden by
internal incidence.

## A continuous family outside the individual cap tests

Use the same proper matrix as in the first example with $r=.01$,
allowing the following independent **closed** intervals.
$$
 |h-.2401|\le10^{-6},\qquad
 \|(x,d,y,t)-(.019,.2215,.036,.358)\|_\infty\le10^{-5}.
$$
This time no equality of second moments across inputs is assumed.
For real block densities one may take the indicator that the sum
of local uniform coordinates modulo one is below the block density.
All blocks remain feasible. These examples have $p=.5$, pivot
internal mass zero, and crossing deficit $.25-h$.

Here are details of the [interval calculation](layers11.py).
Use subscripts $-,+$ for lower and upper endpoints, taking the
opposite endpoint for a subtracted term. The ordinary row and
column degrees are $f_0=(h-r/2-xd)/u$ and $g_0=(h-yt)/w$.
For lower bounds divide lower numerators by upper denominators
and reverse for upper bounds. The bottom right matrix numerator
ranges from $h_- -r/2-x_+d_+-y_+(t_+-r)$ to
$h_+ -r/2-x_-d_--y_-(t_--r)$, strictly between $0$ and $u_-w_-$.
All other entries are immediate from the endpoints.
Subtracting the positive terms at the appropriate endpoints in
$$
 \sigma=h-r/4-xd^2-u f_0^2-yt^2-w g_0^2
$$
places $\sigma$ within $[.007580219557170,.007631606699614]$
inside Focus 2. Take the two tags of masses $x,y$ at actual
degrees $d,t$. Then $I=J_0=0$. To bound $T$ from above use
$$
 .01(.5-\theta)^2+u_+\max_{\pm}(f_{0,\pm}-\theta)^2
                   +w_+\max_{\pm}(g_{0,\pm}-\theta)^2.
$$
The two left sides of H57 (2) are at most $.020209213697533$
and $.000002569743638$, giving (3).

The following failures hold on **arbitrary** cuts in the
respective aspect ranges.

* The H49 table requires deletion of all $X,Y$, since
  $t_+<.475\cdot.95\cdot.80$. But $x_-+y_->.050$.
* [H53 A](../round-10/FOCUS10_CLOCK.md) and [H58 P](FOCUS11_CLOCK.md)
  fail because each vertex would need degree at least
  $.4996\cdot.475>d_+$.
* For H53 B and C and H58 D, E, F, G and T, every vertex in $X$ must
  be on the row side because all column caps are at most $.30$.
  It must be exceptional there because all ordinary row caps
  are at most $.025$. The permitted mass is at most
  $.5004\cdot.035<x_-$.

Thus the nested test adds a global exclusion beyond **these**
specific criteria. This comparison leaves unrelated tests open
and gives no uniform upper below $B_*$ on this family.
