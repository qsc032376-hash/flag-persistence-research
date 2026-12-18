# An unconditional high-density strip

**Computer-assisted theorem.** For any triangle-free original prefix $H$ on $n$ vertices, put $h=|H|/n^2$ and $\delta=1/4-h$. Count each original from its own insertion up to but excluding its first triangle. For every completion the resulting designated lifetime satisfies
$$
 0\le\delta\le .00075
 \quad\Longrightarrow\quad
 \frac{Q_H}{n^4}<.043722+\frac{h}{2n^2}.
$$
In particular the limiting bound is strictly below the [benchmark](../../BIPARTITE_RESULTS.md). The hypothesis allows internal originals and arbitrary missing degrees. This extends the $.0000998$ strip of the E6 last-two-items packet. There is no assumption of stationarity, no numerical lower bound on the one-edge triple density, and no additive tolerance charged per window.

## 1. A cut estimate

Use mass $1/n$ per vertex and $1/n^2$ per unordered edge. Take a maximum cut and write $a=1/2-s\le b=1/2+s$ for the side masses, $i$ for the internal original mass, $c=h-i$ for the crossing original mass, $z=ab$, and $D=z-c=\delta+i-s^2$.

First $i\le\delta$. Indeed the neighborhood of a maximum-degree vertex of degree $pn$ is independent. If the cut around this neighborhood has internal mass $j$, then summing degrees on its complement gives $h+j\le p(1-p)\le1/4$. Maximality gives $i\le j$. Hence $D,s^2\le2\delta$, and each side has mass at least $w=.46$.

Mark a vertex if its crossing degree is at most half the opposite mass. Let $E$ be the marked set, with masses $e_A,e_B$ on the two sides and $e=e_A+e_B$. Every internal original touches $E$ since unmarked vertices on the same side have a common crossing neighbor. Counting missing cross pairs twice gives $e\le4D/w<.015$. Counting only those from a marked vertex to an unmarked vertex now gives $e\le D/(w/2-.015)=D/.215$.

Let $D_0$ count missing pairs between the two unmarked parts and set $k=\sqrt{D_0}$. Consider a marked vertex, writing $b'$ for its opposite side mass, $f$ for the marked mass on that opposite side, and $t,g$ for its unmarked crossing and unmarked internal neighbor masses. There are three constraints,
$$
 t\le b'/2,\qquad gt\le D_0,\qquad g\le t+f.
