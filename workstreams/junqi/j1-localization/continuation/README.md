# J1 follow-up · prescribed edit, exclusion and chronology

**J1 remains open.** The [ledger](LEDGER.md) accounts for all 29
items in the 15 December re-delivery, starting from PR 9 at
306a1405df5cddce43242954eb6a9088c5011d6f. No later node is opened
by this packet. Read [the annular cover](COVER.md) first for the
uniform statement, equality cases, two realizations in global row
61 and the precise missing lemma.

Use unordered mass $h$, degree $f$, $\sigma=h-\int f^2$, and $s$
equal to the actual minimum fractional edit at the optimal spanning
split. Scores count designated originals that remain outside triangles
after each insertion, in units of $n^4$. Each unconditional score
upper here holds for **every** chronological suffix. The H8 test
is conditional on the realized history. The [application to Betti
persistence](CONTACT.md) uses the full free graph.

## Review map

| Item | Result | Reproducible checks |
|---|---|---|
| H3 | [Closed cut ball](VOID.md) of radius .000028 about the specified fractional centers | [void](void.log) |
| H4 | [Density cutoff](DENSE.md) at .24925 with limiting loss .000012 | [dense](dense.log) |
| H5 | [Transport to current holes](TRANSPORT.md) retaining codegree errors | [transport](transport.log) |
| H6 | [Deletion by degree and orientation](STRATA.md) for $\sigma\le11s^2/50$ | [strata](strata.log) |
| H7 | [Entry](ENTRY.md) for $\sigma\le10^{-3412}$ using D, with a stronger inner estimate | [entry](entry.log) |
| H8 | [Sufficient contact test](CONTACT.md) and scope counterexample. No universal payment lemma | [adapt](adapt.log) |
| H9 | [Adjacent pivot repair](REPAIR.md) with linear cost $3R/Z$ | [repair](repair.log) |
| H10 | [Exact weighted merge](POOL.md) for positive rank-one step kernels. The three-class value lies in $[.04069973433710,.04069973433851]$ | [pool](pool.log) |
| H11 | [Every $s\ge.152176$](COVER.md), [degree tests](CAPS.md) covering three delayed examples, partial annular cover | [outer](outer.log), [caps](caps.log), [four](four.log), [mask](mask.log), [pentagon](pentagon.log) |

The [E6 ledger](../../e6-chain/ledger.csv) still has 52 open global
rows, and all three focused rows remain open. New subdomains do
not change those counts. Keep the exact $10^{-3704}$ gate.

## Reproduction

Use Python 3.10+ with assertions, a C++17 compiler named c++, and a
writable executable temporary directory. No numerical libraries,
network or optimization service are used. In the delivery ZIP, start
in an empty directory. With a repository checkout start in
workstreams/junqi and omit the first line.

~~~sh
unzip Junqi-J1-continuation.zip
cd j1-localization/continuation
python3 -BS replay.py > actual.log
diff -u replay.log actual.log
~~~

[Replay](replay.py) launches the 20 named checks as separate processes,
requires an exact match for every saved transcript and prints the
digests in [replay.log](replay.log). Some checks import earlier
Junqi proofs' arithmetic or compare older logs. This does not rerun
every older production job. In particular, the [old E6 chain
reproduction](../../e6-chain/README.md) is separate. To repeat the
**external** L13 comparison in a checkout containing the pinned
PR 19 commit, still in this directory, use

~~~sh
p=3a1bf194164d707774097ea82ca56331880c07ac:phases/persistence_phase76/junrui-j2
git show "$p/verify.py" | python3 -BS - > j2-actual.log
diff -u j2.log j2-actual.log
git show "$p/verification.log" | diff -u j2.log -
~~~

The arithmetic is reproducible. The analytical deductions, including
the applicability of a potential to all continuous histories, rely
on the linked mathematical proofs. No Lean acceptance or external
integrated review is claimed.
