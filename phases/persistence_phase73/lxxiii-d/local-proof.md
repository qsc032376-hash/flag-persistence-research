# Uniform quadratic loss with no D/t case split

Notation and upstream analytic dependencies are from Junqi's [effective-radius notes](https://github.com/qsc032376-hash/flag-persistence-research/tree/a8a9e86855b1ac9dbb28fabc0ff59a4345a64297/workstreams/junqi/effective-local-radius): the actual-edit reduction, trimmed ordinary receipt, signed one-root and two-root receipts, split curvature and exact ideal-star bounds. Below, old estimates are invoked through their stated geometric or numerical conditions, not by applying the old final theorem at a larger radius.

## 1. Setup

Let s be the prescribed-size unordered edit distance, 0 < s <= 10^(-4039). In the actual-edit reduction take an initial cut with cost at most 2s. Write tau=10^(-54), rho=tau/2, and H=10s/tau. Let t be the residual mass in core units, a the normalized smaller core side, D the ordinary missing area, p0=a/(1+t), h=|p0-alpha_*|, m=a-E_nu[d_A] and N=D+tm. The expectation uses the conditional root probability nu, and m>=tau, with the usual t=0 convention. Put N'=N/(1+t)^2. The reduction gives t,D,h,|a-alpha_*| <= H and s <= h+(5/2)N'. Also V=(1+t)^4 q, G=(1+t)^4 F(p0).

Consider only V>=G-8N^2; the reduction to this test is justified in Section 4. Define the ordinary deficit R=F(a)-D^2/2-P0. The ordinary comparison gives R>=0, and the endpoint expansion gives

    R <= t/2 + 3t^2/4 + t^3/3 + 3t^4/32 + 8N^2.

In fact D+R<=H: the actual-edit bounds give D<=8s, t<=32s/(15tau) and N<=D+t. This also gives the ordinary corridor and trimmed receipt: I<=2R, X<=250R, x0<=10^6 R, and I_+ + Z <= R for Z the averaged nonnegative root charge over any subset of roots. The corridor test I<=R+sqrt(D)<10^(-8) and the late-fill missing-degree test in the signed-square proof hold on this domain.

## 2. Sharpened common-clock projection

Write E=H^(1/12). In the constructive root projection of PR #9 the actual and ideal radial paths at the same internal clock have sup displacement K0<=4H^(1/6). Use the same heavy ranks (threshold eta=H^(2/3)) and let P_A,P_B denote contacted mass outside the heavy sets, and g_A,g_B their positive excess over the respective actual radii. For u=a-x,v=b-y, that proof gives

    integral [P_A P_B + (v g_A+u g_B)/2] <= 7H^(1/3).

First measure advance against the **actual radii** in the same rank order, not the ideal radii. These masses U_A,U_B are at most u,v and at most P_A+g_A,P_B+g_B, respectively. Replacing P_S by min(P_S,U_S) in the product estimate gives U_A U_B <= P_A P_B+v g_A+u g_B, so its integral is at most 14H^(1/3). If both advances are at least w after some cut, both stay at least w/2 for the next w^2/8 units of internal clock, because contact persists and each radius increases by at most sqrt(2 times the clock increment). There is that much remaining clock since both respective residual widths are at least w. Thus their minimum is at most (448H^(1/3))^(1/4). Transferring to the ideal radii adds at most K0 to this minimum, giving <=7E. The forbidden-interval repair of the original projection therefore bounds the CDF and degree changes by 20E (including the sqrt(H) small-contact cleanup). It still uses the same common internal clock for each root.

For the lost root-original reward, use u<=10v+11K0 (and the symmetric bound v<=10u+11K0). Since g_A<=u,

    g_A^2 <= 10 v g_A + 11 K0 g_A
          <= 10 v g_A + g_A^2/2 + (121/2) K0^2.

Thus the integral of g_A^2 is at most (280+1936)H^(1/3), and likewise for B. The heavy live-original mass is at most sqrt(2g_A+2eta) on the chosen side by the missing internal rectangle; its integral is at most sqrt(2)*2216^(1/4) E + sqrt(2eta). In the original projection's reward comparison, the contact discrepancy is bounded by (28E+sqrt(H))ab+2K0+4sqrt(eta)+2D/eta, fill reward by D, demoted originals by 14E+sqrt(D), the cuts with opposite contact by D/sqrt(H), and the ideal-clique mismatch by K0+sqrt(2eta) plus the heavy live-original bound. Summing on the stated domain gives loss at most 100E. The repair thresholds and this bound apply also to one-sided limits at a contact burst.

## 3. Shared signed receipt

Call roots good if J_z>=J0-E, with J0=4F(a)-aF'(a); let beta be the bad conditional probability. The ideal tolerance on the good roots is at most 102E since |F'(a)|<=2H, and the ideal degree margin is at least rho.

