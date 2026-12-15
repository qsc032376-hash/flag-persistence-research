# A uniform score gap for every biclique with isolates

**Q1 and Q3. Analytical proof with an exact rational cover.** Use the
post-insertion designated score and unordered masses of [J1](../../README.md).
Put $a=\alpha_*$, $B_*=F(a)$, $k=.2116$. The inputs for the complete split
are the [pooled optimum](../../../BIPARTITE_OPTIMUM.md) and
[global curvature](../../../effective-local-radius/SPLIT_CURVATURE.md),
in particular $F(p)\le B_*-k(p-a)^2$ for $0\le p\le1/2$.

**Theorem 1.** Let $0\le x\le y$, $x+y+e=1$. Take a complete
$x,y$ bipartite prefix with an additional isolated set of mass $e$.
Let $s_0$ be its minimum unordered edit to a spanning complete
$a,1-a$ cut, allowing fractional memberships. For **every** completion,
$$
                         q\le B_*-\frac{s_0^2}{50}.                    \tag{1}
$$
In the finite statement add $xy/(2n^2)$ on the right. The constants
hold on the entire triangle of parameters, including $e\downarrow0$
with $x$ approaching $a$ at an arbitrary rate. There is no hypothesis of
near-maximality. We do not determine the exact optimal suffix.

The proof gives two different upper bounds. The first is already
strict at the requested benchmark. The second couples advancing a
contact with the resulting loss on two actual insertion clocks.
We also prove an explicit stability version for arbitrary original
graphs in [the companion note](STABILITY.md).

## 1. Reduction on the given order

Call the core classes $A,B$. Put $h=xy$ and $c=x+y$. One has
$\sigma=he$, since only triples with one isolate and a cross pair
contribute. By extending the $x$ side against the whole complement
and then nesting at the target size, and also by uniform fractional
selection,
$$
 s_0\le\min\{1/4, |x-a|+ex\}.                                      \tag{2}
$$
Here and below $h$ denotes the density of the **complete** core, even
when we later discuss perturbations. The exact edit is $h+a(1-a)$
less twice the maximum crossing mass. That maximum is $ay$ if $x\ge a$,
$h$ if $x\le a\le x+e$, and $(1-a)x$ if $x+e\le a$.
In the first case use maximum degree $y$. In the middle put all
of $A$ and the needed isolates in the target. In the last case, if
the larger target part contains masses $u,v$ from $A,B$, respectively,
it crosses $uy+xv-2uv$. For fixed $u+v$ this is convex in $u$.
Since $u+v\le1-a\le y$, one endpoint has $u=0$. At the other endpoint
$u=x$ since $u+v\ge1-a-e\ge x$ by $y\ge1-a$.
There the crossing is $x(y-v)\le ax\le(1-a)x$.
Selecting $1-a$ mass within $B$ attains the bound.

In the finite proof the prefix contributes $h^2/2+h/(2n^2)$.
Pairs of isolates cost at most $he^2/2$. For the remaining events
retain the core order and one actual isolate whose own contacts have
at least the mean total reward among the isolates. Deleting all other
stars only removes witnesses. Charge the selected contacts with
multiplicity $en$. This is the upper direction of the
[finite synchronization lemma](../../../low-degree-attachment-rigidity/ISOLATED_VERTEX_COMPARISON.md).
No simultaneous realization of several optimized stars is used.
For $e=0$ simply use the complete split comparison.

Use a common continuous path with the four nondecreasing coordinates
$$
 X^2/2,\quad Y^2/2,\quad P,\quad Q.
$$
The first two are internal insertion masses on $A,B$. The last two
are masses of $A,B$ labels contacted by the selected isolate. At a
finite step use its post-event reward on the whole interpolated slot.
A contact with $A$ moves $P$ by $1/n$ and hence receives event weight
$e/n$, as required. Internal radii end just short of $x,y$ in a finite
graph. Append monotone moves to those endpoints at zero actual reward.

At a state choose $X,Y$ mass from the two sets of internally active
vertices. Such masses exist by clique capacity, and an original incident
to either set has died. Among the remaining pairs at least
$(P-X)_+(Q-Y)_+$ are killed by the chosen star. Hence live mass is at most
$$
 \mathcal L=(x-X)(y-Y)-(P-X)_+(Q-Y)_+.                            \tag{3}
$$
During interpolation every coordinate is bounded above by the corresponding
post-event one, and (3) is nonincreasing in each coordinate. In particular
it bounds the slot reward throughout. The four coordinates here only bound
the reward of one labelled order. No exchange of active sets between windows
is assumed.

