# M16 · Larger low-degree tail allowances on all three Focus rows

**Status.** Focus 1 remains open. The following two subregions have
all-order upper bounds. They also apply to Focus 2 and Focus 3. Keep
the full [canonical domain](../../e6-final/domain/README.md) and
[original indices](../refinement/FOCUS_JOINT.md), including
$p=y\in[17/32,9/16]$, $x=1-p$, $D\le1/64$ on row 1. We use
an overset to prove the upper. In particular the retained coloring
need not match the original independent pivot neighborhood.

For any triangle-free designated original with
$L=.24007\le h\le H=.24013$ and
$.007576368\le\sigma\le.007636368$, let $e(r)=|\{f<r\}|$
in full original degrees. Put $V_+=.0019592124\ge V$.
For every chronological completion the limiting envelope satisfies

| $r$ | $E$ with $e(r)\le E$ | upper for $V_W$ | previous mass allowance |
|---:|---:|---:|---:|
| .439 | .00060 | .043724648624 | .00035 |
| .4315 | .000175 | .043725991443 | .00010 |

Thus the complement requires **both** lower tails strictly above
the new mass allowances. There is no assertion of a better gap
on points already covered by the [previous tests](../round-3/FOCUS2_CLOSURE.md).

## Joint payment used here and in M20

Suppose we remove mass $e\le E$, put $c=1-e$, and the remaining
graph is bipartite with whole-space sides $a\le b$, $a/c\ge A$,
retained edge mass $H_C\ge L-me$ and $D_C=ab-H_C$.
If a clock comparison gives normalized retained score
$Q_C\le B_+-\lambda$ with $B_+=.04372729422144104837$ and
$0<\lambda<B_+$, then
$$
 V_W\le (1-E)^4(B_+-\lambda)+EW_0+E^2/2,\qquad
 W_0=1/2-L+mE+\tfrac23(1/2-A)^{3/2},                        \tag{1}
$$
provided $W_0\ge4B_+$. Indeed use
[H16 (2)](../round-3/JOINT_ATTACHMENT.md) with the $W$ price
for comparisons touching exactly one outside label. For each
such root the bound is
$$
 abc+cD_C+(b^2-a^2)(v-u)/2-(u^3+v^3)/3 ,
$$
where $u,v$ are the actual two retained contact degrees. The
first two terms sum to $c(2ab-H_C)\le1/2-L+mE$.
The $u$ terms are nonpositive and
$(b^2-a^2)/2\le1/2-A$. Maximizing $(1/2-A)v-v^3/3$ gives the
last term in $W_0$. The separate multiple-root cap
$e^2 c^2/2+e^3c/3+e^4/12\le e^2/2$ completes the bound at $e$.
Its right side is nondecreasing on $[0,E]$ by differentiation.
This counts disjoint classes of comparisons and drops the
nonnegative loss from external witnesses just once.

## Extraction and chronology

Remove $f<r$ once, with $m=r$, $A=.4535$.
The retained minimum degree in whole units is at least $r-e>.4$,
forcing bipartiteness by the shortest odd cycle argument.
If the smaller normalized side $x\le A$, its full degree sum
is at least $H_C\ge h-re$. The centered indicator and Cauchy give
$$
 \sqrt{V_+}/2\ge h-re-2hcx
 \ge L(1-2A)-E(r-2LA)>\sqrt{V_+}/2.
$$
The middle bound first uses $h\ge L$, $x\le A$ and then
$r>2LA$. The last strict comparison in the checker is the
contradiction. Also $H_C/c^2\ge L$ because $r<L(2-E)$.

For each normalized aspect interval $[l,u]$ below the relative
mean omission lies in $[d/10^4,d'/10^4]$ by
$$
 1-\frac{H}{(1-E)^2l(1-l)}
 \le 1-\frac{H_C}{c^2x(1-x)}
 \le 1-\frac{L}{u(1-u)}.
$$
Both relative omission caps $k/n,j/n$ in the table hold since
$(r-E)/(1-E)>\max\{(1-k/n)(1-l),(1-j/n)u\}$.
This normalization matters for the larger allowances.

| $10^4[l,u]$ | $d,d'$ at .439 | $n,F,k,j$ | $d,d'$ at .4315 | $n,F,k,j$ |
|---|---|---|---|---|
| 4535–4585 | 298,332 | 160,55,32,7 | 303,332 | 200,76,43,12 |
| 4585–4650 | 315,351 | 120,38,23,7 | 319,351 | 160,58,33,12 |
| 4650–4770 | 334,378 | 120,36,22,10 | 332,378 | 140,44,28,14 |
| 4770–5000 | 361,400 | 100,28,17,13 | 360,400 | 120,36,22,17 |

Use the exact H17 signed [three-clock comparison](../round-3/FOCUS2_CLOSURE.md#chronological-certificate)
including its cell boundary and interpolation convention. The
[checker](contact_strips.py) recalculates all four new potentials,
using the same integer recurrence and quadratic fill partition as
[H17](../round-3/focus2_certificate.py). The second column of
tests uses the unchanged lower loss $.0000174$ certified in the
[H17 log](../round-3/focus2_certificate.log). Substitute the
worst loss of each set of tests into (1), rounding the square
root up by integer arithmetic before cubing. The first two
payment lines in [the replay](global_round4.log) give the
stated ceilings rounded up in units $10^{-12}$.

The core order is always the restriction of the actual history.
Its two internal insertion sets and endpoint unions are nested,
with either unchanged on a window idle on that side. Its unfilled
cross pairs only decrease. The inherited potential integrates on
that path, so a counted loss does not rely on reordering core
events. For marked laws, carry the original color and the removed
label mark in sampling. Conditional incident counts concentrate
uniformly up to vanishing errors by the same union bound as H17.
This includes vertices of degree exactly $r$, which are retained.
The strict extraction and cap inequalities survive sampling, and
the closed mean intervals hold in the limit. Induced-order
restriction preserves every successful retained comparison.
The H16 error on fewer than four labels vanishes. Thus every
marked law has the displayed upper.

## A realized interior point

Take columns of mass $b=.5446$, rows of mass $1-b$. Among rows
use groups of masses $.0005,.001,1-b-.0015$ with degrees
$.20,p,t$ where $p=.535$ and $t$ is determined by $h=.2401$.
Use circular bands of these widths to the columns, with no other
edges. All columns have degree $h/b$. Rational cyclic subdivisions
realize these data, including the maximum-degree group.
The pivot is in that group and $D=p(1-p-h/b)$.
The [exact tests](contact_strips.py) verify the row inequalities,
$R_N>2\cdot10^{-7}$, $R>1.95\cdot10^{-5}$ and
$D+I-\sigma-D^2/[p(1-p)]>9\cdot10^{-6}$.
For $R$ the top mass $\alpha_*$ by degree is on the independent
rows, so its crossing is also the maximum possible degree sum.
Both old H17 tail tests fail because the two tails have mass
$.0005$. This example witnesses the enlargement. The full region
proved above is independent of the example. The nonuniform tails
above both allowances still need a score estimate.
