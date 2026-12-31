# M17 · A residual-to-score implication on Focus 3

**Status.** Focus 3 remains open. Use all original
[row 3 constraints](../refinement/FOCUS_JOINT.md), including
$p\in[15/32,17/32]$ in either orientation and
$1/64\le D\le1/32$. The [larger tail tests](FOCUS1_ROUND4.md)
apply without changing the pivot. For a witness use the same
circular-band construction there with $p=.529$. Its $D$ is
$6199351/389000000>1/64$. Its actual target residual exceeds
$.00019$, the two H17 tails have mass $.0005$ and the new
upper is $.043724648624$. This settles a high-residual subcase
without positing any penalty for degree variance alone.

## A projection test even when mismatch is charged first

Keep the definitions of [M07](../round-3/FOCUS3_RESIDUAL.md).
Write $a=\alpha_*$, $b=1-a$, $z=ab$, $s_0=(1-4a)h+z$,
$R=V-(s_0-s)_+^2/(4z)$, $N$ for the independent pivot neighborhood,
$A$ for a prescribed target cut of maximum crossing and $v=|A\cap N|$.
Use a common pullback or take optimal fractional targets on finite
blow-ups and pass to a common colored limit. Such a limit attains
the same crossing by cut continuity, as in the last paragraph of
[M19](EDIT_EQUALITY_CLASSIFICATION.md).
Set
$$
 \lambda=\int_A(f-2h)/z,\quad d=2h-a\lambda,\quad u=2h+b\lambda,
 \quad Y=f-d-\lambda1_A,\quad
 Z=1_N-(v/a)1_A-((p-v)/b)1_{A^c}.
$$
Put $K=\|Z\|^2$, $\chi=\langle Y,Z\rangle/K$ when $K>0$.
Consider this closed test on row 3.
$$
 R\le .00005,\quad D\ge.0164,\quad
 \int_{\{f<.4315\}}(Y-\chi Z)^2\le2\cdot10^{-9}.              \tag{2}
$$
**Then $K>0$ and $V_W\le.043725991443$.**
The last test can use the full residual norm instead. It isolates
the amount of variation on low labels after accounting for both
target and pivot. In particular it is a sufficient condition on
the distribution of the residual above the known obstruction
$R>.0000195$.

Indeed $V\ge.0018439644$ yields $\lambda>.085$ by
$V\ge z\lambda^2\ge V-R$ and positivity of the lower target
shift. Thus $p\ge u>.528$, while $V\le.0019592124$ gives
$d>.441$. Concavity of
$K=p-v^2/a-(p-v)^2/b$ on $[0,a]$ gives $K>.033$ from the two
endpoints. Also $K\le p(1-p)\le.25$ by orthogonal projection.
We have $\|Y\|^2\le R$, $|\chi|<.039$ and
$$
 \chi K=p(1-p-d)-D-\lambda v
 \le .528(1-.528-.441)-.0164-.085v <0.
$$
Here the first term decreases with $p$ throughout the interval.
Using $|\chi|K\le\sqrt{R}/2$ gives $v<.042$. On $A$ the fitted
degree $d+\lambda1_A+\chi Z$ exceeds $.528-.039$.
On its complement, $Z\le1-(p-v)/b<.144$, so the fitted
degree exceeds $.441-.039\cdot.144>.435$. Every low label
in (2) therefore costs at least $.0035^2$ in that integral,
and the low mass is below $.000175$. Apply (1) and the second
clock certificate of [M16](FOCUS1_ROUND4.md). The scalar checks
are in `projected_tail` of [contact_strips.py](contact_strips.py).
This spends the residual once after projection. It yields no
unconditional score bound on the other sources of mismatch.
