# The structural boundary hidden by the scalar pivot relaxation

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Working HEAD: cb9b5c04a915960e5651c2cbc4d858720f60bedc.
This continues S's relaxation obstruction with additional structural
information. No new residual exclusion is claimed.

## Theorem T: exact motif interface (PROVED)

Let H be a finite simple triangle-free graph, with uniform vertex mass,
or a finite triangle-free template with nonnegative weights summing to
one. Discard zero-weight vertices when discussing its support. Use
unordered edge mass h, normalized degree f, adjacency operator K,
i=h-Kf, and R=E[i(h-i)] as in Theorem N.

Define t4 as the probability that four independent vertex samples
(v,x,y,z) induce exactly the edges vx,xy,yz. Define t22 similarly
for exactly vx,yz. These are labeled induced densities, NOT divided
by automorphism counts. In a template the samples may have repeated
labels, but none can contribute to these two induced patterns.
Then, exactly,

    E(if) = t4 + t22/2,
    (t4+t22/2)^2 <= h R.                              (T1)

For h>0 and C=833/200, lambda=(2C+1)/(4C), A=1/2+2C lambda^2,
the penalty in comparison (9) consequently satisfies

    P_J >= A (t4+t22/2)^2/h.                          (T2)

The graph has R=0 if and only if its positive-weight support is a
single complete bipartite graph plus isolates, allowing the empty
graph. This is a finite support classification, not a quantitative
stability theorem for arbitrary graphons.

### Proof

Since N(v) is independent, i(v) is the unordered mass of edges yz
with both endpoints outside N(v). Thus 2E(if) counts ordered tuples
with edges vx,yz and nonedges vy,vz. Triangle-freeness permits at
most one of xy,xz. If neither is present the induced graph is 2K2;
if exactly one is present it is P4. Swapping y,z interchanges the two
path cases and preserves product measure. Hence 2E(if)=t22+2t4.
No diagonal correction is omitted: any repeated label in these tuples
contradicts one of the required edges or nonedges.

For completeness the operator estimate is self-contained. The cut
interpretation gives 0<=i<=h. Hence 0<=Ki<=hf and, by symmetry of K,
E(f Ki)=E(i Kf)=R. Cauchy on the probability space gives

    (E if)^2=(E Ki)^2<=E[(Ki)^2]<=h E(f Ki)=hR.

This proves T1; T2 follows from P_J=AR+2C E[(Y-lambda X)^2].
It is the structural reading of an existing operator inequality,
not a new stronger operator norm bound.

If R=0, T1 forces both induced patterns absent in positive-weight
support. Two distinct components containing edges would induce 2K2,
so at most one component contains edges. That component is bipartite:
otherwise a shortest odd cycle is chordless, has length at least five
by triangle-freeness, and four consecutive vertices induce P4. Within
a connected bipartite component, a missing pair across its bipartition
has a shortest path of length at least three; the first four vertices
induce P4. Therefore the component is complete bipartite. Conversely,
in a complete biclique plus isolates, i=0 on the biclique and i=h on
isolates, so R=0. The empty graph has all quantities zero.

## Closed-cell and team interfaces

If a cell certifies h<=hu with hu>0, t4>=a>=0 and t22>=b>=0,
then P_J>=A(a+b/2)^2/hu on the whole cell. Take the maximum with
N/R's alternative bounds on P_J; do not add bounds on the same term.
Insert the result into the COMPLETE comparison (9), including the
split loss, negative linear sigma term, quadratic term, imbalance
credit and finite error h/(2n^2). Only a positive final lower bound
eta proves q<=B_*-eta+h/(2n^2). The motif inequality alone supplies
no score gap. At h=0 use P_J>=0 without division.

* Junqi: reviewed moments/README.md at
  306a1405df5cddce43242954eb6a9088c5011d6f via git show. T identifies
  the precise additional four-vertex data that can constrain R in
  (9). The zero-R face is exactly the already studied biclique-isolate
  family in finite support. A quantitative neighborhood of that family
  requires a separate theorem; its exclusion cannot be inferred from
  absence of an exact equality case.
* Sicheng: reviewed HIGH.md at
  994566d1b464eaa609271013f488902e7e8933c7 via git show. This is an
  alternative pivot score test. Combine its score upper with paired
  endpoint score uppers by minimum, never by adding the debits.
* Youyang: reviewed BETTI_LOCAL_ENTRY.md at
  8062abac0d911696285a2959bd60bb2aff13e2d5 via git show. No new
  general entry theorem follows; Betti use still requires the full
  free graph and the transfer theorem, not a chosen initial prefix.

## Verification, dependencies and remaining gap

Run from the repository root:

    python -BS workstreams/junrui/v2/c65d0014fec2134c8070/motif_boundary.py

The actual output is saved in motif_boundary.log. This independently
counts both induced patterns, pivot internal edges and the recognized
complete-biclique support over all labeled triangle-free graphs with
2 through 6 vertices. Integer identities and Fraction comparisons
are exact. The weighted assertion is proved above, not inferred from
these unweighted tests. No Lean verification is claimed.

Read previous-folder FINITE_SNAPSHOT.md and finite_snapshot.log,
current N/R/S proofs and S's log, successful pinned production.log,
verify_interface.py and interface.log. Successful production evidence
was preserved; the production executable was not rerun.

Theorem T needs only elementary graph counting. Its score interpretation
is CONDITIONAL on Junqi's comparison (9). Full annular separation is
OPEN: no uniform positive motif floor, quantitative edit-to-family
estimate, or cover with positive final score margins has been proved.
This result supplies an exact boundary classification and a usable
structural certificate; it does not improve the current sigma cutoff.
Next seek a quantitative version outside the already excluded family
neighborhoods, or combine motif constraints with independent chronology
tests. The scalar barrier S remains valid. No conjecture counterexample,
global equality, node closure, ledger change or publication is claimed.
