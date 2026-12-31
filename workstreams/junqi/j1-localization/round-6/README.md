# LXXVI-J1 · Round VI

[Results](RESULTS.md) · [Theorems](MAIN_THEOREMS.md) ·
[25 tasks](TASK_LEDGER.csv) · [Dependencies](PROOF_DEPENDENCIES.md) ·
[What remains](J1_FRONTIER_ROUND6.md)

Base [PR 25](https://github.com/qsc032376-hash/flag-persistence-research/pull/25)
at 750a8506cbd45e25c5bf18d7b9d405768274080f.
This submission concerns asymptotic designated persistence.
**J1, all three Focus rows and E6 ID 66 remain open.**

## Reading order

1. [Death ranks and joint conflicts](DEATH_RANK_DUAL.md),
   [capacity for simultaneous promotions](RESERVE.md),
   [time-domain promotions](PROMOTION.md).
2. [Sharp ranked stability](SHARP_RANKED.md),
   [signed integrals](SIGNED_TIME.md), [reconstruction](RECONSTRUCTION.md),
   [counterexamples](COUNTEREXAMPLES.md).
3. [Stationary root policies and late deaths](ZERO_DEFECT.md),
   [local variations](VARIATION_LOCAL.md),
   [singular death measures](SINGULAR_CLOCK.md), [joint Hessian](VARIATION.md).
4. [Mixed populations](MULTIROOT.md), [all three Focus rows](FOCUS2.md),
   [realizations](FOCUS_REALIZATIONS.md), [signatures](FOCUS2_SIGNATURES.csv).
5. [Degree price](E6_PRICE.md), [E6 and first box pass](GLOBAL_RECERTIFICATION.md),
   [row 66](ROW66_ROUND6.md), [joint degree prices](ENDPOINT_DUAL.md),
   [final box list](boxes_final.csv), [E6 list](certificates/e6_round6.csv).

CLOSED-ALL denotes a strict uniform all-suffix exclusion on the stated
domain. CLOSED-GLOBAL rules out attainment of the unrestricted optimum.
OPEN and SPLIT in residual tables retain candidates, without asserting
realizability. PROVED in the task ledger refers to the specified
lemma or audit, CERTIFIED to the listed exact check. Allocation is
the requested planning budget in minutes, not a time sheet.

## Clean offline replay

Use Python 3.10 or later, standard library only, with assertions
enabled. No search engine, LP solver or network access is needed.
Allow several minutes for the integer computations. From the folder
containing the archive, run

~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-VI.zip "$dest"
cd "$dest/j1-localization/round-6"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
~~~

Alternatively from a checkout of the review commit use

~~~sh
set -eu
dest=$(mktemp -d)
git archive HEAD:workstreams/junqi | tar -xf - -C "$dest"
cd "$dest/j1-localization/round-6"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
~~~

The [driver](replay.py) runs all 14 Round VI programs plus the full
[Round V driver](../round-5/replay.py). It compares receipts byte by
byte, checks ID counts and references, and rejects a zero lower
defect threshold. Empty diff is success. The endpoint reader verifies
supplied integer dual prices independently of their discovery.
The scripts check exact numerical implications and finite regressions.
The continuum arguments require mathematical review.

For the optional historical checks in the [Round V README](../round-5/README.md)
after zip extraction use the included Junqi-J1-Round-VI.bundle and
branch junqi/j1-round6-final-closure in the clone command. The bundle
retains the pinned archive refs. Git, GNU timeout and a C++17 compiler
with sanitizer support are needed only for the extended historical
instructions. No merge or independent central acceptance is claimed.
