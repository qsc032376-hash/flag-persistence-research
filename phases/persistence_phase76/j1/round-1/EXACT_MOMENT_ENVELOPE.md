# J1 — Exact sharp two-moment edit envelope near the optimum

Independent proof, no solver. Compared with PR 9 at 7c808e7, in particular second-order-rigidity/GLOBAL_EXCLUSION_BRIDGE.md §1 and e6-joint/LINEAR.md. We use their normalization, not the score estimate. Work on triangle-free graphons or the atomless blow-up of finite triangle-free graphs, with vertex mass 1/n and unordered pair mass 1/n². Write a=α*, b=1−a, c=b−a, h₀=ab, Δ=h−h₀, and σ=h−∫f²=h−4h²−V for normalized degree f. Let D_s denote edit to a spanning biclique of smaller side s. No score, minimum-degree or witness hypothesis.

**Global exact lower certificate.** On an arbitrary target cut A|B of masses a,b let m be missing cross mass, i_A,i_B the internal masses, i=i_A+i_B, and m_v,i_v the corresponding degrees. Put w_v=i_v−m_v. Then
\[
 c(m+i)=\sigma+2a\Delta+4c i_A+\int w_v^2.
\]
Indeed f=b+w_v on A and f=a+w_v on B, and ∫_A w_v=2i_A−m, ∫_B w_v=2i_B−m; expand. In particular
\[
 D_a\ge\max\{|\Delta|,(\sigma+2a\Delta+4\Delta^2)/c\}
\]
by Jensen since ∫w=2Δ. This identity does not need triangle-freeness.

**Sharp upper.** Assume ρ=|Δ|+σ≤0.0015. Put
\[
 x=(1-\sqrt{1-4h})/2,\quad y=1-x,\quad
 S=1-\sigma/h,\qquad Y_+=(S+\sqrt{S^2-4h})/2 .
\]
Then for every .422≤s≤x,
\[
 D_s\le h+s(1-s)-2sY_+ .
\]
For every admissible pair of moments this upper is attained by the biclique of masses h/Y_+ and Y_+ together with isolates of mass σ/h. In particular, for Δ≥0 this gives the exact upper envelope at the prescribed aspect s=a. When Δ<0 use D_a≤2x(y−Y_+)+(a−x)(1−a+x). In both cases
\[
 D_a\le 2x(y-Y_+)+|x-a|(1-|x-a|)=(2\sigma+|\Delta|)/c+O(\rho^2).
\]
At h=h₀ the sharp first-order interval is [σ/c,2σ/c]. The upper is exact nonasymptotically there, and both first-order endpoints are necessary.

**Maximum-cut estimates.** Take a maximum cut of masses p≤r=1−p, and now reuse m,i_A,i_B,i,m_v,i_v for this cut. Put k=r−p and H=h−i=pr−m. Averaging the cut around a uniform vertex's independent neighborhood gives crossing mass ∫f²=h−σ, so i≤σ. Thus H≥h−σ>.2439, m≤1/4−h+σ<.0061 and p≥.422, 0≤k≤.157. These numerical bounds use c∈[.1346,.135], 1−2x∈[.109,.157] and ρ≤.0015.

Each vertex has internal degree at most its cross degree by maximality. The product of these two degrees is at most m by triangle-freeness (a missing rectangle), hence i_v≤√m. Each internal edge in a side opposite mass u has endpoint missing degrees summing to at least u. Integrating gives ∫_A i_vm_v≥r i_A and ∫_B i_vm_v≥p i_B. Since ∫_A m_v=∫_B m_v=m,
\[
 i\le\sqrt m\,m/(pr)\le .33m,\qquad J:=\int i_v^2\le 2\sqrt m\,i .
\]
Put d=m−i=pr−h and t=p−x≥0. Then d=t(k+t), k+t≤1−2x≤.157, so i≤(.33/.67)d≤.078t.

For z_A=∫_A m_v² and z_B=∫_B m_v² the missing kernel U satisfies z_A/r+z_B/p≤m+m²/(pr): expand the squared L² norm of U−m_u/r−m_v/p+m/(pr) on A×B and use U²≤U. Thus z_A+z_B≤r m+m²/p. Expanding ∫f² and using the endpoint inequalities gives
\[
 \sigma\ge m-z_A-z_B-k i_A+k i_B-J
 \ge(p-m/p)m-(k+2\sqrt m)i\ge .40m-.32i\ge .40d .
\]
Consequently m≤3.3σ and k²=1−4h−4d≥c²−4Δ−10σ>.003, so p<.473.

