# A stronger reciprocal price and a closed low-density exclusion

**Theorem (M20, all orders).** For triangle-free designated originals
of unordered density $.1997\le h\le .2001$ and every suffix,
$$
 q_n-h/(2n^2)\le .043724416332481131.
$$
This also bounds the limiting envelope on that closed slab. Combined
with [the old density bound](../../e6-chain/levels/README.md), every
$h\le .2001$ has limiting upper $.043726<B_*$. The new portion
includes the full $.1997$–$.2$ slab of the outer cover. There is no
minimum degree, prescribed-cut or maximizing hypothesis.

## 1. Pay the smaller degree with a larger correction

Use the notation and allocation in
[the reciprocal-moment proof, §§1–4](../../e6-chain/MOMENT.md).
At any actual snapshot write $z$ for the minimum missing degree
(counting self), clipped above at $1/2$, $p=1-z$, $\mu$ for mean
missing degree, $M$ for any set of nontriangular marks of mass $L$,
$w$ for the smaller current endpoint degree on each mark,
$R=\int_M 1/w$, $F_z(w)=p/w+w/z-2$.
Here is a stronger bound.
$$
 \mu-z\ge \int_M F_z(w)+2(1-R/z)_+\int_M (w-2z)_+.          \tag{1}
$$
Indeed if $R\ge z$ or $z\ge1/4$, the old [edge price](../../e6-chain/EDGE_PRICE.md)
suffices. Otherwise take
$B(s)=2(\min(s,1-s)-2z)_+$ throughout that allocation.
In particular the outside incidence with omission $s$, marked
degree $g$, and inside neighbor with crossing marked degree $u$
and current degree $t$ receives
$$
 (s-z-RB(s))/g+B(s)u/t.
$$
The omitted set of a maximum-degree vertex is the inside cover.
Since $\int_{\rm inside}u/t\le R$ (use zero at $t=0$), each
outside vertex spends at most $s-z$. The numerator is nonnegative
since $B(s)\le 2(s-z)$ on $s\ge z$. Inside, pay the unchanged
internal price $\kappa(t)$ of (4) there and divide the remaining
budget among crossing marks. The desired price is
$F_z(w)+(1-R/z)B(w)$. A mark with $w\le z$ is covered as before.
For an internal mark with $w>z$, §3 there pays a surplus at least
$(w-z)\min(1,(p-w)/w)/z\ge2(w-z)\ge B(w)$.

On a crossing mark with inside internal marked degree $d$, assume
$z<t\le s<p$. The price lower bound (8) there is still valid since
$g\le z-d$, and is nondecreasing in $s$ because $B$ is
2-Lipschitz and $(1-2R)/(z-d)\ge2$. The cases $B(w)=0$ use the
same endpoint estimates of §§4.1–4.2 there. Two new checks are
needed when $B(w)>0$.

**Inside degree smaller.** Reduce $s$ to $t=w$. Put
$e=t-z$, $b=p-t$, $B=B(t)$, $D=d/z<1$, $r=z/t<1/2$,
$U=u/t\le1-rD$. Subtracting the desired price leaves at least
$$
 \frac{(e-RB)D}{z(1-D)}+\frac{b-d\kappa(t)}{tU}
                           -\frac bt-B(1-U).                  \tag{2}
$$
At $U_0=1-rD$, the last three terms are at least
$-De/(t(1-rD))-BrD$, since $\kappa(t)\le b/t+e/z$.
Decreasing $U$ can lose at most
$$
 B\frac{(U_0-\sqrt{1-D})_+^2}{U_0}\le BD^2/(1-rD).
$$
Indeed for $A=(b-d\kappa(t))/t$ the minimizer of $A/U+BU$
is $\sqrt{A/B}\ge\sqrt{1-D}$, using $\kappa(t)\le b/z$
and $B\le1-4z\le b/t$. The exact loss uses
$(U_0-\sqrt{A/B})_+^2$ in the numerator. If $D=0$ this already
suffices. Otherwise multiply (2) by $z(1-D)/(eD)$. The lower
bound is at least
$$
 1-r-z(B/e)\left(1+r+\frac{D(1-D)}{1-rD}\right)
 \ge 1-r-2r(1-2r)/(1-r)>0 .
$$
Here $z\le r/2$, $B/e=2(1-2r)/(1-r)$, the parenthesis is at
most 2, and $1-4r+5r^2>0$.

**Outside degree smaller.** Write $a=1-s=w$, $e=a-z$,
$b=s-z\ge e$, $B=B(a)$, $D=d/z$, $U=u/s\le1$. Subtract
the desired price from (12) of the old proof. The lower bound is
$$
 F_z(s)-F_z(a)+\frac{(b-RB)D}{z(1-D)}
             +\frac es\left(\frac{1-D}{U}-1\right)-B(1-U).
$$
The last two terms together are at least
$-(B-e/s)_+-(e/s)D/(1-D)$, since
$(1-D)/U+U-2\ge-2(1-\sqrt{1-D})\ge-D/(1-D)$.
Now $(b-RB)/z\ge2e\ge e/s$. Finally $z<a/2$ implies
$zp/(as)\le(1-a/2)/(2(1-a))\le3/4$. Thus
$$
 F_z(s)-F_z(a)=(1-2a)(1/z-p/(as))\ge1-2a\ge(B-e/s)_+
$$
by $B\le2e$ and $e\le s$. This proves (1). All prices are paid
within the same snapshot budgets. For rational fractional marks
one may blow up equally, retaining the same unmarked graph and
marking the requested fractions of pairs. This preserves all
endpoint degrees and costs.

## 2. Consequences on a single rank history

