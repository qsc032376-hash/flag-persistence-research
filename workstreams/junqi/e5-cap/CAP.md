# A weighted chronology bound for incomplete bipartite prefixes

**Proved with an exact integer computation.** Write $h$ for the original unordered edge mass and $\sigma$ for one sixth of the probability that three sampled vertices span exactly one original edge. A global maximizer with $h\in[.24007,.24013]$ and $\sigma\ge .007576368$ cannot have a cut with two positive sides on which almost every vertex misses at most **19.5% of the opposite side**. The bound on missing degrees is a hypothesis. These two moments alone do not establish it.

The computation also gives weighted bounds for **any order** through a bipartite prefix, independent of aspect and stationarity. It combines a convex reduction of the active and weak vertex counts with a second bound using **currently** missing pairs. The two internal insertion counts and the number of filled holes are tracked throughout the same chronology.

## 1. Weighted statement for arbitrary orders

Let the sides have masses $a,b>0$, $a+b=1$. Normalize the vertex measures on **each side separately** to one. The original graph is bipartite, of normalized cross mass $1-d$. Each vertex originally misses at most $k$ of the opposite side. Take $D\le d\le M$. Following the original prefix, write $x^2/2,y^2/2$ for the internal edge masses on the two sides in their own units. Let $f$ count subsequent cross insertions in cross units, so the remaining missing area is $m=d-f$. Write $\ell$ for the normalized mass of still credited cross originals. All edge counts are unordered. Thus the three event measures in whole-graph units are $a^2 x\,dx,b^2 y\,dy,ab\,df$.

For nonnegative weights define
$$
 W(w_A,w_B)=w_A\int \ell x\,dx+w_B\int \ell y\,dy
        -\int(1-d-\ell)\,df .                                      \tag{1}
$$
For every order the following are upper bounds on (1), also valid if either weight decreases.

| Case | $k$ | $D$ | $M$ | $w_A$ | $w_B$ | Upper |
|---|---:|---:|---:|---:|---:|---:|
| focused | .195 | .0313 | .04 | 1 | 1 | .19079799 |
| core | .16 | .018 | .025 | 1 | 1 | .18555617 |
| cut | .15 | .03 | .032 | .83201 | 1.20216 | .21075825 |

For the joint table use $k=.16$, $w_A=w_B=1$, $D=.005j$, $M=.005(j+1)$, $0\le j\le12$. The upper bounds in increasing $j$ are the following integers divided by $10^8$.

~~~
18535915 18541716 18547039 18551359 18554113 18555035 18553911
18550725 18544067 18532049 18515679 18494489 18467372
~~~

These statements concern the limiting four-label lifetime model. They hold directly for kernels on atomless spaces with conditional pair marks. At each cut all internal capacities and current degrees use the conditional adjacency probabilities. The survivor constraints used below follow by integrating the triple condition for credited deaths. The clocks have continuous cumulative volumes because the global birth marginal has no atoms. At a jump of deaths one can take right limits of credited masses. All state inequalities below apply at almost every time, which suffices for the event integrals. Equivalently, one may use limiting finite orders and the same estimates with vanishing boundary errors. [Model and sampling](../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)

In particular, for the unweighted whole-graph lifetime $q$ and $z=ab$,
$$
 q=z^2\big[(1-d^2)/2+W(a/b,b/a)\big].                             \tag{2}
$$
The triangular prefix gives $z^2(1-d)^2/2$. Adding the fills provisionally at reward $z(1-d)$ yields the first term in (2), with the debit in (1) correcting those rewards. Formula (2) uses full prefix credits. The upper comparison survives conservative shortening of prefix credits.

## 2. Upper bound at a specified state

Take lower bounds $X\le x$, $Y\le y$ on the two radii. On the first side let $\alpha$ be the fraction with positive internal degree and $s$ the fraction with internal degree greater than $k$. Call these active and strong, respectively, with weak fraction $\alpha-s$. Define $\beta,t$ on the other side. A live cross edge sees every internal neighbor of either endpoint missing at the opposite endpoint. Consequently a strong vertex has no live edge. At a weak vertex the live degree is at most $k$, by choosing any typical internal neighbor. For a conditional kernel this follows by integrating the zero product of live probability, internal adjacency and present cross adjacency over triples.

For the first side choose $r=\alpha$ or $r=s$, and on the second choose $p=\beta$ or $p=t$. Count first the rectangle left by removing those active or strong sets. Every remaining live pair outside it touches one of the removed weak vertices. There are at least $D-k(r+p)$ original holes in the rectangle. This gives each of the eight bounds
$$
 \ell\le(1-r)(1-p)+k(r-s+p-t)+\epsilon[k(r+p)-D],
 \qquad \epsilon\in\{0,1\}.                                      \tag{3}
$$
We maximize each separately, then take the minimum of the eight resulting uppers.

