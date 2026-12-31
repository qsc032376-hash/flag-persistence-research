# Optimizing a deletion on the same four-label history

**H25, M21, M22. CLOSED-GLOBAL** on the classes below. The gap in
this note is from the unrestricted designated supremum $C$. It does
not by itself imply a gap from the restricted optimum $B_*$. Write
$B_-=.04372729422144104836$ and $B_+=.04372729422144104837$.
The [split certificate](../../effective-local-radius/SPLIT_CURVATURE.md)
gives $B_-<B_*<B_+$, $.43258404247009<\alpha_*<.43258404247010$.

## The optimized test

Take **any** triangle-free designated prefix limit. Mark a measurable
deleted set $E$ of mass $e$ with $0<e<1/4$. Fractional membership
uses a private randomizer on a common pullback. Write $K=E^c$,
$c=1-e$. Use **unordered, whole-space** original masses $H,M,I$ on
$KK,KE,EE$ respectively and $P=M+I$, $h=H+P$. Suppose any history
induced on $K$, normalized to vertex mass one, has score at most
$B_*-L$ for a certified $L\ge0$. Define
$$
 k=H/c^2,\quad m=M/(ce),\quad i=I/e^2,\quad x=e/c,\qquad
 r=6B_+-m^2/2-ki,\quad s=4B_+-mi,\quad t=B_+-i^2/2 .
$$
Here $m$ is a mixed density. The letters $s,t$ in this calculation
are local polynomial coefficients. For every **total** multiplier
$u=1+\lambda>1$ with $u\ge(c+eu)^4$,
$$
 \begin{split}
 C-V_W&\ge\Phi(u),\\
 \Phi(u)&=c^4\{L(1-1/u)-r x^2(u-1)-s x^3(u^2-1)-t x^4(u^3-1)\}.
 \tag{1}
 \end{split}
$$
The optimized right side is strictly positive precisely when
$$
 c^4L > (6e^2-4e^3+e^4)B_+-P^2/2-hI .                  \tag{2}
$$
This describes the exact open sign region of this certificate for
the supplied $L$ and $B_+$. Pointwise positivity can be arbitrarily
small near the boundary. The uniform applications below specify a
fixed positive margin.

