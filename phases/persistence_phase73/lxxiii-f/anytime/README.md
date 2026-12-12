# F: an anytime exact search with a replayable gap certificate

This solver is for a fixed triangle-free designated prefix, not the Betti objective, a global optimum over all prefixes, or the missing eight-clock computation. It uses only the Python standard library, Python 3.10 or newer.

    python3 -B -S anytime.py --budget 0 --reverse-budget 20 --out stopped.json
    python3 -B -S anytime.py --verify stopped.json
    python3 -B -S anytime.py --budget 0 --reverse-budget 200 --out closed.json
    python3 -B -S anytime.py --verify closed.json
    python3 -B -S regression.py

The optional --graph accepts a JSON array of [u,v] original edges and --n specifies the vertex count. --budget bounds expansions in the original-action search. --reverse-budget separately caps recursive nodes in integer target exclusion. --seconds is a soft elapsed-time check between search units, not a hard real-time bound: initialization, one unit, or the final proof replay can overrun. Exact worst-case complexity remains exponential. Do not run the verifier with python -O.

## What is certified

The lower is the direct post-insertion lifetime sum of the provided suffix permutation, with h(h+1)/2 for the triangle-free prefix. This replays independently of the search heap.

At an insertion set S, an original is live iff all of its residual witness masks are nonempty. Because these masks only shrink or disappear through subsequent insertions, an action outside their union can never kill a live original in the future. It is safe to execute such actions immediately, since liveness is nonincreasing. This defines a DAG of normalized action sets; transition reward includes chosen and newly inert actions at their exact post-step live count. Path domination is based on the best prefix reward for the same state only.

The certificate lists the normalized states to expand in an upper-bound replay. The verifier independently explores *every* child of any expanded state. At an unexpanded state it uses a locally proved upper; at an expanded state it takes the minimum of the local upper and the maximum of transition reward plus certified child upper. This is a proof of an upper even if the search ended early, since every branch has a local or expanded-subtree bound. A priority queue is only a heuristic and does not appear in the readout proof.

For r remaining actions and h live originals, let m_e be the number of residual masks for original e. They are pairwise disjoint for a single e. Reverse covering all masks takes at least m_e steps, giving r*h−sum m_e as an upper. For two originals, compute a maximum bipartite matching of intersecting masks, size mu. Their earlier cover time is at least min(m_e,m_f), and their later cover time is at least m_e+m_f−mu. Thus subtract min(m_e,m_f)−mu for each disjoint pair of originals chosen by the program. With few live originals and sufficiently near the root, an additional independent subset-rank cover bound can be used: independently minimize each layer's hitting-set cardinality and minimize their sum along a chain of original subsets. This drops nesting, so it can only increase the score upper.

When the bound is close to the feasible score, the optional exact reverse target check retains nesting. If a target T claims that the score is at least T, the sum of nested-set sizes must be at most prefix+idle+h*r−T. Each step chooses the next original and extends the preceding set with enough actions to cover its masks. Only minimal extensions need be generated: unnecessary actions can be deferred to the first later layer that actually uses them. The subset-rank lower costs prune only impossible remaining budgets. An exhausted node quota answers UNKNOWN, which never lowers the upper. Only a completed exclusion of a precise integer target lowers the bound by one, and the verifier reruns that exclusion. A successful target supplies a new explicit lower order.

## Examples and validation

The proof packets certificate9-20.json and certificate9-200.json are for the prior eight-point core plus one isolate. The former stops at [181,182]; the latter excludes 182 and proves [181,181], without expanding original-action states. The numerical rank relaxation alone gives 182, so the nested check is necessary for these particular packets. The case with two appended isolates yields [262,262]. On all 436 labeled triangle-free prefixes on 3 through 5 vertices (7+41+388), regression.py cross-checks partial certified intervals and full exact answers against the independently computed full insertion-subset DP.