**Convex reduction.** With first-side data $X,\alpha,s$ we have
$$
 X\le\alpha\le1,\qquad X^2\le s^2+(\alpha-s)(k+\min(s,k)).         \tag{4}
$$
Indeed, count the strong square, the weak degree sum and the weak-to-strong edges a second time. This is the [weak-degree bound](../global-structural-theory/QUALITATIVE_RIGIDITY.md) in fractional units. In (3) the objective is affine in $(\alpha,s)$ with the other side fixed. We give a short list of points bounding that affine maximum for **every** choice of coefficients.

First include $(X,X),(1,1)$ from $s=\alpha$. For $X\le k$ also include $(X,0),(1,0)$, which completes this case. Otherwise put $c=X^2-k^2>0$ and $r_0=k+c/(2k)$. On $X\le\alpha\le\min(1,r_0)$, (4) implies
$$
 s\ge k+\sqrt{X^2-2k\alpha+k^2}.
$$
For $\alpha<r_0$ the branch $s\le k$ is impossible by (4), and at equality it requires $s=k$. The displayed lower curve is concave. An affine objective decreasing in $s$ thus needs only its endpoints, and for increasing objectives we already included the upper line. If $r_0>1$ this completes the list.

For $r_0\le\alpha\le1$ use
$$
 s\ge\max\{0,\ k-(\alpha-k)k^2/c,\ 3k-4(\alpha-k)k^2/c\}.          \tag{5}
$$
This is immediate for $s\ge k$. Otherwise (4) gives $\alpha-k\ge c/(k+s)$, and the two linear constraints use the tangents of $1/(k+s)$ at $0,k$. The lower polygon in (5) needs only $\alpha=r_0,1$ and those corners at $k+2c/(3k),k+c/k$ whose first coordinate does not exceed one. Their $s$ coordinates are $k/3,0$. The same reasoning on the other side proves the product-list upper bound used in the code.

**Bound depending on current holes.** Select the $1-X$ lowest-internal-degree vertices on the first side, splitting ties. At a fixed vertex opposite, let $u$ be its current missing fraction and $q_0$ the mass on the first side of internal degree greater than $u$. All its live neighbors have degree at most $u$, so at most $(X-q_0)_+$ lie outside the selected set. As in (4),
$$
 X^2\le q_0^2+(1-q_0)(u+\min(q_0,u)).
$$
For $0<k\le1/5$, set $C(0)=0$ and
$$
 C(X)=
 \begin{cases}
 (1+\sqrt{1-X^2})/X-1,&0<X^2\le2k-k^2,\\
 (X-k-\sqrt{X^2-2k+k^2})/k,&X^2>2k-k^2 .
 \end{cases}
$$
Then $(X-q_0)_+\le C(X)u$. For $X>0$ write $u_0=1-\sqrt{1-X^2}$. If $u\le u_0$ then $q_0\ge u+\sqrt{X^2-2u+u^2}$. This follows by first excluding $q_0<u$ using the linear branch of the capacity inequality. The function $X-u-\sqrt{X^2-2u+u^2}$ is convex on $[0,u_0]$ and vanishes at zero. Its ratio to $u$ is thus at most the ratio at $\min(k,u_0)$.

If $u\ge u_0$ we have $u_0\le k$ and $X^2\le .36$. Now $q_0\ge(X^2-u)/(1-u)$ by the linear branch when $q_0\le u$, and trivially when $q_0\ge u$. For $u\in[u_0,X^2]$ the resulting ratio is at most
$$
 (1-X)\frac{X+u}{u(1-u)}.
$$
Its derivative has the sign of $u^2+2Xu-X$, so its maximum occurs at an endpoint. The endpoint values are $C(X)$ and $1/X\le C(X)$, using $X^2\le1/2$. For $u\ge X^2$ use $X/u\le1/X$. The case $X=0$ needs no charge.

Use the two selected sets simultaneously. Their rectangle contributes at most $(1-X)(1-Y)$. Outside them sum the two estimates just proved, each integrated over the opposite side. Thus
$$
 \ell\le (1-X)(1-Y)+(C(X)+C(Y))m.                                  \tag{6}
$$
Both charges are included in this upper bound. The fill cost in (1) is subtracted only once.

## 3. Three counts in chronological order

Use $T=1600$ equal blocks of each internal measure $x\,dx,y\,dy$ and $F=100$ equal blocks of fill mass, padding by $M-d$ dummy fills at the start. These have zero debit. Keep the internal labels in the order of their block starts and interleave the fill labels in order of their starts as well. A block can span an arbitrarily long portion of the other two clocks. For a transition reaching start counts $(i,j,f_0)$, at every event of the new block at least $(i-1)_+,(j-1)_+,(f_0-1)_+$ blocks of the corresponding types have already completed. Indeed the second start of any one type cannot precede the end of its first block. Ties at a common start can be ordered arbitrarily. Therefore use
$$
 X=\sqrt{(i-1)_+/T},\quad Y=\sqrt{(j-1)_+/T},\qquad
 m\le M\big(1-(f_0-1)_+/F\big).
