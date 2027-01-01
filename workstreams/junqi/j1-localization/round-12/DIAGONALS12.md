# H59. One physical capacity for both missing diagonals

## 1. Setting and conclusion

Use the binary [H55 window](../round-11/NEUTRAL11.md) at
**unrestricted attainment**. Pair measure is unordered, on a
standard atomless vertex space with a single realization of all
pairs. Write $h$ for original mass, $S=1/2-h$ for event mass,
$r$ for uniform original ranks on $[0,h]$, and $p$ for old event
prices (zero on originals). Almost every original $ij$ satisfies
$r_{ij}\le\max(p_{ik},p_{jk})$ at almost every third label.
All originals of rank in $(u,v)$ cross a single cut $A|B$,
$|A|=a, |B|=b$, $w=v-u>0$. Freeze prices outside $[u,v]$ and
optionally at endpoints. Keep the compulsory lower floors of H55.

Lower internal prices on top intervals of volumes $m,n$ on $AA,BB$.
Write $x=m+n$. Raise mutable crossing holes by the minimal unpaid
requests and call the resulting feasible price $p'$. Explicitly, the
request from the row side at $f=kj$, $k\in A,j\in B$, extends from
$p_f$ to the essential supremum of window deadlines
$\alpha=r_{ij}>p_f$ with $p'_{ki}<\alpha$ on a lowered row event.
There is a symmetric column request. These tests use positive
third-label fibers. Let $Y$ be their union, $L=|Y|-x$ the price
loss, and $D$ the pair mass of mutable crossing holes. The uniform
original rank gives exactly $L$ as loss of guaranteed credit.
Let $C$ be the unrestricted optimum, $C\le C_0\le3/32$ and
$$
 \kappa=\frac1{[2+(4a-2)^2]C_0},\qquad
 A_0=1+2\kappa\max(m,n).
$$
The elementary $C_0=3/32$ always works. The pressure used below
is [H61 (4)](PRESSURE12.md). The entire argument also works with
$\kappa=1/3$ using just [H52 (3)](../round-10/EXCHANGE10.md).
Here $x\le |Y|\le wD\le w(ab-w)\le1/64$.

