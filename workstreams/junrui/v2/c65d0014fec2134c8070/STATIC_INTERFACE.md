# Static comparison and limiting integration audit

LXXVI-J1 / J1-20261213-18-R; Junrui; PARTIAL.
Working HEAD inspected: 92ed8c57face6bc9ae88ae01a711e2ad5d52b744.
This continuation preserves the successful production and interface logs.
It addresses their remaining static-envelope/integration dependency, not
the unresolved middle annulus. All masses below are unordered.

## External theorem and precise scope

The external input is Gruslys--Letzter, *Minimising the number of
triangular edges*, Theorem 3, arXiv:1605.00528v1. For every sufficiently
large graph, it supplies a same-order graph consisting of a clique A,
independent sets B,C and all AB,BC edges, with at least as many edges
and at least as many nontriangular edges. This is a theorem about arbitrary
graphs, so applies to every completion snapshot; it does not require the
snapshot to be triangle-free. Theorem 2 alternatively allows an additive
3n/2 nontriangular edges for any n. The external theorem is used, not
re-proved or formally verified here. Its statement was checked at the
[primary source, Theorems 2--3](https://arxiv.org/html/1605.00528).

## Theorem S (PROVED using the cited external theorem)

Let H_n be simple triangle-free designated prefixes, completed by arbitrary
orders inserting every remaining pair once. Let L_n(t) be the installed,
live original edge count divided by n^2, as a step function of insertion
time t=i/n^2, extended by zero after the last insertion to [0,1/2].
For a subsequence with original densities h_n tending to h, put

    E(t)=t for 0<=t<=1/4,
    E(T(u))=u/(1+u^2)^2,
    T(u)=(u^4-u^2+2u)/(2(1+u^2)^2), 1<u<infinity,
    E(1/2)=0.

Then limsup L_n(t)<=min(h,E(t)) for almost every t. The integral of E
is exactly 1/48+pi/128. More generally, if finitely many disjoint intervals
I_j above 1/4 have certified limiting live caps U_j for all their interior
times, and e_j<=inf_{I_j} E, then the limiting normalized designated score
satisfies

    limsup q_n <= 1/48+pi/128 -(1/4-h)^2/2
                 -sum_j |I_j| max(0,e_j-U_j).

One may omit any interval credit. This assertion needs no convergence
of the whole chronology, uniform rate, or common maximizing snapshot.

### Envelope derivation

For t>1/4, comparison graphs cannot have |A|<=1: these are bipartite.
For sufficiently large n their nontriangular edges are exactly BC.
Indeed |A|>=3 makes every clique edge triangular; |A|=2 requires B
nonempty unless there is only one edge. Every AB edge is triangular
when |A|>=2, whereas BC edges have no common neighbor.
Writing a,b,c for normalized part sizes, dropping the negative clique
diagonal term gives

    L_n(t)<=max{bc: a+b+c=1, a^2/2+b(1-b)>=t_n, a,b,c>=0},

where t_n is the snapshot's exact time and t_n tends to t.
For fixed b and 1/4<t<1/2, the best choice is
a=sqrt(2(t-b+b^2)), with 0<=b<=sqrt(1-2t). The objective
b(1-b-a) is zero at the two endpoints, positive in between, and its
interior stationarity equation is

    a=(1-2b)(1+b/a).

Hence b<1/2 and, setting u=1+a/b>1, solving gives
(a,b,c)=(u(u-1),u,1)/(1+u^2). Substitution gives T and E above.
The derivative T'=(u-1)(3u^2-1)/(1+u^2)^3 is positive for u>1,
with endpoints 1/4 and 1/2. Thus every t has exactly one stationary
point, necessarily the global maximum. Also E' as a function of u is
(1-3u^2)/(1+u^2)^3<0. Below 1/4 use L_n<=t_n, and always L_n<=h_n.
This proves the asserted cap, including continuity at 1/4. No assumption
about the structural type of the original prefix beyond its stated
triangle-freeness was added.

### Integral and finite lattice

An antiderivative of E(T(u))T'(u) is

    R(u)+atan(u)/32,
    R(u)=(3u^7+11u^5-43u^3+48u^2-3u)/(96(1+u^2)^4).

Exact polynomial differentiation is checked in static_interface.py.
R(1)=1/96 and R(infinity)=0. The tail integral is pi/128-1/96;
adding the initial triangle 1/32 gives 1/48+pi/128.

Choose the step convention so its integral is the post-insertion sum
divided by n^4. A shifted pre-insertion convention has the same limit:
each original edge is installed once and dies at most once, so total
variation of L_n is at most 2h_n<=1/2. Moving samples one time step
therefore changes the integral by at most 1/(2n^2); extending the last
interval or changing an endpoint likewise has vanishing error. At fixed
t, use the actual snapshot at floor(n^2 t) (or its adjacent step).
The static cap converges by continuity of E. The functions are measurable
and bounded between 0 and 1/4. Reverse Fatou on [0,1/2] consequently gives

    limsup integral L_n <= integral limsup L_n.

On [h,1/4] the cap h subtracts (1/4-h)^2/2. On each late interval,
E(t)-limsup L_n(t)>=max(0,e_j-U_j). Disjointness prevents double
charging. Finitely many interval faces are null sets. This proves S.
The same proof works when pointwise caps are proved by extracting further
snapshot subsequences separately for each t; a single subsequence for
uncountably many times is neither asserted nor required.

## Application and precise dependency change

Combine S with the preserved finite-snapshot, price-rounding, rejection,
closed-density-boundary and limiting-bin proofs, and the pinned successful
production log. Those provide the caps used by S on the 7000 time cells.
When sigma has limiting lower bound .040899, select a score-limsup
subsequence, then convergent h and sigma. The README's closed-cell proof
applies at equality; it does not require sigma_n>=.040899 eventually.
For h<=.1945 the already verified 500-cell cap gives more loss.

Thus the earlier conditional high-tail implication is now supported by
an independently audited analytical interface, **using the external
static theorem and the preserved computational certificates**:

    liminf sigma_n>=40899/1000000
    => limsup q_n<=14823532430723144051/339000000000000000000
                  < B_* -59/10^9.

This is a computer-assisted designated-lifetime consequence, not a new
cutoff or independent implementation of the production loop. The benchmark
bracket remains an upstream input. It is not a theorem about Betti scores
of arbitrary initial segments. No explicit finite n threshold is supplied.
The previous low-sigma theorem still depends on Junqi's rank/curvature
inputs. On s>=rho>0 their union retains gap
min(7rho^2/10000,59/10^9); the residual
5s^2/44<sigma<40899/1000000 is OPEN.

## Actual team review and interface

Read via git show at full commits in this continuation:

* Sicheng 994566d1b464eaa609271013f488902e7e8933c7, HIGH.md:
  supplies the pinned loss and static parametrization. Receives S, which
  justifies the limiting integration without uniform chronological
  convergence and explains the clique diagonal and degenerate cases.
* Junqi 0c788e7e369cdb475ad8b028ff87815ef468a3a8,
  GLOBAL_CERTIFICATE_AUDIT.md and ANNULI.md: the static section agrees
  with this derivation. No change to the N=44/5 certificate or new
  rank/curvature verification; no use of unrelated global search bounds.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5,
  BETTI_LOCAL_ENTRY.md: the high-tail result can be passed through the
  cited full-free-graph transfer only. That transfer is still not
  independently proved in this continuation. Full local entry stays open.

Verification command: python -BS
workstreams/junrui/v2/c65d0014fec2134c8070/static_interface.py.
Actual stdout and exit code are in static_interface.log. The new replay
checks polynomial identities exactly, not merely sample values. The
production run was not repeated; its successful log was left untouched.
No counterexample, Lean certification, new middle-region exclusion,
publication action, ledger edit or node closure is claimed.
