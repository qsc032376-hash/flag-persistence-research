# H78 companion. Actual partial bilateral retention beyond the low-only cut

**PARTIAL for the four signatures.** Continue the binary
[H73_ESCAPE](../round-14/H73_ESCAPE.md) family with six
particular new parameter boxes. They evade all previously
listed structural gates through H67, both prior whole-medium
deletion routes and both H73 tests on their unique proper
low-only cut. A **partial** bilateral retention succeeds.
This is not a claim of escape from every arbitrary H73
deletion, or a history attaining the benchmark.

## Realization and inherited chart

Retain H73_ESCAPE's eight block classes and circular
binary construction, with the following centers:

| Parameter | Value | Parameter | Value |
|---|---:|---|---:|
| $h$ | .24007511 | $r$ | .010 |
| $x$ | .0168 | $t$ | .00235868 |
| $w$ | .00854791 | $y$ | .0185 |
| $m_1$ | .39869697 | $m_2$ | .23825851 |
| $n_0$ | .21098217 | $n_1$ | .14100835 |
| $v$ | .0123 | $d_m$ | .3468 |

These are the previous six centers varied in four entries
$x,y,v,d_m$, not a reuse of H73's structural calculations
at new numbers. For each $p=.4999,.5001$, take
$(\delta,I)=(0,0),(.0002,0),(0,t^2/40)$, respectively.
The pair mass conventions, actual chart orientation and
independent closed radius-$10^{-7}$ boxes on every
listed parameter and $p$ are as before; nonzero $\delta$
varies likewise, exact zeros and the relation $I=t^2/40$
are retained.

Explicitly $b=p+\delta,\ a=1-b,\ z=x-t,\
U=a-r-x-v,\ c=b-w-y,\ d_i=b-m_i,\ u_i=a-n_i,\ e=p/b$.
Using row masses $r,t,z,v,U$ and column masses $w,y,c$,
put
$$
 G=Uc-\{h-I-rp-td_1-zd_2-vd_m-w(u_0-re)-y(u_1-re)\}.
$$
The crossed-density matrix is
$$
 \begin{pmatrix}
 e&e&e\\
 0&0&d_1/c\\
 0&0&d_2/c\\
 0&0&d_m/c\\
 (u_0-re)/U&(u_1-re)/U&1-G/(Uc)
 \end{pmatrix}.
$$
On local circle coordinates connect column-minus-row
difference in $[0,\beta)$ for density $\beta$. In the odd
variant add internal original pairs on the row of mass $t$
at circular distance in $[19/40,1/2)$. The exact reader
checks all entries, $d_1/c<19/40$, and the row degree
$f_1=d_1+2I/t$. Thus internal neighbors share no crossing
neighbor and cannot form an internal triangle; the
overall binary designation is triangle-free. Rational
centers admit finite binary step realizations using
the least common multiple of the displayed rational
denominators and 40, as in H73_ESCAPE; no suffix
chronology is being fabricated.

The remaining high-row and high-column degrees are
$$
 d_3=(h-I-rp-td_1-zd_2-vd_m)/U,\qquad
 g_3=(h-I-wu_0-yu_1)/c .
$$
The original degrees are the five row values
$p,f_1,d_2,d_m,d_3$ and three column values $u_0,u_1,g_3$.
Here each first-row label is an actual maximum-degree
pivot $p$, since
$$
 .10<d_1\le f_1<.111<d_2<u_0<d_m<u_1<.416,\qquad
 .485<d_3,g_3<p .
$$
As in H73, the pivot chart has
$I_{\rm chart}=(h\delta+pI)/b$ and
$D_{\rm chart}=I_{\rm chart}-h+p(1-p)$.
The exact reader [focus15.py](focus15.py) independently
tests all retained previous H68/H73 structural gate
inequalities with the new box values, including the
arbitrary proper-cut uniqueness and minimum-degree
eviction arguments. Its degree-defect intervals are:

| Pivot | Variant | Signature | $10^{12}\sigma$ box enclosure |
|---|---|---|---:|
| .4999 | proper | L0L | 7599069338–7601269695 |
| .4999 | proper, offset | L1L | 7598249335–7600752157 |
| .4999 | odd | L1L | 7599285686–7601486108 |
| .5001 | proper | H0L | 7598369061–7600569740 |
| .5001 | proper, offset | H1L | 7597471170–7599974320 |
| .5001 | odd | H1L | 7598585300–7600786044 |

All inherited scalar gates and the H68 list of arbitrary-cut
arguments in their stated deletion domains apply with these
new validated inequalities. The actual low group is
$X$ (the two rows of total mass $x$), the two assigned
medium populations are the row $M_A$ of mass $v$ and the
columns $M_B$ of total mass $w+y$, and the other
three classes are high. The two assignments still have
zero common high-neighbor support across assignments;
both survive every removal of at most .002. H63 and H67
therefore fail as in H73_ESCAPE (the H67 A mass bounds
and B full-degree threshold fail separately). The chart,
degree defect, original mass and all required strict
structural inequalities were checked on six centers and
six closed boxes, not presumed by parameter closeness.

## Full-orientation and low-only failures

Removing $X\cup M_A$ has mass .0291 at each center
and $X\cup M_B$ mass .04384791. Both exceed the H68
deletion allowance .021 throughout the boxes.
The reader checks the actual retained clock inputs
for these two whole deletions as in H73_ESCAPE:
aspect boxes [.478,.486] and [.493,.500], high side
smaller, and respective old cap pairs
$(26/280,123/280)$ and $(19/280,128/280)$ with mean
omission below .027. Their old uniform retained ceilings
are therefore $U_A=.043489371930236$ and
$U_B=.043516208991461$. Even at the lower deletion
endpoints, $(1-4d)B_--(1-d)^4U<0$ for both; hence
H78.2 (or the inherited convex-tangent argument)
shows that these **particular ceilings and whole removals**
cannot give a positive one-union reweight gap at any
admissible multiplier. This does not rule out a different
stronger ceiling on the same retained cut.

