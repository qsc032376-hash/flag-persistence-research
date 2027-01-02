# Paper A · A3 · Junqi local-modulus audit

Baseline **5e82b225bbc6d915d0e19c39d1e8a96b448fbe73**
(Sicheng A2.7 consolidation, branch sicheng/paper-a-a1-transfer).
All repository changes are additions within
workstreams/junqi/paper-a/a3/. J1 is paused. No merge, website,
formal manuscript or other member files are modified.

**Mathematical status:** the assigned geometric, uniform root,
same-history second-order and fractional-transfer arguments
have been independently audited. The local signed implication
and coefficient follow on the explicitly identified upstream
analytic theorems; no global \(C=B_*\), fixed-radius sharp
inequality, or Lean proof is asserted. See
[A3_SYNTHESIS](A3_SYNTHESIS.md) and
[proof dependencies](PROOF_DEPENDENCIES.md).

| Scope | Document | Exact reader |
|---|---|---|
| A3.2 | [two-sided absorption and true edit](A3_2.md) | [verify_a3_2.py](verify_a3_2.py) |
| A3.3 | [uniform per-root receipt](A3_3.md) | [verify_a3_3.py](verify_a3_3.py) |
| A3.4 | [signed mixed scale theorem](A3_4.md) | [verify_a3_4.py](verify_a3_4.py) |
| A3.4 joint | [actual two-root coefficient](A3_4_JOINT.md) | [verify_a3_4_joint.py](verify_a3_4_joint.py) |
| Fractional | [lossless binary-envelope transfer](A3_FRACTIONAL_AUDIT.md) | [verify_a3_fractional.py](verify_a3_fractional.py) |
| A3.7 | [actual peer exact edit review](A3_7_EDIT_REVIEW.md) | reviewed source's own checker |
| Assembly | [local implication](A3_SYNTHESIS.md) | upstream and new readers |

The peer review is read-only and identifies the exact
commit reviewed. It does not treat another member's absent
or unfinished proof as reviewed.

## Reproducibility

Requires Python 3.10+ with assertions enabled and GNU g++
(C++17, signed 128-bit support) for the inherited recursion.
The new exact readers and upstream proof checks are mathematical
arithmetic/control tests, separate from the analytic proofs.
From A3:

~~~sh
set -eu
actual=$(mktemp)
python3 -BS replay.py > "$actual"
diff -u replay.log "$actual"
~~~

The default runs all five exact new controls, A1.6 and A2.7,
existing curvature, core, root/clock, edit and isolated
checks, and the complete J1 Round XIX recursive upstream
replay. The --local option runs only the five new exact controls.

The offline archive contains the exact committed source,
Git bundle and COMMIT_SHA.txt. It also separately identifies
the reviewed peer source commit. A peer review is not a Git
merge or checkout of another member's branch.

~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-Paper-A-A3.zip "$dest"
git clone -b junqi/paper-a-a3-local-modulus "$dest/Junqi-Paper-A-A3.bundle" "$dest/gitcheck"
test "$(git -C "$dest/gitcheck" rev-parse HEAD)" = "$(cat "$dest/COMMIT_SHA.txt")"
base=5e82b225bbc6d915d0e19c39d1e8a96b448fbe73
test "$(git -C "$dest/gitcheck" rev-parse HEAD^)" = "$base"
git -C "$dest/gitcheck" diff --check "$base" HEAD
git -C "$dest/gitcheck" diff --name-only "$base" HEAD
diff -qr --exclude=.git "$dest/gitcheck" "$dest/source"
cd "$dest/source/workstreams/junqi/paper-a/a3"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
~~~

This verifies the exact source tree, scoped change and new
and complete upstream controls. It is not a mechanically
formalized theorem proof.
