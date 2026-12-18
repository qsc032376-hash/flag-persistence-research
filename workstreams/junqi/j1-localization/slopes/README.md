# The sharp converse at fixed density and triple mass

This supplies the **lower** end of the score-free localization in
[J1 §2](https://github.com/qsc032376-hash/flag-persistence-research/blob/d2f954bc0827185f5c7b9c60a027de8ee6f9d1c6/workstreams/sicheng/lxxvi-j1/README.md).
See [the upper end](../envelope/README.md) for the complementary theorem.
The examples used to attain the two ends can differ. Neither theorem
evaluates chronological persistence.

Let the original graph be a triangle-free symmetric measurable kernel
$W\in[0,1]$ on an atomless probability space. Triangle-freeness means
zero triangle integral. Write
$$
 f(u)=\int W(u,v)\,dv,\quad h=\tfrac12\int f,\quad Q=\int f^2,
 \quad \sigma=h-Q,\quad V=Q-4h^2.
$$
Fix $.4325\le a\le.4327$ (including $\alpha_*$), $b=1-a$, $c=b-a$,
$h_*=ab$, $\Delta=h-h_*$. For each cut $A,B$ of masses $a,b$, let
$C$ be its crossing edge mass, $i=h-C$ its internal edge mass,
and $M=ab-C=i-\Delta$ its missing crossing mass. All pair masses
are unordered. Write
$$
 D_a=\inf_{A,B}(h+ab-2C)=\inf_{A,B}(-\Delta+2i).
$$
A finite graph may be blown up to equal atomless blocks. The proof
allows every target cut, including cuts splitting arbitrarily many
blocks.

## 1. Exact result

**Theorem.** Suppose $.1945\le h\le1/4$, $0\le\sigma\le h-4h^2$.
Let $x\le y$ have sum one and product $h$. The following gives the
minimum of $D_a$ among all triangle-free kernels with these moments.

1. If $h\le h_*$ and $\sigma\le \sigma_1=h(h_*-h)/b$, let
   $X\le Y$ have sum $1-\sigma/h$ and product $h$. Then
   $$
                   D_{\min}=h+ab-2bX.                              \tag{1}
   $$
2. If $h\le h_*$ and $\sigma_1\le\sigma\le\sigma_2=h(h_*-h)/(ab)$, then
   $$
                   D_{\min}=h_*-h.                                \tag{2}
   $$
3. If $h\ge h_*$ or if $h<h_*$ and $\sigma\ge\sigma_2$, set
   $i_0=\max(0,h-ay)$ and define, for $i\in[i_0,ch]$,
   $$
    G(i)=4h^2+\frac{(ch-i)^2}{ab}
     +\frac{[(h\Delta-i^2)_+]^2}{b(i-\Delta)(h-i)}.                 \tag{3}
   $$
   At $i-\Delta=0$ set the last term to zero. There is a unique
   $i_*$ in this interval with $G(i_*)=h-\sigma$, and
   $$
                   D_{\min}=-\Delta+2i_*.                         \tag{4}
   $$
   When $i_J=ch-\sqrt{abV}\in[i_0,ch]$ and $h\Delta\le i_J^2$,
   this simplifies to $i_*=i_J$. These conditions hold throughout
   case 3 with $h\le h_*$.

The formulas agree at shared endpoints. In case 3 the proof works
for arbitrary $0<h\le1/4$. The stated lower density cutoff is used
for case 1. Equality in each formula is attained by a bipartite kernel,
even though the inequalities allow nonbipartite originals.

For preliminaries, on almost every edge the two positive neighbor
supports are disjoint up to null sets. Hence the endpoint degrees sum
to at most one, giving $Q\le h$ by integration. Cauchy gives
$4h^2\le Q$, which also explains the range of parameters in the
theorem. By the same argument an induced part of mass $u$ and internal
edge mass $e$ has internal degree square at most $ue$ and $e\le u^2/4$.
Also $\|f\|_\infty\le y$. Indeed, for almost every vertex the
positive neighbor support is independent and has mass at least the
vertex degree. Integrating $f$ on its complement counts every edge
at least once. Thus $h\le \|f\|_\infty(1-\|f\|_\infty)$ by taking
degrees approaching the essential supremum. In particular $C\le ay$.

## 2. Large triple mass or density above target

We prove case 3 first. For any target with $i\le ch$,
$i\in[i_0,ch]$, $ax\le 2ah\le C\le ay$ and $M\ge0$. Conversely
these constraints on $C,M$ follow throughout $[i_0,ch]$ since
$2h\le y$, and $ay<ab$ for $h>ab$. The only possibility of $M=0$
is $i=\Delta=0$, a full target biclique. We claim
$$
                              Q\ge G(i).                          \tag{5}
$$

Write $j$ for the internal mass on $A$, so the internal mass on $B$
is $i-j$. On $B$, let $v$ be internal degree and $m$ missing
crossing degree. Then $f=a+v-m$, $\int_B m=M$, and on each internal
edge of $B$ the two $m$ values sum to at least $a$. Thus
$\int_B m f\ge\int_B mv\ge a(i-j)$. The centered covariance
integral times $b$ satisfies
$$
 b\int_B(m-M/b)f\ge ab(i-j)-M(h+i-2j)
                   =h\Delta-i^2-(ab-2M)j .
$$
Because $0\le m\le a$, we have
$\int_B(m-M/b)^2\le MC/b$. By Cauchy on $B$ and the mean terms
on the two sides, when $M>0$,
$$
 \begin{aligned}
 Q&\ge \frac{(C+2j)^2}a+\frac{(h+i-2j)^2}b
       +\frac{[(h\Delta-i^2-(ab-2M)j)_+]^2}{bMC}\\
  &=4h^2+\frac{(ch-i+2j)^2}{ab}
       +\frac{[(h\Delta-i^2-(ab-2M)j)_+]^2}{bMC}.
 \end{aligned}
$$
This lower bound is nondecreasing with $j\ge0$. Indeed
$$
 M(ch-i)-a(h\Delta-i^2)=b(C-ax)(ay-C)\ge0.
$$
When $ab-2M>0$, it is at most $C$, so the derivative of the last
term is at least $-2(ch-i)/(ab)$. For $ab-2M\le0$ it is nonnegative.
The squared term preceding it has derivative at least $4(ch-i)/(ab)$.
Putting $j=0$ proves (5). The full target case satisfies (5) directly.

### Attaining each point of (5)

For any $i\in[i_0,ch]$ split $B$ into $R,E$ of masses $r,t$
with $r+t=b$. Use only rectangles $A\times R$ and $E\times R$
and their transposes, at constant densities giving masses $C,i$.
An empty rectangle is omitted.

* If $h\Delta>i^2$, take $r=C/a$, $t=M/a$. Then $A\times R$ is
  full and $i\le tr$ since
  $MC-a^2i=(C-ax)(ay-C)\ge0$.
  On $B$, $m$ takes only $0,a$, and $\int_B mf=ai$. The degree
  on $B$ is affine in $m$ with positive covariance. Thus all the
  estimates giving (5) are equalities. In particular the partial
  density $i/(tr)$ affects the degree square exactly.
* If $h\Delta\le i^2$, take $r=bh/(h+i)$, $t=bi/(h+i)$.
  Here $C\le ar$ by the case condition. Also $i\le tr$ because
  $(h+i)^2\le(2bh)^2\le b^2h$. Degrees are constant on $A$ and
  on $B$, with respective values $C/a$ and $(h+i)/b$, again
  giving equality.

The function $G$ is continuous and strictly decreasing on this
interval unless the interval is a singleton. The first squared term
strictly decreases. A positive correction requires $\Delta>0$,
when $C\ge2ah>ab/2$, so $MC$ increases and the positive numerator
decreases. At $i=ch$ the correction vanishes since
$\Delta\le c^2h$ by $h\le1/4$, yielding $G(ch)=4h^2$.
For $h\le ab$, $G(i_0)=h^2/(ab)$. For $h>ab$, $i_0=(x-a)y$,
$h\Delta-i_0^2=ay(x-a)(y-x)$, and the first construction at
$i_0$ is the full $x,y$ biclique if $x<y$, giving $G(i_0)=h$.
At $x=y$ the interval is a singleton and $4h^2=h$.
These endpoint facts prove existence and uniqueness of $i_*$.

Every target with $i\le ch$ satisfies $G(i)\le Q=G(i_*)$, forcing
$i\ge i_*$. Targets with $i>ch$ satisfy this as well. Consequently
**no alternative target cut** can improve upon the displayed cut
of the construction at $i_*$. This proves (4).

## 3. The flat range

Every cut has $C\le h$, so $D_a\ge ab-h$. On the target cut put a
complete biclique of masses $h/b,b$ with the remaining mass isolated
on $A$. This gives $\sigma_1$. The constant kernel of density
$h/(ab)$ across the target gives $\sigma_2$. Their convex
interpolation on this same cut is triangle-free, preserves $h$,
and its continuous $\sigma$ takes every intermediate value. Each
kernel has $C=h$ on the target, proving (2).

## 4. Low density and small triple mass

Under case 1, $1\ge X+Y\ge b+h/b$, so the roots exist,
$x\le X\le h/b\le a$ and $Y\ge b$. On a complete biclique of masses
$X,Y$ with isolates of mass $\sigma/h$ one has $Q=h(X+Y)$. Taking
$B$ to consist of $b$ mass from the $Y$ part realizes $C=bX$.
It remains to prove that every target in every admissible kernel
satisfies $C\le bX$.

Consider a target with $Z=C/b\ge X$. Then
$$
   .2644\le x\le Z\le a,\qquad i=h-bZ\le Z(a-Z).
$$
Indeed $.2644(1-.2644)<.1945$ and $h\le Z(1-Z)$.
We prove
$$
                         Q\le h(Z+h/Z).                           \tag{6}
$$
Since $Z\le a<\sqrt h$, the function $Z+h/Z$ is strictly decreasing
on this interval. Its value at $X$ equals $Q/h$, so (6) gives $Z=X$.

**Row estimate.** In a bipartite kernel with larger side mass $w$
and edge mass $d$, the sum of the two degree squares is at most
$d(w+d/w)$. Write $R$ for degree on the larger side. The square
integral there is $d^2/w+\iint(R-R')^2/(2w)$. On the other side
it is at most $\iint\min(R,R')=wd-\iint|R-R'|/2$ by intersecting
rows. The claim follows since the range width of $R$ is at most $w$.

### 4.1. Conditioning the internal graph on a crossing neighborhood

Write $j,l$ for internal edge masses on $A,B$ respectively, so
$i=j+l$. On $A$ let $g$ denote internal degree and $bq$ crossing
degree. Define $\eta=\int_A q(1-q)$. Choose a uniformly distributed
point of $B$ and expose its crossing neighbor set $N\subset A$
of mass $n$. For fractional kernels, refine $A$ by a uniform
coordinate $s\in[0,1]$ and take $(u,s)\in N$ when $s<W(u,v)$
for the chosen $v\in B$. Lift the internal kernel unchanged.
Then $n$ is the crossing degree of $v$, $\mathbb E n=Z$,
$N$ is independent almost surely, and for every integrable
function $k$ on the original $A$,
$\mathbb E\int_N k=\int_A qk$. Also
$\mathbb E\int_A(1_N-q)^2=\eta$, with the integral on the refinement.

Put $\lambda_v=j-\int_N g$, the mass of internal edges of $A$
missed by $N$, and $\lambda=\mathbb E\lambda_v$. Independence
gives $0\le\lambda_v\le j$. The sum of crossing degree squares is
$$
              C(b+Z)-b^2\eta+b\,\operatorname{Var}(n).
$$
The mixed terms between internal and crossing degrees equal
$2b(j-\lambda)$ on $A$ and at most $2a l$ on $B$, the latter by
disjoint crossing supports on internal edges. The internal square
on $B$ is at most $bl$. Moreover for almost every $u\in A$ its
independent crossing neighbor support has mass at least $bq(u)$.
Every internal edge of $B$ touches the complement, giving
$l\le b^2(1-q(u))$, hence
$$
                         \eta\ge Zl/b^2.                          \tag{7}
$$

Let $Q_A=\int_A g^2$. On the refined $A$, remove the edges
missed by $N$. The remaining bipartite kernel has edge mass
$j-\lambda_v$ and larger side $w=\max(n,a-n)$. By the row
estimate its degree square is at most
$(j-\lambda_v)\phi(w)$, where $\phi(w)=w+j/w$.
Restoration adds at most $2a\lambda_v$ to the square integral.
Indeed the increase at each point is bounded by twice its final
degree times the restored degree, and final endpoint degrees sum
to at most $a$ on a restored edge. Since $\phi(w)\ge a/2$,
$$
                   Q_A\le j\mathbb E\phi(w)+(3a/2)\lambda .
$$
Use the identities
$$
 \phi(w)=\phi(Z)+(1-j/Z^2)(w-Z)+\frac{j(w-Z)^2}{Z^2w},
 \qquad
 (n-Z)^2=(w-Z)^2+(2Z-a)(w-n).
$$
Here $2Z>a$, $j\le Z(a-Z)<Z^2$, and $\mathbb E(n-Z)=0$.
Consequently
$$
 Q_A\le jZ+j^2/Z+K\,\operatorname{Var}(n)+(3a/2)\lambda,
 \qquad
 K=\max\left(\frac{2j^2}{aZ^2},\frac{j(1-j/Z^2)}{2Z-a}\right).     \tag{8}
$$

### 4.2. Bounding the variance using the same missed edges

Write $s_0=j/a^2\le1/4$. The fluctuation of $n$ has the decomposition
$$
             n-Z=\int_A(1-g/a)(1_N-q)+(\lambda-\lambda_v)/a.
$$
Since $Q_A\le aj$, we have
$\int_A(1-g/a)^2\le a-3j/a$.
For $j>0$ use $(u+v)^2\le(1+3s_0)u^2+(1+1/(3s_0))v^2$,
Cauchy on the first integral, and
$\operatorname{Var}(\lambda_v)\le j\lambda$ on the second summand.
This proves
$$
    \operatorname{Var}(n)\le a(1-9s_0^2)\eta+(s_0+1/3)\lambda.      \tag{9}
$$
For $j=0$ the same estimate follows directly by Cauchy.

Adding the square and mixed terms, (8) and (9) now give
$$
 \begin{aligned}
 Q&\le C(b+Z)+(Z+2b)j+j^2/Z+(2a+b)l-L\eta-P\lambda,\\
 L&=b^2-a(1-9s_0^2)(b+K),\\
 P&=2b-3a/2-(s_0+1/3)(b+K).
 \end{aligned}
$$
On the other hand
$h(Z+h/Z)=C(b+Z)+(Z+2b)i+i^2/Z$.
It suffices that $P,L\ge0$ and
$$
                  L\eta\ge(2a-b-Z-2j/Z)_+\,l.                   \tag{10}
$$

### 4.3. Uniform numerical inequalities

All decimals in these tests are rational. See [verify.py](verify.py).

* We always have $K<.183$. The first entry of (8) is at most
  $2(a-Z)^2/a<.132$. The second is at most $Z^2/[4(2Z-a)]$,
  decreasing in $Z\le a$ and bounded above by
  $.2644^2/[4(2\cdot.2644-.4327)]$. This implies $P>.04$ and,
  for $s_0\ge.1$, also $L>0$.
* If $s_0<.1$, then $j<.0188$. When $Z\ge.28$ the second entry
  of (8) is at most $.0188/(.56-.4327)$. For $Z<.28$, bound its
  numerator by $.0188(1-.0188/.28^2)$, since
  $j(1-j/.28^2)$ increases on $[0,.0188]$. Thus $K<.152$
  and again $L>0$.
* A positive right side in (10) requires
  $Z<2a-b\le.2981$ and
  $j<.2981(.2981-.2644)/2<.0051$. In this case $K<.054$
  by direct substitution of bounds into (8), whence $L>.052$.
  By (7), $L\eta\ge .052\cdot.2644\,l/.5675^2>.0337l$
  when $l>0$, enough for (10).

This proves (6), including simultaneous internal edges on both sides.
Together with the attaining cut it proves (1).

## 5. Consequences and sharp limiting slopes

Write $g(z)=z(1-z)$. At zero triple mass the minimum is
$g(|x-a|)$ by the complete $x,y$ biclique and the theorem. At each
fixed density with $x<1/2$ the one-sided derivative of $D_{\min}$
with respect to $\sigma$ at zero is
$$
 \begin{cases}
 -2b/[y(y-x)] & x<a,\\
 1/c & x=a,\\
 2a/(y-x) & x>a .
 \end{cases}                                                     \tag{11}
$$
For $x<a$, subtract (1) at zero and use
$\sigma=y(X-x)(Y-x)$. For $x=a$ the Jensen formula gives
$\sigma=2ci_*-i_*^2/h_*$, $D_{\min}=2i_*$. For $x>a$ and
$x<1/2$, the first construction in §2 applies near zero because
$h\Delta-i_0^2>0$. It has $r=C/a$, $t=b-r$ and is the
$(1-r),r$ biclique missing mass
$d=r(1-r)-h=(y-r)(r-x)$ uniformly over $E\times R$.
The two nonzero missing degrees are $d/t,d/r$. Expanding the
square integral gives
$$
 \sigma=d-d^2(1/t+1/r),\qquad
 D_{\min}-g(x-a)=2a(y-r).
$$
As $\sigma\downarrow0$, $r\to y$ and $t\to x-a>0$, proving (11).
This derivative is for **fixed density**. A simultaneous limit
$h\to h_*$ need not preserve the smallness of $d/t$, which is why
the full correction in (3) is retained.

For finite integral targets with $an$ an integer, the same lower
bounds apply by restriction. For the nearest integer target the
loss is at most $1/(2n)$, since changing membership on mass $u$
can toggle at most $u(1-u)$ unordered pair mass. The atomless
attainers are also limits of finite triangle-free graphs. Round
their finitely many part sizes, then sample the allowed bipartite
edges independently at the indicated probabilities. For any fixed
cut the probability of a crossing count error larger than $n^{7/4}$
is at most $2\exp(-2n^{3/2})$ by Hoeffding, so the bound holds
simultaneously for all $2^n$ cuts with probability tending to one.
The same estimate for individual degrees with error $n^{3/4}$
and exponent $-2\sqrt n$, followed by a union bound, ensures moment
convergence. Every target on the limiting finite partition is
specified for crossing purposes by its mass in each part. Each such
mass vector can be rounded to vertex counts of the prescribed total
with vanishing error, and every limit of finite vectors is feasible.
Thus the maximum crossing mass and the minimum edit converge.
These statements concern limiting sharpness and do not assert exact
attainment on every finite vertex count.

Run **python3 -BS verify.py** for the rational endpoints and finite
weighted examples in [replay.log](replay.log). The continuous
inequalities and the limiting arguments above are analytical proofs.
The replay does not certify them in a proof assistant.

## 6. A sharp replacement for the localization radius

**Corollary.** Assume $.43258\le a\le.43259$ and either

* $h\ge.24$, with no restriction on triple mass, or
* $h\ge.1945$ and $\sigma\le.00215$.

Let $S=1-\sigma/h$, $\delta=1/4-h$,
$D_0=g(|x-a|)=h+ab-2\min(ay,bx)$, and set
$$
 Y=\frac{S+\sqrt{(S^2-4h)_+}}2.
$$
Then
$$
                 |D_a-D_0|\le 2\min(a,x)(y-Y).                  \tag{12}
$$
For $\delta>0$ a simpler uniform estimate is
$$
        |D_a-D_0|\le\left(1+\sqrt{a/b}\right)
                              \frac{\sigma}{\sqrt\delta}.       \tag{13}
$$
The constant in (13) is the smallest possible on this domain.
At $\delta=0$ necessarily $\sigma=0$, and (12) gives $D_a=D_0$.
For a finite target rounded to the nearest integer, allow $1/(2n)$
on the right of each estimate.

**Proof.** For $S\ge2\sqrt h$ the upper end follows from
[the small-defect theorem](../envelope/README.md) for $h<.24$
and [the dense theorem](../envelope/DENSE.md) for $h\ge.24$.
In their notation $Sp_0=h/r_0\ge x$ since $r_0\le y$. Thus the
$bSp_0$ branch gives $D_a\le D_0$, while the $aY$ branch gives
$D_a\le h+ab-2aY$. For $S\le2\sqrt h$ we use
[the low second moment theorem](../low-S/README.md), with $Y=S/2$,
yielding the same last bound. This range only occurs at $h\ge.24$
in the corollary, since for $h<.24$ the small-defect theorem
guarantees a positive discriminant. In all cases $Y\le y$.

If $x\ge a$, every cut satisfies $C\le ay$, so
$0\le D_a-D_0\le2a(y-Y)$. If $x<a$, then
$bx-aY=x(y-Y)-(a-x)(1-y+Y)\le x(y-Y)$, which proves the upper
deviation in (12). For the opposite deviation with $x<a$, split according to $Y$.

* When $Y\ge b$, we have $S\ge b+h/b$, hence $\sigma\le\sigma_1$.
  By (1), with $X=h/Y$,
  $D_0-D_a\le2b(X-x)\le2Y(X-x)=2x(y-Y)$.
* When $Y<b$, the elementary $D_a\ge ab-h$ gives
  $D_0-D_a\le2x(y-b)\le2x(y-Y)$.

This proves (12). It is sharp for $x\ge a$ throughout the domain,
by the attaining families of the cited upper bounds. For $x<a$
it is also sharp when $Y=b$, by (1).

For (13) take $h<1/4$ and $\sigma>0$. At fixed $h$ the ratio
$2x(y-Y)\sqrt\delta/\sigma$ is maximized at $S=2\sqrt h$.
Indeed for $S\ge2\sqrt h$ it equals
$$
 \frac{2\sqrt\delta}{y-X},\qquad X=h/Y ,
$$
by $\sigma=x(y-Y)(y-X)$, and increases with $\sigma$. For
$S\le2\sqrt h$ it equals
$\sqrt\delta/y+2x\delta/\sigma$, decreasing with $\sigma$.
The value at the switch is
$$
 \frac{y-x}{y-\sqrt h}=1+\frac{\sqrt h}{y}.
$$
Even if the switch is outside the allowed range at this $h$, the
same calculation gives an upper bound. For $x\le a$ this last
expression is $1+\sqrt{x/(1-x)}$, increasing in $x$. For $x\ge a$
the extra factor $a/x$ in (12) gives $a/x+a/\sqrt h$, decreasing
in $x$. Both branches meet at $1+\sqrt{a/b}$. Equality is attained
at $h=ab$, $S=2\sqrt h$ by the balanced complete biclique of
masses $\sqrt h,\sqrt h$ with isolates. The case $\sigma=0$
follows directly from (12).

In the joint limit $(h,\sigma)\to(ab,0)$ with $\sigma>0$, the
sharp asymptotic prefactor in front of $\sigma/\sqrt\delta$ is
**one**. Indeed $X\to a$, $y\to b$, and
$2\sqrt\delta/(y-X)\to1$. Equality to first order holds along
$h=ab$ by the complete $X,Y$ biclique with isolates. More precisely,
at fixed $.1945\le h<1/4$, the limiting worst absolute prefactor
is $b/y$ if $x<a$ and $a/x$ if $x\ge a$. The former follows from
(11) because the upper envelope is below $D_0$ for sufficiently
small positive $\sigma$ at such fixed density. The latter follows
from sharpness of (12) and $X\to x$.
