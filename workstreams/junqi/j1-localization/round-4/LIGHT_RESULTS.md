# L21–L40 · Individual checks

See [the 20 records](LIGHT_LEDGER.csv). Replay with **python3 -BS light_replay.py**.
The main replay also recomputes the signed grid and cover ledgers.

* L21, L22. [The core calculation](FIVE_CLASS_CORE_BUDGET.md) and
  [profile log](light_checks/profile.log) check the five masses, full
  degrees and three rational cyclic stripe capacities.
* L23. For any target side $S$ of mass $\alpha_*$ the crossing is at
  most $\int_S f$. The top degrees are $A_0$ followed by $U$, with
  $.01<\alpha_*<.448$. Taking all of $A_0$ and the appropriate mass
  of $U$ attains this degree sum, since those rows are independent.
  Thus actual prescribed edit is
  $h+\alpha_*(1-\alpha_*)-2[.0053+(\alpha_*-.01)2836/5475]$,
  in $[.0371657391013056,.0371657391013057]$. This handles ties,
  fractional target cuts and all band geometries.
* L24. [The scalar code](light_checks/profile.py) bounds $R$ in
  $[.0007923501211517,.0007923501211518]$, $V$ in
  $[.0018971918160572,.0018971918160573]$, $A_f$ in
  $[.0079206267557046,.0079206267557047]$ and $\Delta$ in
  $[.0220167681839427,.0220167681839428]$ using the H22 definitions.
* L25, L26. The same code checks the retained fourth power, split
  series ceilings, $187/225$ and both conditional profiles.
* L27, L28. [Pair replay](light_checks/pairs.log) compares 114
  single-root and 41 two-root optima with direct maxima. The
  single-root replay additionally imports the Round III recursion.
* L29, L30. [The collision](SHARED_WITNESS_DUAL.md) has two unit
  claims on one actual loss. Installing the root edge at rank 3
  permits 17 in the L30 example, compared with 16 for the five
  other suffix ranks. The separate original-root-edge case gives 17.
* L31. All 41 labelled triangle-free four-vertex patterns, 2880
  order/prefix cases and [70 five-class multisets](light_checks/four_labels.csv)
  are tested. [The joint order restriction](FOUR_LABEL.md) is analytical.
* L32. The pair relaxation improves from 53 to the attained 52.
  A separate agreement transfer improves $53/2$ to $51/2$.
  Price signs, unit capacities and zero-sum transfers are checked.
* L33–35. [Clock controls](light_checks/clocks.py) reject the
  decreasing and idle-switch examples, test moments under 32 nested
  subsets, detect two illegal hole creations, check 97440 labelled
  retreat inequalities and test the signed rounding rules.
* L36–38. [The variation replay](variation_verify.log) checks all
  15 coefficients, nullspace and perturbed singular cases and the
  optimizing biclique guard. [The proof](ROOT_STATIONARITY.md)
  covers the continuous inequalities.
* L39. The [Focus ledger](focus2_domains.csv) uses first matches
  with both orientations. M20 preserves exact positive lower faces
  and may retain overlapping closed boundaries. No E6 row count is
  subtracted for a second partition. The scripts check the input
  intervals, status counts, inclusion of surviving boxes, closed
  profile endpoints and upper signs. Completeness of continuous
  interpolation is proved in [M15](SEVEN_REGION_CLOCKS.md).
* L40. [The remaining lemma](J1_FRONTIER_ROUND4.md) is isolated
  with the reduction proof. Its truth remains open.
