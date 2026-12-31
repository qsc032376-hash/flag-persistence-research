# H23 · Vertex, pair and mixed variations

Use the marked comparison representation in [the reduction audit](ZERO_DEFECT_THEOREM.md).
All functions below act on **vertices** of the same history, including
auxiliary independent coordinates on pullbacks. A density on pairs need
not give an admissible perturbation. Write $T$ for integration against the
symmetrized conditional probability of a successful comparison divided
by four, $Q=T(1,1,1,1)$, and $\eta=C-Q\ge0$. For every bounded nonnegative
vertex function $w$ of mean one, $T(w,w,w,w)\le C$ by sampling.

## Pair kernel of the successful comparisons

At a global optimum $Q=C>0$, set
$P(x,y)=T_{x,y}(1,1)/Q$, leaving the first two coordinates unintegrated.
For centered bounded $f$, expanding at $1\pm t f$ gives
$T(f,1,1,1)=0$ and $T(f,f,1,1)\le0$. Thus the root score
$4T_x(1,1,1)$ equals $4Q$ almost everywhere, $P$ has row sums one,
and $M=1-P$ is positive semidefinite as an integral form **on all
functions** by subtracting the mean. These first two derivative tests
were already available [upstream](../../asymptotic-rigidity/STRUCTURAL_LEMMAS.md#2-root-and-compression-tests-for-deterministic-orders).

Here is a pointwise and simultaneous refinement. Let $d$ be original
degree, $h=\int d/2$. For all bounded nonnegative $u,v$ put
$$
 R(u)=(\textstyle\int u)^2-
 \frac{(\int u d)^2+h\int W(x,y)u(x)u(y)\,dx\,dy}{12Q}.
$$
Then
$$
 0\le M[u,u]\le R(u),\qquad |M[u,v]|^2\le R(u)R(v).
 \tag{1}
$$
Indeed the prefix part of the symmetrized credit density is
$(W_{12}W_{34}+W_{13}W_{24}+W_{14}W_{23})/24$. This uses a full
prefix credit, as required at optimality, and independent disjoint
births with no ties. Integrating the last two labels gives
$12Q P(x,y)\ge h W(x,y)+d(x)d(y)$. Apply positivity and
Cauchy–Schwarz. For almost every pair,
$$
 |1-P(x,y)|^2\le
 (1-d(x)^2/(12Q))(1-d(y)^2/(12Q)),\qquad d(x)^2\le12Q.        \tag{2}
$$
To obtain this conclusion use normalized indicators of partition
cells for $u,v$ in (1), dropping only the nonnegative $W$ terms.
Take an increasing sequence of finite partitions generating the
vertex sigma field on a standard representation. The averages of
$d$ and the rectangular averages of $P$ converge almost everywhere
by martingale convergence. This argument avoids assigning values
of a graphon to its null diagonal. Every matrix $(M[u_i,u_j])$ must
be positive semidefinite with the **same** diagonal bounds (1),
even with overlapping or redundant tests.

For a deterministic globally optimal binary presentation write $b$
for birth rank, $D$ for death tag and $\tau=2h$. Define
$$
 \ell(t)=\tfrac12\int W_{ij}1_{D_{ij}>t}\,di\,dj,\qquad
 R_{xy}'=\int W_{xz}(1-W_{yw})1_{D_{xz}> b_{yw}}\,dz\,dw.
$$
Then the quantity tested in (2) can be evaluated without sorting
four labels at a time,
$$
 12Q P(x,y)=d(x)d(y)+h W_{xy}
 +W_{xy}(D_{xy}-\tau)/2+(1-W_{xy})\ell(b_{xy})
 +R_{xy}'+R_{yx}' .
$$
For suffix credits one of six ordered matching assignments makes
$xy$ the original, one makes it the event, and two each put $x$ or
$y$ alone in the original. Multiplying by $12/4$ yields the displayed
factors. All terms refer to the same chronological witness sets.

## A joint finite-scale fourth-order bound

The [Round III flat-direction test](../round-3/FRONTIER.md) has a
quantitative version that works even with a positive optimality gap
and no flat directions. Take centered $f$ with $\|f\|_\infty\le1$
and finitely many centered $g_i$. Let $L>0$ bound the pointwise
Euclidean norm of $(g_i)$. Put
$$
 \begin{gathered}
 B(f)=-6T(f,f,1,1),\quad D(f)=-T(f,f,f,f),\\
 A_{ij}=-6T(g_i,g_j,1,1),\quad v_i=12T(f,f,g_i,1),\quad
 l_i=4T(g_i,1,1,1).
 \end{gathered}
$$
For $0<t<1$, $s>0$, $t+sL\le1$ and $0<rL\le1$, set
$$
 \beta=\eta+t^2B(f)+t^4D(f),\quad
 \xi=\eta/r^2+Qr^2 L^4,\qquad
 H=A+[\xi+Q(6t^2L^2+4sL^3+s^2L^4)+\beta/s^2]\mathrm{Id}.
$$
Then $\beta\ge0$, $H\succeq0$ and
$$
 (l+t^2v)(l+t^2v)^\top\preceq 4\beta H.                         \tag{3}
$$

Indeed average at $1\pm t f$ to get $\beta\ge0$. For unit $\lambda$
use $g=\sum\lambda_i g_i$ and average at $1\pm r g$ to get
$\lambda^\top A\lambda\ge-\xi$. Average next at $1\pm t f+z g$.
The terms beyond $Q-t^2B(f)-t^4D(f)$ are
$$
 z\lambda^\top(l+t^2v)-z^2\lambda^\top A\lambda
 +4z^3T(g,g,g,1)+6t^2 z^2 T(f,f,g,g)+z^4T(g,g,g,g).
$$
Use both signs of $z$ with $|z|\le s$ and the nonnegative kernel of
total weight $Q$. This gives
$$
 |z|\,|\lambda^\top(l+t^2v)|\le\beta+z^2\lambda^\top H\lambda.
$$
Here $\lambda^\top H\lambda\ge\beta/s^2$. For $\beta>0$ use
$z=\sqrt{\beta/(\lambda^\top H\lambda)}\le s$.
For $\beta=0$ divide by $|z|$ and take the limit at zero. This
proves (3) without solving a singular system. The term $\beta/s^2$
prevents minimizing outside the permitted perturbation interval.

At a maximum $\eta=0$, $l=0$, one may pass to $r\downarrow0$.
If also $B(f)=0$, choose $s=t/L$ for $t\le1/2$, divide (3)
by $t^4$ and pass to $t\downarrow0$. This recovers
$vv^\top\preceq4D(f)A$, including the null-space restriction.
Averaging alone cannot erase a nonzero pure cubic on a flat
direction. That cubic vanishes separately by testing both signs
of $1+t f$ for small signed $t$.

## Directions and controls

For a concrete family let $\mathring u=u-\int u$. Use the centered
indicators of high and low omission sets, of the two exceptional
sides, of deleted and retained labels, and of any two unequal
neighborhood classes. Differences between their normalized indicators
are mass exchanges whenever the masses are positive. For prescribed
and pivot cuts with indicators $p,n$ use $\mathring{(p-n)}$.
For one-edge triples and common-neighbor distinctions respectively use
$$
 u(x)=\int (1-W_{xy})(1-W_{xz})W_{yz}\,dy\,dz,\qquad
 u(x)=\int W_{xy}(d_S(y)-d_T(y))\,dy ,
$$
where $d_S(y)=\int_S W_{yz}\,dz$ and $S,T$ are test sets.
Center either function. Rescale the first direction to norm at most
one. Test the others simultaneously in (3), allowing zero directions.
For the five-class example the finite discard of $Y$ already yields
[a contradiction to global optimality](GLOBAL_VARIATIONAL_RIGIDITY.md).
No loss from (3) is added to that contradiction. A positive integral
of the first triple function does not imply a flat direction or even
a nonconstant centered test.

[The replay](variation_verify.py) checks L36 by counting all terms,
and L37 by the singular model $-(x+2y-u^2)^2$, with flat direction
$u$ and Hessian cost $(x+2y)^2$. A perturbation of the mixed vector
in a null direction is rejected. This polynomial is an algebra
control only. For L38 the maximizing biclique and its optimal order
satisfy all exact-maximizer reweighting tests with $Q=B_*$, because
every reweighted prefix is still a complete biclique, of possibly
different split. The script encloses the maximizing split and verifies
the curvature sign. Removing at most $.026$ leaves a normalized smaller
side at most $.432585/.974<.48$, so the new deletion gate does not
exclude this optimizer. These checks do not establish unrestricted
optimality.
