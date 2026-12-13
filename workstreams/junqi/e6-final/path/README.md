# An all-order score certificate for global rows 71 and 74

Both rows include real prefixes, even with the positive-defect gate. Their common boundary has
$h=7/32$, $\sigma=1/64$. The [structural proof, §4](../structural/README.md)
forces the path with successive vertex masses $r,r,s,s$,
$r=(2-\sqrt2)/8$, $s=(2+\sqrt2)/8$. We prove the following upper for
**every** limiting suffix order in both rows.

$$
q\le \frac{49568181467332915792875367811}
              {1143828125000000000000000000000}
<.043335340672213<B_* .
$$

## Fixed graph and four clocks per root

Write $E$ for the first class of mass $r$. The remaining originals are
the full product of $X$ (third class, mass $s$) and $Y$ (second and
fourth classes, mass $b=1/2$). Each root $v\in E$ is originally joined
to mass $r$ on $Y$ only. There are no originals within $E$. The proof
also works with arbitrary such neighborhoods of mass $r$ in $Y$.

We use the [labelled state](../labelled/README.md) and this fixed
partition throughout, keeping the originally selected chart cut as
well. The score bound uses four functions of that state. For each root
remember the cumulative contacts $g,d$ into $X,Y$, including the
original contacts. Use the same two core internal counts $x^2/2,y^2/2$
for all roots. The active core sets are the actual endpoints of the
inserted core internal edges. They grow by union, and each stays
unchanged whenever its internal counter is unchanged. Their masses
are at least $x,y$ by capacity.

Let $L$ be surviving core-original mass. An active endpoint has lost all
its core originals since $X\times Y$ is complete. The contacted product
of **any one root** is also unavailable. Consequently
$$
 L\le C(x,y,g,d):=(s-x)(b-y)-(g-x)_+(d-y)_+.                    \tag{1}
$$
Indeed, if the active masses are $u,w$, the two intersections with
inactive vertices have masses at least $(g-u)_+,(d-w)_+$. The resulting
expression $C(u,w,g,d)$ is nonincreasing in both $u,w$ since $g\le s$
and $d\le b$. And $C$ is nonincreasing in both contact coordinates.
Once $g>0$, no original of this root survives, again by completeness.

These statements hold in the marked limit for almost every vertex.
For example on a live cross pair the integral of the product of the
two current edge probabilities at a possible witness must vanish.
Applying Tonelli to that condition gives (1) for almost every root
at each rational checkpoint. Monotone right limits give its inequality
for the post-event live mass at all times on one full-measure set of
roots. Core clock measures and total contact measure have no atoms.
Individual contact measures may have atoms. One can use the same
pre-jump state to upper bound each piece of a jump. For the own
contacts of a root, the other core clocks are continuous, and the
global live mass is continuous outside a countable set of times,
which has zero total contact measure. At such a contact one can
equivalently take the limit of (1) from **after** the jump.
For background see the
[marked limit reduction](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7/workstreams/junqi/asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
In passing to limits keep the four parts as vertex colors. The $o(n^2)$
structural discrepancies disappear in the **original adjacency marginal**
and the closed sampled triangle restriction still holds. This argument
requires no continuity assertion about a specified order under edits.

Let $\nu$ be conditional probability on $E$. Besides the prefix $h^2/2$,
allow $hr^2/2$ for all events in $E$ and $2r^3s$ for root originals
at all root-core suffix contacts (their total event mass is $2rs$).
At core internal events average (1) once over $\nu$, allowing $r^2$
for root originals only when this root still has $g=0$. At each
root-core event use (1) with its **own root**. The remaining contribution
is bounded by the $\nu$-average of
$$
 \int(C+r^2{\bf1}_{g=0})(x\,dx+y\,dy)
             +r\int C\,(dg+dd).                                  \tag{2}
$$
Here $d$ is the cumulative contact coordinate, so $dd$ denotes its
Stieltjes increment. No missing core mass is subtracted twice.
Each root is integrated against its own contact times in the original
order. There is no independence assumption on the root histories.

## Fixed potential and directed error accounting

Divide each of $g,d-r,x,y$ into $n=110$ equal increments in the
respective ranges $s,s,s,b$. For each actual root, order the $4n$
increments by **start** time, breaking ties arbitrarily. During one
such increment its own coordinate is at least its starting value.
For any other clock with $j$ earlier starts, at least
$\max(j-1,0)$ increments have finished at this start. For simultaneous
contact jumps use a splitting of the contact mass, as justified above.
Thus a bound throughout the entire increment is obtained by evaluating
(1) at precisely those lower indices, including the indicator in (2).
This is an explicit allowance for every window, with no extra terminal
error. Onesided limits also suffice for flat intervals.

Use $S=10^6$ and round $r,s$ into $[73223,73224]/S$ and
$[426776,426777]/S$. For indices $i,j,k,f$ in $x,y,g,d-r$ order after
the preceding correction, the upper numerator for $C$ in units
$(Sn)^{-2}$ is
$$
 426777(n-i)500000(n-j)
 -426776(k-i)_+[73223n+426776 f-500000 j]_+ .
$$
Add $73224^2 n^2$ for the root term at an internal event if $k=0$.
The weights in units $1/(2S^2 n^2)$ are
$2\cdot73224\cdot426777 n$ for either contact,
$426777^2(2i+1)$ for $x$, and $500000^2(2j+1)$ for $y$.
These are upper bounds on the exact increments of the measures in (2).
All numerical slack is already inside these products.

The [transcript](potential.gz) defines a potential $V$ on the grid.
It is zero at the terminal vertex. In descending lexicographic
$(g,d-r,x,y)$ index order, each nonterminal vertex has two bits,
packed low end first. They prescribe an equality
$V(z)=V(z+e_j)+w_j(z)$ in that direction, with $w_j$ the product
above. The [checker](check.cpp) reconstructs this value and checks
$V(z)\ge V(z+e_i)+w_i(z)$ on **every** available arc, including those
never used by a defining equality. Adding along the actual start
sequence bounds (2) by $V(0)/(2(Sn)^4)$. This does not assemble
trajectories from projected extrema. In particular it needs no
exchangeability of the active core sets.

Edge and credit factors are below $10^{16}$, hence fit signed 64-bit
integers. The value is at most $440\cdot10^{32}$, below $2^{127}$.
The checker uses rolling storage in the first coordinate. The
[rational driver](verify.py) adds the three remaining terms with upper
endpoints for $r,s$ and prints the exact upper. Run
**python3 -BS verify.py** here. The [replay](replay.log) verifies
601,757,640 directed inequalities without an order solver.
