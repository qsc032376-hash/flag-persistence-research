# Paper A · A3 independent completion

Exact #40 baseline 4137a1fc5486cf01bda590045f4d826b36c94152.
Start with [complete integrated English proof](A3_COMPLETE.md).
The [A3.5 construction](A3_5.md) and [A3.6 coefficient proof](A3_6.md)
independently complete the previously assigned remaining work.
See [A3.7 adversarial verification](A3_7_STATUS.md),
[A3.1 dependency audit](A3_1_DEPENDENCY_AUDIT.md),
[geometry audit](A3_7_GEOMETRY_AUDIT.md) and
[clock audit](A3_7_CLOCK_AUDIT.md).

Mathematical result: local asymptotically sharp coefficient
\(K/[2(1+K)]\) on the prescribed-cut designated envelope,
including fractional graphons; A1.6 transfers this to the
optimized full-free-graph limit Betti envelope. All identified
analytic prerequisites are stated, no global \(C=B_*\) premise,
no fixed-radius exact coefficient or Lean proof. Independent
adversarial checks are not reciprocal Qian approval. The actual
peer A3.5.1 has been reviewed; no unreceived peer manuscript is
marked reviewed. J1 remains paused.

## Replay

Requires Python 3.10+ with assertions enabled; GNU g++ C++17
with signed 128-bit support for the inherited full recursion.
From this directory:

~~~sh
set -eu
actual=$(mktemp)
python3 -BS replay.py > "$actual"
diff -u replay.log "$actual"
~~~

The full run verifies all new exact controls and reruns the
complete #40 A3 dependency chain and its upstream recursive
J1 Round XIX replay. The --local option skips upstream.
The exact arithmetic controls do not replace analytic proofs.

The offline archive contains the exact committed source and Git
bundle, COMMIT_SHA.txt, and a separate immutable snapshot of
the actually reviewed peer A3.5.1 proof and checker with its
commit ID. From an empty directory with Junqi-Paper-A-A3-Complete.zip:

~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-Paper-A-A3-Complete.zip "$dest"
git clone -b junqi/paper-a-a3-complete "$dest/Junqi-Paper-A-A3-Complete.bundle" "$dest/gitcheck"
test "$(git -C "$dest/gitcheck" rev-parse HEAD)" = "$(cat "$dest/COMMIT_SHA.txt")"
base=4137a1fc5486cf01bda590045f4d826b36c94152
test "$(git -C "$dest/gitcheck" rev-parse HEAD^)" = "$base"
git -C "$dest/gitcheck" diff --check "$base" HEAD
git -C "$dest/gitcheck" diff --name-only "$base" HEAD
diff -qr --exclude=.git "$dest/gitcheck" "$dest/source"
python3 -m zipfile -e "$dest/Sicheng-A3_5_1-reviewed-source.zip" "$dest"
python3 -BS "$dest/peer-reviewed-source/workstreams/sicheng/paper-a/a3/verify_a3_5_1.py"
cd "$dest/source/workstreams/junqi/paper-a/a3/supplement"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
~~~

Only scope additions within Junqi A3/supplement expected.
No merge, website or other member file changes, no manuscript
or A4–A7 work.
