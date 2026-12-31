# M13 · Fractional pricing of projections to pairs of roots

Take one triangle-free designated prefix $H$, one core $C$ with fixed
induced order, and its complement $E$ of $k\ge2$ labels. Use the post-step
count, sets $K_t$ and common prefix convention in [M12](TWO_ROOT_RECURSION.md).
As in Round III, $n^4 J$ counts successes on comparisons with at least one
outside label and $n^4 L$ counts lost core-only successes relative to
restriction. All inputs below can be specified before choosing an
interleaving.

## Pair bound

For every $S\in[E]^2$ set $w_{\{z\}}=1/(k-1)$ for $z\in S$ and
$w_S=1$. Assign prices and signed transfers satisfying
$$
 \lambda_{S,tg}\ge0,\qquad \sum_S\lambda_{S,tg}\le1
       \quad(g\in K_t), \qquad
 \sum_{S\ni z} h_{S,tzi}=0\quad (z\in E,\ i\in C).
$$
Let $M_S$ be the M12 maximum on $C\cup S$ with these weights and
prices and with signed term $h_{S,tzi}$ exactly when installing $zi$
at core clock $t$. Let $U_{\ge3}$ bound the number of successes on
comparisons involving at least three distinct outside labels.
Then
$$
 \boxed{n^4(J-L)\le U_{\ge3}+\sum_{S\in[E]^2} M_S.}
$$
One universal choice of $U_{\ge3}$ sums [the static cap](FOUR_LABEL.md)
over four-sets containing at least three outside labels, and adds
one per triple entirely in $E$ containing an original. On a triple
the last edge kills all originals, so only the first edge tested at
the second step can contribute with precisely that triple as support.

**Proof.** Sort the original prefix once and restrict that same order
to every $C\cup S$. A success with outside support $\{z\}$ remains a
success in every one of its $k-1$ projections. A success with support
$S$ remains a success in its unique projection. Restriction preserves
the installed statuses at the comparison and can only remove witnesses.
A charged core slot in a projection has a witness in $S$, hence is
lost in the full history. Its total charge is at most one. In terms
of root prices one may give each projection's charge at that slot to
its least witnessing member, assigning zero if there is no witness.
The resulting root allocations satisfy $\sum_z\lambda_{zgt}\le1$ at
every slot. Only the fixed pair prices enter the maxima. No independently
reoptimized witness allocation is required. Every contact has the
same core clock in all projections containing its root, so its signed
terms sum to zero. Now maximize each path separately. This proves the
bound even when the maximizing paths are mutually incompatible.

More generally signed terms can enforce agreement of the marginals
on **each arc** of a single-root path. Delete the other root and
its incident insertions, retaining the clock, actual contacts and
moves of the first root together with all core moves. The arc indicators
for this restriction agree across projections on every real history.
Give them zero-sum coefficients over pairs containing that root,
payable only on transitions that survive restriction. This works
for arbitrary signs. In particular all these prices and transfers
admit an LP with one epigraph inequality per projected path, minimizing
the sum of epigraph bounds under the displayed capacity and balance
constraints. Any feasible dual prices give a certificate by weak
duality, without a claim that all compatible marginals glue to a full
order. With $k=2$, unit prices, zero transfers and $U_{\ge3}=0$ recover
the exact recursion.

## Strict gains, in finite count units

Here $ij$ denotes an unordered pair. L32 uses integer or rational
dynamic programming, with a separate rank calculation for the
attaining order.

1. **Single-root relaxation.** Take core order $03,01,12,13,23,02$,
   roots $4,5$ and originals $03,04,14,24$. With uniform loss prices
   $1/2,1/2$ the two single-root maxima are $11,3$. Assigning each
   slot entirely to root 4 gives $10,3$. The same upper bound on
   comparisons with two outside labels can be added in either case.
2. **Pair relaxation, sharp for this input.** Take core order
   $01,03,12,02,23,13$, roots $4,5,6$ and originals
   $01,03,14,24,34$. The only possible successes with three roots
   test $14,24,34$ at insertion $56$, so $U_{\ge3}=3$. The three
   projected maxima in the order $45,46,56$ for uniform prices
   $(1/3,1/3,1/3)$ on each slot are $(21,21,8)$. Prices
   $(1/2,1/2,0)$ give $(41/2,41/2,8)$. Both use zero signed transfers.
   This lowers the total from 53 to 52. The order
   $$
     01,03,14,24,34,15,16,25,26,35,36,56,12,45,46,02,23,13,04,05,06
   $$
   attains difference 52, proving the optimum for this core order.
3. **Collision.** L29 takes core $0,1,2$ and original $01$ only.
   Follow it by $03,13,04,14,02,12,23,24,34$. At core insertion
   $02$ the restricted original $01$ is alive but both $3,4$
   witness a triangle. There is one lost slot in total and two
   singleton claims. Full independent prices one would double it.

4. **Strict compatibility gain with no lost slots at all.** Take core
   order $01,12,02$ and originals $04,05,15,35$. The outside labels
   are $3,4,5$. No core edge is original, so no choice of ordinary
   loss prices can affect the maxima. Without transfers the three
   projected maxima for $34,35,45$ are $5,21/2,11$. At the insertion
   of $25$ with core clock exactly 3, add $-1$ in projection $35$
   and $+1$ in projection $45$. The new maxima are $5,19/2,11$,
   saving one count before adding the identical remainder bound.
   This gain comes solely from requiring this contact to occur at
   the same clock in both projections.

L32 also tests rejection of a negative price, an excess total and a
nonzero transfer balance. The strict examples concern projection
bounds at fixed finite orders. No positive asymptotic gap is inferred
from these examples.