$$
The code further rounds $X,Y$ down. Let $U$ be the minimum of one, the eight maximized bounds in (3), and (6). The upper reward of an internal block is $w_A U/(2T)$ or $w_B U/(2T)$. A fill block contributes at most $-(1-M-U)_+ M/F$. If it includes dummies then both radial lower bounds are zero and the debit bound is zero, since $U\ge1-D$. These inequalities allow partial and overlapping blocks. A longest path on the three start counts bounds (1) by induction, starting at zero. The code stores only the previous and current first-clock rows by updating in increasing second and third counts.

The [integer implementation](focused_cap.cpp) uses scale $S=10^6$. It encloses every support point by lower and upper integers, evaluates positive rectangle factors and weak fractions upward, and uses upper active or strong masses for the positive hole correction in (3). Square roots use integer bisection. In $C$ the positive square root is rounded up and the subtracted one down. Writing $M/F=P/H$ in lowest terms, one path unit is $1/(2THS)$. Weighted live rewards are rounded up at scale $S$ before multiplication by $H$, and the fill debit uses the same upper live bound. All listed runs have $H\le20000$. The largest support products, including $4(1-k)k^2$ in cubic scale, are below $2\cdot10^{17}$. Complete path magnitudes before the final factor 100 are below $10^{14}$ in path units. Replay uses signed 64-bit integers with undefined-behavior checks.

## 4. Applying the bound at a global maximizer

Let $Q_A,Q_B$ be contributions on internal events in the two sides, including their true whole-graph scales. All other credited pairs have two endpoints on each side. At a global maximum the [root variation](../asymptotic-rigidity/STRUCTURAL_LEMMAS.md) gives
$$
 Q_A-Q_B=(4a-2)q.                                                    \tag{7}
$$
Indeed, weight vertices in the first side by $1+\epsilon$ and vertices in the second by $1$, then divide by the new total mass. Successful comparisons of disjoint pairs persist under this equivalent measure and time reparametrization. Their total gives a lower bound on the competitor score, equal to the maximum at zero. Before dividing by $(1+a\epsilon)^4$, the three contributions have powers $3,1,2$ of $1+\epsilon$, respectively. Differentiating at zero proves (7).

Write $\gamma=(b^2-a^2)/(a^2+b^2)$ and $K=2a^2b^2/(a^2+b^2)$. For every order through a bipartite prefix we have
$$
 q+\gamma(Q_A-Q_B)
 \le z^2(1-d^2)/2+zK W(1,1).                                        \tag{8}
$$
Indeed $(1+\gamma)a^2=(1-\gamma)b^2=K$, and the fill debit has coefficient $z^2\ge zK$. At a maximum the left side is $(6z-1)q/(1-2z)$ by (7).

Suppose the focused moment conditions hold and the relative cap is $.195$. Two vertices on the same side have intersecting original opposite neighborhoods, so no internal original is possible. Take $a\le b$. Jensen on each side gives $h-\sigma\ge h^2/z$, whence
$$
 z\ge\frac{.24007^2}{.24007-.007576368}>.4541\cdot .5459=:z_0 .
$$
The substituted ratio is increasing in $h$ at this threshold. Thus $.0313<d=1-h/z<.04$. Using the [restricted constant](../BIPARTITE_RESULTS.md), if $q\ge B_*>.0437272$, (8) would imply $W(1,1)>.19148$. In fact $z^2(1-d^2)/2=zh-h^2/2\le zH-H^2/2$ for $H=.24013$, and
$$
 .0437272(6z-1)-(1-2z)(zH-H^2/2)-2(.19148)z^3>0
$$
on $[z_0,1/4]$. At $z_0$ the polynomial is positive, and replacing $z$ by $z_0$ in the positive linear term of its derivative and by $1/4$ in the negative quadratic term gives a positive lower bound. This contradicts the focused upper in §1. Only this final exclusion invokes stationarity. It leaves open prefixes with no such cut.

## Replay

Run the following from this directory with Python 3.10 or newer, assertions enabled, and a C++17 compiler.
~~~
python3 -BS verify_cap.py | diff - replay.log
~~~
The [driver](verify_cap.py) verifies the aspect inequalities by rational arithmetic, compiles and runs all sixteen cases and checks the displayed upward bounds. The [log](replay.log) gives the unrounded fractions. Passing an extra command-line argument to the compiled C++ program instead selects just the thirteen joint cells with weights $(.8,1.25)$. The analysis is unchanged for these weights. This is a mathematical and computer-assisted certificate, with no claim of Lean verification.
