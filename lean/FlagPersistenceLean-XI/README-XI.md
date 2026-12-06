# Lean-XI: two-sided repair and joint density budgets

Research draft, not peer reviewed or Lean certified. All counts below are normalized by n or n². As in Phase VI/VII and Lean-X, C is the asymptotic maximum lifecycle score, transferred to degree-one persistence by the earlier triangle-removal and normal-form arguments. We use the earlier static envelope E(t); those dependencies are included and are not newly verified here.

## 1. Iterated two-sided cut repair

Suppose h>=1/4-delta. For any cut with side masses a,b, internal original edge mass I and missing cross mass D, (a-1/2)^2+D=1/4-h+I<=delta+I. Thus if I<=I_k, D<=D_k=delta+I_k and both sides have mass at least p=1/2-sqrt(D_k). Let Z_A,Z_B be the vertices on each side missing at least half the opposite side; their total mass z is <=4D_k/p. The two unchanged good sets are independent: endpoints of an internal original edge have disjoint original cross neighborhoods, so their missing degrees sum to at least the opposite side mass. The missing cross mass D_g between the good sets satisfies D_g<=D_k-p*z/2+z_A*z_B<=D_k-p*z/2+z²/4<=D*-p*z/2, where D*=D_k+4D_k²/p².

For each bad vertex u, its original neighborhoods in the two good sets have no original edges between them (triangle-free), so their product of masses is <=D_g. Place u on the side with smaller good-neighbor mass, giving internal edges from bad to good of mass at most z sqrt(D_g). Edges with both endpoints bad have mass <=z²/4 by Mantel. Since D_g>=0, put r=p*z/(2D*) in [0,1]. The inequality r²(1-r)<=4/27 gives

I_new <= 4(D*)^(3/2)/(3 sqrt(3) p)+4D_k²/p².

Keep the old cut if better. Iterate. Initial bound is Lean-X section 1, sharpened by Mantel on its bad set from z²/2 to z²/4, hence initial I0<=.77*(2delta)^(3/2)/(1/2-sqrt(delta))+(2delta)^2/(1/2-sqrt(delta))². We use .77>4/(3sqrt(3)) and outward rational square root bounds. Four iterations are sufficient for the reported certificate.

## 2. Joint budget for arbitrary suffix states

Use the repaired cut; write a=1/2+s,b=1/2-s. D is now the missing cross mass in the current suffix graph G, no larger than the original cut missing mass. Thus s²+D<=e:=delta+I_bound. Let X,Y be the high-internal-degree sets of G (degree >eta), x,y their masses, w=x+y, z=x²+y². By relabeling the sides take x>=y. Every internal edge outside the two induced high sets touches a low-degree vertex, so the total internal edge mass is <=z/2+eta(1-w). If t is total edge density, this gives

K0=z/2-t+1/4+eta(1-w),  s²+D<=K0,  R=min(e,K0).

More precisely, K_X=x²/2-e(G[X]), K_Y=y²/2-e(G[Y]) are nonnegative (diagonal ordered pairs included), and K_X+K_Y<=K0-s²-D. This is the extra joint constraint absent from Lean-X. Negative K0 is infeasible. The low-low live cross mass is at most (a-x)(b-y); live cross edges incident to X or Y are bounded by xD/eta and yD/eta respectively, since all live neighbors of a high vertex must have missing cross degree >eta. Internal live edges are original edges in a normal suffix and have mass <=I_bound. Thus, with B=(1/2-x)(1/2-y)+I_bound and d=x-y,

L<=B+(w/eta)R+max_{0<=v<=sqrt(R)}[d*v-(1+w/eta)v²] = B1.

We maximize over |s|, using d>=0, rather than requiring s>=0.

## 3. Missing ordered-pair rectangle bound

For any v on side B, let l be its live cross degree into X and m its missing cross degree into side A. For each live neighbor u in X, none of the vertices in X which are adjacent to v can be internally adjacent to u; otherwise the live edge uv lies in a triangle. Therefore the ordered missing pairs in X×X number at least l(x-m)n². There are 2K_X n² ordered missing pairs, including the diagonal. Hence lx<=2K_X+l*m<=2K_X+x*m. Sum over v in B and divide by n, yielding L_X<=D+2b K_X/x when x>0. This counts all live cross edges incident to X; the bound on Y remains yD/eta. Write c=2b/x, c_-=(1-2sqrt(e))/x, c_+=(1+2sqrt(e))/x, q=max(0,1+y/eta-c). Then

L<=B+s*d-s²+c*K0-c*s²+(1+y/eta-c)*D
 <=B+c_+*K0+q*R+s*d-(1+c_-+q)*s².

One may take the minimum with B1. For interval boxes use the upper bound on q in qR and its lower bound in the quadratic coefficient. All bound directions are monotone: c_- uses the largest x and an upper sqrt(e), c_+ the smallest positive x and upper sqrt(e). The low-low term is bilinear so its maximum over a rectangle is at a corner. The quadratic maximum over v in [0,sqrt(R)] is achieved at min(d/(2c),sqrt(R)) for coefficient c>0; outward square root enlargement yields an upper bound. With x=0 or a box containing zero, simply omit B2. No integer or continuous state is excluded except by x>=y, w<=1 and the necessary nonnegative K0.

## 4. Exact area certificate and global bound

`certify.py` uses only Python standard library fractions and integer square roots. It checks closed rational boxes by bisection, stopping only if infeasible or one of B1,B2 is <= target; at maximum depth an unclosed box is failure, not an assumed certificate. The time t is the left endpoint of a parameter interval, so all bounds remain valid throughout that interval by monotonicity of K0. E(t) is decreasing on the later-time domain (see Phase VI). The right-endpoint E minus the prescribed gap is the target. Distinct intervals are disjoint. For delta=33/50000, nine certified intervals, each with gap 1/10000, yield area > 2.2664e-7 > delta²/2=2.178e-7. This is verified exactly by the script. If the original prefix has density h<1/4-delta, the loss on [1/4-delta,1/4] is at least delta²/2 because live edges never exceed h. Otherwise the new suffix certificate applies. Combining with the static envelope elsewhere proves (conditional on earlier reduction and static envelope)

C <= 1/48+pi/128-1089/5000000000 = .04537680813950359... .

No general structural comparison or final conjecture has been proved. The previous lower estimate is numerical; use .0437272 as the certified strict lower bound. A test at delta=.00067 did not certify sufficient area with the selected intervals; it is not an impossibility result. Exact rational branch bounds are distinct from exploratory floating point grid estimates. `analytic_repair.py` provides an independent simpler certificate at delta=.00061. `FlagPersistence/JointBudget.lean` adds four algebraic proof drafts (not a formalization of the entire graph argument). No Lean compiler is present; no external review. To reproduce: `python analytic_repair.py`, `python certify.py 0.00065`, `python certify.py 0.00066`, `python certify.py 0.00067`. The .00067 test is expected not to pass the area criterion.
