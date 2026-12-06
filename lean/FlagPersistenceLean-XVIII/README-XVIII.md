# Lean-XVIII — Schedule-dependent minimum-cut repair

Scope: prefix-only objective Q* of Lean-XVII. No homological transfer or global extremal claim.

## 1. Exact repair loss and a computable upper certificate

Let H ⊆ J be triangle-free on the same n vertices, h=|H|, D=|J\H|, M=binom(n,2)-|J|. Fix any suffix order pi of H. Let L_f be the set of old H edges still in no triangle immediately after original event f. Write F=J\H and T=E(K_n)\E(J), ordered by pi. Move F into the prefix of J. Choose S ⊆ T to retain in original order, then append T\S.

For each e in T let W_e be the set of old H edges g such that e,g and an edge of F form a triangle. Define
 U_e = {(g,f): f in T, e <=_pi f, g in W_e ∩ L_f}.
Let U(S)=union_{e in S} U_e. Define c_f=|L_f|, and A=sum_{f in F}(h-c_f).

**Theorem.** For every S,
 Q(H,pi) - Q*(J) <= -D(D+1)/2 - A
   + sum_{f in T\S} c_f
   + |{(g,f) in U(S): f in S}|.
In particular replacing the final term by |U(S)| gives a valid upper certificate.

Proof. The prefix gain is hD+D(D+1)/2; the moved events formerly contribute hD-A. A dropped event loses at most c_f. At a retained event f, an originally live old edge g that is dead in the repaired filtration has a triangle witness. At least one witness edge is in F, since all other repaired edges present at f were already present originally. Both witness edges cannot belong to J, by triangle-freeness of J. The other is a retained e<=f, so (g,f) is in U_e. Conversely such a pair really is a lost old edge at a retained f: both witness edges are present in the repaired state. The union counts each lost old edge once. New J edges and appended-event rewards can only improve the repaired score. Subtraction proves the theorem.

## 2. Minimum cut construction

Build a directed network with source s, sink t, one node for each event e in T, and one node for each distinct pair p in union U_e. Add arcs s->e of capacity c_e, e->p of capacity C=1+sum c_e whenever p in U_e, and p->t of capacity 1. Let lambda be the minimum s-t cut capacity. Then
 lambda = min_{S ⊆ T} [sum_{e notin S} c_e + |U(S)|].
Indeed the cut putting all events and pairs on the sink side costs sum c_e, so no minimum cut crosses a C arc. If an event is on the source side all its pairs must be there. For any fixed S placing exactly U(S) on the source side minimizes remaining costs. This proves equality, including empty T.

Consequently
 Q(H,pi) <= Q*(J) - D(D+1)/2 - A + lambda.
This is polynomial in n for a supplied schedule (naive network size O(n^6) incidences, O(n^4) pair nodes; each event has at most 2(n-2) old-edge triangle witnesses, so O(n^5) incidences suffices). It does not optimize over all original schedules. A sufficient condition for strict improvement of the supplied schedule is lambda < D(D+1)/2+A.

## 3. Dominance over the uniform threshold certificate

For any thresholds of Lean-XVII, take S to be its retained events. The same witness argument applies at ALL original events f in T, including dropped ones: every e in S already met its threshold, and the requisite original neighbors persist through f. Thus |U(S)| <= M E, and sum_{f notin S} c_f <= hR. Therefore lambda <= hR+ME, including independently optimized thresholds. The new certificate also retains A. Unlike the rectangle-size estimate, it can exploit short remaining lifetimes even when a missing rectangle is macroscopic.

## 4. Remaining obstacle

For a global theorem one needs a uniform bound on lambda-A over optimal schedules or a structural choice of J that makes the cut cheap. A single favorable schedule does not bound Q*(H); the maximum over all schedules is still required. The cut relaxes the retained-time condition and ignores rewards of new J edges, so failure of this certificate does not disprove the conjecture. This is a mathematical draft, not Lean-kernel verified. No new numerical global bound is asserted.
