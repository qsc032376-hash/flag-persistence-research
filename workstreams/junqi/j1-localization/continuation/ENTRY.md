# L13, H7 · Moment entry and an edit loss on the whole small-defect strip

**Theorem (marked limit).** For every triangle-free original and
arbitrary completion let $s$ be prescribed edit and $\sigma$ the
one-edge triple mass. The following implications impose **no**
additional restriction on $s$.
$$
\begin{array}{rcl}
 0\le\sigma\le 2\cdot10^{-3703}&\Rightarrow&q\le B_*-.1598167563s^2,\\
 0\le\sigma\le 10^{-3412}&\Rightarrow&q\le B_*-.00383s^2 .
\end{array}
$$
Since $\sigma\le s$ by triple counting, the same thresholds suffice
on edit itself. The first row also gives a quadratic edit loss for
all $10^{-3704}\le\sigma\le2\cdot10^{-3703}$, however large the
actual edit. The new deduction uses the [previous strip proof](../../e6-final/strip/README.md)
**before** its last conversion to a loss in $\sigma$. Its analytical
dependencies include [D §§2–3 at aec5e01](https://github.com/qsc032376-hash/flag-persistence-research/blob/aec5e01bccff6ddbf3b1702692e983e3e957d0de/phases/persistence_phase73/lxxiii-d/local-proof.md)
and the signed root receipts listed there. No PR 19 inequality is
needed for this deduction.

## Retaining aspect loss

Fix a row $(u,k)$ and assume $q>B_*-ks^2$. A neighborhood cut with
edit at most $3\sigma$ exists by the strip pivot argument. Let $p$
be its smaller mass and $x=|p-\alpha_*|$. Then $s\le x+3\sigma$
by nesting and $q\le F(p)+(79/2)\sigma$ by the
[linear comparison](../../e6-joint/LINEAR.md). At $\sigma=0$ this
already contradicts [global curvature](../../effective-local-radius/SPLIT_CURVATURE.md).
Otherwise
$$
 .2116x^2\le (79/2)\sigma+.16[(17/16)x^2+153\sigma^2]
 \quad\Rightarrow\quad x\le40\sqrt{\sigma}.
$$
Here the square estimate uses Young with parameter $1/16$.

Apply the strip absorption at cost $\le3u$ with this initial split
bound. Retain its notation $t,D,N,p_0,V,G,H,E$ and write
$y=|p_0-\alpha_*|$, $N'=N/(1+t)^2$. The sole changed aspect input
in the reduction is bounded by
$40\sqrt u+6u/\tau+15u/2<E$ for both rows. Thus $a,p_0$ remain
in $[.432,.433]$ and $|F'(a)|<E$. Taylor gives
$B_*-F(p_0)\ge A y^2$ with $A=.234898042942$, since
$-F''(\alpha_*)/2\ge.4697960858862/2$ and the cubic error is
at most $.254E y^2$. Before the competition test the candidate
cut of strip (4), **adjusted by moving mass $y$**, gives
$s\le y+5N'/2$. This is an upper on the infimum, regardless of
whether this particular cut is optimal. When $t=0$ the ordinary
cap gives $q\le F(a)-D^2/2$ and $s\le y+D$, which suffices.

For $t>0$ do not infer the strip's earlier score test from a loss
in $\sigma$. Split on the actual order.

* If $V<G-8N^2$, then $B_*-q\ge A y^2+8(N')^2$.
  Its coefficient on $s^2$ is at least $8A/(8+25A/4)>k$.
* Otherwise the expansion gives strip (5) directly. All subsequent
  smallness tests are unchanged: $D\le12u$, $t\le16u/(5\tau)$,
  $D+R\le H$, the derivative is bounded by $E$, and each residual
  root misses at least $\tau$ on each side. Use the signed receipt
  of strip §§2–3 with the same averaged root measure, single constraint
  $I_++Z\le R$, common contact clock and mixed term $-tmD$.
  In its notation $W=(N+b\beta t)/(1+t)^2$,
  $q\le F(p_0)-B W^2$ with $B/C^2\ge c$, where
  $c=.49999999999959,.0039$ respectively.
  The final assignment of roots to the larger side has discrepancy
  at most $CW$ before adjustment, so $s\le y+CW$. Consequently
  $B_*-q\ge A y^2+c(CW)^2\ge Ac\,s^2/(A+c)>ks^2$ when $s>0$,
  and $q\le B_*$ when $s=0$.

Both branches contradict the assumption. [entry.py](entry.py)
replays both endpoint parameter checks and the new displacement,
curvature and weighted-square tests. The old initial estimate
$15\sqrt\sigma$ is **not** used in the new displacement. This
is an analytical implication of the intermediate receipt bounds,
not an extrapolation of a theorem stated for a smaller final radius.

## An intermediate, parameterized entry criterion

For $|h-h_*|\le.0005$, $\sigma\le.0001$, $h_*=\alpha_*(1-\alpha_*)$,
the [sharp upper envelope](../envelope/README.md) gives
$$
 s\le 8|h-h_*|+17\sigma.                                         \tag{1}
$$
Indeed with $S=1-\sigma/h$, $Y=(S+\sqrt{S^2-4h})/2$,
$Z=S(1-\sqrt{1-4h/S})/2$, the two branches subtract
$2\alpha_*Y$ or $2(1-\alpha_*)Z$. The second cannot increase with
$\sigma$ because $Z=2h/(1+\sqrt{1-4h/S})$. The first has derivative
$2\alpha_*Y/(h\sqrt{S^2-4h})<17$ since $Y<.572$ and the radical
exceeds $.123$. At zero the maximum is at most
$|h-h_*|/(\sqrt{.25-h}+.5-\alpha_*)<8|h-h_*|$ for nonzero
difference, and is zero at equality. The [exact lower](../slopes/README.md)
can independently remove the annulus when its upper endpoint
is below $s_{\min}$. An upper estimate alone cannot force a positive
minimum distance.

For any $0<R\le.001$ with a proved local loss $k_R s^2$ through $R$,
(1) transfers that loss to $8|h-h_*|+17\sigma\le R$. Also, by
[H6](STRATA.md), $\sigma\le.22R^2$ and $q>B_*-.000035R^2$
force $s<R$. This alternative needs no bound on $h$. For a fixed
annulus $s\ge\rho$, the union of $s\le R$, the moment-entry set and
$\sigma\le.22R^2$ has loss at least
$\min(k_R\rho^2,.000035 R^2)$ (outside the radius use H6).
The full small-defect strip above works even outside this union.
Only after applying the limit theorem at a fixed $R$ may one let
the annulus shrink. No finite Betti rate follows.

## Radius pins and scopes

| Source | Closed edit radius | Lower coefficient | Use |
|---|---:|---:|---|
| [PR 9 initial](../../effective-local-radius/EFFECTIVE_LOCAL_RIGIDITY.md) | $10^{-1000000}$ | .1598167563 | Prior analytic proof |
| D, cited above | $10^{-4039}$ | .1598167563 | Prior analytic proof |
| H7 with D's intermediate estimates | $2\cdot10^{-3703}$ | .1598167563 | Derived above |
| H7, wider | $10^{-3412}$ | .00383 | Derived above |
| [PR 19](https://github.com/qsc032376-hash/flag-persistence-research/tree/3a1bf194164d707774097ea82ca56331880c07ac/phases/persistence_phase76/junrui-j2) | $10^{-257}$ | .1598167563 | Conditional here |
| PR 19 | $10^{-193}$ | .1597 | Conditional here |

PR 19's two sufficient radii differ by $10^{64}$. Its wider radius
is $10^{3219}$ times H7's wider one. [Scalar replay](j2.log) agrees
with PR 19. The two-pass analytic proof is not certified by that
replay. In particular this packet does not use either proposed
radius unconditionally. Even with PR 19, $s>10^{-193}$,
$\sigma>.22s^2$ and the other residual tests still need analysis.
