# Tests that cannot be promoted to universal reductions

## A vertex order need not dominate a given prefix's optimum

Let $W$ be the disjoint union of four complete balanced bicliques,
all eight color classes having mass $1/8$. Its degree is $1/8$ and
$h=1/16$. For any uniform vertex rank $s$ on any pullback, the tail
mass in [the ranked functional](ZERO_DEFECT.md) satisfies
$L(t)\le h(1-t)$ by integrating the full degree over the tail.
Moreover $dZ(t)\le t\,dt$ since all pairs, including originals, have
cumulative maximum-rank mass $t^2/2$. Thus every such order satisfies
$$
 Q_{\rm v}\le h^2/2+h/6=19/1536.
$$
On the other hand align the colors of the components and fill all
remaining crossing pairs first. All designated originals survive until
that whole block has been filled. Even dropping all further credit gives
$$
 V_W\ge h^2/2+h(1/4-h)=7/512>19/1536.
$$
These block orders are realizable on multiples of eight. The strict
difference is $1/768$. This disproves both a universal ranking
replacement and the implication that every *fixed-prefix* optimum
admits the vertex horizons of (15). It says nothing adverse about
global maximizers since these scores are small. Those crossing fills
are free insertions and are not added to the designation.

## Other scope checks

* An optimal complete biclique admits the ranked construction, has
  zero structural deficit and cannot satisfy a strict exclusion gate.
  The balanced one can saturate its own split envelope without reaching
  $B_*$. These control the signs in the split and deletion inequalities.
* The [bilateral stress case](FOCUS2_CLOSURE.md) is a counterexample
  to coverage by the listed structural predicates, with no claim
  that its optimized score reaches the benchmark.
* Full row contacts can kill the same core original as another label.
  [M25](FULL_ROWS.md) prices disjoint event roles. The
  [shared-slot example](../round-4/SHARED_WITNESS_DUAL.md) prevents
  treating multiple witnesses as multiple separate deaths.
* Birth ties on incident pairs can have positive probability, for
  instance under maximum endpoint rank. Atomlessness for an independent
  event does not remove these ties. See [the diagonal proof](PAIR_BOUND.md).
* An equal pentagon blow-up has positive defect but every nonedge
  has common neighbors. The obstruction test for missing crossing
  pairs alone therefore cannot settle the nonbipartite case.
* [The free graph and the initial segment](../../BETTI_BRIDGE.md)
  can be far apart. A lifetime inequality on one designation gives
  no automatic upper on the corresponding actual Betti continuation.
