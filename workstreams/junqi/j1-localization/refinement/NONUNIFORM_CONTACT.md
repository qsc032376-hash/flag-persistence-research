# H13 · A centered second moment in place of maximum missing degrees

Use any cut $A,B$ of masses $.421\le a\le.5$, $b=1-a$, $z=ab$.
Write $D=\int_{A\times B}(1-W)$, $\kappa=D/z$ and
$d_A(x)=\int_B(1-W(x,y))\,dy$, with the symmetric definition
of $d_B$. These degrees are in whole-space units. Set
$$
 E=\int_A d_A^2+\int_B d_B^2-D^2/z
   =\int_A(d_A-b\kappa)^2+\int_B(d_B-a\kappa)^2 .
$$
The equality uses $\int_A d_A=\int_B d_B=D$. All scores below
are limiting designated-prefix scores on a triangle-free original.
An internal original on either side is allowed.

**Theorem.** If
$$
 \kappa<k=.0499,\qquad
 E\le \tfrac52 a^2(k-\kappa)^2D^2,                              \tag{1}
$$
then every completion satisfies
$$
 q\le F(a)-.03D^2-.6D^3.                                      \tag{2}
$$
Thus one can use $C=1/z+(5/2)a^2(k-\kappa_{\max})^2$
on any fixed $\kappa\le\kappa_{\max}<k$. For example one can add
$.00004322$ to $1/z$ at mean at most $.04$. This is a small
variance domain. Individual omissions can still reach 100%.

### Proof

Mark as exceptional all rows with $d_A>kb$ and columns with
$d_B>ka$. Their total mass $e$ is at most $E/[a^2(k-\kappa)^2]$
by integrating squared deviations on disjoint color classes.
In particular $e\le2.5D^2<.0004$ since $D\le.0125$.
Put $c=1-e$. In the remaining induced graph every missing degree
in opposite-side units is at most $k/(1-e/.42)<.05$. Thus
common opposite neighbors prohibit internal originals on the retained
part. Its renormalized smaller side $a'$ satisfies
$|a'-a|\le .58e/c$ by subtracting the deleted mass in each side,
then taking the minimum. Also $a'\ge.42$. Write $D_C$ for the
retained missing cross mass **before** normalization. We have
$D_C\ge D-.58e$, since the removed strips touch at most $.58e$
of the cross rectangle, counting their overlap only once.

Apply [the contact theorem](../contacts/CONTACT.md) to the
induced order. For four distinct labels with at least one
exceptional vertex, at most two disjoint comparisons can score,
as proved in [the deletion inequality](../contacts/FOCUS.md).
Use that inequality with the cubic retained. This gives
$$
 q\le c^4 F(a')+(1-c^4)/12
       -D_C^2/2-D_C^3/(6c^2(a')^2).                            \tag{3}
$$
The finite direct-cap version adds $1/(8n^2)$ for an integral
input cut. At a marked limit restrict the vertex labels, sample
the induced order and use the retained limiting envelope as in
the linked proof. In particular no renormalized uniform birth
assumption is imposed on the retained events. Internal clocks,
fills and their nested endpoint sets are those of one history.
Retained-only comparisons pay the contact charge once. All other
comparisons use the four-label bound only, including those with
several exceptional labels. This prevents a repeated charge of the
core deficit to correlated exceptional roots. If the crossing
deficits on the two removed strips are $D_A,D_B$ and their
intersection carries $D_{AB}$, the square in (3) is exactly
$(D-D_A-D_B+D_{AB})^2$. In particular the use of $(D-.58e)^2$
below includes the linear-in-$e$ mixed term.

On $[.42,.5]$ one has $|F'|\le 27/1024$ and $F\ge.0427$.
Indeed $F'$ decreases to $-27/1024$ by
[split curvature](../../effective-local-radius/SPLIT_CURVATURE.md).
The base polynomial plus the positive series gives
$F''\ge-3a+4a^2\ge-9/16$, so $F'(.42)\le(9/16)(.432585-.42)$.
Use concavity, $F(.5)=1051/24576$ and the slope bound from
$\alpha_*$ to $.42$. Consequently the first two terms of (3)
are at most
$$
 F(a)+[4(1/12-.0427)+.58(27/1024)]e < F(a)+.18e
$$
for $e>0$, with equality to $F(a)$ for $e=0$. Now
$D_C\ge(1-.58\cdot2.5\cdot.0125)D=(1571/1600)D$.
[Exact substitutions](nonuniform_contact.py) yield (2).

For a nonuniform binary example take $a=.45$ and isolate a
relative fraction $u=10^{-9}$ of the rows. On the remaining
rectangle use a biregular omission pattern of relative width
$\delta=.02$, for instance a cyclic band on two unit circles.
Then $\kappa=u+(1-u)\delta$ and
$E=ab^2u(1-u)(1-\delta)^2$ satisfy (1). The specified cut
fails every uniform degree cap below one.

### Why a bare moment ratio on an arbitrary cut cannot work

Take the actual balanced complete bipartite kernel, but let the
test halves each contain exactly half of each actual side.
Every missing degree across the test cut is $1/4$, $D=1/8$,
and the uncentered second moment is $1/16=4D^2$.
There is a completion of value $F(.5)$, contradicting every
positive same-cut penalty in (2) if one imposes only the ratio
with $C\ge4$. For $C<4$, Cauchy already forces $D=0$.
The counterexample uses internal originals on the test cut.
It does not disprove a version restricted to a proper bipartition
or to a small mean omission.

## L03 · Where the unchanged five-percent proof first breaks

[contact_cap_scan.csv](contact_cap_scan.csv) tests the implication
$v\le2t$ at $x=.15$ immediately after (5) of
[CONTACT](../contacts/CONTACT.md). The earlier structural counts
and $W\ge(1-2K)Z$ still hold with the new $K$ substituted.
Choose strong row fraction $w=K$, weak active fraction
$v=(x^2-K^2)/(2K)$ and surplus $t=w+v-x$. Give the strong rows
a clique and join them completely to the weak rows, with no other
internal edges. The weak rows have internal degree $K$ and
the strong ones exceed it. Omit originally just the rectangle
from strong rows to a $K$ fraction of columns, and install this
internal graph before any fills. Both caps hold. The ordered
internal mass is exactly $x^2$, and the weak rows are still live
to the omitted columns. Hence $L_A=Kv$. At $K=.05$ the test
is tight. At every larger requested $K$ it has $v>2t$, so also
$L_A>2Kt$. All strict failures persist on an interval just above
$.15$ by continuity in $x$. These are actual states, not violations
of the score theorem. Any changed proof has to address the
failed step or replace it.

### Wider nonuniform domains from L04

Using the [directional grid](asymmetric_caps.md), the same proof
also gives $q\le F(a)-.014D^2-.59D^3$ on each of the following
domains. Keep (1) with its new gate $k$.

| Aspect $a$ | Mean and deletion gate $k$ | Retained cap |
|---|---:|---:|
| $[.421,.5]$ | .08965 | .09 |
| $[.421,.5]$ | .0996 | .10 |

Indeed, with $a_0$ the listed left endpoint and $K$ the retained
cap, $e\le e_0=2.5(K/4)^2$ implies $a'>a_0-.001$ and
$k/(1-e_0/a_0)<K$. Replace $1571/1600$ by $1-.58(2.5)K/4$.
The [scalar check](nonuniform_contact.py) verifies both resulting
coefficients on all rows. Thus (1) remains sufficient with no
maximum degree assumption on the original graph.
