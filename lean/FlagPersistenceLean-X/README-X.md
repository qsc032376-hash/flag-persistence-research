# Lean-X — near-Mantel cut repair and a strict chain-independent global upper bound

Research draft, not externally reviewed. We work with the maximum Q of the sum of nontriangular edge counts, using the normal form of Phase VII and the asymptotic equivalence to first-Betti persistence and static envelope of Phase VI. Those earlier arguments and the cited extremal theorem are dependencies, not newly formalized here. We prove a new unconditional (within that framework) upper bound, not the complete-bipartite conjecture.

## 1. Cut repair for arbitrary dense triangle-free H
All masses and degrees in the proof are normalized by n or n² as appropriate. Suppose h=e(H)/n²≥1/4−δ. Pick a maximum-degree vertex, let A be its neighborhood (independent), B its complement, a=|A|/n. Let I be the internal edge mass of B, D the missing cross-edge mass. Summing degrees over B gives h+I≤a(1−a). Hence I≤δ−(a−1/2)², D≤2δ, and a≥1/2−sqrt(δ). Write m_v for the normalized missing cross degree of each vertex v in B, and c_v=a−m_v. The sum of m_v/n over B equals D.

Let Z⊂B be vertices with m_v≥a/2, z=|Z|/n. The remaining B\Z is independent: two endpoints of an internal edge have disjoint A-neighborhoods, hence their missing degrees sum to at least a. Put D_g=(1/n) Σ_{v in B\Z} m_v≤D−az/2. For u∈Z, write d_g(u) for its normalized degree to B\Z. Each such neighbor misses all A-neighbors of u by triangle-freeness, giving c_u d_g(u)≤D_g. Move u to A iff c_u≤d_g(u), leaving other vertices fixed. The resulting cut has internal original edge density I' at most z sqrt(D_g)+z²/2: edges between Z and the two unchanged sets incur min(c_u,d_g(u)), and edges within Z contribute at most z²/2. Since 0≤z≤2D/a, use r=az/(2D)∈[0,1] (D=0 trivial), and r²(1−r)≤4/27, which follows from (r−2/3)²(r+1/3)≥0. Therefore

I' ≤ [4/(3 sqrt(3))] D^(3/2)/a + 2D²/a².

For the new cut, write side sizes a'=1/2+s, b'=1/2−s, and missing cross mass D'. Then s²+D'=1/4−h+I'≤δ+I'. This gives the explicit near-Mantel bipartite repair O(δ^(3/2)); no novelty claim for the asymptotic stability order. Importantly the cut now need not have an independent side. All internal edges of the *prefix* are counted in I'.

## 2. A chain-independent suffix bound
In any later G⊇H, count only live original edges. In a normal suffix these are all the nontriangular edges. Let t=e(G)/n², η>0, and x,y be the proportions of vertices on the two sides having normalized internal G degree >η. Write w=x+y and z=x²+y². Every internal edge either joins high-degree vertices or has at least one low-degree endpoint, so

t ≤ 1/4 + z/2 + η(1−w).

For a live cross edge uv, every internal neighbor of u must be a missing cross-neighbor of v, and conversely. Thus if u is high, v has missing cross degree >η. On each side at most D'n/η vertices have such missing degree, because G has no more missing cross edges than H. Cross live edges with at least one high endpoint are at most (x+y)D'n²/η; other cross live edges at most (a'−x)(b'−y)n². Internal live original edges at most I'n². Consequently

L ≤ (a'−x)(b'−y)+w D'/η+I'
  ≤ 1/4−w/2+xy+I'+(δ+I')w/η+s(x−y)−(1+w/η)s²
  ≤ F(w,z) := 1/4−w/2+(w²−z)/2+I0+(δ+I0)w/η+(2z−w²)/(4(1+w/η)),

where I0≥I' is any upper bound and the last inequality completes the square. The identity (x−y)²=2z−w² was used. The sign in s(x−y) is correct for a'=1/2+s. This bound applies to every suffix state without specifying a live-target chain. Constraints are 0≤w≤1, w²/2≤z≤w², z≥2(t−1/4−η(1−w)).

