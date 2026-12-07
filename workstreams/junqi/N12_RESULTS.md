# Unrestricted 12-vertex result and reproduction record

**Exact optimum over every field: 520.** Every maximizer visits $K_{5,7}$ after 35 insertions. Avoiding that state gives exact optimum 519. The seven formerly open layers contain 946 connected triangle-free isomorphism classes. Both field-independent searches excluded even a tie for each of those classes. [Proof and general pruning lemmas](UNRESTRICTED_N12.md) · [Attaining edge order and Betti profile](n12/witness.json)

## Search ledger

The reported certificate uses a target of 519 throughout the seven layers. The quotient search accumulates certified terminal upper bounds and records the largest. The labeled search proves a budget by recursive inequalities. Its printed 519 is a proved ceiling, not an assertion of attainability at a given prefix. Generated children include those eliminated immediately by a stage or rank bound. Expanded counts are processing events, so a labeled state revisited under a tighter budget can contribute more than once.

| Prefix edges | Classes | Largest certified upper | Quotient expansions | Quotient children | Labeled expansions | Labeled children |
|---:|---:|---:|---:|---:|---:|---:|
| 28 | 553 | 519 | 17,294 | 280,192 | 224,223 | 7,137,542 |
| 29 | 229 | 519 | 21,059 | 308,573 | 391,837 | 12,133,125 |
| 30 | 96 | 519 | 15,119 | 201,465 | 697,015 | 20,548,188 |
| 31 | 41 | 519 | 7,726 | 94,883 | 1,142,554 | 31,930,017 |
| 32 | 17 | 519 | 3,151 | 36,841 | 548,505 | 14,986,090 |
| 33 | 7 | 519 | 1,384 | 15,222 | 528,809 | 13,892,889 |
| 34 | 3 | 519 | 478 | 4,813 | 625,428 | 15,646,953 |
| **Total** | **946** | **519** | **66,211** | **941,989** | **4,158,371** | **116,274,804** |

The graph6 column identifies a representative on vertices 0–11. The next columns give its edge count, smaller bipartition size (zero for nonbipartite), inclusive prefix upper bound, and the common ceiling. The remaining columns contain the quotient upper and replay counters. There are no unresolved cases. [Machine-readable class certificates](n12/certificates.csv) · [Unresolved-case ledger](n12/unresolved.csv) · [Full representative list](n12/prefixes.g6)

## Portable reproduction

From the repository root, with Python 3.10+ and a GCC- or Clang-compatible C++17 compiler on the path, run

~~~sh
python3 workstreams/junqi/verify_n12.py
~~~

The script compiles into a temporary directory. It regenerates the census by minimum-degree vertex augmentation, checks graph isomorphism, independently recomputes every prefix budget using integer partitions, and recomputes the stage envelope and boundary cases from the base branch. It checks the full witness by component counts, checks its barcode in characteristics 2 and 3, then replays all 946 exclusions using integer triangle-row pivots, labeled states and no isomorphism library. Neither rank certificate depends on choosing a field. [Verifier](verify_n12.py) · [Search source](search_n12.cpp) · [Stage envelope](n12/envelope.txt)

To replay one layer alone, for example the 34-edge cases, use

~~~sh
c++ -std=c++17 -O3 workstreams/junqi/search_n12.cpp -o /tmp/n12-labeled
/tmp/n12-labeled workstreams/junqi/n12/prefixes.g6 workstreams/junqi/n12/envelope.txt 34 34 519
~~~

The final argument is the requested ceiling. In the labeled build, a printed upper of $-1$ signals that the bound failed to certify that row; it cannot establish a counterexample. Every row in the recorded work has a successful certificate.

## Reproducing the optional isomorphism quotient

The second build uses nauty 2.8.9. The following shell commands regenerate the independent graph6 census, compare it byte for byte with the supplied file, and check the quotient search as well as the labeled one. Run from the repository root. [nauty distribution](https://pallini.di.uniroma1.it/) · [Pinned source archive](https://pallini.di.uniroma1.it/nauty2_8_9.tar.gz)

~~~sh
set -eu
n12_repo=$PWD
n12_build=$(mktemp -d)
curl -fsSL https://pallini.di.uniroma1.it/nauty2_8_9.tar.gz -o "$n12_build/source.tar.gz"
(cd "$n12_build" && echo 'c97ab42bf48796a86a598bce3e9269047ca2b32c14fc23e07208a244fe52c4ee  source.tar.gz' | sha256sum -c -)
tar -xzf "$n12_build/source.tar.gz" -C "$n12_build"
n12_nauty="$n12_build/nauty2_8_9"
(cd "$n12_nauty" && ./configure && make -j4 geng nauty.a)
"$n12_nauty/geng" -cqtl 12 28:34 "$n12_build/raw.g6"
LC_ALL=C sort "$n12_build/raw.g6" > "$n12_build/sorted.g6"
cmp "$n12_build/sorted.g6" "$n12_repo/workstreams/junqi/n12/prefixes.g6"
c++ -std=c++17 -O3 -DN12_NAUTY -I"$n12_nauty" \
  "$n12_repo/workstreams/junqi/search_n12.cpp" "$n12_nauty/nauty.a" -o "$n12_build/quotient"
python3 "$n12_repo/workstreams/junqi/verify_n12.py" --quotient-solver "$n12_build/quotient"
~~~

As a control, the same executables were also run on the three connected triangle-free classes at 35–36 edges with ceiling 519. The quotient upper bounds are 520 for $K_{5,7}$, 519 for $K_{6,6}-e$, and 519 for $K_{6,6}$. The labeled checker declines the false ceiling at $K_{5,7}$ and certifies 519 in both other cases. Attainment at 520 is established by the explicit witness. To repeat the control using the preceding build directories and the standalone labeled executable:

~~~sh
"$n12_nauty/geng" -cqtl 12 35:36 "$n12_build/outer.g6"
"$n12_build/quotient" "$n12_build/outer.g6" workstreams/junqi/n12/envelope.txt 35 36 519
/tmp/n12-labeled "$n12_build/outer.g6" workstreams/junqi/n12/envelope.txt 35 36 519
~~~

**Recorded combined replay** (Python 3.12.14, GCC 14.2.0).

~~~
Attainment: all 66 edge stages, total 520 over every field; 24 bars over GF(2), GF(3).
K(6,6) minus an edge: rooted types=544, inclusive suffix=173, exact total=519
Boundary layers: h<=27 at most 518; K(6,6)-e and K(6,6) at most 519.
Independent augmentation census: [(28, 553), (29, 229), (30, 96), (31, 41), (32, 17), (33, 7), (34, 3)]
labeled: 946 class certificates, 116274804 legal children inspected.
quotient: 946 class certificates, 941989 legal children inspected.
M_12 = 520 over every field. Unresolved prefix classes: 0.
~~~

The shared mathematical inputs are the normal-order reduction, the stage envelope, and the three boundary cases at 35–36 edges. The labeled search verifies the result without the quotient search's link-order bounds, twin reduction, or join terminal. The general component-capacity, join continuation, missing-cross-star, and normalization results have direct proofs. The finite exhaustion has not been formalized in Lean. [Previous boundary-case proof](BIPARTITE_RESULTS.md) · [All-fields argument](UNRESTRICTED_N12.md)
