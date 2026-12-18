#!/bin/sh
# scan the PR #8 skew family for the smallest AFC violation (n <= $1)
for n in $(seq 8 $1); do
  for s in $(seq 1 $((n/4))); do for c in $(seq 1 $((n/4))); do for e in $(seq 1 $((n-s-c-1))); do
    v=$((n-s-c-e)); [ $v -ge 1 ] || continue
    ./afc_ce $s $c $e $v | awk -v a="$s $c $e $v" '/Q_H\(pi\) - AFC/{ if ($5>0) print a, $5 }'
  done; done; done
done
