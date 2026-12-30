# L03 · A replacement proof at six percent

For $.42\le a\le .5$ and $b=1-a$ both **weighted** missing degree
caps in [CONTACT](../contacts/CONTACT.md) can be raised to $K=.06$,
retaining the full conclusion
$$
 q\le F(a)-D^2/2-D^3/(6a^2).
$$
In the limiting support version the same two **support** caps .06
and another $\delta\le .01$ mean weighted omission inside that
support give the full square and cubic factor at least $.9984$,
improving to $1$ when the outside-support hole fraction is at least
$.15\delta$. The old .05 support theorem with $\delta\le.05$
remains useful. The two domains are incomparable.

Use the definitions, finite self correction $q=q_n-h/(2n^2)$,
marked-limit interpretation and identities (2)–(4) in CONTACT.
They use the actual labelled history, including installed pair
lists and their nested endpoint unions on both sides. A fill with
$Z=\max(x,y)$ has debit $zW$ in bracket units per unit fill
fraction, with $z=ab$, $W\ge(.88 Z-\delta)_+$ by the proof of
CONTACT (5). For direct caps use $\delta=0$ and count every
unfilled cross pair in $M$. For support caps apply CONTACT §5:
$M$ counts only unfilled pairs outside support, the live degrees
are weighted, and the debit inside support may be dropped. All
claims below keep this same choice. In particular the square
charges the sum of the two hole sources before squaring.

## 1. Two strip estimates

Write $U=1-x,V=1-y$, $P=UV$, $\alpha=x+t,\beta=y+s$.
Let $L_A$ be live mass on active rows. If $V\ge.10$, then
$$
 L_A\le Vt+M .                                                   \tag{A}
$$
For $\alpha>0$ set $j=x/\alpha$. The argument for CONTACT (6),
using the active independent set of §5 there, gives
$$
 L_A\le K(1+j)t+\sqrt{1-j^2}\,M.
$$
Indeed in $\alpha L_A$ the degree-complement terms cost at most
$K(\alpha^2-x^2)$ and the degree terms at most
$\sqrt{\alpha^2-x^2}\,M$. Active rows live at a fixed column form
an independent set, and each has internal degree at most the
missing mass of that column among active rows. This proves (A)
if $j\le2/3$. Otherwise apply the
[unrestricted trim estimate](../ranks/README.md) to the internal
graph restricted to the active rows, of relative radius at least
$j$. Keeping its $t$ mass of lowest-degree rows in whole-side
units gives
$$
 L_A\le Kt+(2/j-1)M .
$$
In detail, normalize the active rows to unit mass. At a column
missing mass $m$ among them in whole-side units, each live row
has internal degree at most $m/\alpha$ in this normalization.
The trim bound outside the lowest $1-j$ fraction is
$(2/j-1)m/\alpha$. Undoing the normalization cancels $\alpha$.
For the retained $t$ rows use their individual live caps.
Combine the first estimate with weight $\lambda=2/(3j)$ and
the second with weight $1-\lambda$. The $t$ coefficient is
$.10$, the $M$ coefficient at most
$$
 .75\lambda+(1-\lambda)(3\lambda-1)
 \le(19/4)^2/12-1<1,
$$
since $\sqrt{1-j^2}\le.75$ here. The empty case is immediate.

Now suppose $y\ge.76$, $x\le.90$. Let $w$ be the strong row
fraction for internal threshold $K$, $v=x+t-w$ the weak active
fraction and $r=(x-w)_+$. Put $z_0=.071$. As in CONTACT (4),
for $x>K$, $r\le 2K t/(x-K)$. Applying this also on the
column side bounds active-column live mass by
$K(y+K)s/(y-K)\le z_0s$. Assign double-active pairs to columns.
Using $v\le t+r$ gives
$$
 \ell-P
 \le Kr-(U-z_0)s-(V-s-K)_+ t
 \le Kr-(V-K)_+\min(t,U-z_0).                                  \tag{B}
