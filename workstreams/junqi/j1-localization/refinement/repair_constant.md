# L07 · The optimal universal coefficient is three

In [REPAIR (5)](../continuation/REPAIR.md) the weight is
$\min(f(u),f(v))$ on ordered original anchors. The integrated
missing mass is at most $R$ and the mass outside the rectangle at
most $2R$, from the two endpoint budgets. Adding these and dividing
by $Z$ gives the coefficient three for edit $\Delta$ to a complete
biclique with arbitrary isolates and arbitrary side sizes.

Take the **equal** complete five-cycle blow-up. Here $f=2/5$,
$h=1/5$, $i=h-Kf=1/25$, $R=4/625$, $Z=4/25$ and
$R/Z=1/25$. At every anchor the two neighborhoods have mass
$2/5$ each with one missing type rectangle, and the remaining
type is independent with two incident rectangles. Both terms
of (5) attain equality.

One still has to minimize over *all* choices of biclique. Give
each type three possible destinations, the two sides and the
isolates. Holding the other types fixed, the edit as a function
of masses $x,y$ of the present type assigned to the sides is
affine plus $xy$ because the type is independent. The mean cost
of assigning this type wholly to one destination with probabilities
$5x,5y,1-5x-5y$ is the affine part. Some unsplit assignment
therefore does at least as well. Repeat for each type, also on
fractional extensions. For $p\le q$ whole types on the two sides,
$25\Delta=5+pq-2e(A,B)$ at an optimal assignment,
$e(A,B)\le\min(pq,2p)$ and $p+q\le5$. The cases $p=0,1,2$
all give at least three, and a center versus its two neighbors
achieves three. Hence $\Delta=3/25=3R/Z$.

All four proposed reductions fail, even above density $.1997$.
[Exact replay](pentagon.py) checks the 243 unsplit assignments
and the four gaps as a regression. The rounding argument establishes
the full minimum. This example is excluded from competition by
[the terminal-core result](../contacts/CORE.md). It does not
rule out an improvement conditional on a score or another condition,
or concern prescribed-size edit $s$.