**Proof of (1).** Here are the details of the
[positive perturbation](../round-4/GLOBAL_VARIATIONAL_RIGIDITY.md)
used as input. Take an attaining marked law, or pass to the limit of
laws tending to the supremum. Raise original death marks to at least
the prefix endpoint, which every triangle completion must reach. For
$j=0,\ldots,4$ let $q_j$ count successful comparisons involving exactly
$j$ labels in $E$ in score units, so that $\sum q_j=V_W$ and
$q_0\le c^4(B_*-L)$. Indeed sampling only retained vertices preserves
each such comparison, and can remove additional witnesses. Birth
ranks may be sorted again after sampling. For every fixed bounded
nonnegative vertex density the sampled triple constraints still hold
and disjoint pair ties stay null. These are the sampling and pullback
properties in the [marked reduction](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
For a sequence of colored finite histories the same argument applies
on a joint marked subsequence. The overlapping-label error vanishes
after normalization by $n^4$. The hypotheses on the retained prefix
must hold in the limit. No finite extremal equation is assumed.

Weight labels of $E$ by $u$, keeping weight one on $K$. The new
total mass is $c+eu$. Thus
$$
 (c+eu)^4 C\ \ge\ \sum u^j q_j
 \ \ge\ uV_W-(u-1)c^4(B_*-L)+u(u-1)\Lambda,
$$
where
$$
 \begin{split}
 \Lambda
 &=M^2/2+HI+(u+1)MI+(u^2+u+1)I^2/2\\
 &=P^2/2+HI+uPI+u(u-1)I^2/2.
 \end{split}
$$
Indeed the prefix-only comparisons have polynomial
$(H+uM+u^2 I)^2/2$ because two disjoint originals earn exactly one
comparison. Keep only those contributions in $(u^j-u)q_j$ for $j\ge2$.
The indexing counts vertices, with no charges to individual witnesses.
With $A=u-(c+eu)^4\ge0$, the resulting expression for $u(C-V_W)$
has coefficient $A$ on $C$, so use $C\ge B_*$. The combined coefficient
of $B_*$ is $A-(u-1)c^4$, strictly negative by expansion at $u=1$,
so replace $B_*$ by $B_+$. Dividing by $u$ and collecting powers gives (1).

**Strict concavity.** Always $t>0$ by Mantel's inequality $i\le1/4$.
In fact $s>0$ without a mixed-degree hypothesis. In units of $E$,
for almost every retained point its neighbor support $S$ in $E$ is
independent by triangle-freeness. If $z=|S|\le1/2$, then $zi\le1/8$.
Otherwise put $R=E\setminus S$ and let $D_{SR}$ be the unordered
missing mass in $S\times R$. Each internal original of $R$ requires
combined missing degree into $S$ at least $z$. Integrating with original
weights gives $zI_R\le (1-z)D_{SR}$ for internal mass $I_R$ in units of
$E$. Hence $i=z(1-z)-D_{SR}+I_R\le z(1-z)$, so $zi\le4/27$.
Integrating this support bound over the retained labels proves
$mi\le4/27<4B_+$. Consequently
$$
 c^{-4}\Phi''(u)=-2L/u^3-2s x^3-6t x^4u<0.
$$
This proof permits negative $r$. The right derivative at one is
$c^4(L-rx^2-2s x^3-3t x^4)$, equal to the left side minus the right
side of (2). Also $\Phi(1)=0$. The sign domain is $1<u\le\gamma(e)$,
where $\gamma>1$ is the unique solution of
$e=1/(1+u^{1/4}+u^{1/2}+u^{3/4})$. These observations prove (2).

**Optimizer.** For $L>0$ or $r<0$ there is a unique positive $\zeta$
satisfying
$$
 L/\zeta^2=r+2s\zeta+3t\zeta^2 .
$$
The difference decreases strictly from a positive limit to a negative
one. For $L=0,r\ge0$ use $\zeta=0$. At fixed normalized data, the
maximal positive range of (1) is
$0<e<\min(1/4,\zeta/(1+\zeta))$. There the unique maximizing $u$
is $\min(\gamma,\zeta/x)$, because this solves the derivative test
with the upper endpoint constraint. Otherwise the supremum on the
nonempty multiplier interval is zero as $u\downarrow1$. At $e=0$
one can use $C-V_W\ge L$ directly. For $e\ge1/4$ the sign substitution
has no allowed positive increment.

At fixed $k,m,i,L$ the maximizing multiplier decreases with $e$ on
the positive range. At fixed $e$ it is nondecreasing in each of
$L,k,m,i$ (keeping the other normalized parameters fixed), strictly
in $L$ until clipped. At fixed $e,h,I,L$, increasing whole incident
mass $P$ at the expense of $H$ increases the perturbation gain, since
$\partial_P\Lambda=P+(u-1)I$ and
$\partial_P\partial_u[(u-1)\Lambda]=P+2(u-1)I\ge0$.
Thus the optimizer can only move right until clipped. These are
comparisons between feasible data. A change in $P$ need not physically
preserve the same $L$.

## Uniform deletion regions

Suppose $K$ admits a split with normalized smaller side $a\in[.42,.5]$,
total missing cross mass $D$ in **normalized core units**, and both
essential relative weighted missing degrees at most $10\%$ of the
opposite retained side. These caps force independent sides since each
same-side pair has common neighbor mass positive. By the
[directional contact theorem](../refinement/asymmetric_caps.md)
for arbitrary histories one can take
$$
 L=B_*-F(a)+D^2/2+D^3/(6a^2).
 \tag{3}
$$
It suffices to use any lower bound for this loss. No assumption is made
on the incident edges or internal graph on $E$ beyond triangle-freeness.

Each row below applies on the **whole closed domain**
$0\le e\le e_0$, $a_0\le a\le.5$, including both orientations at
equality. The gap is a strict lower bound on $C-V_W$. The last column
rounds down the sign cutoff in $e$ when only the displayed split loss
$L_0$ is used and all external prefix bonuses are dropped.

|$e_0$|$a_0$|$L_0$|$u$|gap in trillionths|cutoff floor|
|---:|---:|---:|---:|---:|---:|
|.005|.440|.000012812769319|1.384|970891|.006907950063|
|.010|.445|.000035703986202|1.146|560680|.011443725817|
|.014|.450|.000069818966707|1.137|962905|.015882930393|
|.015|.450|.000069818966707|1.060|211435|.015882930393|
|.020|.456|.000125231001373|1.055|322160|.021083972082|
|.030|.468|.000281613842863|1.037|325659|.031078693628|
|.047|.490|.000712607856589|1.022|288788|.047998189641|
|.055|.500|.000961994742274|1.001|1439|.055073110570|

The continuous proof uses monotonic decrease of $F$ above $\alpha_*$
and the directed series upper at $a_0$ to give $L_0\le B_--F(a_0)$.
Drop $\Lambda\ge0$. At a fixed $u>1$ the resulting lower bound
$[A B_+-(u-1)c^4(B_+-L_0)]/u$ decreases with $e$, since
$(c+eu)^3B_+>c^3(B_+-L_0)$. The sign check $A\ge0$ is also hardest
at $e_0$. The [rational replay](deletion5.py) checks just these endpoints,
brackets the cutoff via (2), and never indexes a continuum by
rounding $e$ or $a$ to a nearest grid point. This is a sufficient
region. Its sign cutoff carries no claim of sharpness for actual orders.

## M21. Independent low-row certificate

In the Round IV escape example take whole sides $.47,.53$, full rows
$.01$, deleted rows $e=.0127$ of degree $.225$, with the remaining
row band biregular and the deleted band biregular. The unordered
original mass is $.2401$. Deleting the low rows gives
$$
 c=.9873,\quad M=P=1143/400000,\quad I=0,\quad H=94897/400000,\quad
 a=4573/9873,\quad D=.0051265/c^2=512650/97476129 .
$$
All the omitted mass now lies in the rectangle of sides $.4473,.53$.
The maximum relative omissions are $10253/474138$ and $10253/484738$,
using $.4573$ for the full retained row mass in the column denominator.
Both are below $.022$. In (3) use the split loss
$.2116(a-.43258404247010)^2$, valid by the global curvature certificate.
For $\lambda=5/4$ the total multiplier is $u=9/4$. The coefficient
$A>1.18497$ is positive. Direct rational substitution gives
$$
 C-V_W>.000064030660281643>.00006403 .
$$
Since $0<a-\alpha_*<1/32$, using $.225913194784$ instead of $.2116$
already gives $>.000071104534414773$. Using the lower split loss
$\lfloor10^{15}(B_--F_{\rm upper}(a))\rfloor/10^{15}$ plus both
hole terms, the optimum of (1) lies between $.000071383776288908$
and $.000071383776288909$. The derivative root lies between
$2.34932777746679842$ and $2.34932777746679843$. The script evaluates
the lower endpoint of a finer rational bracket and uses its tangent
as an upper bound on the maximum. This last enclosure is for the
certificate, with no assertion about equality in the score inequality.

## A family and cut neighborhood

Still use sides $.47,.53$ with complete rows of mass $R\in[.005,.025]$,
low rows of mass $e\in[.011,.015]$ and mean degree $d\in[.20,.25]$,
and $h\in[.24007,.24013]$. Require constant degree on the ordinary
remaining rows and constant total degree $h/.53$ on columns.
The retained rectangular omission lies in
$[.00897-.015\cdot.33,.00903-.011\cdot.28]$.
Absolute row and column omissions there are bounded by
$.00595/.43$ and $.00903/.53$ respectively. Therefore (3) applies
with $a>.461$. Dropping all bonuses and using $u=1.65$ gives
$C-V_W>.000029683$ uniformly.

For every triangle-free prefix within **closed cut distance $10^{-5}$**
of any such realization, choose a common pullback with rectangle cut
discrepancy at most $.0000101$. From the retained core discard also
rows whose absolute missing degree on old retained columns has increased
by more than $.02$, and apply the transposed test on old retained rows.
Each bad set has mass at most $w=.0000101/.02$ by testing that rectangle.
After both removals, absolute omissions have increased by at most $.02$
over the original bounds, as restricting the opposite set can only
decrease missing mass. Remaining side masses are at least
$p=.455-w,\ q=.53-w$, so the two relative caps remain below $.10$,
the smaller-side ratio is at least $p/(p+.53)>.461$, and
$e_{\rm total}\le1-p-q<.017$. Using $u=1.5$ proves the uniform gap
$C-V_W>.000019307$. These last two applications allow arbitrary
correlations and use no pointwise continuity of degrees in cut distance.

The replay is [deletion5.py](deletion5.py) with
[exact output](certificates/deletion5.log). The split series and
contact inequalities are analytical dependencies. The scalar script
verifies the substitutions and interval directions only.