Two bounds from the proof of the ideal-star lemma are useful here. Positive B lead is at most 2020 times the tolerance, and at y>=w the A deficiency is at most 1640 times the tolerance divided by w (the weighted A deficit is at most 7*101 times tolerance, and a>=.432). In the initial pure-B stage, the weighted lag integral is at most 1515 times tolerance / rho, and a lag k at radius y costs at least a k^2/2 from preceding ranks between y-k and y. Hence the early lag is at most sqrt(7020 times tolerance / rho). These inequalities hold after demoting any B originals as in the ideal-star lemma, which does not change the contact clock. The same stage covers actual y=.1 after the radius comparison.

Put delta=10^9 E, p=10^4 delta, and v0=10^31 sqrt(E). Good roots have d_B<=delta, positive B lead <=delta, and A miss <=delta for actual y>=.1; indeed the ideal y at such a cut is >=.05. Also C_B>=.05 at actual y=.1 and thereafter by monotonicity. These are the conditions needed in the one-root proof: in the bad A-contact region y<.1 the old x corridor ensures u,v>.4; when C_B<(tau/2)y it is again y<.1 and x<=x0<tau/2, permitting the original signed payment. Its favorable-region test uses 2delta/p=.0002 and the terminal region still uses K0<.0001. Retain the actual good-root charge Z in the favorable square-root estimate instead of replacing it by R. Bad roots have J_z<J0-E and D<=H<<E, so provide spare loss beta E/2. Averaging gives

    J <= J0 + sqrt(2 I_f I_+) - mD + (5p+10delta)D
        + 10^6 sqrt(delta Z) + (10^7/tau)R - beta E/2.

Here I_f<=1 and I_++Z<=R. Combine the two radicals by Cauchy before optimizing the single ordinary deficit -R. This costs at most t^2[I_f/2+(10^7/tau)t+5*10^11 delta], since (10^7/tau)t<=1/2. In particular the additional term is linear in delta.

At the single common clock v0^2/2 the ideal path is the pure-B stage, with y_*=v0. The early lag, lead and CDF errors imply v0/2<=C_B<=3v0/2 and A deficiency <=v0 on every good root at that cut. In the two-root receipt, evaluate at this clock (not separately for each root); the error is at most 3v0+2beta+2D/v0+v0^2/4 <= 4v0+2beta. Terms of order three and four are bounded by t^3/3+3t^4/32. Subtract the normalization expansion of G; the structural terms remaining are

    -D^2/2 - tmD - t^2 m^2/2 = -N^2/2.

The error other than 2beta t^2 and -beta t E/2 is bounded by 10^140 sqrt(E) N^2. Indeed its ratio to N^2 is at most

    (5p+10delta)/tau
    + [4v0+5*10^11 delta+(10^7/tau)H+H/3+3H^2/32]/tau^2,

using tm<=N, D<=N, and t<=N/tau for t>0. At t=0 the ordinary comparison suffices. Dividing by sqrt(E) makes the bound nondecreasing in H, so checking H<=10^(-3984) at the endpoint is sufficient. Since 2t<=E/4, the bad-root penalty also pays 2beta t^2 and leaves beta t E/4. Set B=1/2-10^140 sqrt(E). The remaining bad-root penalty is at least B[(N+b beta t)^2-N^2], since N,t<=H and (3/2)H<=E/4, with b=1-a. We obtain V<=G-B(N+b beta t)^2.

## 4. Edit and conclusion

The same comparison cut as in PR #9 yields

    s <= h + [N + t(delta + b beta) + t^2/2]/(1+t)^2
      <= h + C (N+b beta t)/(1+t)^2,    C=1+10^64 E.

The last inequality uses (delta+t/2)/tau<=10^64 E. Let A=K/2-H, with K=-F''(alpha_*). Taylor's theorem and the certified |F'''|<2 imply F(p0)<=B_*-Ah^2. Set c=AB/(B+AC^2). Any contender q>=B_*-c s^2 passes the initial performance test: maximize c(h+(5/2)N')^2-Ah^2 over h to bound F(p0)-q by [25B/(4C^2)](N')^2 <=8(N')^2. Orders outside that test already satisfy the desired result.

For orders inside the test, let W=(N+b beta t)/(1+t)^2. The identity

    (B+AC^2)(Ah^2+BW^2)-AB(h+CW)^2 = (AC h-BW)^2

gives B_*-q>=c s^2. As s tends to zero, c=K/[2(1+K)]-O(s^(1/24)). The endpoint rational bounds imply c>=0.1598167563 throughout the radius. If s=0, use target cuts of arbitrarily small positive cost bound and the same analysis with that external scale. This is an edit-local theorem only.
