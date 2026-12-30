# H18 · Extreme rows can be cheaper than medium rows

**Theorem.** Consider any test cut of a triangle-free limiting prefix
with smaller side $a\in[.424,.5]$. Set $b=1-a$, let $D$ be the
whole-space cross-hole mass, and assume $D\le.02$. Use the three
strata of [tail accounting](TAIL_CONTACT.md), with lower threshold
$.098$ on both sides. Write $e$ for total removed mass, and $\nu$
for original mass **between** these labels and the retained labels,
including any same-side contacts. If
$$
                 e\le 10D^2,\qquad \nu\le .20D^2,               \tag{1}
$$
then, for every chronological suffix,
$$
             q\le F(a)-.03 D^2-.46D^3.                          \tag{2}
$$
There is no upper cap on individual removed degrees or omissions.
Only contacts with retained labels enter $\nu$. More generally
the loss is at least $.5D^2+.46D^3-.041e-.277\nu$ if only
the first inequality of (1) holds.

**Proof.** The deletion costs at most $.004$ in mass. The new
smaller mass after normalization is at least $.42$ and retained
omission fractions are at most $.098/(1-.004/.424)<.10$.
Use $c,u,v,a',D_C,H$ of the tail proof. Since
$D_C\ge D-be\ge .884D$, the retained cubic is at least $.46D^3$.
There is an important cancellation in the quadratic term. The
discount $vD_C$ in the contact integral uses the **same retained**
holes, with one copy per unit of external mass, so
$$
 \frac12D_C^2+evD_C\ge
 \frac12(D-be)^2+e(b-e)(D-be)
 \ge \frac12 D^2-e^2(D+b^2/2).
$$
Both lower factors are nonnegative. One cannot use a full-copy
discount for each external type separately.

The inherited [profile bounds](../refinement/NONUNIFORM_CONTACT.md)
give $F\ge.0427$, $|F'|\le27/1024$ and $c|a'-a|\le.58e$.
Also $uv(v+u/2)\le1/(3\sqrt3)<.19246$ by maximizing
$x(1-x)(1-x/2)$ at $1-1/\sqrt3$ on $[0,1/2]$.
The spent coefficient per unit of $e$, net of retained scaling,
is therefore at most
$$
 .19246-.0427\sum_{j=0}^3.996^j+.58(27/1024)
 +.004(.02+.58^2/2+1/2)<.041,
$$
using $M(e)\le e^2/2$. The coefficient on $\nu$ is
$c^2/2-H\le .5-.42(.58)+.02<.277$.
This proves the general assertion. Substitution of (1) leaves
$.5-.41-.0554>.03$. At $e=0$ one keeps the original full
contact estimate. Numerical comparisons are rational in
[the checker](hole_rigidity.py).

## A centered, truncated sufficient condition

For instance use the upper threshold $.98$. Suppose $\kappa=D/(ab)<.098$.
The following inputs suffice.

* The extreme mass is at most $9.8D^2$.
* The centered energy $E_2$ left **after subtracting the extreme
  integral** is at most $.14a^2(.098-\kappa)^2D^2$.
* Retained same-side contacts with deleted labels total at most $.004D^2$.

Then medium mass is at most $.14D^2$ by the tail inequality, and
$\nu\le[.58(.02\cdot9.8+.14)+.004]D^2\le .20D^2$.
Thus all three groups can be present simultaneously. If only an upper
on $E_2$ is available one must subtract a **lower** bound on its
extreme part. Eligibility does not require a canonical pivot,
a maximum cut, or a unique orientation.

## Strict extension on actual prefixes

Take a proper cut of masses $.45,.55$, isolate $.0002$ whole mass
of the rows, and on the rest omit a circular band of relative width
$.02$. Use product-uniform coordinates on the two surviving sides
so all their relative missing fractions on this subrectangle are
$.02$. Then $e=.0002$, $\nu=0$, and $.005<D<.0051$. The extreme
rows violate every original uniform cap below one. The centered
energy exceeds the largest previous centered gate
$2.5a^2(.0996-\kappa)^2D^2$ even using only the isolated contribution.
The new theorem applies on the original cut. It also applies with
strict slack to sufficiently small perturbations giving the extreme
rows positive degrees. These are examples of the hypothesis, not a
claim that every earlier score method fails on them.

For the balanced biclique with the mixed half-half test cut,
$E_2=0$ but $D=1/8$ and $e=1$. As in
[the earlier counterexample](../refinement/NONUNIFORM_CONTACT.md),
the attained score is $F(.5)$. Dropping the size and contact controls
and using just $E_2/D^2$ would contradict this example.
The result is for the designated score, with no assertion on arbitrary
Betti extensions of these prefixes.
