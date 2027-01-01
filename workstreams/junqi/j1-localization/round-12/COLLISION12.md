# H59 control. Exact triggering pairs can concentrate on a negligible diagonal

This is a counterexample to a **price-level** transport assertion.
It satisfies exact neutral color balance, both witness conditions
and optimality on the indicated price family. It is far from a
globally attaining history. The distinction matters for applying
[the polynomial bound](DIAGONALS12.md).

## A family with a unique midpoint

Take a nonempty set $S_0$ of $M$ residues modulo an odd $N$ such
that $s+t=2d$ for $s,t,d\in S_0$ implies $s=t=d$.
Use four equal vertex parts $K,I,J,L$ on independent copies of
the product of uniform residues and a uniform coordinate in
$[0,1]$. Denote residue differences by subtraction of the
lower-case labels and auxiliary coordinates by $z_i,z_\ell$.
The cut is $K\cup I$ against $J\cup L$. Take as originals just
$$
   ij:\ j-i\in S_0,\qquad k\ell:\ \ell-k\in S_0 .
$$
The prefix is proper. Put $b=M/(16N)$, $h=2b$. Give originals
the ranks $h z_i$ and $h z_\ell$, respectively. Both types
have mass $b$ and their sum has the required uniform rank law.

Use the full rank window. The only mutable event sets are
$$
 E_1=\{ki:i-k\in S_0\},\quad E_2=\{j\ell:j-\ell\in S_0\},
 \quad F=\{kj:j-k\in 2S_0\}.
$$
Here $2S_0=\{2s:s\in S_0\}$ uses dilation modulo $N$. All have mass $b$. Set prices on the first two to $h z_i,h z_\ell$
and on $F$ to zero. Freeze every other event at $h$.
This is feasible. For an original $ij$ through $k$, either
$ki$ costs at least the rank or $kj$ is frozen high. Through
$\ell$, $i\ell$ is high. Through another $I$ or $J$ vertex
there is a high within-part leg. The other original type has
the symmetric verification.

Lower the two internal sets to zero and raise $F$ to $h$.
For each $kj\in F$ the common midpoint $k+d$ is the only possible
residue of either triggering $i$ or triggering $\ell$, since
$j-k=2d$. Each has the full auxiliary coordinate range.
Thus every slot on $F$ is requested by both colors and
the raises are minimal. All other constraints remain true.
The savings are $m=n=bh/2$, so $x=bh=|Y|$ and the loss is zero.

Even arbitrary measurable changes on those three event sets at
these ranks cannot reduce total price. For fixed $k,j$ on $F$
at trial contact price $q$, the entire midpoint class of
$I$ obeys $\max(p_{ki},q)\ge h z_i$ a.e. Its mean saving relative
to $h z_i$ is at most $\int_0^{q/h} h z\,dz=q^2/(2h)$.
For fixed $k$, admissible $j$ residue classes correspond
bijectively to its $i$ classes in $E_1$, with equal measures.
Integrate, including the $j$ auxiliary coordinate, to bound the
first saving by $\int_F q^2/(2h)$. Holding $j$ fixed instead
gives the other bound. Together these are at most $\int_F q$.
This proves restricted optimality on the entire mutable family.

## Exact pairs versus the enlarged relation

If one insists on using **both** actual triggering witnesses from
the same request, the opposite diagonal $i\ell$ must join equal
residues. Its entire price capacity, even allowing arbitrary
retiming in the window, is at most
$$
                     h/(16N)=x/M.
$$
The same bound holds if roles are shared. Positive common
request mass and neutral optimality within the family therefore
do not imply a constant fraction of transport along the exact
triggering pairs.

In fact this restricted transport can be smaller than any fixed
positive power of $x$. For integer $d\ge2$ put $D=2^d$,
$N=(2D)^d+1$. Take base-$2D$ strings of length $d$ with digits
in $[0,D-1]$ and one fixed squared Euclidean norm, choosing the
most frequent norm. There are at most $dD^2$ possible norms so
$M\ge D^d/(dD^2)$. Sums of two strings have no carries or modular
wrap. A midpoint of two points on the same sphere has that same
norm only if both points coincide, as required. Thus
$x=(M/N)^2/128$ has $\log(1/x)=O(d+\log d)$ whereas
$\log M$ grows quadratically in $d$. This proves the assertion.

The enlargement in H59 is substantive. On the same family take
$t\in(0,h/4)$ on $F$, choose $i$ uniformly in its midpoint class
with $z_i\in(1/2,3/4)$, and choose $\ell$ uniformly among **all**
$M$ neighbor classes of $k$ with $z_\ell\in(3/4,1)$.
Take $s$ uniformly between $t+h/16$ and $t+h/8$.
These choices satisfy the directed relation at $\delta=h/8$.
Use one sixteenth of first-slot mass. To check capacity, a
specified output residue pair $(i,\ell)$ has at most $M$ input
residue pairs. Indeed $k=i-d$ and $j=i+d$ for some $d\in S_0$.
Each input gives probability $1/M$ to the output column residue
if admissible. Thus the residue density is at most one before
thinning. Restriction of the two output auxiliary coordinates
costs a factor 16. The time convolution has density at most one
against rank Lebesgue measure starting with the restricted
Lebesgue first times. The two slot supports $F$ and $I L$ are
disjoint, so the joint marginal budget holds. We obtain mass
$x/64$ independent of $M$ as a fraction of $x$.

The original rank trial can have price atoms, and its frozen
prices are imposed by the test. It does not refute any necessary
condition at unrestricted attainment. In particular the
[H55 component test](../round-11/NEUTRAL11.md) would also
notice that all raises occur on just one of the two orientations
between the original components. [Finite controls](diagonal12.py)
verify the residue incidences separately from this atomless proof.
