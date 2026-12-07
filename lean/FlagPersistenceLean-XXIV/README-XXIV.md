# Lean-XXIV — Degree-weighted max-cut obstruction and macroscopic horizon penalty

Scope: prefix-only lifetime objective, using protected-edge capacity from XX. No claim of the original homological transfer or global optimum.

## 1. Exact weighted identity

Let S be a nonempty protected edge graph on n vertices, k=|E(S)|, and J any supergraph of the current graph preserving every S edge (no triangle contains it). Write x_v=n-1-d_J(v), M=binom(n,2)-|E(J)|, c=MaxCut(S), Delta=maximum degree of S.

For uv in S the open neighborhoods N_J(u),N_J(v) are disjoint, since a common neighbor would form a forbidden triangle. Consequently the number of vertices w with neither u nor v in N_J(w) equals n-d_J(u)-d_J(v)=x_u+x_v-(n-2).

Summing over protected edges and exchanging the order of summation yields the exact identity
 sum_v d_S(v)x_v = (n-2)k + sum_w e_S(V minus N_J(w)).
Each N_J(w) is independent in S: an S edge between two neighbors would form a forbidden triangle. Hence the cut with parts N_J(w) and its complement crosses all S edges except those inside the complement; its size is at most c. Therefore
 sum_v d_S(v)x_v >= (n-2)k+n(k-c).
Since sum_v x_v=2M and d_S(v)<=Delta,
 M >= ceil(((n-2)k+n(k-c))/(2Delta)).
This is an unconditional lower bound on omissions of every safe completion, not necessarily tight. It strengthens the same degree-weighted argument without the max-cut term; it is not asserted to dominate all earlier bounds.

## 2. Simultaneous horizon bound for arbitrary protected L

Let L be the original live protected graph in current G, p=|L|>0, Delta_L>0 its maximum degree, C=MaxCut(L), and m the number of missing edges of G. For any k-edge surviving subset S of L, MaxCut(S)<=min(k,C), Delta(S)<=Delta_L. Thus
 H_k(G,L) <= m-ceil(((n-2)k+n max(0,k-C))/(2Delta_L)).
Apply XX's sum-of-horizons bound and discard ceiling only to obtain a convenient real inequality:
 residual <= p m - (n-2)p(p+1)/(4Delta_L)
              - n(p-C)(p-C+1)/(4Delta_L).
This is uniform over all insertion orders. The last summand is the additional max-cut penalty relative to the degree-weighted baseline, not relative to the conjectured global benchmark B.

At G=H, L=H triangle-free prefix, h=p and m=binom(n,2)-h:
 Q*(H) <= h(h+1)/2 + h m
          - (n-2)h(h+1)/(4Delta_H)
          - n(h-C)(h-C+1)/(4Delta_H).

If h-C >= epsilon n^2 for a fixed epsilon>0, Delta_H<=n-1 gives a penalty at least epsilon^2 n^4/4. More precisely if h/n^2->rho, C/n^2->gamma, Delta_H/n->d>0, the limsup normalized bound is
 rho/2-rho^2/2 - [rho^2+(rho-gamma)^2]/(4d).
This reaches fourth order for a macroscopically nonbipartite prefix. It need not be below B, and does not imply all extremizers are bipartite.

## 3. Regular protected graphs

If S is d-regular with d>0, k=nd/2, the first inequality becomes
 M >= n(n-2)/4 + n(k-c)/(2d).
For a sequence with k-c=Theta(n^2) this yields a quadratic omission penalty above the regular degree baseline. The analogous full-horizon bound uses Delta_L and remains valid for irregular surviving subsets.

## 4. Additional independent-set bound

Let tau(S)=n-alpha(S) be the minimum vertex-cover size. Since every N_J(w) is independent in S, every d_J(w)<=alpha(S); hence x_w>=tau(S)-1 and M>=n(tau(S)-1)/2. Combine this bound, XXIII's packing bound, and the weighted max-cut bound by taking their maximum, not their sum, because they can count the same omissions.

## 5. Validation

Exhaustively enumerated all 1088 labeled graphs on n=4,5 and all nonempty subsets of triangle-free-in-J edges. For each protected state checked exact identity by independently counting protected edges outside each open neighborhood, enumerated all cuts for c, and checked both inequalities. 7267 states including 12 nonbipartite protected states passed. No general-n computational verification claimed. The horizon inequalities follow analytically from section 1 and XX; no independent global numerical benchmark or Lean kernel check yet.

## 6. Remaining obstruction

A fourth-order penalty against this baseline is not automatically a fourth-order gap below B. One still needs tighter control of degrees, simultaneous survival horizons, and a global comparison with the best complete bipartite construction. No change to conjecture status. Structural repair and homological-transfer workstreams remain separate.
