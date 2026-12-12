# An effective upper for the direct two-root coefficient

**PROVED — ANALYTICAL.** The cut inequality (1) below holds at every actual reference cut after the original prefix, with arbitrary exceptional neighborhoods, exceptional-to-exceptional originals, and ordinary omissions. Its consequence (3) uses just one early cut for estimates on a possibly heterogeneous population. Individual stars can be compared to different ideal witnesses. One never needs to realize those ideal witnesses simultaneously.

Use ordinary vertex mass one, a bipartite ordinary prefix with sides $A,B$ of masses $a,b=1-a$, $h=ab$, and ordinary missing mass $D$. Give exceptions their normalized conditional vertex measure $\nu$ of mass one. Their physical mass $t$ is accounted for by the factor $t^2$ on $P_2$. The coefficient $P_2$ counts successful pairs of disjoint edges involving two ordinary vertices and two exceptions, in unordered-edge units. The first edge must be original and alive through the second event. Sort the ordinary originals first; the total original-pair area and every suffix state are preserved. The ordinary internal clock has duration $T=(a^2+b^2)/2$. For vertex $z$ of the exceptional population write $d_A(z),d_B(z)$ for its original degrees into the two ordinary sides and use a bar for the $\nu$-mean. Define the benchmark
$$
 P_f=\frac{ab}{2}+a\bar d_A-\frac{\bar d_A^2}{2}
     =\frac a2-\frac{(a-\bar d_A)^2}{2}.
$$

## 1. One chronological cut

Fix a single cut of the **reference** order after all originals. Write $\sigma$ for the ordinary internal mass already inserted and $M$ for the ordinary cross mass still missing there. Let $C_A(z),C_B(z)$ be the masses of $z$'s present ordinary contacts at this cut, $m(z)=a-C_A(z)$, and $l_A(z)$ the mass of its still-live original edges into $A$. Then
$$
 P_2-P_f\ \le\ \bar d_B+\bar d_A\bar C_B+
          (b-\bar C_B)\bar l_A+\sigma/2+
          (T-\sigma)\min\{1/2,\bar m/a\}.                       \tag{1}
$$
For any $k>0$,
$$
              \bar l_A\le a\,\nu\{C_B<k\}+M/k.                     \tag{2}
$$
The cutoff need not be a continuity point of a projected star clock. In a gap in the ordinary internal births, the actual reference time determines which contacts and fills have occurred. Equations (1)–(2) hold also in finite orders for the four-distinct-endpoint coefficient, dividing by $n_C^2 n_E^2$ and using the actual finite duration $T$ of the ordinary internal pairs. Repeated-label credits in the full finite score enter the separate whole-graph $O(1/n)$ comparison; dividing this error by $t^2$ need not give a small coefficient when few exceptional vertices remain. The continuum version uses the conditionally sampled unary star marks where necessary.