## 3. Two independent rational certificate methods
F is nonincreasing in z for w≥0. For δ=1/2000, I0=63/10^6 via section 1 with D≤1/1000, a≥477/1000 and sqrt(D)≤317/10000. Fix η=1/25 and t∈[.369,.3695]. Partition w into 10000 equal intervals [l,r]. Put Z=max(l²/2,2(.369−1/4−η(1−l))). Discard Z>r². Otherwise F(w,z)≤F(w,Z)≤1/4−l/2+r²/2+I0+(δ+I0)r/η−Z/2+(2Z−l²)/(4(1+l/η)). Last numerator upper bound is nonnegative. `certificate.py` verifies all 10000 intervals exactly. The maximum bound is 7782346619/191760000000 < .0407. Static construction with u=53/20 has t*=7614881/20595362>.3695 and E*=424000/10297681, so static deficit area exceeds 2.95e−7 > δ²/2=1.25e−7.

Stronger method: for t0>1/4+η write k=t0−1/4−η. Feasibility forces w≥r0=η+sqrt(η²+2k). Substitute z=max(w²/2,2k+2ηw). The breakpoint is r1=2η+sqrt(4η²+4k). For r0≤w≤r1 the substituted function equals a quadratic (leading coefficient 1/2) plus η(4k−5η²)/(4(w+η)) (and affine/constant terms); its second derivative is 1+η(4k−5η²)/(2(w+η)^3)≥0 when 4k≥5η². For w≥r1 the function is 1/4−w/2+w²/4+I0+(δ+I0)w/η, also convex. In the range checked 0<r0<r1<1. Thus the maximum is at r0,r1,1, with respective values

1/4−r0/2+I0+(δ+I0)r0/η+r0²/(4(1+r0/η)),
1/4−r1/2+r1²/4+I0+(δ+I0)r1/η,
I0+(δ+I0)/η.

All square roots are enclosed using integer square roots at resolution 10^−10. The endpoint bounds use lower values for negative terms and denominators, upper values for positive terms. `analytic.py` chooses among rational η=.032,.033,...,.052, uses the repair bound with coefficient 77/100>4/(3sqrt(3)), and divides u∈[2.5,2.85] into 350 bins. The Phase VI parameter t(u) is increasing and E(t(u))=u/(1+u²)^2 decreasing; the static envelope on each bin is at least its right-end value. The suffix bound at the left end is valid throughout the bin. Summing positive differences times exact bin lengths gives a certified area deficit. For δ=.00057, 188 positive bins, the exact sum is >6.22e−7 >δ²/2=1.6245e−7. Smaller tested δ pass too; .00058 and .00059 do not pass this test, not impossibility results.

## 4. Global upper bound
For a normal-form optimal Q filtration, if h<1/4−δ, the live count never exceeds h, giving deficit area at least δ²/2 from E(t)=t on [1/4−δ,1/4]. Otherwise the cut repair and later-time certificate apply; the area deficit from the static envelope exceeds δ²/2. Elsewhere use the previously established uniform static bound T(G)/n²≤E(t)+o(1). Uniform asymptotics and Riemann sums imply

C ≤ 1/48+π/128−3249/20000000000 = 0.04537686348950359...

(the weaker first certificate gives subtraction 1/8000000). Here δ=.00057 and δ²/2=3249/20000000000. Relative to Phase VIII subtraction 9/1250000000, the subtraction factor is 22.5625. Absolute improvement over Phase VIII is 1.5525e−7; the gap to the complete-bipartite benchmark is still about .00165. The previous lower benchmark .04372729422 is numerical; the earlier certified strict lower bound is .0437272. No exact finite-n Betti upper is claimed.

## 5. Reproduction and limitations
Run `python certificate.py` and `python analytic.py`. Only Python standard library required; all certified quantities computed as exact rational numbers. The second method is analytical in w, not a numerical optimizer. `FlagPersistence/DenseCut.lean` contains algebraic supporting proof drafts only, not the graph-theoretic or external-theorem formalization. Build attempt recorded separately; no Lean kernel certification. Prior Lean files copied from IX, not all past experiments. No external peer review or novelty certification. References: Phase VI–VIII notes (included), Beers–Botnan, SoCG 2025 DOI 10.4230/LIPIcs.SoCG.2025.14; Gruslys–Letzter, arXiv:1605.00528. Next: extend the chain-independent inequality away from near-Mantel density, using additional structural constraints or an effective partition with more than two parts. 
