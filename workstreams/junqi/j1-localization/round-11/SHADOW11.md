# H54. A projected test with an odd cycle

This application uses the vertex indicator of one side. It compares
directly with [H51 (6)](../round-10/MATCH10.md) at the **same** cut and
compressed crossed ranking. It rules out globally maximizing histories
in a rank neighborhood. It makes no claim about all other rankings
of this graph.

## Routed form

Let $|A|=a$, $|B|=b=1-a$. Use the notation of [the full dual](DUAL11.md).
Suppose all monochromatic originals are in $AA$, of mass $I$ with
maximum degree at most $\rho b$, $0\le\rho<1$, and crossed originals
have mass $H>0$. In this section use H51's **compressed** rank
$R_g=d_G(D_g)$ on $G$ and $P_e=d_G(b_e)$ at suffix time $b_e$.
Here $D_g$ is an original's death time, $d_G$ the crossed cumulative
death mass. At attainment these ranks are uniform on $[0,H]$
by the [window result](../round-5/ZERO_DEFECT.md). Let $A_w$ be
the cost of crossed compulsory floors and $\mathcal M(w)$ the
corresponding above-floor matching, imposing just $G$ deadlines.

For $-1/2\le\lambda\le0$ put $d=1+\lambda(4a-2)>0$ and set
$$
 w_{AA}=1+\lambda,\qquad w_{BB}=1-\lambda,\qquad
 w_{AB}=1-\rho .
$$
At global attainment,
$$
 \begin{aligned}
 d C&\le T_\lambda-A_w-\mathcal M(w),\\
 T_\lambda&=H^2/2+(1+\lambda)HI+(1+2\lambda)I^2/2+I(S-H)\\
 &\quad+H\big[(1+\lambda)(a^2/2-I)+(1-\lambda)b^2/2+ab-H\big].
 \end{aligned}                                                \tag{7}
$$

Indeed the root derivative gives $d C$ for the actual credit
tilted by $1+\lambda(k_A-2)$. Equivalently use the attaining full
guarantee of (5), which agrees almost everywhere with actual
credit by equality of totals and inclusion. The prefix integral
gives the first three terms. Crossed successes against an event
have mass $H-P_e$ and weights $1+\lambda,1-\lambda,1$ respectively.
Each $M$ success has weight at most one. For its deadline use
$D_g\le S-H+P_e$ at the later leg through a uniformly sampled
column. Indeed $H-d_G(D_g)\le S-D_g$ by the remaining-edge bound
in [H46 price P](../round-9/ODD9_GRID.md), and that leg is installed
no earlier than $D_g$ for almost every column. Triangle-freeness
makes it a crossing event. The aggregate density at a hole is at
most $\deg_M(i)/b\le\rho$ by integrating over the other endpoint
at row $i$. This spends the reserved part once, leaving exactly
the displayed lower capacities. Apply H51 or (1) with the crossed
rank and no guards. In particular (7) reduces to H51 (6) at zero.
One can instead test its left side at a trial stationary attaining
prefix value. No nonzero tilt is imposed on arbitrary suffixes.

## A strict separation of these tests

All terminating decimals are exact. Use $a=.43$, $b=.57$, and
$$
 A=U\sqcup X,\quad U=Y\sqcup V,\quad B=C_0\sqcup Z,
 \qquad (u,x,y,v,z)=(.405,.025,.375,.030,.0001),\quad c=b-z,
$$
using lower case for masses. Take complete originals **only** on
$U C_0$, $(V\cup X)Z$ and $XY$. This is the blow-up of the cycle
$X,Y,C_0,V,Z,X$. In particular it is triangle-free and genuinely
nonbipartite. Write
$$
 I=xy,\quad \rho=y/b,\quad p=(v+x)z,\quad H=uc+p,\quad
 h=.24019,\quad d_0=3c/4,\quad f=p+u d_0 .
$$

Give $(V\cup X)Z$ any uniform first ranks in $[0,p]$. Use uniform
row and column coordinates $i\in[0,u]$, $j\in[0,c]$ with $V$ first
and $Y$ last. On $U C_0$ give the first $d_0$ columns ranks $p+u j$,
and the remaining columns ranks $f+(c-d_0)i$. The two pushforwards
are Lebesgue on consecutive intervals. Call the resulting crossed
rank $R_0$. Three lower bounds on the unweighted floor integrals are
$$
 \begin{array}{ll}
 U U: & L_A=u^2 f/2+(c-d_0)u^3/3,\\
 C_0 C_0: & L_B=p d_0^2/2+u d_0^3/3+H(c^2-d_0^2)/2,\\
 X C_0: & L_F=x[p d_0+u d_0^2/2+H(c-d_0)] .
 \end{array}                                                 \tag{8}
$$
For the first two use the maximum of the two incident row or
column essential suprema via common originals on the rectangle.
The initial square of columns uses the larger column coordinate,
and any later column gives supremum $H$. For $X C_0$ the other
leg to a $Y$ row is original. The supremum over these rows is
$H$ on every later column up to null sets since $Y$ reaches the
end of $U$. None of these arguments requires a maximizing label.

For **any** uniform crossed rank with
$\|R-R_0\|_\infty\le\epsilon=.0002$ essentially, each of these
floors drops by at most $\epsilon$. Therefore (7) at $\lambda=-2/5$
would give
$$
 C\le
 \frac{T_\lambda-(1+\lambda)L_A-(1-\lambda)L_B
 -(1-\rho)L_F+(1+|\lambda|)S\epsilon}{1+\lambda(4a-2)}
 <.04215<B_- .
$$
Here $B_-=.04372729422144104836$ by the
[benchmark](../../e6-final/BENCHMARK.md). This excludes the
entire rank neighborhood at global attainment irrespective of
interleavings with $M$. The argument spends no above-floor
matching mass.

**Control using the true matching supremum.** In the crossed
relaxation at $R_0$ set prices to the three pointwise maxima
integrated in (8), to $H$ on $C_0Z,ZZ,YZ$, and to $p$ on
$XV,XX$. This covers every crossed constraint. Early deadlines
are at most $p$ and have a suffix leg. For $U C_0$ deadlines
use the internal maximum through another row or column, the
$X C_0$ price through $X$ (the later columns have price $H$),
and the $C_0 Z$ price through $Z$. Thus adding $\epsilon$ to
all event prices capped at $H$ covers $R$. Even the optimum of
the H51 (6) relaxation yields a right side **at least**
$$
 T_0-L_A-L_B-(1-\rho)L_F-H(cz+z^2/2)
 -(1-\rho)Hyz-p(vx+x^2/2)-S\epsilon >.04412>B_* .
$$
This direction follows from a feasible crossed cover, independently
of whether any matching algorithm finds an optimum. It does not
lower-bound the actual score. The comparison concerns this
reservation, cut and rank in H51 (6). It does not claim the example
survives unrelated tests. Exact arithmetic is in [dual11.py](dual11.py).
