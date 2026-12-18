# Prescribed edit without a score hypothesis

Use $a=\alpha_*$, $b=1-a$, or indeed any prescribed smaller fraction
$0\le a\le1/2$ in this note. Write $g(t)=t(1-t)$,
$r=\sqrt{1/4-h}$, $\gamma=1/2-a$, $z=|r-\gamma|$.
Vertex, edge, and triple masses are normalized by $n,n^2,n^3$,
respectively, with each unordered object counted once. A vertex
can be split into independent copies carrying the same neighborhood.
Let $s$ be the least discrepancy to an $a,b$ cut under such splitting,
and $E$ the corresponding infimum over cuts of **any** size. In finite graphs
both extrema are attained.

## A uniform shell, including coalescing roots

Set
$$
 U=\begin{cases}
 \min\{3\sigma,(1-\sqrt{1-64\sigma})/16\},&0\le\sigma\le1/64,\\
 3\sigma,&\sigma>1/64,
 \end{cases}
 \qquad
 w=\max\{r-\sqrt{(r^2-U)_+},\
              \min(1/2,\sqrt{r^2+U})-r\}.
$$
Then
$$
 \begin{aligned}
 &\max\{\sigma,|h-ab|\}\le s\le h+ab-4abh\le1/4,\\
 &|s-g(z)|\le U+g(w)\le\sqrt U .                                  \tag{1}
 \end{aligned}
$$
One may also intersect the interval
$[\sqrt{(r^2-U)_+},\min(1/2,\sqrt{r^2+U})]$ with $[0,1/2]$
and take the exact range of $g(|u-\gamma|)$ there, enlarging each
endpoint outwards by $U$. This keeps the asymmetry between the two
directions. For $r>0$ the radius in (1) is at most
$3\sigma(1+1/r)$ from [PR 18 §2](https://github.com/qsc032376-hash/flag-persistence-research/blob/d2f954bc0827185f5c7b9c60a027de8ee6f9d1c6/workstreams/sicheng/lxxvi-j1/README.md).
At fixed $0<r<1/2$ the new radius has expansion
$(2+1/r)\sigma+O_r(\sigma^2)$, by Taylor expansion of the two roots.
The exact extrema on the dense range are given in the companion notes.

**Pivot and parity.** In a finite triangle-free prefix, let $f$ be
normalized degree and $Q=\int f^2$. Summing $1-f(u)-f(v)$ over
unordered edges gives $\sigma=h-Q$, exactly the mass of one-edge
triples. Every complete cut has even parity on triples. Under an
edit a one-edge triple must touch some mismatch, giving $\sigma\le s$.
The density bound follows by counting edges, and the upper bound
by putting a fraction $a$ of every vertex in the smaller part.
Here $4h^2\le Q\le h$ gives $h\le1/4$.

At a uniform vertex take its independent neighborhood as a cut side.
The crossing mass has mean $Q$ by counting length-two walks.
The cut capacity has mean $\int f(1-f)=2h-Q$. Thus internal edge mass
averages to $\sigma$, omissions to $2\sigma$, giving $E\le3\sigma$.
A minimizing cut for $E$ can be chosen integral. Indeed the cost for
fractional memberships is affine in each coordinate off the diagonal
blocks and concave on each empty diagonal block, so round one coordinate
at a time. Single flips at an integral minimum give maximum mismatch
degree at most $(n-1)/(2n)$.

For any fixed coloring on a set of mass $c$, let $Z$ be the unordered
mass of its mismatch graph, $d$ its degree in whole-space units and
$T$ its unordered triangle mass. Its one-edge original triple mass is
$$
             cZ-\int d^2+4T.                                      \tag{2}
$$
Indeed parity is $k-2\binom k2+4\binom k3$ for $k$ mismatches.
Integrating over ordered triples with factor $1/6$ gives (2).
Repeated finite labels have even parity, so this proof also includes
their cancellation. If $d\le K$ with $K>0$, then
$$
 \int d^2=\int_{\text{unordered mismatches }uv}(d_u+d_v)
             \le KZ+2Z^2/K.                                      \tag{3}
$$
Use $(K-d_u)(K-d_v)\ge0$ and bound the integral of $d_ud_v$
over mismatches by $(\int d)^2/2=2Z^2$. This is the same degree
bound used on the retained core in [the annulus proof](ANNULI.md).

At the integral minimum take $c=1,K=1/2,Z=E$. Hence
$\sigma\ge E/2-4E^2$. For $\sigma\le1/64$, $E\le3\sigma<1/16$
lies on the increasing branch of this quadratic. Inversion gives $E\le U$.

**Size correction.** Write $p\le1/2$ for the minimizing split and
$u=1/2-p$. Two cuts differing by a set of mass $v$ disagree precisely
on mass $g(v)$. Both $v$ and $1-v$ are at least $|p-a|$ for a target
cut, and nesting realizes equality. Thus the distance from the complete
$p$ cut to the target family is $g(|u-\gamma|)$. By the triangle
inequality for distance to a family,
$$
 |s-g(|u-\gamma|)|\le E,\qquad
 |u^2-r^2|=|g(p)-h|\le E.
$$
In particular $|u-r|\le w$. For $x,y\in[0,1/2]$,
$|g(x)-g(y)|\le g(|x-y|)$, proving the first radius in (1).
As $\sigma\le h-4h^2\le1/16$, $w\le\sqrt U\le1/2$,
so $U+g(w)\le\sqrt U$. For $r>0$ also $w\le U/r$.
If $h=1/4$ then $\sigma=0$ and $s=g(\gamma)$ exactly.
More generally at $\sigma=0$ the shell collapses to the distance of
the complete split, including the empty graph. Even at a positive
edit one cannot demand a positive lower bound on $\sigma$ from edit alone.

**Integral and limiting versions.** At integral prescribed size,
two fractional blocks can be rounded oppositely at fixed sum.
The crossing mass is convex along this line (the mixed coefficient
is nonpositive, with zero diagonal), so one endpoint does at least
as well. Iteration gives the integral optimum. Changing the target by
$v$ changes the infimum by at most $g(v)$ by nesting, so nearest
rounding costs at most $1/(2n)$. All inequalities also hold for
triangle-free graphons by finite sampling. The moments are continuous
subgraph densities, and for each prescribed cut the change of discrepancy
under aligned cut-norm error $\epsilon$ is at most $5\epsilon/2$
by one whole square and twice one rectangle, uniformly in the split.
Infima preserve this estimate. See [Betti bridge §3](../BETTI_BRIDGE.md)
for the common atomless extension convention. At the piecewise boundary
for $U$ the minimum is $3\sigma$ on both sides.
