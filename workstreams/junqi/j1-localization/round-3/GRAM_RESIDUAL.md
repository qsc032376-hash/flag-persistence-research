# H20 and L18 · A shared variance budget

Write $f$ for the degree of the triangle-free designated original,
$h=\int f/2$, $\sigma=h-\int f^2$, $X=f-2h$ and
$V=\|X\|_2^2=h-4h^2-\sigma$. A vertex may carry extra coordinates
for memberships, deletion times and directions of cuts. Take all
coordinates on **one probability space**, keeping their joint law.
The degree and the moments do not change under this pullback.

For any real centered square-integrable directions $\phi_i$, write
$G_{ij}=\int\phi_i\phi_j$, $b_i=\int X\phi_i$. For every signed
vector $\lambda$,
$$
 V=2\lambda^\top b-\lambda^\top G\lambda
      +\|X-\textstyle\sum_i\lambda_i\phi_i\|_2^2.               \tag{1}
$$
A vector in the kernel of $G$ represents the zero function by the
norm identity and annihilates $b$. Thus $b$ lies in the range of
$G$. Maximizing the first two terms gives $b^\top G^\dagger b$,
as follows by diagonalizing on the positive eigenspaces. Any solution
of $G\lambda=b$ is optimal. A rational dual trial in (1) is valid
without inversion or a lower bound on a determinant.

For a vertex class $E$ of mass $t$, use $1_E-t$. With another class
$F$ of mass $r$, the entry is $|E\cap F|-tr$. This applies equally
to cut sides, a pivot neighborhood, the terminal core, its complement,
initial and individual deletion strata, high omission rows and low
degree attachments. Actual disjointness or nesting fixes an overlap.
Otherwise one may bound it between $(t+r-1)_+$ and $\min(t,r)$.
In lower bounding the dual use a **larger** entry for a positive
$\lambda_i\lambda_j$ and a **smaller** one for a negative product.
Use a lower moment for positive $\lambda_i$, an upper moment for
negative $\lambda_i$. This yields safe bounds even when the adverse
endpoints are incompatible. It does not certify joint realization.
The core and its complement supply exactly one direction. A redundant
copy cannot increase the optimized projection.

For a partition into cells $S_i$ of positive masses $p_i$ and conditional
means $f_i$, taking all cell indicators gives
$$
 V=\sum_i p_i(f_i-2h)^2+\sum_i\int_{S_i}(f-f_i)^2.               \tag{2}
$$
Refining a cell replaces its second term by the analogous sum for
its children centered at the parent mean. Zero-mass cells can simply
be omitted. Thus the residual can be spent on a new direction only
after subtracting its projection on the previous span. In particular
the target and the pivot are distinct cuts with an unknown overlap.

The sharp target lower used here follows directly. Put
$a=\alpha_*$, $b=1-a$, $z=ab$, $s=D_*$ and $s_0=(1-4a)h+z$.
For a target $A$ of mass $a$ within $\epsilon$ of minimum discrepancy,
$$
 \int_A X\ge (h+z-s-\epsilon)/2-2ha=(s_0-s-\epsilon)/2.
$$
Its full degree sum counts every crossing edge and twice its internal
originals. Optimizing a nonnegative multiplier in (1) and taking
$\epsilon\downarrow0$ gives
$V\ge (s_0-s)_+^2/(4z)$. Fractional cuts are allowed. The score-free
statements use no transfer between designated lifetime and Betti persistence.

## Limits and controls

One can work first on finite equal-block blow-ups with fractional
target memberships. In cut distance, the crossing integral on any
set changes by at most the cut norm on a common representation,
uniformly in the set. Pullback or splitting atoms does not change
the fractional optimum. The first two degree moments are edge and
two-star densities and also converge. Additional labels are taken
on the same finite realizations, passing to subsequences of bounded
scalar data. The pivot colors and their joint use with a marked
order follow the common-extension convention in
[FOCUS_JOINT](../refinement/FOCUS_JOINT.md).

The L18 tests in [multi_projection.py](multi_projection.py) use
nested classes of masses $2/5$ and $2/5-\epsilon$ on three atoms,
including $\epsilon=0,10^{-30}$. The two-direction determinant is
$(2/5-\epsilon)\epsilon(3/5)$. Duplicates, complements and a zero
direction are adjoined. The script checks (1) exactly, three
equality choices and a strict double-counting failure on a repeated
nonzero direction. These finite tests check arithmetic. Equation
(1) itself proves validity for arbitrary finite systems and all
coefficient signs.
