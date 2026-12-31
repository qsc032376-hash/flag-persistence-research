# M41 and M42. Simultaneous tests on three sets and on three typical roots

These tests address **global maximality** in the designated problem.
They do not give an arbitrary-order upper below the biclique benchmark.
All three populations always come from the same marked law.

## 1. Coefficients from one history

Write $T$ for the symmetric four-linear form of the successful
comparison kernel divided by four, and $Q=T(1,1,1,1)$. In independent
vertex notation one can symmetrize
$\mathbf1_{\{p_{12}=1,\ b_{12}<b_{34}<D_{12}\}}/4$ using the
original full clock and its marked-law death tags. Original tags are
raised at least to the prefix endpoint. On any bounded nonnegative
vertex density $w$, sampling gives
$$
 T(w,w,w,w)\le C(\textstyle\int w)^4 .                       \tag{1}
$$
Indeed old strict successes on disjoint labels survive, since a null
set of forbidden witness triples is still null. The new density can
vanish. Rerank the actual birth order, using its atomless marginal
under normalized independent sampling. Ties on incident pairs are
allowed. This is the [marked comparison argument](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
No reoptimization of the chronological order is needed for the lower
competitor. In particular a strict violation of (1) with $Q$ in place
of $C$ produces a better order.

Assume $Q=C$. Expanding at $w=1+\epsilon g$ for centered bounded $g$
of either sign gives constant root marginal $4T_x(1,1,1)=4C$ and
$T(g,g,1,1)\le0$. Write
$$
 \Pi(x,y)=12 T_{xy}(1,1),\qquad M(x,y)=12C-\Pi(x,y).
$$
The row sums of $M$ are zero, so subtracting the mean proves
$M[g,g]\ge0$ on all functions. On a deterministic binary presentation
use unordered suffix mass as time, $h$ for original mass, $\ell$ for
survival, $f_x$ for degree, $\mu_x$ for the original death measure and
$\nu_x$ for the suffix event measure at $x$. These incident measures
have masses $f_x$ and $1-f_x$. With $b$ zero on originals and $D$
now in suffix units, the [pair formula](../round-5/PAIR_BOUND.md) gives
$$
 \Pi_{xy}=f_xf_y+R_{xy}+R_{yx}+
 \begin{cases}
 h+D_{xy},&xy\ \text{original},\\
 \ell(b_{xy}),&xy\ \text{suffix},
 \end{cases}
 \qquad R_{xy}=\int 1_{r>s}\,d\mu_x(r)d\nu_y(s).
$$
On a typical independently sampled tuple the correct diagonal entry
for $\Pi$ is
$$
 H_x=f_x^2+\ell(T_x)+2A_x,\qquad
 A_x=\int (1_{r>s}+\tfrac12 1_{r=s})\,d\mu_x(r)d\nu_x(s),
$$
where $T_x$ is the last original death horizon. This uses the full
diagonal limit in that reference. Replacing it by a value of a
kernel on a null diagonal would invalidate the test.

## 2. Joint Hessian exclusion

Take three bounded probability densities $u_i$, which can overlap
and need not span a three-dimensional space. Define
$P_{ij}=\Pi[u_i,u_j]$, including the diagonal. Alternatively take
three independent typical roots, with off-diagonal $\Pi_{ij}$ and
diagonal $H_i$. Write $K=12C$. Then $K\mathbf1\mathbf1^\top-P$
is positive semidefinite by (1) or the diagonal limit. The following
is a necessary **and sufficient** test for that matrix condition,
with no generic-invertibility assumption.

Put
$$
 a_{ij}=2P_{ij}-P_{ii}-P_{jj},\quad
 L=\begin{pmatrix}
 a_{13}&(a_{13}+a_{23}-a_{12})/2\\
 (a_{13}+a_{23}-a_{12})/2&a_{23}
 \end{pmatrix},\qquad v_i=P_{33}-P_{i3}\ (i=1,2).
$$
Require $L\succeq0$, $v\in\operatorname{im}L$, and
$$
                    K\ge P_{33}+v^\top L^\dagger v.          \tag{2}
$$
To prove this, change basis to $(e_1-e_3,e_2-e_3,e_3)$.
The matrix becomes
$\begin{pmatrix} L&v\\v^\top&K-P_{33}\end{pmatrix}$.
If $L$ has a null direction with nonzero pairing against $v$, one
can vary its coefficient to make the form negative. Otherwise
complete the square on the image. For rank two the scalar correction
is $(L_{22}v_1^2-2L_{12}v_1v_2+L_{11}v_2^2)/\det L$.
For rank one choose any $L_{ii}>0$ and require
$L_{ii}v_j=L_{ji}v_i$, with correction $v_i^2/L_{ii}$.
Rank zero requires $v=0$ and gives correction zero. Collinear
and repeated labels are thus covered exactly. An independent upper
on $C$ may replace $C$ for a sufficient exclusion. In particular
$\det L<0$ excludes the triple for every value of $C$.

The failing direction has a direct variational interpretation. For
a negative vector of the three-by-three form, combine the three
densities with its coefficients and center. Its weighted score has
strictly positive second-order coefficient. For the third-root
version, use shrinking positive-measure cells for the three roots.
All entries converge jointly for almost every triple, so a strict
failure persists on sufficiently fine cells. The sharp diagonal
argument is needed only for typical roots, not for known finite
populations.

Here is also a quantitative version without assuming stationarity.
For any bounded centered perturbation $g$ of a fixed law, let
$p=T(g,g,1,1)>0$ and $u=\|g\|_\infty>0$. If $Q>0$, choose
$t^2=\min(u^{-2},3p/(Qu^4))$. Averaging (1) for the two signs gives
$$
 C-Q\ge 6t^2p-t^4Qu^4\ge 3t^2p>0.                           \tag{3}
$$
Indeed the absolute pure fourth term is bounded by $Qu^4$ using
the nonnegative comparison kernel. This applies after the actual
centering, even when an estimated constant row sum is unavailable.

For a triple with exactly one original, say $12$, use the observed
times on all three pairs in (2). In particular
$\max(b_{13},b_{23})\ge D_{12}$. A useful form of the centered
condition on the vector $(1,1,-2)$ is
$$
 \begin{split}
 &(f_1+f_2-2f_3)^2+2D_{12}+4d(D_{12})\\
 &\quad\le
 d(T_1)+d(T_2)+4d(T_3)-2(A_1+A_2+4A_3)\\
 &\qquad-2(R_{12}+R_{21})
       +4(R_{13}+R_{31}+R_{23}+R_{32}),                      \tag{4}
 \end{split}
$$
where $d=h-\ell$. Expand the centered quadratic form, then use
$d(b_{13})+d(b_{23})\ge d(D_{12})$. One may retain the actual sum for
a stronger test. In particular define
$K_{ij}=R_{ij}+R_{ji}-A_i-A_j$. When $\max|K_{ij}|\le\epsilon$
and all $d(T_i)\le d(D_{12})+\delta$, the sharper triangle condition
$a_{12}\le(\sqrt{a_{13}}+\sqrt{a_{23}})^2$ from $L\succeq0$ gives
$$
 2D_{12}+2d(D_{12})-(f_1-f_2)^2-2\epsilon
 \le
 \left(\sqrt{2\delta+2\epsilon}
       +\sqrt{2d(D_{12})+2\delta+2\epsilon}\right)^2 .           \tag{5}
$$
Indeed $T_1,T_2\ge D_{12}$, and at least one of $13,23$ has
birth at least $D_{12}$. Thus a late one-edge triple cannot have
both matched temporal profiles and nearly identical degree and death
data at its endpoints. This conclusion requires the stated
bounds on the corrections. A common lifetime distribution in the
marginal alone does not fix them.

## 3. An exact three-population finite-amplitude test

Let $S_1,S_2,S_3$ be disjoint positive-mass sets, with masses
$p_i$ and $P_0=\sum p_i$. Keep their complement unchanged.
Fractional colors are allowed on a common private-coordinate
extension. Use $u_i=1_{S_i}/p_i$. The family consists of weights
$$
 w=1+\sum_{i=1}^3 (x_i-p_i)u_i,\qquad
 x_i\ge0,\quad\sum_i x_i=P_0 .                               \tag{6}
$$
Thus (1) applies even on every boundary edge and at its vertices.
Arbitrary overlapping tests can first be refined into disjoint
Boolean cells. Equation (6) tests three cells or three disjoint
unions of cells at a time. For the Hessian no such refinement
is needed. A single sum of the actual comparison weights with a
given pattern of colors suffices to construct the polynomial in
(6). A comparison with two or three endpoints of the same color
keeps the full corresponding power.

At stationarity, for each cyclic permutation $(i,j,k)$, set
$x_i=0,\ x_j=P_0 z,\ x_k=P_0(1-z)$ on the opposite edge, $0\le z\le1$.
Let $g=g(z)=w-1$ for this boundary choice. Define
$$
 B=-6T(g,g,1,1),\qquad J=4T(g,g,g,1),\qquad F=T(g,g,g,g).
$$
These are univariate polynomials in $z$ of degrees at most $2,3,4$.
At the intermediate weight $1+t g$ the exact score change is
$t^2(-B+tJ+t^2F)$ for $0\le t\le1$. Every noncentral point in (6)
lies on one such segment by extending its ray to the first
coordinate that vanishes. Thus absence of a strict improvement in
the whole family is **equivalent** to the following tests on the
three closed edges:
$$
 \begin{aligned}
 B&\ge0, & B-J-F&\ge0,\\
 F<0,\ J>0,\ J+2F<0\quad &\Longrightarrow\quad J^2+4BF\le0 .
                                                               \tag{7}
 \end{aligned}
$$
These are the two endpoints and the only possible interior maximum
of the quadratic. When $F=0$ or the stationary point is at an
endpoint the first line suffices. If the root means of the three
classes differ, transfer a sufficiently small mass toward the larger
one to improve linearly before using this test. If their union is
independent then $F\equiv0$, since no original can be supported there.
In this case the Hessian and the three edge polynomials suffice.

The tests include directions on which the Hessian vanishes. Passing
the Hessian alone or the boundary alone is insufficient, as shown
by the exact polynomial controls in [the replay](variation6.py).
Its sign test partitions the unit interval at all roots of the
nonzero factors of each strict failure condition, using a rational
Sturm chain. Every failure in (7) is open in the edge parameter
and therefore contains a point outside the finite root set. This
includes failures first observed at the boundary by continuity.
One sample in each complementary interval is sufficient. Rational
test tensors in the replay are algebra controls, without an assertion
that every such tensor is a realizable history.

## 4. Exact controls

[variation6.py](variation6.py) checks the Schur test against the
principal-minor criterion on all 15,625 symmetric integer matrices
with entries in $[-2,2]$ in dimension three. The following algebra
examples distinguish the tests. Set $K=1$, $P_{ii}=.75$, $P_{12}=1.2$,
$P_{13}=P_{23}=p$. At $p=.8$ the pair tests all pass, yet $L$ is
indefinite. At $p=1.2$ the centered test on those three labels passes
but the full test requires $K\ge21/20$.

For a control on three populations of equal starting mass, write
$x=(3p_1-1)/2,\ y=p_2-p_3$ on the unit simplex. Consider the tensor
with polynomial
$$
 \tfrac1{30}+\tfrac1{1000}[-x^2/5+x^3-x^4-y^2].
$$
To make this homogeneous substitute $p_1+p_2+p_3$ for one in the
linear coordinates and multiply lower-degree terms by the required
powers of the sum. Each linear factor has coefficient magnitudes at
most one. Symmetrizing gives tensor entries within $.0032$ of $1/30$.
The center is stationary with negative definite Hessian on the
simplex. All three boundary edges pass, as checked by exact signs.
But $x=1/2,y=0$ gives a strict improvement of $1/80000$. This
illustrates the need for the interior branch in (7). See the
[receipt](certificates/variation6.log). These are tests of the
algebraic implications only.