Replace $P,Q$ by $\max(P,X),\max(Q,Y)$ pointwise. Formula (3) is
unchanged. Each contact integral against the nonincreasing $\mathcal L$
increases weakly by integration by parts, since the cumulative contacts
have only advanced and the endpoints are unchanged. We can therefore
assume $P\ge X,Q\ge Y$. All integrals below are on this one path.
Parameterize it by $X+Y+P+Q$ to obtain a Lipschitz
path. A rank on any single clock has a unique attainment time except at
countably many flat values. This justifies changes of variables and
Fubini also for overlapping clock increments.

After omitting the finite prefix correction the score is bounded by
$$
 \frac{h^2}{2}+\frac{he^2}{2}
  +\int\mathcal L\,\{X\,dX+Y\,dY+e\,dP+e\,dQ\}.                  \tag{4}
$$

## 2. The contact-only estimate

At total contact mass $w=P+Q$, independently of the internal clocks,
the contacted rectangle of mass $PQ$ is dead. Since $x\le y$,
$PQ\ge y(w-y)_+$ by minimizing the concave quadratic in $P$ at the
ends of its allowed interval. Also (3) is at most $h-PQ$.
Integrating $h-y(w-y)_+$ from zero to $c$ charges the selected star
at most $h(y+x/2)$. Project the rest to the core and use its pooled
optimum. Including the pairs of isolates gives
$$
 q\le c^4F(x/c)+\frac{eh(1+y)}{2}.                                \tag{5}
$$
Use zero for the first term when $c=0$. As throughout, restore the
finite prefix correction in a finite application. This proof allows
contacts arbitrarily late in the internal clocks.

## 3. A common comparison order and its loss

Assume now $x\ge1/3$, $e>0$. Write $b=y+e=1-x$, $v=y-Y$,
$u=x-X$, $A'=P-X$, $B'=Q-Y$. Compare with the complete split $x,b$,
beginning the larger-side expansion with all $e$ new labels, then
following $(X,e+Y)$. Its reference score is
$$
 \frac{x^2b^2}{2}+\int_0^e x(b-j)j\,dj
                 +\int uv\,\{X\,dX+(Y+e)\,dY\}.
$$
The first two terms equal
$h^2/2+he^2/2+exh+x^2e^2/2+xe^3/6$.
Thus our comparison allows all $A$ contacts at the start at reward $h$
and $B$ contacts at activation, and still reserves the **positive**
amount $x^2e^2/2+xe^3/6$ for subtraction.

Use the [rank identity (4)](../../ranks/README.md) for this reference.
Let $R_i$ be the $Y$ coordinate at $X$ rank $i\in[0,x]$.
For fixed $0<r<y$ and $r+e\le z\le b$, the reference falls short
of $F(x)$ by at least
$$
 \int_{\{i:R_i\le r\}} L(R_i)\,di,\qquad
 L(R)=\int_{e+R}^z [j(b-j)-G]\,dj,\qquad G=3x^2/16.                \tag{6}
$$
Indeed for this rank all later $B$ ranks supply at least the positive
priority differences against the pooled $A$ priority, which is at
most $G$. Use only $[e+R_i,z]$, dropping the positive part for a
lower bound. With $P_b$ the pooled priority and
$S_b(w)=w(3b/4-w)_+^2/3$, the separate earlier-$B$ pooling gain
and the later-$B$ differences together supply at least
$$
 S_b(e+R_i)+\int_{e+R_i}^z(P_b(j)-G)\,dj
 =L(R_i)+S_b(z)\ge L(R_i).
$$
Each pair of ranks is used
once for the priority difference, and the primitive is used once.

## 4. The contact gain and two disjoint witness charges

Index the $A$ contacts by $i$ on $P$, pairing them in rank order with
the $X$ ranks. This is a representation of (3). It does not identify
two different actual vertex lists. At the contact write $t_i=Y$ and
$w_i=Q$. At activation write $R_i=Y$ and $b_i=Q-Y$. Then
$t_i\le R_i$, $t_i\le w_i\le R_i+b_i$, because $P\ge X$.
Omit the subscript on $t,w,R$ inside the following formulas.

1. At its contact, the reward loss relative to $h$ is at least
   $xt+i(w-t)$, since (3) gives exactly this loss plus $X(y-w)$.
2. Disintegrate the $Q$-contact reward in (3) over the $i$ ranks
   of $A$. Ranks already activated earn zero. A rank still waiting
   for contact earns at most $y$ per $dQ$, and after contact and
   before activation earns $y-Q$. Its total is bounded by
   $wy+\int_w^{R+b_i}(y-j)\,dj$. Compared with
   $\int_0^R(y-j)\,dj$ in the reference, its gain is at most
   $w^2/2+b_i(y-R)-b_i^2/2$.