$$
The middle one uses the missing rectangle of its neighbors. The last follows from flipping that vertex in the maximum cut. Therefore
$$
 g\le f+\frac{k}{w-e-k}(b'-f-t).
$$
For $t\le k$ this follows from $g\le t+f$. For $t\ge k>0$ use $g\le k^2/t$ and $t(b'-f-t)\ge k(w-e-k)$ by concavity. At $t=b'/2$ the product is at least $.23(.23-.015)$, more than $k(w-e-k)$ since $k<.04$. If $k=0<t$ use $g=0$.

Integrating over $E$ counts all edges joining marked and unmarked vertices on the same side. The first term contributes $2e_Ae_B$, and edges within $E$ contribute at most $e^2/4$ by Mantel. The missing pairs counted in the second term have total mass at most $D-D_0$. Thus
$$
 i\le \frac{3e^2}{4}+\frac{\sqrt{D_0}(D-D_0)}{w-e-\sqrt{D_0}}
 \le \frac34(D/.215)^2+\frac{.385D^{3/2}}{w-D/.215-\sqrt D}.
 \tag{1}
$$
The maximum of $\sqrt u(1-u)$ on $[0,1]$ is $2/(3\sqrt3)<.385$. The right side of (1) is increasing in this range. Starting at $D\le .0015$, use $D\le .00075+i$ to obtain successive strict uppers $.000841,.000784,.000780$. The last step gives $i<.000030$ and $\delta+i<.000780$. Hence $s<.028$.

## 2. A bound for each actual state

The cut, $H$, and all vertex labels are fixed once. The state retains the precise suffix pairs $I$ inserted so far, hence also the present graph $G=H\cup I$, its two internal graphs, the missing pairs, and the surviving originals. On a transition only one absent pair is inserted. Internal active labels are the endpoints of present internal pairs. Insertion on that side adds its two endpoints to the active set and leaves the opposite internal graph and its active labels unchanged. A fill leaves both internal graphs unchanged. These rules also hold for the separate supports of suffix internal pairs alone. Thus active labels are nested on both sides and are frozen over any interval with no internal insertions on their side. No internal originals are removed or designated anew.

Normalize the two side measures separately to one. Write $u=x^2/2,v=y^2/2$ for the present internal edge masses in units $a^2,b^2$, $m$ for the remaining missing cross mass in units $z$, $d=D/z$ for its initial value and $\ell$ for the surviving original cross mass in units $z$. The following estimate uses the [two trims](../asymmetric/README.md) at cap one. For $0\le X\le x$, $0\le Y\le y$ set
$$
 C(0)=0,\qquad C(X)=\frac{\max(1,1+\sqrt{1-X^2}-X)}{X}\quad (X>0).
$$
Then
$$
 \ell\le U=\min\{1,1-X+C(X)m,1-Y+C(Y)m,
           (1-X)(1-Y)+(C(X)+C(Y))m\}.                       \tag{2}
$$

Here is the trim argument. Select the $1-X$ lowest-degree fraction of the first side in its present internal graph, splitting ties if necessary. For an opposite vertex missing fraction $r$, all its live neighbors have internal degree at most $r$ by the triangle test. If $t$ is the fraction of vertices of internal degree above $r$, the opposite vertex's live mass outside the selection is at most $(X-t)_+$. Count the high-degree square, the low degree sum, and the crossing pairs between the two groups once more to get
$$
 X^2\le t^2+(1-t)(r+\min(t,r)).
$$
For $0<X\le1$ and $r\le r_0=1-\sqrt{1-X^2}$, $r<1$, this forces $t\ge r+\sqrt{X^2-2r+r^2}$. The difference $X-r-\sqrt{X^2-2r+r^2}$ is convex and zero at $r=0$, so it is at most $r(X-r_0)/r_0$. For $r_0\le r\le X^2$, $r<1$, the same count gives $t\ge (X^2-r)/(1-r)$. Now $(X-t)_+/r$ is bounded by $(1-X)(X+r)/(r(1-r))$, whose maximum is at an endpoint since its derivative has the sign of $r^2+2Xr-X$ for $X<1$. Both endpoint bounds are covered by $C(X)$. For $r\ge X^2$ use $X/r\le1/X$. The zero-radius case has no outside mass. Integrate on both sides, using either selection or their product rectangle, to get (2). The selections count pairs of the one state and never change its labels.

## 3. Directed potentials and the full score

For $s$ in any one interval $[l,r]$ of width $.001$ from $0$ to $.028$ set
$$
 R=(1/2+r)/(1/2-r),\qquad M\ge\frac{.00078-l^2}{.25-l^2}\ge d .
$$
The second inequality uses decreasing $(.00078-s^2)/(.25-s^2)$ in $s$. The verifier takes $M$ rounded up to a multiple of $20/10^7$.

Use a potential on the exact state by evaluating a trilinear function of $(u,v,M-m)$. Its grid coordinates are $i^2/(2N^2),j^2/(2N^2),fM/F$, with $N=1200,F=20$ and indices starting from zero. Here $i$ as a grid index is separate from the internal original mass. At each node compute (2) with
$$
 X=(i-1)_+/N,\qquad Y=(j-1)_+/N,\qquad m\le M-(f-1)_+M/F.
$$
Use weights $w_A=1/R,w_B=R$. Starting with zero at the grid origin, require each difference from a predecessor to this node to be at least the corresponding entry
$$
 \frac{2i-1}{2N^2}w_AU,\qquad
 \frac{2j-1}{2N^2}w_BU,\qquad
 -\frac MF(1-M-U)_+.                                        \tag{3}
$$
The fixed recurrence takes the largest of these predecessor requirements with upward rounding. The verifier checks every inequality. Write $P$ for the last corner value. Reflecting this function in the first two coordinates gives a potential for the exchanged weights, with the same corner. Take a convex combination of the two potentials whose second weight is $b/a\in[1/R,R]$. Its first weight is at least $a/b$ by convexity of the reciprocal. This gives one potential for the actual order with both true weights covered, still with last value $P$.

For each labelled insertion, evaluate the potential along the segment joining its two counter triples. Within each grid box the slope is a convex combination of the parallel edge slopes. All upper endpoints used there have the one-step slack in (2), so they bound the **same actual post-insertion graph** even if the segment crosses several boxes. Thus for internal steps the change multiplied by $z^2$ covers the surviving cross credit, since $z^2(a/b)=za^2$ and likewise on the other side. On a fill, relative to crediting all $c$ initially, the change covers the signed correction since $1-d-\ell\ge(1-M-U)_+$. This is a pointwise inequality on the given labelled chain. The segment introduces no intermediate graph, and no scalar path is presumed realizable.

Sum the inequalities over the complete suffix. All fills occur and both internal directions are nondecreasing for the potential, so the final value is at most $P$, even with finite internal clocks ending short of $1/2$. The initial value times $z^2$ is at least $ci$. To see this, evaluate the two internal coordinates from zero up to their prefix values at fixed $m=d$. Every slope uses the actual prefix as upper witness, where all crossing originals survive. The potential on the initial fill axis is nonnegative. This calculation on a function does not alter the order of any original.

The prefix adds $h^2/2+h/(2n^2)$, the full fill credit is $cD$, and internal originals receive at most $i(1/2-h)$ in the suffix. Subtracting $ci$ therefore gives
$$
 \frac{Q_H}{n^4}\le
 \frac{h}{2n^2}+\frac{z^2-D^2}{2}+z^2 P+\frac{i^2}{2}+i(1/2-h).
$$
The rational driver drops $-D^2/2$, uses $z\le .25-l^2$ and the bounds in §1. All 28 intervals pass $.043722$. For sequences approaching the closed density range the strict cut estimates still give $\delta+i<.000780$ and $i<.000030$ eventually by continuity of the finitely many strict comparisons. The score bound then passes to the limit. This also applies to the [sampled marked model](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).

## Replay

Run the following from this directory with assertions enabled, Python 3.10 or newer and a C++17 compiler.

~~~sh
python3 -BS verify.py | diff - replay.log
~~~

The [C++ verifier](verify.cpp) uses $S=10^7$ for fractions and $2N^2S$ for potential denominators. It rounds the radii down before evaluating (2), rounds the root in $C$ up by integer bisection, rounds $U$ and the weighted rewards up, and rounds the positive fill debit down. With the displayed constants the numerator forming the fill mesh is at most $7.8\cdot10^{17}$. The debit product is below $7\cdot10^{16}$ and the other products are below $10^{17}$. The [rational driver](verify.py) checks the cut estimate, coverage, and final inequalities independently of any numerical search. [Output](replay.log). This is a computer-assisted proof with no Lean claim.
