# L — Bilateral coupling and surplus-multiplier certificates

Scope: finite triangle-free H, suffix state J, live original edges. The new inequalities are unconditional. The leading-order bound uses XLVI's cut repair, the established static nontriangular-edge envelope, and Junqi's asymptotic transfer. No Lean kernel verification or external review.

Theorem: C* <= 1/48 + pi/128 - 3607123/400000000000 = .04536800813200359... . This improves XLIX by .0000010960335. Equality with B* is not proved.

## 1. General bilateral dual

Retain all notation from XLVIII and XLIX. In particular x>=y>0, A0=r/(2y), B0=s/(2x), K=2(A0+B0), c=x/y, c'=y/x, base=(1-x^2-y^2)/2. d0,d1,d2,d3 are missing masses on XY,RY,XS,RS and l0,l1,l2,l3 are live masses. Lc=sum l. Write P=d1^2/(2y^2)+d2^2/(2x^2).

Take beta1 in [0,c], beta2 in [0,c']. The two coupling lemmas of XLIX (the second obtained by exchanging sides) allow convex combinations of the two upper bounds on e_J(R,X) and e_J(S,Y), with respective weights beta1/c and beta2/c'. Thus the unsimplified bound of XLVIII acquires the additional term
 -beta1*l1-beta2*l2+(beta1*r/x+beta2*s/y)*d0+(beta1+beta2)*d3.

For any u1,u2 satisfying
 u1>=max(0,K-A0-beta1), u2>=max(0,K-B0-beta2), u1+u2>=K,
 the live terms are bounded by
 (K-A0-beta1)l1+(K-B0-beta2)l2+K*l3
 <= u1(l1+l3)+u2(l2+l3)
 <= u1(d1+d3)+u2(d2+d3).
All inequalities follow from nonnegative live counts and the bad-support constraints. Inserting this gives the finite master
 T <= base-K*Lc + C0*d0+C1*d1+C2*d2+C3*d3-P,
 C0=-1+beta1*r/x+beta2*s/y,
 C1=c+A0-1+u1,
 C2=c'+B0-1+u2,
 C3=-1+beta1+beta2+u1+u2.
This contains XLIX and is valid even if the sum of coupling weights exceeds K/2. The earlier limit was only a sufficient choice for discarding the l3 term, not necessary for a certificate. For arbitrary theta1,theta2>=0 and D<=D0, Lc>=L, taking tangents to the two squares gives
 T<=base-K*L+(theta1^2*y^2+theta2^2*x^2)/2
       +D0*max(0,C0,C1-theta1,C2-theta2,C3).
The zero branch is required for substituting D0. This gives a family of linear duals with a quadratic tangent cost. No optimization over the parameters is asserted to be exact for the graph problem.

For beta1+beta2<=K/2 and each beta_i within its indicated range, choose u1=K-A0-beta1,u2=K-B0-beta2. They are nonnegative and their sum >=K. The coefficients then simplify to C1=K+c-1-beta1, C2=K+c'-1-beta2,C3=3K/2-1. The first executed integer test enumerates every integer pair of beta weights in units 1/(2xy) in unnormalized vertex counts. This checks the state inequality retaining both squares.

## 2. A one-parameter surplus choice for global certificates

We use the new general dual with beta2=0, and
 beta1=min(c,K/2+tau*B0), 0<=tau<=1.
Since K/2+B0=K-A0, u1=K-A0-beta1>=0. Set u2=K-B0+lambda, where lambda=max(0,beta1-K/2). Then u1+u2>=K and 0<=lambda<=tau*B0. Consequently
 C0<=K-1,
 C1<=max(K/2+c-1-tau*B0,K-1),
 C2<=K+c'-1+tau*B0,
 C3<=3K/2-1+tau*B0.
The first follows from beta1<=c; the second from min in beta1; the others from lambda and the exact dual formulas. This is a new admissible tradeoff: the main d1 coefficient can decrease by tau*B0 while the d2,d3 coefficients may increase by tau*B0. Both tradeoffs are counted; no overlap of omission budgets is assumed.

Using theta=theta1>=0, theta2=0, get the explicit upper bound
 T <= base-K*L+theta^2*y^2/2 + D0*max(
   0,K-1,K/2+c-1-tau*B0-theta,
   K+c'-1+tau*B0,3K/2-1+tau*B0).
The alternative K-1 branch of C1 after subtracting theta is safely bounded by the existing K-1 branch. Keeping c'=y/x rather than replacing it by 1 helps when the supports are imbalanced. This certificate and XLIX can be used by taking the minimum of their valid upper bounds.

## 3. Outward-rounded interval implementation

Reuse the 10^9 scale, joint cut budget, split/support boxes, and lower K evaluation from XLIX. In a split cell [al,au] and support box [xl,xu] times [yl,yu], clip yu<=xu as before. Use
 blo=max(0,1-au-yu)/(2*xu) <= B0 <= max(0,1-al-yl)/(2*xl)=bhi
 with outward integer rounding, since s=1-a-y>=0. Also c'<=min(1,yu/xl), and c<=xu/yl. Test tau=1/4,1/2,3/4,1. The new B1 branch subtracts D0*tau*blo from the old XLIX B1; B2 and the exact c' branch add D0*tau*bhi. The other two branches are base-(L-D0)K-D0 and base-LK. All products subtracted from bounds are floored, all additions are ceiled. The tangent cost uses upper y, and theta is any nonnegative choice; code selects a rational in units 1/1000, clipped at 100. The formula is valid even if an upper coefficient falls below zero, because the zero branch is explicitly included. The implementation first tests the XLIX inequalities, then the four new choices. L>2D0 ensures the K coefficients subtracted from all branch bounds are nonnegative. Failed boxes never certify a time bin.

## 4. Executed certificates and global coverage

Use XLVI's cut repair exactly as in XLIX and the same late parameter grid [2.2,3.3] with rational gap list. The following five executed certificates suffice (all areas rounded down, boxes include failed branches):
delta | split cells | v step | I0 upper | successful bins | boxes | late area lower numerator at 10^12
.004 |128|.01|.000516578|54|38133448|17392354
.00418 |256|.005|.000556182|62|101477552|3125191
.00422 |256|.005|.000565164|35|86024802|504747
.00423 |256|.005|.000567420|24|80383452|195454
.004235 |256|.005|.000568549|16|78961047|73975
Additional .0041 and .0042 runs yielded positive lower areas; .00424 and .00425 credited zero bins. These latter failures are not counterexamples.

For actual prefix deficit d=1/4-h use the same disjoint prefix loss d^2/2 and early suffix loss from XLIX, integrated on [t(1),t(1.03)] with 300 rational right-endpoint cells. At .004235 the latter has lower numerator 50195 at scale 10^12. Set A=(.004235)^2/2+50195/10^12=3607123/400000000000. The exact global_check.py combines each late lower bound at its upper defect endpoint with the prefix and early lower bounds at its lower endpoint. The six disjoint density cases give lower losses:
 d<=.004: .000017392354
 .004<d<=.00418: .000011167462
 .00418<d<=.00422: .000009289205
 .00422<d<=.00423: .000009149315
 .00423<d<=.004235: .000009070441
 d>.004235: .0000090178075
Each >=A. Prefix, early and late intervals are disjoint; none of these losses is counted twice. Integrate the previously established static envelope, whose integral is 1/48+pi/128, and apply the uniform asymptotic error estimates and sampling transfer. This gives the stated leading bound.

## 5. Executed finite tests

Two independent JavaScript loops, enumerating all nonempty labeled triangle-free H on n=3..5, every suffix subset, and all nontrivial cuts modulo side exchange. Counts cumulative: 433 graphs, 42,734 states, 636,218 cuts, 25,949 with both supports nonempty. The bilateral dual with total coupling weight <=K/2 was checked with both squares for every grid pair. 1,530 support states obtained a strictly better linear maximum than XLIX (best gain 1/4 edge). The surplus choices tau=1/4,1/2,3/4,1 and theta=0 or 1/4 were checked by integer arithmetic in 207,592 comparisons; 5,640 states had a strictly better linear bound than XLIX. All assertions passed. An initial script failed to parse due to a reused variable name; the corrected script was rerun in full. These checks are for local state bounds, not full Q* optimization and not a proof by enumeration for arbitrary n.

## 6. Reproduction and remaining gap

g++ -O3 -std=c++17 box.cpp -o box
python3 certify.py .004 128 10
python3 certify.py .00418 256 5
python3 certify.py .00422 256 5
python3 certify.py .00423 256 5
python3 certify.py .004235 256 5
python3 global_check.py
node verify.js

The integration checker combines recorded lower numerators; rerun the five searches for independent reproduction. No claim of verified novelty, full formalization, or solution of the global equality. Main only, collaborators' branches unchanged. The existing paper has not been updated.