3. On $Y$ moves the unavailable mass $A'B'$ in (3) costs
   $\int A'B'Y\,dY$. For that rank $i$, the interval from contact
   to activation contributes at least
   $\int_t^{\min(R,w)} j(w-j)\,dj$, since $Q$ never decreases.
4. The loss on $X$ moves is exactly
   $\int i(P-i)b_i\,di$ for (3), with $P$ taken at activation.

The two internal losses have disjoint insertion clocks. After dividing
the gain over the reference contact allowance and internal reward by $e$,
the resulting upper integral over $i$ has integrand
$$
 \begin{aligned}
 &\psi_i+b_i(y-R)-b_i^2/2-i(P-i)b_i/e,\\
 &\psi_i=w^2/2-xt-i(w-t)
        -\frac1e\int_t^{\min(R,w)} j(w-j)\,dj.                   \tag{7}
 \end{aligned}
$$
In particular a star advancing on both sides cannot retain the full
reward of a core whose contacts were delayed.

## 5. An early interval and a late interval

Put $V=y-r$ (a length, unrelated to degree variance). Require
$$
 xr\ge y^2/2+V^2,\quad rV\ge ex,\quad
 r^2(y/2-r/3)\ge e y^2/2,\quad 8eV\le3x^2 .                     \tag{8}
$$
Use a common allowance $p_i=(2e^2/3)\,\mathbf1_{\{i\le3e/8\}}$.
If $w\le R$, write $d=w-t$. Then
$$
 \psi_i=t(t/2+d-x-d^2/(2e))+d^2/2-d^3/(6e)-id\le p_i .
$$
The first term is nonpositive by $d-d^2/(2e)\le e/2$ and
$y+e\le2x$. The cubic has maximum $2e^2/3$ and its ratio to
$d>0$ is at most $3e/8$. The total cost $e\int p_i\,di$ is at
most $e^4/4$.

**Early ranks $R\le r$.** For $w\ge R$, the expression for $\psi_i$
is convex in $w\in[R,y]$ at fixed $t\le R$, since the integral has
fixed endpoints. The value at $w=R$ was just covered. At $w=y$ the
derivative in $t$ is $-(x-i)+t(y-t)/e$. On $[0,r]$ its nonnegative
set is a terminal interval by (8) and concavity. Hence the maximum
on $[0,R]$ occurs at $0$ or $R$. Thus
$$
 \psi_i\le p_i+\max\{0,\ y^2/2-xR-i(y-R),\
                  y^2/2-iy-R^2(y/2-R/3)/e\}.                    \tag{9}
$$
The other three terms of (7) cost at most $(y-R)^2/2$.

Choose $0\le I\le x$ satisfying $L(0)-ey^2+eIy\ge0$.
Require nonnegativity on $[0,r]$ of the two cubics
$$
 \begin{aligned}
 L(0)-ey^2/2+ GR-yR^2/2+R^3/3,\\
 L(0)-ey^2+eIy+[G+e(x-I)]R-yR^2/2+R^3/3 .                      \tag{10}
 \end{aligned}
$$
These express the surplus of (6) over $e(y-R)^2/2$ plus the
respective zero and middle alternatives in (9) at $i=I$.
For the last alternative the surplus is $L(0)-ey^2+eIy+GR\ge0$.
The costs are nonincreasing in $i$ with slopes bounded by $ey$
in absolute value. So the part beyond the allowance for early
ranks costs at most $\int_0^I ey(I-i)\,di=eyI^2/2$ after (6).

**Late ranks $R>r$.** If $t\ge r$, $\psi_i\le y^2/2-xr\le -V^2$.
Otherwise shorten the integral in (7) by replacing $R$ with $r$.
Inequality (9) at $r$ now gives $\psi_i\le p_i$ by (8). Let $m$
be the length of late ranks with $t\ge r$. They form a final segment
by monotonicity. Their net contribution per rank to (7) is at most
$-V^2/2$. At every other late activation all contacts with $t\le r$
have already occurred, so $P\ge x-m$. After the common allowance,
maximizing over $b_i\ge0$ bounds the remaining integral by
$$
 \frac12\int_0^{x-m}\left(V-i(x-m-i)/e\right)_+^2\,di-mV^2/2
 \le \frac{2eV^3}{3x}.                                           \tag{11}
$$
For $m\ge x/2$ use the trivial bound $(x-m)V^2/2$ on the first
term. Otherwise fold at the midpoint and use
$i(x-m-i)\ge i(x-m)/2$ on the first half. Integration gives
$2eV^3/[3(x-m)]$. The increase over $2eV^3/(3x)$ is at most
$mV^2/2$ by (8). The distinction between $R\le r$ and $R>r$
allows even a whole interval of $X$ ranks with $Y=r$.

