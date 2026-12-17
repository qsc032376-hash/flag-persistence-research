# Finite prescribed-size cuts and the chronology correction

Let G have n vertices and h original edges. Replace each vertex by an independent block of mass 1/n. Let C(S) count unordered edits from G to the spanning complete bipartite graph with sides S and its complement. For target smaller-side mass alpha, write n alpha=k+theta with 0<=theta<1. For 0<alpha<1 the fractional target edit of the blow-up is exactly

    n² s = theta(1-theta)
           + min over |S|=k, i outside S of [(1-theta) C(S)+theta C(S∪{i})].

To see this, let x_i be the fraction of type i on the designated side. The prescribed total cross area is fixed. The remaining edit objective, up to constants and the fixed scaling, is minus twice the original cross mass. Along a move increasing x_i and decreasing x_j by the same amount, the objective is concave (or affine for a nonedge). Move to a better endpoint repeatedly; a minimizer exists with at most one fractional type by compactness. Its inter-type edit is the displayed convex combination, and its own same-type missing cross area contributes theta(1-theta). When theta=0 this is exactly the integer cut. No separate O(1/n) error is needed if using this fractional distance directly.

Suppose now that G is a triangle-free designated prefix and n>=3. In the equal-block lift of any finite insertion order, each inter-type edge has a birth interval of length 1/n². Within each prefix interval play its whole block pair; the prefix is triangle-free so integration of its ramp rather than its post-insertion endpoint reduces the prefix score by exactly h/(2n^4). All intervals that do not kill an original contribute at least the finite post-insertion score. Put same-type pairs after the inter-type order.

During a suffix interval filling type pair i,j, use the rank max(x_i,x_j)^2, where the two endpoint coordinates are uniform on [0,1]. By relative time z the filled rectangle has area z and each endpoint projection has mass sqrt(z). An original killed by this event shares exactly one endpoint type with the event, and cannot die within this interval before its endpoint in that type is activated. All other inter-type triangle events are either already finished or not yet started; a same-type witness cannot occur earlier. Thus each newly killed original contributes at least the added relative duration

    integral from 0 to 1 of (1-sqrt(z)) dz = 1/3

compared with the finite endpoint score. By completion all h originals die when n>=3, so for the normalized continuum prefix score of this valid lift,

    Q(G, order)/n^4 <= q_lift + h/(6n^4).

Apply the local theorem at the exact fractional edit s, whenever s is within its radius. Taking the best finite suffix gives Q*(G)/n^4 <= B_*-0.1598167563 s²+h/(6n^4). This is a designated-prefix statement, not a direct finite-field Betti bound.
