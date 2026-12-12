# Exact certificates and replay

Use Python 3.10 or later, a C++20 compiler, and for the formal replay the Lean 4.24.0 distribution without external packages. Run the following in this directory. The two catalogue generators check the stored JSON by default. Each finite generator compiles its executable into a temporary directory. The independent implementation recomputes finite optima and reclassifies all marked completions. The analytical proof of the universal modulus quantifies over arbitrarily small defect; its scope comes from the proofs, not from enumerating the finite samples.

~~~sh
python3 -B verify_trimmed_clock.py
python3 -B verify_root_receipts.py
python3 -B verify_sharp_modulus.py
python3 -B verify_two_class.py
python3 -B verify_oriented_bonds.py
python3 -B verify_alarm_repair.py
python3 -B verify_isolated.py
python3 -B verify_edit_rounding.py
python3 -B attachment_search.py
python3 -B attachment_atlas.py
python3 -B verify_attachment.py
lean -DwarningAsError=true -o /tmp/LowDegreeAttachmentAlgebra.olean LowDegreeAttachmentAlgebra.lean
~~~

| Verified item | Evidence and scope |
|---|---|
| Ordinary clock numerical budgets | Exact rational outer endpoints certify the support slack, both middle and late fill bills, and the positive fill reserve $1/250$. The parameter branches and the zero-radius cases are justified in the analytical proof. [Code](verify_trimmed_clock.py) · [Output](trimmed_clock_replay.log) |
| Direct rooted receipt regression | Exact labeled contact states and rational weighted snapshots exercise the witness rectangles and case branches. [Scope and methodology](RECEIPT_AUDIT.md) · [Independent checks](verify_root_receipts.py) · [Output](root_receipt_replay.log) |
| Sharp limiting coefficient | The verifier propagates the certified curvature interval by integer cross multiplication and checks 44,528 integer target/class-size combinations for the matching family. [Code](verify_sharp_modulus.py) · [Output](sharp_modulus_replay.log) |
| Band coefficient | The positive radical determining the first clock height is enclosed by rational operations and integer square roots. The rank at which the surviving mass vanishes is verified inside the initial plateau. [Code](verify_two_class.py) · [Output](two_class_replay.log) |
| Extra directed-bond estimates | Exact rational receipts include 487,188 finite checks. [Code](verify_oriented_bonds.py) · [Output](oriented_bond_replay.log) |
| Full and partial delayed repairs | The checker tests survivor inclusion on 147,456 finite suffix subsets in its three displayed instances, plus 64 full schedules. [Code](verify_alarm_repair.py) · [JSON output](alarm_repair_checks.json) |
| Isolated-root synchronization | Full-graph and single-root calculations agree on 102 labeled cases. [Code](verify_isolated.py) · [Output](isolated_replay.log) |
| Prescribed edit under blow-up | All simple graphs through five vertices, all half-integral assignments and every feasible target mass. The general real-valued statement has an endpoint-rounding proof. [Code](verify_edit_rounding.py) · [Output](edit_rounding_replay.log) |
| Finite attachment orders and counterexamples | 726 structured attachment records, plus all 5,116 marked completions in the atlas. Independent optimal scores on 209 graph isomorphism classes. [Generated witnesses](attachment_certificates.json) · [Atlas](attachment_atlas_certificates.json) · [Independent replay](verify_attachment.py) · [Output](attachment_independent.log) |
| Scalar formalization | Twelve theorems compiled with warnings as errors. The actual version, command and axiom printouts are recorded. No graphon, scheduling or unrestricted graph theorem is presented as kernel-verified. [Source](LowDegreeAttachmentAlgebra.lean) · [Output](lean_replay.log) |

The full finite program compares precise order projections, deferred suffix insertions and reoptimized orders; their differences have different signs. Details and reproducible examples appear in the [counterexample catalogue](COUNTEREXAMPLES.md). Decimal displays in the manuscripts refer to outward enclosures or explicitly indicated approximations. The irrational side proportion and curvature use the pinned rational certificates. [Curvature verifier](../exceptional-vertex-rigidity/verify_constants.py) · [Curvature output](../exceptional-vertex-rigidity/verify_constants.log)

The global interval is inherited unchanged from PR #8. No new global numerical search is used in the local theorem.
