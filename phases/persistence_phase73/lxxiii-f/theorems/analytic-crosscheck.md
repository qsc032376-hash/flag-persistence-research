# Growing twins: exact designated-original lifetime for every n ≥ 5

**Theorem.** Let k=n−4≥1, and let H have edges A=03, B=12, C=23 and Pᵢ=0i, Rᵢ=1i for 4≤i<n.
Put h=2k+3 and m=2k+3+binom(k,2). With prefix credit h(h+1)/2 and post-insertion live-original rewards, the optimum is

    Q(H) = (n−3)(n²+5)/3.

This is for this one connected family, not for arbitrary prefixes or homological persistence. No finite extrapolation or assumption that optimal hitting sets are nested is used.

## Rank accounting and a feasible order

For a fixed suffix, sort the originals in forward death order, breaking ties arbitrarily. Before the (j+1)st death,
let W be all originals not yet debited (so |W|=h−j). The actions unplayed just before the corresponding insertion must hit every triangle-witness mask of W, even for the later entries in a tie. Let τ(W) be the minimum size of such a hitting set and let S(W)=m−τ(W). The original being debited scores the number of preceding insertions, at most S(W). Thus the suffix score is at most the sum of S along this deletion chain. Write C₂(z)=z(z−1)/2.

Use as target scores per death, indexed by j=0,...,h−1:

    B₀=B₁=0, B₂=1;
    B_{2ℓ+1}=B_{2ℓ+2}=C₂(ℓ−1)+2ℓ  for 1≤ℓ≤k.

Insert 02,13, then process leaves in order: for each i insert 2i,3i and all edges from i to earlier leaves; insert 01 last. The first two insertions kill A,C and then B. The first insertion at leaf i kills both Pᵢ and Rᵢ, and no previous event has killed either. Hence the scores per death are exactly B. The total is
h(h+1)/2 + 1 + 2 binom(k,3) + 2k(k+1) = (n−3)(n²+5)/3.

## Cost by leaf types

Let z be the number of empty leaves in W, a,b the numbers retaining only P or only R, and s the number of retained special originals A,B,C. Then j=2z+a+b+3−s. While j increases by one, either a special edge is removed or the leaf types change, increasing z by at most one. In particular z is nondecreasing.

Use x=02, y=13, w=01, pᵢ=2i, qᵢ=3i, with true meaning unplayed.
Every leaf pair with at least one nonempty endpoint must be unplayed. Beyond these pairs, the exact requirements are

- A: x, (y or w), and all qᵢ.
- B: y, (x or w), and all pᵢ.
- C: x,y and each (pᵢ or qᵢ).
- Pᵢ: w,qᵢ and (x or pᵢ).
- Rᵢ: w,pᵢ and (y or qᵢ).

These follow by checking all possible third vertices; the only unconstrained leaf pairs are among the z empty leaves.

If z=k, only one, two or three specials remain. In the first two cases a single live original requires k+2 disjoint masks hit, so S≤m−k−2=B_j. With three specials, x,y and all pᵢ,qᵢ are mandatory, so S≤m−2k−2=B_j.

Otherwise w is mandatory, and there are three cases:

1. If s=0, both actions at each empty leaf are free. For P-only leaves one may save all a actions pᵢ by paying x or save x by paying all those pᵢ, giving max(1,a) free actions; likewise for b. Thus
   S=C₂(z)+2z+max(1,a)+max(1,b)=C₂(z)+j−1−1[a>0]−1[b>0].
2. If A and B are retained, all non-leaf-pair actions are mandatory and S=C₂(z).
3. In the remaining cases s>0. With A but not B, all qᵢ and x are forced, leaving at most z+a free pᵢ and at most one free y if C is absent. This gives S≤C₂(z)+j−z−1. The B case is symmetric. With C alone the free count is at most C₂(z)+z+a+b=C₂(z)+j−z−2, so the same bound holds.

## Which ranks can improve?

At j≤2 the above bounds give S≤B_j. For j=2ℓ+1 or 2ℓ+2, ℓ≥1:

- In case 1, z≤ℓ−1. At even j there is at least one singleton leaf since a+b is odd. Substitution gives S≤B_j.
- In case 2, z≤ℓ+1 and C₂(ℓ+1)=B_j−1.
- In case 3, z≤ℓ, since at least one special is absent. The upper bound C₂(z)+j−z−1 is convex in z. At z=ℓ it is at most B_j (one below for odd j). At z=0 it is j−1, at most B_j except for j=4,6. At these exceptions, the value at z=1 and also at z=ℓ is ≤B_j, so a gain is possible only if z=0 and s>0, and its size is at most one.

## Compensation along a chain

If j=6 gains, z₆=0 and s₆>0, so 2k−3≥k+1 and k≥4. At j=7, z≤1, hence S≤6<B₇=7 by the three cases. At j=9, z≤3<k. If s=0 then z≤2 because one of the three removals was special. In case 1 this gives S≤9; case 2 gives S≤3; in case 3, C₂(z)−z≤0 on 0≤z≤3 so S≤8. All are ≤B₉−1=10. These two deficits cover both possible gains.

Otherwise the only possible gain is j=4. If it occurs, z₄=0,s₄>0, so k≥2. At j=5, z≤1. If z=1, a special could not have been removed, and cases 2 and 3 give S≤3. If z=0 and s=0, case 1 gives S≤3 because a+b=2. Thus either j=5 loses at least one relative to B₅=4, or z₅=0,s₅>0. In the latter case k≥3, so j=7 exists and z≤2<k. If s=0 there, z≤1 because a special was removed. Case 1 then gives S≤6; cases 2 and 3 with z≤2 also give S≤6<B₇. This compensates the only gain.

Therefore the entire chain scores at most the target total, attained by the explicit order. This argument covers k=1,2,3 without separate enumeration. ∎
