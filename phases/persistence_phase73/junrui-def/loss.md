# D. Loss scales and a joint comparison test

Use [the joint budget and DP](README.md). All gaps in the first two
sections compare specified schedules. They do not compare two independently
optimized prefixes.

## A cancellation identity

Let a triangle-free full prefix $F$ have $M$ edges. Delete a set $Z$ of
$d$ edges from the marked prefix, insert them immediately afterwards
as unmarked edges, and then follow the same suffix as for $F$. The full
score minus the reduced score, in counts, is exactly

$$
\binom{d+1}{2}+\sum_{\text{common suffix steps }j}|Z\cap R_F(J_j)|.
$$

In the first $M$ positions the reduced score is
$\binom{M-d+1}{2}+d(M-d)$ by triangle-freeness. Thereafter the graphs
agree and only the tags differ. In particular the linear prefix term
cancels. With $\delta=d/n^2$ the normalized first term is
$\delta^2/2+\delta/(2n^2)$. The second term can still be linear in
$\delta$. This proof applies to every common continuation.

## Exact examples on the same vertex partition

Take $F=K_{X,Y}$ with $|X|=a_0$, $|Y|=b_0$, $y=b_0/n$.
Let $E\subset X$ have size $r\ge2$, $e=r/n$, and remove
$Z=E\times S$ with $S\subseteq Y$, $|S|=s$, $z=s/n$.
Here the core is $X\setminus E,Y$, so $D=0$ and $h_E=e(y-z)$.
The deletion density is $ez$.

After filling the holes grow a clique on $E$, adding vertices one at
a time and all their edges to earlier vertices before continuing.
In the full cut an original dies at first internal contact of either
endpoint. After any of the $j-1$ insertions introducing vertex $j$
there are $r-j$ untouched rows. The sum is $\binom r3$ by counting
triples with middle index $j$. No deleted original survives the clique.
For any subsequent common order the normalized gap is exactly

$$
\frac{\binom{rs+1}{2}+s\binom r3}{n^4}
=\frac{e^2 z^2}{2}+\frac{ez}{2n^2}
+\frac{ze(e-1/n)(e-2/n)}{6}.
$$

More generally each untouched-row count after $i$ insertions inside
$E$ is bounded by $r-\min\{j:\binom j2\ge i\}$, so this is also the
largest gap over orders finishing that clique first.

* Fixed positive $z$ gives quadratic loss as $e\to0$.
* For $z=\Theta(e)$ the loss is $\Theta(e^4)$, even for bounded $r\ge2$.
* For $z=0$ there is no loss. More generally the same full prefix can
  carry any feasible exceptional label mass without altering its score.

For a **linear** example set $S=Y$. In both orders grow the clique on
$Y$ immediately after the respective marked prefix. Finish all internal
edges, putting the removed rectangle last in the reduced order.
All remaining originals die by the end of the clique for $b_0\ge2$.
During the clique the full cut has $r$ extra live edges for each
untouched column. With $d=rb_0$, $M=a_0b_0$ the gap is

$$
\frac{d(2M-d+1)/2+r\binom{b_0}3}{n^4}
=e\left[(1-y)y^2+y^3/6\right]+O(e^2+e/n).
$$

For fixed $0<y<1$ this is linear. The same pair of marked graphs admits
the preceding quadratic comparison by changing the orders. Partial
column deletion does not justify this linear formula because an internal
contact with a missing neighbor may fail to kill the row's original.

## Comparing structural loss and exceptional rewards

For fixed $H$ the prefix offset attributable to the $m_E$ originals by
subtracting the core-only offset is
$m_E(2m-m_E+1)/2$. The exceptional suffix contribution is at most
$m_E(N-m)$. Their normalized sum is at most $h_E/2$. This accounting
keeps core suffix rewards on the **actual** graph. A crude additive
allowance of this size can consume a quadratic margin when $h_E$ is
linear. The focused DP instead includes the reward and incurs only
$e/(2T)+2T/S_0$ uncertainty.

A sharper decision test fixes a benchmark $b_*$ in normalized units.
At the prefix assign the full offset to the baseline. For every boundary
path $P$ let $A(P)$ be that offset plus the sum of the arc core optima
$c$, and $X^+(P)$ the sum of exceptional layer maxima, all in counts.
A sufficient certificate of loss at least $\lambda$ is

$$
\max_P [A(P)+X^+(P)]\le n^4(b_*-\lambda).
$$

The DP evaluates this joint maximum. If the true normalized optimum is
at most $b_*-\lambda-\eta$ and the focused width bound including rounding
is at most $\eta$, the test succeeds (use the focused intervals alone).
This is uniform over interleavings, including paths where individually
optimal core and exceptional orders disagree.

## Conditional local comparison with the continuum benchmark

Import the [local theorem and its hypotheses](https://github.com/qsc032376-hash/flag-persistence-research/blob/aec5e01bccff6ddbf3b1702692e983e3e957d0de/phases/persistence_phase73/lxxiii-d/README.md).
For an equal-block lift let $\alpha_*\le1/2$ be the prescribed small
side and $s_*$ the minimum unordered edit mass to such a cut, allowing
fractional blocks. Set $g=n^{-1}\sum_{v\in E}(\alpha_*-f_v)_+$.
Then

$$
s_*\ge R=\max\{\sigma, |ab-D+h_E-\alpha_*(1-\alpha_*)|,
g/2,g-e^2/2\}.
$$

The edge count gives the second entry. For three independent uniform
points the probability of exactly one prefix edge is $6\sigma$ by
disjoint neighborhoods. A full cut has zero such triples. A union bound
over the three pairs costs at most $6s_*$, also for split blocks.
Every target degree is at least $\alpha_*$. Thus incident edits on $E$
must total at least $g$, and double counting costs at most the smaller
of $s_*$ and $e^2/2$. These arguments prove the lower certificate directly.

**Conditional on the imported estimate** and $s_*\le10^{-4039}$ one gets
$q\le B_*-0.1598167563 R^2$. In particular $g\ge\gamma e$ forces a
quadratic margin for fixed $\gamma>0$. Small $R$ alone does not certify
the radius. For finite scores the imported
[transfer](https://github.com/qsc032376-hash/flag-persistence-research/blob/aec5e01bccff6ddbf3b1702692e983e3e957d0de/phases/persistence_phase73/lxxiii-d/finite-transfer.md)
adds $m/(6n^4)$ for $n\ge3$. Keep this term when $e$ is of order $1/n$.
No unconditional positive penalty follows from labels alone. Global
exclusion outside the local regime and $C_*=B_*$ remain open here.