For precision, the following specifies the changes to
[the level proof](../../e6-chain/levels/README.md), hereafter
Levels. Keep the actual order and use all of Levels §§1–2, so
$$
 q_n-h/(2n^2)=h(1-h)/2-\tfrac12\int_0^h\mu(l)\,dl.
$$
Use $N=10000$ equal bins of reverse last-live rank. At bin $i$
retain marks of ranks in $(0,L]$, $L=ih/N$, each with its actual
pair of endpoint labels. Use ordinary price $F_z$ (all $c_{ij}=1$)
except where $i h_+/N\le .03$ on the density slab $[h_-,h_+]$.
For these late bins $i>0$ take $r=L/.36\le\sqrt{L/2}$.
By Cauchy and convexity (1) adds at least
$2L(1-R/z)_+(L/R-2z)_+$. For $R\le\sqrt{L/2}$ the two factors
cannot both be negative. The tangent at $r$ to
$2L(1-X/z)(L/X-2z)$ is therefore valid by convexity in $X$.
It remains valid for larger $R$, since this tangent is nonpositive
at $\sqrt{L/2}$ with nonpositive slope. The resulting per-mark price
at $v=\log w$ is
$$
 G(v,z)=(1-z-k)e^{-v}+(e^v-\ell)/z-2+4(.36-z),\qquad
 k=.2592-4L,\quad \ell=2L.                                    \tag{3}
$$
Round $k,\ell$ **up** over the density slab to multiples of
$1/S$, $S=10^{13}$, as in [the checker](degree_history.py).

Use the reference formula (5) in Levels and the rounded $k_i$.
For $i>0$ the program verifies $a_j\ge 1/3$, nondecreasing
$Z_i\le1/2$ and, on late bins, $\ell_i\le Z_i\le.15$,
$.1392\le k_i\le.2592$, $\ell_i\le.06$ and
$\ell_i\le2.002 i h_-/N$. Here $\ell_i$ is the price parameter,
not a logarithmic average. Ordinary supports are exactly Levels §4.
For (3) the same supporting inequality (6) there holds, including
$(z-Z_i)^2/(16Z_i)$. To check it, the prescribed log slope is
$P=a_j/Z_i-(1-Z_i-k_i)/a_j>-.1$. Minimize $G(v,z)-Pv$
over $v$ and write $e^v=zx$ there. Then
$D=(1-z-k_i)/z\ge.4816$, $x(x-P)=D$, so $x>.64$.
The minimized second derivative times $z^2$ equals
$$
 2(x-\ell_i/z)-(x^2-1)^2/[x(x^2+D)].
$$
Throughout the segment from actual $z$ to $Z_i$, one has
$\ell_i/z\le2.003$ since the cover implies $z\ge L$ at
the actual graph. Also $z\ge.7408/(1+x(x+.1))$.
For $x\le1$ use $\ell_i/z\le.18$ and bound the negative
term at $.64,.48$. For $1\le x\le4.1$ the expression is at least
$x-.12(1+x(x+.1))/.7408$, concave with both endpoints above
$1/16$. For larger $x$ use $x-2(2.003)>1/16$. Integration as
in Levels §4 proves the stated support.

The slope signs in each column again change at most once from
positive to negative since $Z_i(1-Z_i-k_i)$ is nondecreasing,
using $Z_i\le.15$ on late bins. Their sum is zero by the exact
reference formula. The log degree is nonincreasing in reverse
rank **for each individual original**, proving Levels (7) without
any exchange of witnesses, endpoints or installed edges. Neither
clock nor support mobility is inferred from the projection.

## 3. Integer certificate and endpoints

Use Levels (8) with late intercept term $1.44i$ replacing
$2i\theta_i/5$ and negative slope magnitude term $4i$ replacing
$i\theta_i$. The integer script uses the common scale $SN10^6$
instead of $8SN10^6$, since all coefficients $c_{ij}=1$.
In (8) $A_i=\sum_{j\le i}a_j-i\ell_i$ is rounded down in units
$1/S$ and up by adding $2i$ integer units. $B_i=\sum_{j\le i}1/a_j$
is rounded down using $a[j]+2$, valid jointly in both terms
since $1-k_i-z\ge0$. The references are certified by integer
square roots enclosing $Sa_j$ in $[a[j],a[j]+2]$ using the two
denominators $\sum_{i\ge j}\lfloor S/Z_i\rfloor$ and that sum
plus $N-j$. The cover floor uses the first square-root bound in
Levels (2), rounded down. The script rounds the intercept down
and negative slope magnitude up. It retains the better of minimizing
the linear term at the adverse endpoint and completing the square
over all $z$. The infimum of the unrounded relaxed row over fixed
$z$-bounds is concave in $h$ by affinity at fixed $z$. Use the
chord between endpoint lowers and maximize the resulting quadratic
as in Levels (9). Ceiling to units $10^{-18}$ is included.

The three printed rows in [the log](global_round4.log) give the
closed endpoints in millionths, $N$, least lower log-reference
**degree** and last $Z$ in units $1/S$, both lower sums in units
$1/(N^2 S10^6)$ and the score upper. The largest is the displayed
theorem. Boundary sequences are allowed by the argument after
Levels §7. In detail, $h_n\to h$ changes the lower floors and
the required price coefficients by $o(1)$, with integrated error
$o(1)$ since $L/z\le1$ and $\int_M1/w\le1$ by charging smaller
endpoints. The tangent range has slack $L\le.03<.36^2/2$ and
the $2.003$ bound still holds. The chronological cancellation
holds before taking limits. Marked-kernel sampling and strict
comparisons then give the same upper on every admissible marked
law, exactly as in Levels. No Betti transfer or new compactness
hypothesis is used here.