Now remove only $X$. Put $A_0=a-x$ and
$$
 H_0=h-I-td_1-zd_2,\qquad
 g_c=(H_0-wu_0-yu_1)/c .
$$
This cut has widths $A_0<b$. Its proper coloring
is unique up to reversal: every two surviving
columns have positive common support in the
surviving rows since $2u_0-a>.060>x$, and every surviving
row has a positive column neighborhood. Any cut with
H73's maximum omission caps would be proper, so
could only give this coloring. On it the row medium
population has fraction $v/A_0>.025$ and omission
$1-d_m/b>.305>.035$ across the boxes. The H73 S
ordinary-row cap and exceptional allowance therefore
fail. The H73 T **maximum** row cap .305 also fails.
This is an obstruction to both H73 profiles for this
specific low-only deletion on **any** cut, not just
the displayed orientation; it is not a statement
about every possible partial deletion.

## One realized partial bilateral deletion

Use the independent tag construction of [H78 §3](H78.md).
After removing $X$, retain fraction $\theta_A=.55$
of $M_A$ and $\theta_B=.60$ of both columns in
$M_B$, keeping all high labels. This is one concrete
deletion of mass
$$
 d=x+(1-\theta_A)v+(1-\theta_B)(w+y),
$$
whose center is .033154164. Denote its actual retained
side widths by $A=a-x-(1-\theta_A)v$ and
$B'=b-(1-\theta_B)(w+y)$. All original edges on
the remaining graph are crossed, since the internal
odd edges were in $X$. The medium row retains all
its original degree $d_m$, and the two medium
columns retain $u_0,u_1$: the opposite medium
populations have no original incidence to one another.
The actual retained high-label degrees are exactly
$$
 \begin{aligned}
 p_{\rm ret}&=p-(1-\theta_B)(w+y)e,\\
 d_{3,\rm ret}&=d_3-(1-\theta_B)
                   [w(u_0-re)+y(u_1-re)]/U,\\
 g_{c,\rm ret}&=g_c-(1-\theta_A)vd_m/c .
 \end{aligned}
$$
The original crossed mass becomes
$$
 H_{\rm ret}=H_0-(1-\theta_A)vd_m
                    -(1-\theta_B)(wu_0+yu_1).
$$
The reader verifies this independently from H78.3,
using the four actual crossed-hole quantities
$$
 \begin{aligned}
 O(K_A,K_B)&=rc(1-e)+G, & O(M_A,K_B)&=v(c-d_m),\\
 O(K_A,M_B)&=w(r+U-u_0)+y(r+U-u_1),&
 O(M_A,M_B)&=v(w+y)>0 .
 \end{aligned}
$$
Their retained expression with coefficients
$1,\theta_A,\theta_B,\theta_A\theta_B$
equals $AB'-H_{\rm ret}$ at every exact center.
In particular the entire opposite-medium hole
term is genuine, and neither side's deletion
has been inferred from an unrelated allocation.

The exact boxes give the following simultaneous
bounds on this one actual retained graph:
$$
 \begin{gathered}
 .03315<d<.03316,\quad .493<\alpha=A/(1-d)<.495,\quad
 0\le \kappa=1-H_{\rm ret}/(AB')<.0137,\\
 k_{\max,A}<.292,\quad k_{\max,B}<.396,\qquad
 k_{0,A}<.010,\quad k_{0,B}<.0041,\\
 0<\theta_A v/A<.0142,\qquad
 0<\theta_B(w+y)/B'<.0333 .
 \end{gathered}
$$
Both medium populations remain positive. These
actual cap and omission data meet the **same**
H73 T normalized cap inputs, but the deletion
is deliberately beyond .030. H78's T row
[.493,.495] with enlarged deletion allowance
.0365 uses the existing H73 retained upper
.043320695610820 and multiplier 1.012. Its
one-union gap is uniformly $>6.05\cdot10^{-8}$.
Thus this particular partial retention is a
new admissible certificate on all six boxes.

This is not the only possible partial deletion.
The exact reader also demonstrates a smaller partial
choice $\theta_A=.90,\theta_B=.85$, deletion
in (.021,.030), aspect in [.491,.493], and the
same T cap inputs. H73 already permits that
smaller choice, though not the low-only
deletion. Consequently our example is not
claimed to lie outside every possible H73
arbitrary retention. It demonstrates the
failure of the earlier low-only and full-medium
fixed routes; partial bilateral selection using
the actual missing rectangles can repair them.
It also illustrates the larger H78 domain on a
different explicit deletion, without suggesting
that the larger budget is necessary for this
particular family.

**Remaining limitation:** no structural box here
has been certified to pass all H73 arbitrary
partial deletion tests, let alone the new H78
ones, and none has an actual suffix history
satisfying the simultaneous old rank, price
stationarity, shared-budget matching, and
true-time recovery conditions at the benchmark.
The H72/H77 temporal implications concern those
missing data on a single actual window. The
new structural nonattainment does not supply
that temporal certificate, nor prove the four
full L0L/L1L/H0L/H1L intersections empty.

The command python focus15.py checks six exact centers,
six closed parameter boxes, and the two partial
deletion controls at each. The parameter boxes
are closed in this family, not cut-distance balls.
