# H52 · Matching in the perturbed vertex measure

[H36 §5](../round-7/ODD7.md) already gives ordinary terminal
saturation at an optimum. Here we test the same history against
a family of matching problems with different **two-sided marginal
capacities**, with an exact price for changing the vertex density.
A violation yields the lowering set, the compensating contacts
and the perturbation together. An example below needs both the
exchange and the perturbation.

## A directed matching criterion

Use the full rank notation $r,p,h,q$ of
[the directed exchange](EXCHANGE10.md). Fix $0\le u<v\le h$
such that originals $u<r<v$ cross a common cut $A,B$. For instance
at global attainment and $h\ge .24007$ use the terminal $.0328$
ranks by [H36](../round-7/ODD7.md). Freeze all events outside
$u\le p\le v$. Endpoint events may optionally be frozen too,
with a disjoint assignment to windows at a common endpoint.
Original legs are always frozen. On each mutable event $e$ put
$$
 l_e=\max\big(u,\operatorname*{ess\,sup}
       \{r_g:u<r_g<v,\ \text{other leg is frozen at price at most }u\}\big).
$$
The supremum runs over window originals incident in a witness
triple with $e$, with both orientations, and is zero on an empty
fiber. This includes the other leg being original. Then $l_e\le p_e$.
The high frozen legs at or above $v$ already protect all window deadlines
where they occur.

For either parity choose a supply of paid slots
$\mathcal D=\{d_e<s<p_e\}$ on mutable events of that parity, with
$l_e\le d_e\le p_e$. Use unpaid request slots $p_f<t<v$ on
mutable events of the opposite parity. The conflict measure is
as in [H52 (1)](EXCHANGE10.md) using the full ranks of window
originals. Lower only on the chosen parity within these limits
and raise only on the opposite parity up to $v$. Original ranks
are fixed. Original constraints below $u$ and above $v$ are
unchanged, the latter because no lowered event could have served
them. Near the endpoints a positive atom of the *event* prices
is allowed. The original rank marginal is uniform.

For a bounded nonnegative density $\rho$ of positive integral, put
$\rho_e=\rho_i\rho_j$ on any pair. Let $\lambda(s)$ be the density
of $r_*(\rho_g\,dg)$ relative to Lebesgue measure. This bounded
density exists by uniformity of $r$ on the originals. Use the
slot measure
$$
      d\mu_\rho(e,s)=\rho_e\lambda(s)\,de\,ds .
$$
These are weights in a **different** problem from H51's accounting
capacities. Feasibility is always tested on the original a.e. triple law,
even if $\rho$ vanishes on positive mass. Only the capacities
and credits are reweighted. Let $m_\rho$ denote the matching supremum with these
slot capacities on both sides. Let $Q(\rho)$ be the old guaranteed
score in the changed, unnormalized measure, i.e.
$$
 Q(\rho)=\frac12\left(\int_W\rho_g\,dg\right)^2+
       \int_{W\times E}\rho_g\rho_e 1_{p_e<r_g}\,dg\,de .
$$

**Theorem.** Among the indicated price changes the supremal
**increase of guaranteed credit** in the changed measure is exactly
$$
             \Delta_\rho=\mu_\rho(\mathcal D)-m_\rho.         \tag{7}
$$
Consequently if
$$
              \Delta_\rho>q\left(\int\rho\right)^4-Q(\rho)   \tag{8}
$$
there is a strictly improving joint move relative to $q$. For
disjoint open windows one may sum the best of the two directional
deficiencies on each window in (8), using the same density and
paying the right side only once.

Indeed use (1) of the companion note with the new weights (divide
both sides by a common upper bound if needed). Expand a deficient
set to top intervals $X_e=(x_e,p_e)$. Lower to $x_e$ and raise
the opposite legs by precisely the neighboring unpaid intervals
$Y_f=(p_f,y_f)$. The low frozen constraints are protected by $l_e$.
This gives a feasible change by the same fiber proof. The gain
on disjoint labels is exactly $\mu_\rho(X)-\mu_\rho(Y)$ by
integrating the changed comparisons. Conversely a lowering by
$X$ must pay at least $Y$ up to slot-null sets, so (7) follows.
Sorting the resulting prices and renormalizing the labels gives
an actual order earning the guarantee by
[H48 §3](../round-9/SWAP9.md). A strict violation permits
an approximating set. No minimizer or chosen single witness is
needed. For disjoint windows the prices stay in their respective
closed intervals. A protected original in another window cannot
lose its required leg. Gains add since the changed event sets
are disjoint by the disjoint assignment. For a countable
collection, a strict test follows from a finite subcollection.

