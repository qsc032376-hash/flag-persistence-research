# Round V · Principal statements

All masses are in a probability space, with unordered edge measure.
The original graphon is triangle-free. Write $q$ for a chronological
designated score, $V_W$ for its optimized envelope with fixed limiting
prefix and $C$ for the unrestricted supremum. Use
$.04372729422144104836<B_*<.04372729422144104837$.

## 1. A sharp theorem on vertex rankings

[H28 §§5–7](ZERO_DEFECT.md) proves for **every** such graphon and
uniform vertex rank $u_x$ on any coupled extension,
$$
 Q_{\rm v}=\frac{h^2}2+
 \frac14\int W_{ij}(1-W_{xy})
 1_{\{\max(u_x,u_y)<\min(u_i,u_j)\}}\,di\,dj\,dx\,dy
 \le B_*-\frac{D_*^2}{125000}.
$$
Equality in the unpenalized bound forces the optimal complete
biclique and the benchmark is attained. The proof includes a
stronger piecewise penalty. It first optimizes a compact *restricted*
problem. The vertex first variation, joint installed and tail mass
bounds, and a 332-leaf root envelope exclude low degrees there.
A terminal-core argument gives bipartiteness, then completing the
holes on the same ranking yields the result. Quantitative peeling
gives the penalty for nonextremal inputs. This applies to any history
whose original deaths precede both endpoint horizons and whose suffix
births follow both horizons, allowing equality. The
[four-component counterexample](COUNTEREXAMPLES.md) prevents an
unconditional substitution of this functional for $V_W$.

## 2. Necessary chronology of an unrestricted maximizer

In an attaining deterministic presentation the suffix survival curve
is continuous and strictly decreasing. By [H28 §§1–4](ZERO_DEFECT.md),
cumulative original deaths satisfy
$d(z)\ge 8Cz/(1-8C)>.538031726673z$ for every positive suffix mass
$z$. Every suffix birth equals the essential latest obstructing
death in (8). The [exact two-point bound](PAIR_BOUND.md) incorporates
half of the conditional same-vertex ties on its diagonal. If the
prefix has positive defect, the excess from earlier contacts over
the loss in the induced tail must meet the explicit penalty in (17).
An inequality proving this impossible is missing. At $h\ge .24007$,
[H28 §8](ZERO_DEFECT.md) forces bipartiteness if the premature
mass and the gains there satisfy $.34R+j(x)\le .009$ almost
everywhere. This test alone does not exclude incomplete bipartite
maximizers.

## 3. Strict all-order bounds

* [H24](EXTREME_LOW_ROW.md) bounds the specified extreme-row
  construction by .04364924484510649185, and an unrestricted
  triangle-free cut neighborhood of radius $2\cdot10^{-9}$ around
  the regular family by .043711. The complete $t,d$ range in the
  assignment is included. The orientation and additional controls
  for .70 relative omissions are explicit in profile Z.
* [H27 A–C](MULTIROOT_ATTACHMENT.md) prices a population of up to
  .047 exterior mass, allowing arbitrary triangle-free external
  originals in A and C. Each bound has its own degree restrictions.
  B gives an independent proof for the extreme rows.
* [E6 global row 5](ROW5_ALL.md) has ceiling .043726918193
  on the entire canonical cell. The proof uses an independent-set
  third moment and a reweighted **density-dependent** comparison.
  Its [leaf reader](verify_row5.py) is separate from the generator.
* [Focus subregions](FOCUS2_CLOSURE.md) include low degree bands,
  bilateral high omissions, nonpivot proper colorings and a mixed
  nonbipartite example. A whole Focus row is not established.

## 4. Exclusions from global attainment

[H25](UNIFORM_DELETION.md) gives an exact sign criterion for its
optimized polynomial deletion bound. One consequence excludes
all prefixes admitting a retained normalized smaller side at least
.45, both omission caps at most .10, and deletion at most .015.
The endpoint .047 is possible under the stronger split condition
.49. [Independent pricing](INDEPENDENT_PRICING.md) proves that
no maximizer has an independent set of mass at least $5/8$.
Combining it with weighted Mantel and the two-moment restriction
excludes 13 complete E6 IDs from global attainment, including ID 5.
These statements alone do not identify $C$.