For $0<\delta<w$ define the following **directed relation** between
crossing hole slots. Both roles use the same slot space
$$
 \mathcal P=\{(d,s):d\text{ a crossing hole},\quad
                              u<s<v,\quad s<p'_d\}.
$$
The first slot $(f,t)$ must be common to both requests even at
$t+\delta$, with $p_f<t$. In addition, in one of the two color
orientations require

* $f=kj$, with $k,i$ on the first side and $j,\ell$ on the other.
  The second slot is $(d,s)$ with $d=i\ell$.
* $ij,k\ell$ are window originals of ranks
  $t+\delta<\alpha=r_{ij}\le\beta=r_{k\ell}$.
* $ki$ is a lowered event with $p'_{ki}<\alpha$.
* $t+\delta/2<s<t+\delta$.

The reference measure is the sum over orientations of product
label and time measures restricted by these conditions. In fact
the two originals are induced. The old constraint on $k\ell$
through $j$ gives $p_{j\ell}\ge\beta$, and the new one through
$i$ gives $p'_{i\ell}\ge\beta$. Also $p_{ki}\ge\alpha$ and
$p'_f\ge\alpha$ by the two constraints on $ij$. The opposite
hole may have moved. A frozen hole above the window is allowed
as second slot.

The choice of $\ell$ is important. A common request supplies two
actual triggers. Keep the one of smaller deadline and allow
**any** window neighbor of the opposite endpoint with deadline
at least that large. The resulting rectangle still forces the late
diagonal. The replacement need not itself trigger the other color
request. [An obstruction](COLLISION12.md) shows why insisting
on the exact two triggering legs can be very costly.

Write $M_\delta$ for the supremal mass of nonnegative densities
against this relation whose **sum** of two projected slot marginals
is at most $dd\,ds$ on $\mathcal P$. Here $dd$ denotes pair mass
of the hole $d$. All directions and both uses of a hole share this
one constraint. Then for every $\theta>0$,
$$
 \boxed{\quad
 L+\delta D+A_0 S\theta+
       \left(1+\frac{2wA_0}{\theta\delta}\right)M_\delta
       \ \ge\ \kappa(m^2+n^2).
 \quad}                                                       \tag{1}
$$
Taking the infimum of the scalar cost over $\theta$ yields
$$
 L\ge \kappa(m^2+n^2)-\delta D-M_\delta
                    -2A_0\sqrt{2w S M_\delta/\delta}.          \tag{2}
$$
These are loss tests using a **true supremum or certified upper**
on it. A small feasible packing is insufficient. At $x>0$ choose
$$
 \delta=\kappa x^2/(8D),\qquad
 \theta=\kappa x^2/(8 A_0 S).
$$
Then $\delta<w$ by $x\le wD$, $x\le1/64$ and
$\kappa\le 1/(2B_*)<12$. In particular
$$
 L\le\kappa x^2/8\quad\Longrightarrow\quad
 M_\delta\ge\frac{\kappa x^2}{8(1+2wA_0/(\theta\delta))}.      \tag{3}
$$
This is a polynomial obstruction with a positive time separation.
The full four-label density result of [H55](../round-11/DENSITY11.md)
and (3) control different objects. In particular a large mass
of a possibly very concentrated density is not a corresponding
lower bound on product measure.

## 2. Duality with one budget

The relation projects onto each slot with bounded density, by
integration in the other two labels and time. The following dual
uses one function on $\mathcal P$.
$$
 M_\delta=\min\left\{\int z:\quad 0\le z\le1,\quad
            z(f,t)+z(d,s)\ge1\text{ a.e. on the relation}\right\}.  \tag{4}
$$
Indeed the cover constraints integrated against bounded
nonnegative tests are weak-star closed on the unit order interval.
They impose the a.e. condition. For any cost level strictly below
the minimum, compactness already excludes that level by finitely
many tests. Separating the compact convex cost/test image from
the required closed orthant as in [H54 §2](../round-11/DUAL11.md)
gives a nonnegative bounded combination $z_0$ of the tests with
$$
                \int z_0-\int(h_1+h_2-1)_+
$$
above the level, writing $h_i$ for its two marginal densities.
The cost multiplier is positive since a cover exists. Thin each
edge by the smaller of the two factors
$\min(1,1/(h_1+h_2))$ at its endpoints, using one at zero.
The total lost mass is at most the sum of the two endpoint
reductions, namely the subtracted integral. Both marginals
together now fit. Integration against a cover proves weak duality.
No integral matching, exact primal optimizer or bipartition of
the slot relation is assumed.

For any such cover and $0<\xi<1$ mark first slots with
$z\ge\xi$ as $U$ and second slots with $z\ge1-\xi$ as $V$.
These marks hit almost every relation edge. Under a uniform
threshold each marked volume has expectation $\int z$.
The marks may overlap. They bound costs in a comparison proof,
while the **physical allocation** in (4) still uses the sum of
the two endpoint loads.

## 3. Cover to comparison

Fix $U,V$ arising as above. On each side, for a vertex $k$ and
incident window original $k\ell$ define
$$
 d_k(\beta)=|\{z:kz\text{ window original},\ r_{kz}\ge\beta\}|.
$$
The measure of neighbors with $d_k(r_{k\ell})<\theta$ is at
most $\theta$ by the upper quantile bound, including atoms
(the sets above weak thresholds are nested). In the **column**
trial forget suffix credits on those $k\ell$ with $k\in A$
failing this test. In the **row** trial forget those $ij$ with
$j\in B$ failing the analogous test. Denote these discarded
original sets by $G_B,G_A$ respectively. Then
$|G_A|+|G_B|\le(b+a)\theta=\theta$. This statement is a bound
on the sum, allowing the same original to appear in two different
trials.

Mark a row vertex $i$ when
$$
 \int_B\int_u^v 1_V(i\ell,s)\,ds\,d\ell\ge\theta\delta/2 ,
$$
and mark columns by the transposed rule. Restore to its old price
each proposed lowering incident to any marked vertex of its
side. The sum $R$ of restored volumes is at most
$$
       R\le (a+b)w\,2|V|/(\theta\delta).                       \tag{5}
$$
Indeed the number in vertex mass of marked rows is at most
$2|V|/(\theta\delta)$, each incident to row-pair mass at most
$a$. Use $b$ on columns. We used unordered pair measure and
upper bounds on unions even at two marked endpoints.

Run the two color moves separately with these restorations.
For each trial, the requests need protect only window originals
outside its discarded set, while all original legs and all window
floors are kept. Write $Y_A^*,Y_B^*$ for these reduced request
sets. They are subsets of the old respective requests. We claim
$$
                 |Y_A^*\cap Y_B^*|\le |U|+\delta D.            \tag{6}
$$
Remove the top $\delta$ length, or less if shorter, of each
common request fiber. If a remaining common slot $(kj,t)$
lies outside $U$, both reduced requests reach above $t+\delta$.
They give positive fibers of witnesses with both deadlines
strictly above $t+\delta$. Form their conditional product. In
at least one orientation a positive product mass has
$\alpha=r_{ij}\le r_{k\ell}=\beta$, with $ki$ still lowered.
In that orientation $k\ell$ was retained in the other trial,
so there is at least $\theta$ mass of neighbors $\ell'$ of
$k$ at rank at least $\alpha$. For almost every such neighbor,
the new price in the **original union move** satisfies
$p'_{i\ell'}\ge r_{k\ell'}$. The old price of $j\ell'$ also
meets that deadline. Therefore every $s\in(t+\delta/2,t+\delta)$
up to null sets gives a relation edge with second hole $i\ell'$.
The cover forces these slots into $V$, so $i$ was marked.
This contradicts the unrestored lowering. All null-set assertions
can be made after integrating in $k,j,t,i$ and then $\ell',s$,
since the set of failing relation edges is product-null.
No exact attaining witness was chosen. This proves (6).

Let $r_A,r_B$ denote restored volumes and $d_i=r_i+S|G_i|$ for
the two sides. For a side of original lowering volume $m_i$
the trial has formal price loss $|Y_i^*|-m_i+r_i$. Deleting
all remaining suffix successes on $G_i$ makes it a guaranteed
comparison by sorting. This costs at most $S|G_i|$, also in
absolute color integral since the discarded originals cross.
The signed color integral before that deletion has magnitude
$m_i-r_i$, as crossing compensators have zero color. Thus H61
(4) implies
$$
 |Y_i^*|-m_i+d_i\ge \kappa(m_i-d_i)_+^2
                    \ge \kappa(m_i^2-2m_i d_i).
$$
This use of H61 needs only nonnegative comparisons preserved by
vertex reweighting, valid also after forgetting selected suffix
successes. Sum over the two trials. Their request union costs
at most $x+L$. Apply (5) and (6) to obtain
$$
 L+\delta D+|U|+A_0(S\theta+2w|V|/(\theta\delta))
 \ge\kappa(m^2+n^2).
$$
Averaging the threshold and using (4) proves (1). If $D=0$,
global attainment implies $x=0$ and (1) is trivial. No division
by a vanishing $D$ or $x$ is required in the general statement.