Combining (4), (6)–(11), we obtain the **joint bound**
$$
 B_*-q\ \ge\
 k(x-a)^2+e^2\left(\frac{x^2}{2}+\frac{xe}{6}
                   -\frac{e^2}{4}-\frac{2V^3}{3x}\right)
                    -\frac{eyI^2}{2}.                           \tag{12}
$$
Subtract $h/(2n^2)$ from the lower bound in the finite convention.
The order of the advance, the two witness losses and the priority
penalty all refer to the same chronology.

## 6. Exact cover of the parameter triangle

[verify.py](verify.py) uses rational arithmetic throughout. Use
$a\in[.43258404247009,.43258404247010]$ and
$B_*\ge B_0=.04372729422144$ from the
[split certificate](../../../effective-local-radius/curvature_certificate.json).
The replay at the parent level checks these enclosures against the
recomputed series bounds. In this section subscripts $-,+$ denote lower
and upper interval endpoints. In the code the capitals X, Y, E are the
upper endpoints for $x,y,e$, unrelated to the insertion clocks.

Start at $[0,1/2]\times[0,1]$ in $(x,e)$. Intersect with $2x+e\le1$
by clipping both upper endpoints and enclose $y$ between
$\max(x_-,1-x_+-e_+)$ and $1-x_--e_-$. Bisect the longer surviving
coordinate at its midpoint whenever neither test succeeds. Both children
are closed. The only discarded boxes have $2x_-+e_->1$.

* For (5), bound the loss below by
  $$
    e[B_0(1+c+c^2+c^3)-xy(1+y)/2]+k c^2(x-ac)^2.
  $$
  Multiply the lower bound for the bracket by the worse endpoint of
  $e$ and use the minimum distance between the intervals for $x,ac$.
  Compare to $1/50$ times the squared upper bound from (2).
* For (12), choose a single $r,z$ for the whole box. The formulas
  use integer square roots at scale $10^{12}$ only to propose
  rationals. Check $x_-\ge1/3$, $0<r<y_-$, $r+e_+\le z\le1-x_+$
  and (8) directly at adverse endpoints. For $L(0)$ integrate
  $j(1-x_+-j)-3x_+^2/16$ up to $z$. The resulting integral is
  concave in its lower endpoint because $e_+<(1-x_+)/2$.
  Its smaller endpoint value $\ell$ is therefore a lower bound.
  Require $\ell\ge0$. For $e_+>0$ take
  $I=\max(0,y_+-\ell/(e_+y_+))\le x_-$.
  Then $e y(y-I)\le e_+ y_+(y_+-I)\le\ell$.
  In (10) the first constant term is at least
  $\ell-e_+y_+^2/2$ and the second at least
  $\max(0,\ell-e_+y_+^2)$. Bound the linear coefficients from
  below using $x_-,e_-$ and the negative quadratic using $y_+$.

For the resulting cubic $f(R)=A+BR-YR^2/2+R^3/3$, $Y=y_+$,
the checker first requires $A\ge0$. If $B\ge3Y^2/16$, the
nonconstant part is nonnegative by maximizing $YR/2-R^2/3$.
Otherwise check $f(r)\ge0$. Endpoints suffice if $4r\le3Y$
because the difference from the chord is
$R(r-R)[Y/2-(r+R)/3]$. They also suffice when $r(Y-r)\ge B$,
since $f'$ is an upward quadratic nonpositive at $r$, so there
is no strict interior minimum. In all other cases use eight equal
segments $[u,v]$ with length $d$. The Bernstein coefficients are
$f(u),f(u)+df'(u)/3,f(v)-df'(v)/3,f(v)$. Nonnegativity of all four
suffices by the nonnegative Bernstein basis.

Finally $(|x-a|+xe)^2\le6(x-a)^2+6(xe)^2/5$.
After subtracting this allowance divided by 50 from (12), require
a positive lower bound for the remaining coefficient of $e^2$,
then use $e_-^2$ and the minimum squared distance to the interval
for $a$ to pay $e_+ y_+ I^2/2$. For the face $e=0$ use the
complete split directly. No term is divided by the actual edit.
The [recorded run](replay.log) uses 1,964 contact boxes and
5,125 joint boxes, with maximum depth 25.

The calculation proves the scalar implications on closed intervals.
The reduction from the actual order is mathematical, as are the
finite-to-limit and perturbation arguments in [STABILITY.md](STABILITY.md).
