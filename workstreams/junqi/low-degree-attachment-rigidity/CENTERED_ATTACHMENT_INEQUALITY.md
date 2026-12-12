# The centered attachment inequality for arbitrary triangle-free prefixes

**PROVED — ANALYTICAL.** Let $C$ be the canonical retained core of PR #8, or any induced positive-mass core. In whole-graph units its mass is $U=1-r$. Normalize each optimized score by the fourth power of the mass of its own graph. Set $G=B_*-q(C)$ and $Z=q(H)-U^4q(C)-4B_*rU^3$. For the universal radius in (U) and $0<D_*(H)\le D_0$,
$$
 Z\le U^4G+B_*(6r^2-8r^3+3r^4)-D_*(H)^2/100.                 \tag{O}
$$
For finite graphs under (UF) add $3/n$. Neither $G$ nor the density of internal original edges needs an assumed sign in this statement. The proof of the quantitative bound is the [trimmed ordinary receipt](UNIFORM_TRIMMED_CLOCK.md) and the [uniform local theorem](UNRESTRICTED_LOCAL_RIGIDITY.md). They compare actual joint schedules, using a possibly enlarged core in the proof. Applying their final bound to the given $H$ and subtracting its canonical core baseline gives (O) for the *original specified* $C$. The identity alone would leave the sign undetermined.

## Exact bookkeeping at four distinct endpoints

For an ordered original $e$ and insertion $f$ on four distinct labels give one credit if $e$ is present and is still in no triangle immediately after $f$. Equivalently the birth of $f$ belongs to the credited lifetime of $e$, with the actual post-event death convention. This includes prefix credits. Denote ordinary vertices by $C$ and the rest by $E$. All witnesses, including vertices outside these four endpoints, must still be tested.

| Number of exceptional labels | Original and insertion types that can earn, in this order |
|---|---|
| 0 | $CC,CC$ |
| 1 | $CC,CE$ and $CE,CC$ |
| 2 | $CC,EE$ and $EE,CC$ and $CE,CE$ |
| 3 | $CE,EE$ and $EE,CE$ |
| 4 | $EE,EE$ |

Use ordinary-core units, $t=r/U$, and let $P_j$ be the ordered credit integral on the indicated endpoints with exceptional vertices sampled conditionally in unit mass. The incidence multiplicities are the expansions of the two unordered pair measures; in particular an unordered pair of exceptional vertices has mass $1/2$ before applying the type factor. Then $q(H;\pi)=U^4\sum_{j=0}^4 t^j P_j$ in the limiting order. At finite $n$ omit repeated endpoint labels first and restore their exact credits separately. Their total has normalized magnitude at most $2/n$. The terms with three and four exceptional labels are bounded by constants times $t^3,t^4$ in core units; the two-label term has a signed second-order comparison.

Let $P_0^{\rm proj}$ be the credit in the induced ordinary chronology when deaths are recomputed in the ordinary graph. Then
$$
 q(C)-P_0=[q(C)-P_0^{\rm proj}]+[P_0^{\rm proj}-P_0].
$$
The first nonnegative term is the regret of the induced order. The second counts ordinary original/insertion pairs whose original died by an additional exceptional witness. An earliest witness may be selected for each original death; a credited pair lost in this way is counted once regardless of how many triangles it acquired. Analogously, in the $CE,CC$ terms a living ordinary neighbor of the root forces an entire currently missing ordinary rectangle against its contacted opposite neighbors. Those two signed budgets appear explicitly in (2) and (6) of the trimmed estimate. In the $EE,CC$ term an internal exceptional original surviving a positive ordinary internal time needs *disjoint present contact sets*. On the partial maximizing face both ends already contacted all of the smaller side. This term vanishes in the leading two-root count. None of these deductions replace the event times by independent opportunities for each endpoint. [Finite signed demotion](INTERNAL_EXCEPTIONAL_ORIGINALS.md) · [Explicit simultaneous repair](MULTI_ROOT_CHARGING.md)

In the proof's enlarged core, $R=F(a)-D^2/2-P_0$ separately retains the crossed-hole prefix/fill loss $D^2/2$, positive priority inversions, a share of the other inversions, and a positive share of each delayed fill's time. It dominates the contact obstruction for *each typical root* with unit weight. One uses an average over the conditional root law and pays $R$ once in the score. As a result, on competitive partial-root families the three leading subtractions combine as $D^2/2+t mD+t^2m^2/2$, where $m$ is the smaller side's mean missing mass per root. The split loss $B_*-F(a/(1+t))$ is separate. These are signed terms in actual edge mass. They establish (O) even when a simple deletion of exceptional-to-core originals costs more than the entire required gap.