## Color pressure

For internal supply choose $\rho=z>0$ on $A$ of mass $a$, and
one elsewhere. Divide the capacities by $z^2$. Then supply is
weighted by $z$ on $AA$ and $1/z$ on $BB$, while every request
retains unit weight, since $\lambda=z$ on window ranks. Denote
this scaled supremum by $M_z$. A necessary condition at global
attainment is
$$
 M_z\ge z|\mathcal D_{AA}|+z^{-1}|\mathcal D_{BB}|-
        \frac{q(az+1-a)^4-Q(\rho)}{z^2}.                     \tag{9}
$$
All old comparison coefficients by number of $A$ labels are
independently measurable. They can be retained in the polynomial
even when earlier monochromatic originals occur.

There is also a uniform version. For **every** measurable source
subset $X$ in the internal band, its unpaid neighbors satisfy
$$
        |N(X)|\ge |X|+
                 \frac{(|X_{AA}|-|X_{BB}|)^2}{3}.            \tag{10}
$$
For top intervals use the constructed move. Its loss is
$|N(X)|-|X|$ and $\int(k_A-2)J=|X_{AA}|-|X_{BB}|$, since
every affected original crosses and opposite events contribute
zero. Apply the explicit perturbation (3) in
[the companion note](EXCHANGE10.md). For a general set take the
top expansion. The right side of (10) is increasing separately
in its two masses because each is at most $h(1/2-h)\le1/16$.
This proves (10). In particular a nonempty one-sided neutral
Hall block of positive mass cannot occur at a global optimum.

These inequalities account for overlap. For example with supplies
given weights $1+s$ and $1-s$ on $AA$ and $BB$, $|s|\le1$,
there exist matchings to unit-weight requests leaving at most
$3s^2/4+\epsilon$ supply unmatched, for every $\epsilon>0$.
Use (10) and maximize $sd-d^2/3$, where
$d=|X_{AA}|-|X_{BB}|$, in the weighted Hall formula. Separate
matchings for the two colors could reuse the same request.
The supply perturbation here tests the *common* matching geometry.
It does not authorize exceeding the original H51 slot weights
in a score estimate.

## A stationary test where both operations are needed

Let $P,Q$ each have mass $a=(2-\sqrt2)/4$ and $R,S$ each mass
$b=\sqrt2/4$. Thus $2(a+b)=1$ and $b/a=1+\sqrt2$.
Use the cut $PR\mid QS$, meaning $A=P\cup R$, $B=Q\cup S$.
The original graph consists exactly of $P\times Q$ and $R\times S$,
with $h=a^2+b^2$. Give each class uniform circular coordinates.
On $R\times S$ take $r=b^2\{x+y\}$ and on $P\times Q$ take
$r=b^2+a^2\{x+y\}$, where braces are the fractional part.
In particular each conditional rank within its component is
uniform. The suffix prices use two blocks.

* $RR,SS,PS,QR$ have $p=b^2$.
* $PP,QQ,PR,QS$ have $p=h$.

The $R\times S$ deadlines are immediate since every witness
needs a suffix pair. For $P\times Q$ the internal legs or the
$PR,QS$ pairs protect each deadline. The guarantee is
$$
              q=h^2/2+a^2(b^2+2ab)=1/64 .
$$
This is a root-stationary **trial**. Indeed write the four class
masses as $p_0,q_0,r_0,s_0$. Its polynomial is
$$
 \frac{(p_0q_0+r_0s_0)^2}{2}
   +p_0q_0[(r_0^2+s_0^2)/2+p_0s_0+q_0r_0].
$$
Root marginals are constant within each class since the
comparison indicators depend only on classes. Derivatives on
$P,Q$ equal $ah+ab^2+3a^2b$, and on $R,S$ equal
$bh+a^2(a+b)$. Their difference vanishes by
$b^2=2ab+a^2$. Thus all four equal $4q$.

