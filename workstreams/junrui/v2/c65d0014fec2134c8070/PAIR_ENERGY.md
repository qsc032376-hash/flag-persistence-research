# Pairing the endpoints halves the chronological energy budget

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Working HEAD: 01b123251c9142f52ddeb3837eb51d493f42ec24.

## Theorem I (PROVED)

Let H be any simple graph on n>=2 vertices with h=|H|/n^2>0,
f(v)=deg_H(v)/n, X(v)=f(v)-2h and V=E X^2. Let
H=J_0 subset ... subset J_k=K_n be a nested full completion, allowing
repeated snapshots. Use the definitions delta_j and a_j of Theorem H.
Assume M=1-1/n-2h>0. Then

    sum_(delta_j>0) a_j^2/delta_j <= R_pair-Q_H <= R_pair,
    R_pair = (1/2-1/n)V - V^2/(2h),
    Q_H = (1/(2n^2)) sum_{uv in H} (X(u)+X(v)-V/h)^2 >= 0.

Zero delta_j forces a_j=0. Also sum a_j=-V and the interval bounds
of Theorem H still hold. This improves its R_n by exactly V/2,
even after discarding Q_H. No triangle-free assumption is needed for
this theorem. For the designated-score applications below, H is
triangle-free and V=h-4h^2-sigma as before.

Proof. Put E_j=J_j\J_(j-1) and Y_uv=X(u)+X(v). Counting both
endpoints of each newly inserted unordered edge gives

    delta_j=2|E_j|/n^2,   a_j=(1/n^2) sum_{uv in E_j} Y_uv.

Cauchy--Schwarz on E_j gives a_j^2/delta_j <=
(1/(2n^2)) sum_{uv in E_j} Y_uv^2. These edge sets partition the
nonedges of H. Since sum_v X(v)=0 and sum_v X(v)^2=nV,

    sum_{u<v} (X(u)+X(v))^2 = n(n-2)V.

Meanwhile sum_{uv in H} Y_uv = sum_v deg_H(v) X(v)=n^2 V.
Expanding the square about its mean V/h on H therefore gives

    (1/(2n^2)) sum_{uv in H} Y_uv^2 = V^2/(2h)+Q_H.

Subtract this original-edge contribution from the all-pairs identity
and sum the insertion inequalities. This proves the theorem, including
all diagonal corrections. The diagonal is excluded from unordered
inserted pairs; it accounts for the -V/n term.

The bound is sharp for unequal complete bipartite H=K_(p,n-p):
Y is constant on original edges, so Q_H=0, and it is constant within
each of the two internal pair classes. Insert all internal pairs of
one side, then those of the other, and take snapshots at that boundary.
Every Cauchy--Schwarz step is equality (an empty class contributes zero).
Thus the constant 1/2 in the limiting bound cannot be reduced uniformly
for triangle-free originals. This is a sharpness example, not a
counterexample to the conjecture or a residual-annulus realization.

## Exact score interface

In Theorem H's rational dual replace R_n by R_pair, or by R_pair-Q_H
when Q_H is known. Leave its interval, eta, lambda, A0, delta and psi
unchanged. Then, for lambda>=0,

    sum beta_i C_i <= U_pair
      = A0-eta V+lambda R_pair+sum_j delta_j psi_j.

The proof is exactly H's pointwise quadratic majorization, now using
Theorem I. Relative to the same dual parameters in H this lowers U
by lambda V/2. Theorems F and G therefore give

    q <= h^2/2+h/(2n^2)+D+U_pair.

Alternatively replace E in the square-root or rational t version by
E_pair=R_pair-V^2/M. It is nonnegative for actual graph data, because
sum a_j=-V and Cauchy--Schwarz give V^2/M<=sum a_j^2/delta_j.
All other terms in those certificates remain unchanged. This is an
explicit route to a score improvement, not a statement that its right
side is already below B_*.

For fixed partitions in graph limits set 1/n=0. The rational dual is
continuous for h,M>0; repeated snapshots and V=0 are allowed. A full
annular certificate still must cover all possible moments, omission
bins and trajectories, and bound the score by B_lo-epsilon with one
epsilon>0. There is no such coverage certificate in this note.

## Strictness over the previous scalar relaxation

Take limiting h=1/5, V=1/1000, sigma=39/1000,
delta=(3/10,3/10), a=(-11/1000,1/100). Then sum a=-V,
the box constraints -2h delta_j<=a_j<=(1-2h)delta_j hold, and

    sum a_j^2/delta_j = 221/300000,
    R_old = 399/400000,   R_pair = 199/400000.

Thus the previous boxed relaxation admits data excluded by Theorem I.
For beta=(0,1), b=(1,0), lambda=10 and eta=-1/2, both unconstrained
quadratic maximizers lie inside the permitted box. The new rational
dual bounds the support objective -a_1 by 369/40000, strictly below
the displayed old-feasible value 11/1000, by 71/40000.
This is a COUNTEREXAMPLE to a scalar-relaxation implication only.
No graph, prescribed edit s, or full collection of snapshot tests is
asserted to realize these data. It does not refute any graph theorem.

## Dependencies, team interfaces and replay

This proof uses finite pair counting and Cauchy--Schwarz. Its score
application uses FINITE_SNAPSHOT.md and Theorems F/G/H. No curvature,
external static comparison, or optimization convergence is used in I.
The existing successful production.log, verify_interface.py and
interface.log were read and preserved; production was not repeated.
The previous folder's proof and finite_snapshot.log were also read.

Reviewed with git show at actual commits:

* Sicheng 994566d1b464eaa609271013f488902e7e8933c7, HIGH.md:
  use R_pair in the shared chronological dual alongside paired live
  caps. Positive omission prices still use bin upper endpoints and
  all omission bins must be covered. The new theorem does not repair
  an incomplete paired-cap cover or remove the static dependency.
* Junqi 0c788e7e369cdb475ad8b028ff87815ef468a3a8, ANNULI.md:
  its stated sigma<=s^2/9 strip is unchanged. The stronger 5s^2/44
  strip in our previous folder is our separate rational extension,
  not a theorem claimed in this pinned ANNULI.md.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5,
  BETTI_LOCAL_ENTRY.md: any eventual gap is for designated lifetime;
  Betti use still requires the full-free-graph transfer. No claim
  about an arbitrary initial prefix is made.

Run `python -BS workstreams/junrui/v2/c65d0014fec2134c8070/pair_energy.py`.
Actual output is recorded in pair_energy.log. The checker verifies
the exact pair identities, the stronger energy inequality, sharpness,
and its mixed-score dual substitution with rational arithmetic.
These are finite regressions, not a proof assistant formalization.

Theorem I and the dual substitution: PROVED. Regressions:
COMPUTATIONALLY CERTIFIED. Separation on
5s^2/44<sigma<40899/1000000 under the assigned h,V conditions: OPEN.
Next: use the halved budget in a complete paired-cap trajectory cover;
retain Q_H if the structural representation controls original pair sums.
No new cutoff or node closure. Controller owns ledger and publication.