**Proof.** An ordinary original on an exceptional–exceptional event contributes at most $(h-D)/2$, since exceptional unordered pair space has mass $1/2$. In the reverse direction, exceptional–exceptional originals on ordinary fill events contribute at most $D/2$. This cancels the $-D/2$ in the preceding upper. The ordinary original-prefix events precede them. Up to the chosen cut the remaining ordinary internal events can earn at most $\sigma/2$ on exceptional–exceptional originals. If such an original $zz'$ survives at the cut, its ordinary $A$ contact sets are disjoint, so $m(z)+m(z')\ge a$. Thus its unordered live mass is at most
$$
 \frac12\iint\frac{m(z)+m(z')}{a}\,d\nu(z)d\nu(z')=\bar m/a .
$$
The trivial $1/2$ upper is also valid. A dead edge cannot regain credit in the remaining $T-\sigma$ units. In a random-mark representation fix both exceptional types and sample the common ordinary endpoint with its two conditional marks. Positive intersection of present contacts forces a triangle; the elementary two-set measure bound still applies to their marginal sizes. The edge joining these exceptional types may be correlated with both degree profiles.

For distinct exceptional-to-$A$ original pairs the earlier original can earn on the later one at most once. Exchanging the two disjoint pairs gives the upper $\bar d_A^2/2$. The available nonoriginal exceptional-to-$A$ event mass is $a-\bar d_A$, costing at most $\bar d_A(a-\bar d_A)$. An exceptional-to-$B$ original on any exceptional-to-ordinary event costs at most $\bar d_B(a+b)=\bar d_B$. Finally split exceptional-to-$A$ originals on exceptional-to-$B$ events at the fixed reference cut: their two bounds are $\bar d_A\bar C_B$ and $\bar l_A(b-\bar C_B)$. These product uppers use independent sampled *disjoint pairs* at a common cut, without any independence assertion for edges with a shared endpoint or for the optimizing schedules of the roots. In finite samples the products may additionally include repeated vertices, which only increases the bounds. All positions in $P_2$ have now been counted, giving (1).

A live $zA$ original and a present $zB$ contact require their ordinary opposite pair to be missing. Hence $l_A(z)C_B(z)\le M$ for each typical $z$, again by independent sampling of its two ordinary endpoints and the triangle constraint. On $C_B(z)\ge k$ this bounds $l_A(z)\le M/k$; on the complement use $l_A(z)\le a$. This proves (2). No contribution from an internal exceptional original has been discarded at a cost proportional to its original density.

## 2. An explicit tolerance for the exceptional population

For $.432\le a\le.433$ and $0<w\le1/10$, suppose at a common cut at least $1-\eta$ of the exceptional mass satisfies
$$
              w/2\le C_B(z)\le 3w/2,\qquad m(z)\le w .
$$
All other stars are unrestricted. Then
$$
             P_2\le P_f+3w+2\eta+2D/w+\sigma/2.                    \tag{3}
$$
Indeed $\bar d_B\le\bar C_B\le3w/2+b\eta$, $\bar l_A\le a\eta+2D/w$, and $\bar m\le w+a\eta$. In (1) the resulting coefficients of $w,\eta$ are at most $3(1+a)/2+T/a<3$ and $(1+a)b+ab+T<2$, respectively, and $2b<2$. Thus whenever $\sigma\le w^2$, $D\le w^2$, $\eta\le w$, the excess is at most $8w$. Conditional on the cut hypothesis this is an explicit modulus even if the entire exceptional internal graph is original subject to triangle-freeness. The error in the unnormalized score is $t^2$ times this bound.

Here is a useful interface with quantitative comparisons for **one star at a time**. Let $j_0$ bound the reward of all ideal comparison stars (for instance the larger of the two clone tangents in the relevant optimal aspect interval). Suppose that, apart from an exceptional fraction $\zeta$, each root has an ideal comparison of reward $\widehat J_z\ge J_z-e$ and that at the common cut its two actual contact masses differ from the ideal ones by at most $e_C$. For a nonnegative joint one-root shortfall $G\ge j_0-\bar J$, the good roots' integrated ideal shortfall is at most $G+e+2\zeta$. Indeed $J_z\le2$ directly from the available ordinary originals, contact mass and ordinary events, and $j_0\ge0$. Consequently, for any $g>0$, the fraction failing the projection or having ideal shortfall greater than $g$ is at most
$$
                    \eta=\min\{1,\zeta+(G+e+2\zeta)/g\}.            \tag{4}
$$
If the ideal one-root estimates at the corresponding early cuts give $|\widehat C_B-w|\le w/4$ and $a-\widehat C_A\le w/2$ at shortfall $g$, then $e_C\le w/4$ puts the remaining roots under (3). The ideal radius in this invocation may vary by root only when its proved interval still gives the two displayed inequalities. The comparison law for one root has no role in the calculation of another root's $l_A$ or the actual joint two-root term. In particular applying the individual comparison does not spend two incompatible ordinary losses. The case $D/t$ large does not require this precision: the raw tuple bound $P_2\le3/2$ gives $t^2(P_2-P_f)\le 3t^2/2$.

For an equivalent check directly from observables, take $e_-=\mathbb E(w-C_B)_+$ and $e_+=\mathbb E(C_B-w)_+$. Without separating bad types, substitute $\bar C_B\le w+e_+$ and $\bar l_A\le 2a e_-/w+2D/w$ in (1). If $\bar m$ is also known this bounds the direct error on a particular order using only its normalized averages. It remains essential that these averages refer to the same physical cut.

## 3. Why core deficit alone cannot give such a modulus

**DISPROVED — unconditional two-root extension.** Take the exact optimizing biclique at $a=\alpha_*$, and roots with zero original ordinary degree. Split the roots into two equal classes and designate all between-class pairs as original. Sort the core originals first, then these exceptional originals, of area $1/4$ in unit exceptional-pair measure. Insert *all* ordinary internal pairs in the optimum core order while every root is still disconnected from the core and both exceptional classes still have no internal pairs. Finish arbitrarily. This is an admissible designated-prefix order. Its first contact between the disconnected populations is free, so the suffix need not satisfy the triangle-creating condition used in the homological transfer. Its four-core coefficient is $F(a)$ and $D=R=0$. Core originals earned at least $ab/4$ on the exceptional original events; those exceptional originals then earn $T/4$ on ordinary internal events. Therefore
$$
          P_2\ge (ab+T)/4=1/8,
          \qquad P_2-P_f\ge (a-b)^2/8>0 .
$$
Its one-root coefficient is zero, because there are no root originals, all exceptional-to-ordinary events come after the ordinary originals have died, and the ordinary core order is unchanged. Thus an error bound vanishing just with $R,D,t,|a-\alpha_*|$ and the original root degrees is false even on an exactly optimal core. This does not contradict (3) or an upper for a jointly competitive total score: the order has a strictly suboptimal linear coefficient.

**Reproduction.** Run `python3 -BS workstreams/junqi/effective-local-radius/verify_two_root.py` from the repository root. The script takes every labeled triangle-free prefix in each listed ordinary/exception split, retaining the bipartite ordinary hypothesis, and every physical state extending the prefix. Two exact subset dynamic programs calculate the largest two-root count attainable through that state, independently of the receipt. It then tests (1) using exact fractions. The finite runs check counting conventions; the argument above proves the general inequalities. [Exact program](verify_two_root.py) · [Replay](two_root_replay.log)

## 4. A parameter-only bound on the defective chronological core

**PROVED — ANALYTICAL.** Here are simultaneous numerical cutoffs for (3). They use the [star projection theorem](EFFECTIVE_ROOT_CLOCK.md) and the [ideal star inequalities](IDEAL_ROOT_MODULUS.md). Assume the former's bipartite ordinary core and receipt hypotheses, in particular $I\le2R$, where $R=F(a)-D^2/2-P_0$. Suppose each actual root misses at least $2\rho$ mass of each side, $0<\rho\le1/4$. Let $H\ge R+D$, $0<H\le1$, $e=H^{1/24}$, and set
$$
 j_0=4F(a)-aF'(a)+|F'(a)|,\quad
 G=\max(0,j_0-\bar J),\quad
 \theta=\min\{10^{-10}\rho^3,10^{-10}\rho w^3,10^{-6}w^2\}.
$$
Use $0<w\le1/10$ such that $|F'(a)|\le\theta$ and $20e\le\min(\rho,w/4)$. Then all the actual coefficients satisfy
$$
 P_2-P_f\le 3w+2\min(1,(G+200e)/\theta)+2D/w+w^2/4.                \tag{5}
$$
In particular, $G+200e\le w\theta$ and $D\le w^2$ suffice for $P_2\le P_f+8w$. The requirement on the mean one-root reward $G$ is measurable for each order; for orders near the enlarged biclique benchmark it can be supplied by the explicit first-order comparison. Positive $t$ alone gives no such conclusion, as §3 shows.

To verify (5), project each typical star individually, at a loss at most $200e$ in its reward and displacement at most $20e$ in both contact CDFs and both degrees. Every such ideal star still misses at least $\rho$ of both sides. It earns at most $j_0$. The Markov bound (4) with $\zeta=0$ applies, as every star on an event of ideal shortfall greater than $\theta$ loses at least $\theta$ against the same $j_0$. Equivalently one can define the exceptional bad event only in terms of actual $J_z<j_0-\theta+200e$ and apply Markov to the nonnegative measurable quantity $j_0+200e-J_z$. This avoids a measurability assumption on the family of ideal representatives.

For a remaining root the ideal theorem applies with its parameter $g+|F'(a)|\le2\theta\le10^{-9}\rho^3$. At the single ordinary clock $\sigma=w^2/2$ the ideal path has $x_*=0,y_*=w$. Consequently its $B$ deviation is at most $(2\cdot10^7\theta/\rho)^{1/3}\le w/4$ and its $A$ contact deficiency is at most $2\cdot10^5\theta/w\le w/2$. The star projection uses this same internal clock, so the actual cut also has $w/2\le C_B\le3w/2$, $m\le w$. Choose the common reference cut at the end of any burst there, using the right-continuous CDFs on all stars. The ideal contact estimates hold even inside an ideal burst. Applying (3) completes the proof.

**Actual-edit specialization.** Apply the [reabsorption and contender estimates (1)–(8)](EFFECTIVE_EDIT.md) to a triangle-free prefix of actual edit $s$, absorption cap $0<\tau\le10^{-54}$, and an order with $q\ge B_*-s^2/100$. In this paragraph $t>0$; for $t=0$ the term $t^2P_2$ vanishes. Fix $\rho=\tau/2$, choose $0<w\le\rho$, and impose the fully explicit test
$$
 0<s\le \frac\tau3
            \left(\frac{10^{-10}\rho w^4}{300}\right)^{24}.         \tag{6}
$$
It implies the required $s\le\tau^2/32$. The contender estimates give $R+D\le H=3s/\tau$, $|F'(a)|\le H$, and $\mathbb E(j_0+200H^{1/24}-J_z)\le204H^{1/24}$. Thus $G+200e\le204e$ (if $G=0$ use $200e$ directly). Since $w\le\rho$, the minimum defining $\theta$ in (5) is $10^{-10}\rho w^3$. Consequently (6) implies $e\le w\theta/300$, $D\le H\le w^2$ and $20e\le\min(\rho,w/4)$. It follows that
$$
                 P_2\le a/2-(a-\bar d_A)^2/2+8w .                   \tag{7}
$$
This modulus holds at every ratio $D/t$ on the stated contender class. For example taking $\tau=10^{-54}$, $w=10^{-120}$, inequality (6) holds for $s\le10^{-13200}$, and (7) bounds the unnormalized two-exception error by $8\cdot10^{-120}t^2$. This is a radius for the direct coefficient; proving local rigidity there would additionally require the sharp signed one-root and ordinary-order estimates at that scale.
