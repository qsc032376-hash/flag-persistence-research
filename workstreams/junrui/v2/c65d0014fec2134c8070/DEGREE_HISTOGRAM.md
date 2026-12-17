# Degree marginals suffice for a safe endpoint-tail certificate

Junrui; LXXVI-J1; J1-20261213-18-R; PARTIAL.
Working HEAD: ae80a4d4a208d4c4fe6cf04cfb7fa4ada0dc6e5a.

## Theorem K (PROVED)

Let H be any simple graph on n>=2 vertices with h=|E(H)|/n^2>0.
Set f(v)=deg_H(v)/n, X(v)=f(v)-2h, V=E X^2, with uniform vertex
expectation. Let nu give mass 2/n^2 to (X(u)+X(v))/2 for every unordered
nonedge. For any real threshold r write phi_r(x)=(r-x)_+ and

    P(r) = integral phi_r dnu,
    Q(r) = E_{u,v} phi_r((X(u)+X(v))/2),
    D(r) = E_v phi_r(X(v)),
    U(r) = Q(r)-D(r)/n-(2hr-V)_+,
    I(r) = E_v [(1-1/n-f(v))*phi_r(X(v))].

The two independent degree-only bounds are

    0 <= P(r) <= min(U(r), I(r)).                       (K1)

The product expectation Q includes all ordered pairs, including the
diagonal. Neither triangle-freeness nor assumptions on completion are
needed. Empty complements are allowed. The theorem uses no division by
V, so regular graphs and thresholds at support endpoints are included.

Proof. Partition all ordered pairs into diagonal, original edges and
nonedges. If E_r=(2/n^2) sum_{uv in E(H)} phi_r((X(u)+X(v))/2), then

    P(r)=Q(r)-D(r)/n-E_r.

The original-edge measure has mass 2h and first moment
(1/n^2) sum_{uv in E(H)}(X(u)+X(v))=E(fX)=V.
Convexity, or summing separately the two affine lower bounds 0 and r-x,
gives E_r >= (2hr-V)_+. This proves P<=U.
On each nonedge convexity gives phi_r((X(u)+X(v))/2)
<= (phi_r(X(u))+phi_r(X(v)))/2. Summing and using nonedge degree
n-1-deg_H(v) proves P<=I. Both bounds are nonnegative as consequences
of these proofs, not by clipping a potentially invalid numerical value.

If all original edges have the same endpoint degree sum, then their
centered pair value is V/(2h), and P(r)=U(r) for every r. This includes
every complete bipartite graph, also with unequal parts. The identity
concerns endpoint tails only; it is not an optimal lifetime theorem.

## Outward rational histogram version

Suppose a disjoint assignment of vertices to bins is known, with exact
rational masses p_a and centered degrees in [l_a,u_a]. Then

    Qplus = sum_{a,b} p_a*p_b*(r-(l_a+l_b)/2)_+,
    Dminus = sum_a p_a*(r-u_a)_+,
    P(r) <= Qplus-Dminus/n-(2hr-V)_+.                 (K2)

Indeed the hinge is decreasing; use lower bin endpoints in the positive
product term and upper endpoints in the subtracted diagonal term.
This is useful even without information about which degree classes are
joined by original edges. If only h in [hlo,hhi], V in [Vlo,Vhi] are
known, replace 2hr-V in the subtraction by 2*r*hlo-Vhi for r>=0,
or 2*r*hhi-Vhi for r<0. The centered-degree bins must enclose the same
actual X=f-2h. Unknown bin masses require an outward bound on the full
quadratic expression, not independent substitution into signed terms.

For n tending to infinity, the diagonal term disappears and K1 becomes
P(r)<=Q(r)-(2hr-V)_+. Fixed-threshold hinges are bounded continuous
on the uniformly bounded degree domain, so this limit follows along
weakly convergent degree measures. No smoothness or positive variance
is needed. A prescribed moment pair alone still does not determine Q.

## Interface to a positive score gap

Use the notation of Theorem J in ENDPOINT_DISTRIBUTION.md, with
nonincreasing b_j, block prefix masses S_j and A0 from J4. Select any
rational thresholds r_j and upper bounds Pplus_j from K1 or K2. Then

    L(S_j) >= r_j*S_j-Pplus_j,
    q <= h^2/2+h/(2n^2)+D+A0+b_k*V
         -sum_{j<k}(b_j-b_(j+1))*(r_j*S_j-Pplus_j).  (K3)

This follows by substitution in J1/J4; the nonnegative coefficient
differences justify each direction. Here D is the mixed live-cap term
from F, not the diagonal hinge expectation D(r). K3 requires triangle-free
designated originals and valid live caps/omission bounds from F or G.
All completions are covered. A full structural and trajectory cell is
excluded only when an outward bound on K3 is below B_lo-eta with eta>0.
The limiting form omits h/(2n^2). No such complete residual cover is
claimed here. The practical new input is a degree histogram instead of
the more detailed nonedge-pair histogram previously required by J.

## Exact witness and scope

For K(2,3), n=5, h=6/25, V=6/625. At r=0,

    P=U=I=12/625.

Here U recovers the entire exact endpoint-tail function. For a strict
comparison instead use one edge and one isolated vertex: n=3, h=1/9,
V=2/81, and at r=0 one obtains P=U=2/81<I=4/81. Neither example
is a counterexample to the conjecture or in the assigned residual domain.
They check diagonal subtraction and the original-edge correction.

The resumed checker initially failed at the illustrative K(2,3) value:
the draft incorrectly stated I=24/625. Direct substitution gives 12/625.
The exhaustive inequalities preceding that assertion had passed. The
example and assertion were corrected; the general theorem is unchanged.

Verification command:

    python -BS workstreams/junrui/v2/c65d0014fec2134c8070/degree_histogram.py

Actual counts and exit status are recorded in degree_histogram.log and
the latest README entry. The checker uses Fraction arithmetic, tests all
nonempty simple graphs through five vertices, thresholds at every pair
support point and all intervening midpoints, outward bins, and complete
bipartite equality. Finite regressions are COMPUTATIONALLY CERTIFIED;
the proof above is analytical, not Lean formalization.

Reviewed with git show at actual commits:

* Sicheng 994566d1b464eaa609271013f488902e7e8933c7, HIGH.md: receives
  K2/K3 to combine degree cells with paired endpoint live caps. Complete
  omission-bin and trajectory coverage is still required.
* Junqi 0c788e7e369cdb475ad8b028ff87815ef468a3a8, ANNULI.md: the pinned
  s^2/9 strip and our earlier separate 5s^2/44 extension are unchanged.
  K uses neither the rank theorem nor curvature; those remain inputs
  to the separate low-sigma exclusion.
* Youyang 8062abac0d911696285a2959bd60bb2aff13e2d5,
  BETTI_LOCAL_ENTRY.md: any resulting designated-score gap still needs
  full-free-graph transfer for Betti applications.

Prior FINITE_SNAPSHOT proof/log, J proof/log, and successful production
and interface evidence were read and preserved. The residual
5s^2/44<sigma<40899/1000000 with the assigned h,V restrictions remains
OPEN. Next: certify degree-bin masses and optimize K3 with paired caps
over complete residual cells. No new annular cutoff or node closure.
Ledger, scheduling, network, commits and PR publication remain controller-owned.