In the terminal window $[b^2,h]$, allow both boundary prices to
move. The $PP,QQ$ floors are $h$ by conditional uniformity and
opposite originals. For each fixed third label in $R$ or $S$
and a.e. threshold $t\in(b^2,h)$ the graph of $P\times Q$
ranks above $t$ is regular of positive degree on the two
equal sides. The contacts priced at least $t$ must cover it.
Integrating the two endpoint indicators against this graph and
dividing by the common degree gives total contact mass at least
$a$ at that label and threshold. Thus layer integration gives
cost at least $a(h-b^2)$ above $b^2$ per such label. The old
prices meet the lower bound, so *no change of terminal prices
alone* can improve the guarantee with the given ranking and
early lower bound.

Take just $PR$ as internal supply with $d_e=b^2$.
Lower the whole supply and raise its entire neighbor $QR$.
The latter is precisely the requested fiber by conditional
uniformity. The two volumes equal $x=ab(h-b^2)=a^3 b$.
Each comparison switched on has three $A$ labels and each
switched off has two. Ordinary directed matching has supremum
$x$ by (7) and the cost lower bound. For $z>1$ the scaled
matching supremum in (9) is still $x$ by the unchanged request
volume and the availability of the old approximate matchings.

Under the side multiplier $z$, the old slack is exactly
$$
 q((z+1)/2)^4-Q(\rho)
 =z(z-1)^2(q/2-a^2b^2/2)+q(z-1)^4/16\ge0 .
$$
Indeed $a^2b^2<q$ by the formula for $q$.
Thus the old cut tilt alone cannot improve this guarantee either.
The simultaneous switch gains $x z^2(z-1)$ before normalization,
strictly more than this slack at $z=101/100$. This directly
violates (9). The [exact checks](exchange10.py) include this
comparison in $\mathbb Q(\sqrt2)$.

Both trials admit orders realizing their stated guarantees in
the limit. At the start of the first event block, install $RR$
pairs by increasing circular distance. Every positive initial
width gives almost every $R$ vertex a neighbor, killing
$R\times S$ immediately. Likewise start the second with $PP$.
Each $P\times Q$ original survives all of the first block by the
paired prices. Other pair blocks can use diffuse keys. This also
works after the side tilt. The trial has atomic deaths, which are
allowed in this construction. It is neither a fixed-prefix
optimum nor a global candidate. Indeed advancing the initial
$PS,QR$ events before $RR$ in the old order can save earlier
credits. The test isolates the limitation of **terminal**
saturation plus old root stationarity alone.

## A local consequence without solving any matching

In the same window formulation let disjoint $P,Z\subseteq A$
have $P\times Z$ entirely mutable suffix events. Assume that
a.e. $z\in Z$ has no incident window originals. Let $Q\subseteq B$
contain all the window-original neighbors of $P$ up to null
sets, and require $Z\times Q$ to be mutable suffix events.
Put
$$
 x_z=\int_P(p_{zi}-u)\,di,\qquad
 y_z=\int_Q(T_j-p_{zj})_+\,dj,\qquad
 T_j=\operatorname*{ess\,sup}_{i\in P:\ ij\text{ window original}}
                       r_{ij}
$$
with empty supremum $u$. Then global attainment requires, for
**every** measurable $D\subseteq Z$,
$$
     \int_D(y_z-x_z)\,dz\ \ge\ \frac13\left(\int_D x_z\,dz\right)^2.
$$
Indeed the $P\times D$ floor is $u$ and lowering those prices to
$u$ can require only the indicated raises on $D\times Q$, since
the window originals involved are incident at $P$. Apply (10).
Hence $y_z\ge x_z$ a.e., and
$$
            \int_{\{z:y_z\le (1+\epsilon)x_z\}}x_z\,dz
                       \le 3\epsilon\qquad(\epsilon\ge0).
$$
In particular a positive mass of balanced fibers with
$x_z=y_z>0$ excludes global attainment. The trial above has
this obstruction with $Z=R$. In general the test needs actual
mutable contacts, and zero-degree status concerns the specified
window alone.

## Boundaries

Keep the [R8 sparse counterexample](../round-8/DOUBLE8_EXAMPLE.md).
Neither matching saturation nor stationarity supplies the hypotheses
of the fiber test at arbitrary fixed prefixes. A late coloring does
not extend automatically to earlier deadlines. The remaining gap
is to force a violating band or density from the surviving candidate
profiles, or to give a strong independent matching lower bound
without using their paid volume as a proxy for the score.