$$
The second inequality uses $s+(V-s-K)_+\ge(V-K)_+$.
Because $t\le U$, this yields
$$
 \ell-P\le r\left[K-
 (V-K)_+\left(1-\frac{z_0}{U}\right)
             \frac{(x-K)_+}{2K}\right]_+.                     \tag{C}
$$
For $x\le.26$ the parenthesis $1-z_0/U$ may be replaced by 1:
both $t$ and $U-z_0$ are at least $r(x-K)_+/(2K)$ since
$.26(.26-K)/(2K)\le.74-z_0$.

## 2. The central window

Stop this window at the first $Z=.90$. While both radii are at
most $.76$, use CONTACT (10) with $c=d=2$, since $4K=.24$.
On a row increment, bound
$$
 L_A\le 2Kt+M{\bf1}_{x<.18},\qquad
 L_B\le 2Ks+Ky{\bf1}_{y<.18}
$$
using (A)'s first, uncombined estimate or
$v\le(x+K)t/(x-K)$ for $x\ge.18=3K$.
The $Ky$ term is paid by $H_b(y)$ as in CONTACT since
$.58^2(.90)K<.42^2(.75-.18)^2/3$. Transpose for a column increment.

For other states let $y\ge x$ by symmetry, so $y\ge.76$. When
$x\ge.24$, (C) gives $\ell-P\le0$. Indeed
$V-K\ge.04$, and for $.24\le x\le.26$ use the stronger version
of (C). On $[.26,.90]$ the concave function
$(x-K)(1-z_0/(1-x))$ is at least $.18$ at both endpoints.
When $x\le.24$, a column increment uses (B) with $r\le x$ and
$H_a(x)$ up to $x=.18$. From $.18$ through $.24$ the stronger
(C) bounds excess by $.02x$, also paid by $H_a(x)$.
For a row increment use (A) and the one-sided trim in CONTACT
(9), charging at most $1.35M$ since the column trim fee at
$.76$ is less than $.35$.

At a central fill with $Z<.76$ the cumulative charge per hole is
at most $S\min(Z,.18)^2/2$, $S=a^2+b^2$. For any later fill,
the entire central charge is at most
$$
 C_0=.42^2(.18)^2/2+.58^2(1.35)(.24)^2/2=.015936912 .
$$
Indeed at most one side ever has own radius at most .24 and
opposite radius at least .76. Its charges including the earlier
window are bounded by rate 1.35 through .24 on its own clock.
The other side pays rate at most 1 through .18. Maximizing the
convex sum in the side mass gives the stated endpoint. The side
leading at $.90$ need not be the same as at $.76$.

## 3. Tail accounting

Orient $y$ to be the first radius reaching $.90$. On column
increments $x\le.5$ use $H_a(x)+J_B^\to$ to pay (C).
Here is the full enclosure on every closed square of side $.01$
in $[0,.5]\times[.90,1]$. Write endpoints $x_-,x_+,y_-,y_+$.
A lower bound on the debit is
$$
 .42^2 x_-(.75-x_+)^2/3+
 (.75-x_+)[3(.42)^2/16-.58^2y_-(1-y_-)].
$$
In (C) use $V=1-y_+$, $U=1-x_+$, $x=x_-$ in $(x-K)_+$.
Multiply by $.58^2 y_+$ and $r\le x_+$.
When $x_-^2>2K-K^2$, further bound $r$ by
$x_--K-\sqrt{x_-^2-2K+K^2}$. This follows from CONTACT (4):
$w\le K$ would force $x^2\le2K-K^2$, and on the upper branch
the expression is decreasing. [raised.py](raised.py) checks all
500 comparisons, rounding radicals down at scale $10^8$.

