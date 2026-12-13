# LXXVI-J1 — Midscale near-extremal structure

This checkpoint contains the three completed rounds of J1 analysis, not a proof of the full midscale classification. Scores are designated-original prefix lifetime scores. Distinguish direct, arbitrary-order bounds below the biclique benchmark B* from necessary conditions stated relative to the unrestricted supremum C*. This checkpoint does not establish C* = B*.

| Round | Results |
| --- | --- |
| [1. Midscale defect](round-1/README.md) | Sharp edit–moment envelope, internal-edge scale, and realizable degree/profile collisions. |
| [2. Near-extremal structure](round-2/README.md) | Arbitrary-order exclusion of a two-patch prefix, sharp local quadratic cone, and quantitative stability at two structural faces. |
| [3. Stronger score and time constraints](round-3/README.md) | Arbitrary-order exclusion of two Focus center prefixes, three-clock and support-cap parameter exclusions, sharp capped cubic loss, and global snapshot-restart constraints. |

Run `bash round-1/run_all.sh`, `bash round-2/run_all.sh`, and `bash round-3/run_all.sh` from this directory. The regular suites use Python 3, a C++17 compiler, and SymPy for the round 3 root-tail checker. See the round READMEs for the optional full integer-grid and Bernstein replays. The source notes identify earlier results used as inputs. J2–J4 are outside this checkpoint.