**A row-degree lemma.** Consider a bipartite kernel on a row set of mass l, row degrees g, total edge mass u, and arbitrary columns. Denote the sum of its row and column degree square integrals by Q. When the range of g has width at most l,
\[
 Q\le l u+u^2/l.
\]
Indeed the column square integral is at most ∫∫min(g(v),g(w))=lu−½∫∫|g(v)−g(w)|, while ∫g²=u²/l+(1/(2l))∫∫(g(v)−g(w))². If 0≤g≤Y and l≤Y instead, then Q≤Y u+u²/Y. To see this, replace each row by the initial interval of length g in [0,Y], keeping row degrees and maximizing each row-pair overlap. Now apply the first result to the transpose.

**Proof of sharp upper.** Take the s mass of highest cross degrees on the p-side. Let u be its crossing mass to the r-side, Y=u/s, L=H−u, and l=p−s. If l=0 then p=s=x and m=i=0, so the claim is immediate. Otherwise each selected row has degree at least
\[
 L/l\ge(h-i-sr)/l\ge s-i/l\ge .422-.078=.344,
\]
since s≤x, h≥s(1−s) and l≥t. Its degree is at most r≤.578. Thus the selected rows have range width <s, and the first row lemma bounds their contribution by u(s+Y). The remaining rows have degree at most Y with l≤.078<Y, since Y≥H/p>.515>√h. Their contribution is at most L(Y+L/Y). Recombining the two column-square integrals costs at most 2sL since selected-column degrees are ≤s. Hence
\[
 Q_{\rm cross}\le u(s+Y)+L(Y+L/Y)+2sL=H(Y+H/Y).
\]
For every internal edge the endpoint cross degrees sum to at most the opposite mass by triangle-freeness. Adding the internal degrees therefore gives
\[
 \int f^2\le H(Y+H/Y)+(2r+2\sqrt m)i\le h(Y+h/Y).
\]
Indeed 2r+2√m≤1.313, whereas Y+(h+H)/Y≥2√(h+H)>1.39. Thus Y+h/Y≥S; also S²−4h≥1−4h−2σ/h≥c²−4Δ−(2/.2439)σ>0. Since Y>√h, Y≥Y_+. The chosen s-set has total crossing mass at least u=sY, proving the displayed claim.

For sharpness, Y_+≤y by monotonicity, so h/Y_+≥x≥s. The stated biclique-plus-isolates example has the prescribed h and ∫f²=hS. Its maximum degree is Y_+, and any s mass in the smaller class meets the upper degree cap with all edges crossing. This proves equality. To get the general local expansion use the s=x estimate, the toggle cost of moving |x−a| mass, and σ=h(y−Y_+)(1−x/Y_+).

**First-order witnesses.** A complete biclique of smaller side a+t has σ=0, D_a=t(1−t) and Δ=t(c−t) for small positive t. The upper moment endpoint at Δ=0 is realized by K_{a+t,h₀/(a+t)} plus isolates, with D_a/σ=2/(c−t); thus even the exact linear upper 2σ/c is false. For the lower endpoint take A of mass a, R of mass b−t, X of mass t and Y⊂R of mass a. Put all edges A×R and X×Y, no others. Then h=h₀. On A | (R∪X) one has i_A=0, m=i_B=at and ∫w²=2at². So σ=2at(c−t) and σ/c≤D_a≤2at, giving limit 1/c.

**Transfer.** For an atomless graphon one may pass through finite triangle-free samples and use the cut-distance continuity argument of PR 9 GLOBAL_EXCLUSION_BRIDGE.md §1; the numerical margins above are strict (and survive a sufficiently small increase of .0015). In a finite graph take a maximum cut, pass to its blow-up, and clone-split at most one vertex in selecting the top s mass. For integral sn no selection rounding is necessary. At a nonintegral target, moving from x or a to the nearest integral side changes the blow-up cost by ≤1/n; the selected side consists of whole cells except at most one and can be increased or decreased to the target using whole vertices after rounding that cell. Thus the bound with a return move from x to a loses at most 2/n on the discrete graph.