For row increments up to $\theta$ after the crossing, use (B)
to bound total cost by $a^2 K\theta^3/3$. As in CONTACT §3,
if this portion is nonempty all column ranks $[v_0,.90]$
occurred at $x\le\theta$. The inversion debits there exceed
this cost using
$(.75-\theta)\int_{v_0}^{.90}(3l^2/16-(1-l)^2y(1-y))\,dy$
for the lagging mass interval $[l,u]$. They are disjoint from
the preceding leading-column use and all central split charges.

| Lagging mass | $\theta$ | $v_0$ | $G$ |
|---|---:|---:|---:|
| $[.42,.43]$ | .13 | .89 | .648 |
| $[.43,.45]$ | .195 | .88 | .529 |
| $[.45,.50]$ | .25 | .87 | .433 |
| $[.50,.58]$ | .30 | .85 | .349 |

For the remaining increments use the sum of trim fees in
CONTACT (9). Take its function (8) with $K=.06$, replacing
the first branch by $2/x-1-x/2$. Indeed the unrelaxed first
branch is $\max(1/x,(1+\sqrt{1-x^2})/x-1)$ in
[the original trim proof](../../e6-chain/tail/README.md).
Here $x\le\sqrt{2K-K^2}<.342$ and the stated replacement
dominates both terms. It decreases, including the downward jump,
since the second term in that maximum agrees with the upper
branch at the junction. Call this fee $C(x)$. The checker
integrates $xC(x)$ from $\theta$ through 1 by left fee values
on the $.001$ grid, integrating the linear weight exactly.
The result is below $G$ in each row. Moreover
$C(.5)<1.242$ and $C(.90)<.12$. Thus the cumulative charge
through any late fill is bounded by
$$
 C_0+a^2(G+.06)+1.362b^2(1-.90^2)/2<.190
 <.2436(.88\cdot.90-.01),
$$
by the two endpoints of each convex quadratic. Here and in the
central window all charges against $M$ stop at the corresponding
fill, by the integration over future fills of CONTACT §4.

## 4. Early fills and cubic loss

For direct caps every central bill is covered by
$.88zZ$ using §2. For mixed support use CONTACT §5 with
$Z\le.055$, $\lambda=.86$ and rate
$K/(2(\lambda-2K))=3/74$. More explicitly its independent-set
bound with $M_A\le K\alpha$ gives
$L_A\le\lambda t+(3/74)M$. The corner test works since
$(\lambda+K)/(1-.055)<1$. Thus on row increments
$\ell-P\le(3/74)M+Ky$, and likewise by transposition.
Replace the early central charge by this smaller rate.
At fills with $Z\ge.76$ the mixed debit covers $C_0$
or the late bill. At $.055\le Z<.76$ use
$S(.18)Z/2<.2436(.88-.01/.055)Z$. For
$1.15\delta\le Z\le.055$ use
$(3/74)S Z^2/2\le.2436(.88-1/1.15)Z$.

Finally apply CONTACT §6 through
$Y=\max(\kappa,1.15\delta)\le.07$. Name the leading mass there
$d$, the lagging mass $c$, terminal lag radius $u$.
The leading increments up to $\kappa$ save $d^2\kappa^3/6$
at cost at most $d^2 uY^2/2$. The lag integral costs at most
$.40 c^2uY^2$ since $1/3+(1-1/1.15)/2<.40$. For the remaining
leading increments charge only $(3/74)M$ and count the $Kx$
error directly at most $K d^2uY^2/2$. All positive error
terms fit under the split budget since
$$
 .07\max_{.42\le d\le.58}[(1+K)d^2/2+.40(1-d)^2]
 <.42^2(.75-.07)^2/3 .
$$
The same early inversion rectangle as in CONTACT, with both
ranks at most $.75$, raises the saving to
$\max(c,d)^2\kappa^3/6$. Only fills with $Z<1.15\delta$ could
remain unpaid. By the same completion of a square the relative
loss is at most $3(3/74)(1.15^2-1)^2/8<.0016$, and vanishes
if $\kappa\ge1.15\delta$. Multiplication by $z$ proves the claims.
