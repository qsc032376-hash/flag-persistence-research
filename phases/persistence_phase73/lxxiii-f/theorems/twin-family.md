# LXXIII-F final: closed form for a growing connected family

Let H_n have the core edges 03,12,23 and both edges P_i=0i and R_i=1i for each i=4,...,n-1. This is C5 with one independent twin class of size k=n-4, and the entire residual interaction graph is connected. For every n>=5 the exact designated-original lifetime score is

     Q*(H_n) = (n-3)(n^2+5)/3.

This is not the unrestricted maximum on n vertices and is not a Betti calculation. The preceding F closure package covers the general window envelope and a different family obtained by adding isolates.

## Reverse-cover weights
Put h=2k+3 and r=3+2k+C(k,2). The exact forward score of any suffix equals h(h+1)/2 + h*r minus the sum of the reverse times needed to hit every missing-action witness mask of each original. Sorting those cover completion times yields a chain of increasing original subsets. If a subset S needs at least tau(S) actions to hit its masks, its rank in the chain contributes at least tau(S). Consequently maximizing the sum of deficiencies Delta(S)=r-tau(S) along a chain supplies an upper bound on Q minus the prefix area. In this example the upper bound is attained.

A subset is described by o empty leaves, p P-only leaves, q R-only leaves, and the selected subset of A=03, B=12, C=23; remaining leaves are double. Use x,y,z for membership of actions 01,02,13 in a hitting set. Each leaf pair with at least one selected leaf is forced, so it contributes C(k,2)-C(o,2) used actions. For x,y,z, the requirements are x=1 if a leaf original is selected; A requires y and (x or z); B requires z and (x or y); C requires y and z. A P-only leaf saves one of its two private actions iff y=1 and B is not selected. Analogously R-only iff z=1 and A is not selected. Double leaves save none. Empty leaves save g private actions: g=0 if both A and B are selected, g=1 if the core selection is nonempty but does not contain both A,B, and g=2 if the core selection is empty. These are exact by enumerating the two private actions 2i,3i. Thus Delta is the maximum over the feasible x,y,z of

     C(o,2) + 3-x-y-z + p*[y and not B] + q*[z and not A] + g*o.

When no leaf original is selected, the three core-only ranks have cost at least k+2, k+2, 2k+2 respectively. The empty set is not charged.

## Uniform early-rank bound
For rank j <= 2k-7, write 2k-j=2u+delta, delta in {0,1}. Let s be the number of selected core edges. Then p+q=2u+delta+s-2o. With a nonempty leaf selection x=1. We show Delta <= B_u=C(u,2)+2u+2:
* s=0: o<=u. If p+q=0 this is immediate. Otherwise at most p+q-1 saving can remain after paying for y,z, giving the bound C(o,2)+1+2u+delta.
* For A-only, B-only, C-only, AC, BC, at o<=u the expression is bounded by C(o,2)-o+2u+delta+2. This convex quadratic in o is at most B_u at both endpoints 0 and u (u>=3). The only other possible case is o=u+1. For one selected core edge this requires delta=1 and p+q=0, yielding at most C(u+1,2)+(u+1)+1=B_u. For AC/BC, p+q=delta and the core-action saving is zero, also giving at most B_u.
* For AB and ABC the deficiency is C(o,2). Since o<=u+2 this is at most B_u.
For ranks with no selected leaf, the core-only costs above imply the same bound. This establishes the desired early rank contribution pointwise.

## One fixed terminal certificate
For k>=10, start at j=2k-6. All such states have 2o+p+q=6+s, hence o+p+q<=9, so at least one leaf is selected both there and at all later ranks. The ten remaining charges, including the starting rank's, now depend only on the bounded integers (o,p,q) and the three-bit core selection, not on k. The pure-integer recursion in verify.py checks all 181 initial quadruples and all subsequent legal additions; the maximum sum of Delta on this terminal interval is 38. The path that takes leaf originals in pairs before the core achieves terminal deficiencies 11,7,7,4,4,2,2,1,0,0, also totaling 38. Ranks prior to the terminal interval were bounded independently above. For k=1,...,9 the same exact local formula gives a finite full chain table, checked in verify.py.

## Attainment and simplification
Forward, insert 02,13, then for each i=4,...,n-1 insert 2i,3i and all pairs to earlier leaves, then 01. The first two steps kill A,C and then B. Both originals of leaf i die at 2i; no other new deaths occur in that block. In reverse each leaf pair in group t=1,...,k completes at 1+2t+C(k,2)-C(k-t,2), and the final core completions cost r-1,r,r. The sum of reverse times is 3r-1+2k+2k(k+1)(k+2)/3. Substitution gives the stated formula and certifies the exact endpoint. The accompanying direct chronological verifier separately plays the order with integer adjacency bitsets, including 100, 200, and 300 vertices. The independent count-state implementation in crosscheck/family.js uses a different recurrence and directly checks the finite large examples.

## Old-grid provenance, separate from the theorem
The recorded eight-clock values came from a pasted report; the original parameter box, recurrence/reward code, and executable inputs were not recovered. With the stated assumptions that each tick increments one coordinate and all eight coordinates reach either 240 or 64, the reported 864 ticks imply exactly two long clocks and six short clocks, and 241^2*65^6=4,380,404,586,390,625 candidate states. Knowing dimensions and the reported fractions does not determine any weights or constraints. The four-clock LXV–LXVI archive is not the missing eight-clock replay.
