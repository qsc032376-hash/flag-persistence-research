# J1 — Sharp two-moment control of prescribed-aspect edit

Independent proof; no solver. Compared with PR 9 at 7c808e7, in particular second-order-rigidity/GLOBAL_EXCLUSION_BRIDGE.md §1 and e6-joint/LINEAR.md. We use their normalization, not the score estimate. Work on triangle-free graphons or finite triangle-free graphs with mass 1/n per vertex and 1/n² per unordered pair; fixed irrational aspect means the atomless blow-up. For a genuinely discrete target on a finite graph one may instead take a=k/n in [.4325,.4327] throughout (see rounding below).

Let a=α*, b=1−a, c=b−a, h₀=ab, Δ=h−h₀, and σ=h−∫f²=h−4h²−V. Let D_s denote edit to a spanning biclique with smaller side s. The following has no score, degree, or witness hypothesis.

**Global exact lower certificate.** On an arbitrary target cut A|B of masses a,b let m be missing cross mass, i_A,i_B the internal masses, i=i_A+i_B, and m_v,i_v the corresponding degrees. Put w_v=i_v−m_v. Then
\[
 c(m+i)=\sigma+2a\Delta+4c i_A+\int w_v^2.
\]
Indeed f=b+w_v on A and f=a+w_v on B, and ∫_A w_v=2i_A−m, ∫_B w_v=2i_B−m; expand. In particular
\[
 D_a\ge\max\{|\Delta|,(\sigma+2a\Delta+4\Delta^2)/c\}
\]
by Jensen since ∫w=2Δ. This identity itself does not need triangle-freeness.

**Explicit upper.** Assume ρ=|Δ|+σ≤0.0015. Let x=(1−√(1−4h))/2, c_x=1−2x. Then
\[
 D_a\le |x-a|(1-|x-a|)+\frac{2\sigma}{\sqrt{c^2-4\Delta-10\sigma}}
 \le\frac{|\Delta|+2\sigma}{\sqrt{c^2-10\rho}} .
\]
Consequently D_a≤(|Δ|+2σ)/c+O(ρ²). At h=h₀ the sharp first-order interval is [σ/c,2σ/c]; both endpoints occur as limits.

**Proof.** Take a maximum cut of masses p≤r=1−p, and now reuse m,i_A,i_B,i,m_v,i_v for this cut. Put k=r−p. Averaging the cut around a uniform vertex's independent neighborhood gives crossing mass ∫f²=h−σ, so i≤σ. Thus pr≥h−σ, m=pr−h+i≤1/4−h+σ<.0061 and p≥.422, 0≤k≤.157. These numerical bounds use c∈[.1346,.135], c_x∈[.109,.157] and ρ≤.0015.

Each vertex has internal degree at most its cross degree by maximality. The product of these two degrees is at most m by triangle-freeness (a missing rectangle), hence i_v≤√m. Each internal edge in a side opposite mass u has endpoint missing degrees summing to at least u. Integrating gives ∫_A i_vm_v≥r i_A and ∫_B i_vm_v≥p i_B. Since ∫_A m_v=∫_B m_v=m,
\[
 i\le\sqrt m\,m/(pr)<.33m\quad(m>0),\qquad J:=\int i_v^2\le 2\sqrt m\, i .
\]
Put d=m−i=pr−h and t=p−x≥0. Then d=t(k+t), k+t≤c_x≤.157. In particular t≥m/r (also trivial if m=0).

Let z_A=∫_A m_v² and z_B=∫_B m_v². For the missing cross kernel U, nonnegativity of the squared L² norm of U−m_u/r−m_v/p+m/(pr) on A×B, together with U²≤U, gives
\[
 z_A/r+z_B/p\le m+m^2/(pr).
\]
Expanding the degree square as above and using the endpoint inequalities yields
\[
 \sigma \ge m-z_A-z_B-k i_A+k i_B-J
 \ge r m-k z_A/r-m^2/r-k i_A+k i_B-J.
\]
Also z_A+z_B≤r m+m²/p, so
\[
 \sigma\ge(p-m/p)m-(k+2\sqrt m)i
 \ge .40m-.32i\ge .40d.
\]
Thus m≤(1+.32)σ/.40=3.3σ when σ>0, and d≤2.5σ. Hence k²=c_x²−4d≥c²−4Δ−10σ>0.

Move a mass t from A to B choosing the highest missing degrees. Its incident missing cross mass is ≥z_A/r since the fractional choice m_v/r already has mass m/r≤t and captures z_A/r. This move toggles t(1−t) pairs, of which at least z_A/r were already disagreements. Internal original edges from the moved set to the rest of A yield additional cancellations. Thus
\[
 D_x\le m+i+t(1-t)-2z_A/r.
\]
Using kt=m−i−t², multiply by k and substitute the previous bounds:
\[
 k D_x \le 2\sigma+2m^2/r-2rt^2+(2k-2p)i_A-2r i_B+2J\le 2\sigma .
\]
The last step uses t≥m/r and k+2√m≤.314≤p. Finally move |x−a| mass to obtain the target, and use |x−a|=2|Δ|/(c+c_x). This proves both displayed upper bounds.

**Rounding.** For graphons it suffices to pass through finite triangle-free samples, or approximating cuts for the maximum. In a finite simple graph, round t upward to a multiple of 1/n in the move above; its toggle cost increases by at most 1/n. Returning from the rounded x to an integer target costs at most |x−a|(1−|x−a|)+1/n. Thus the discrete upper has at most 2/n extra; the identity and lower are exact at the chosen integer aspect. For atomless limits no loss remains. The cut-distance continuity argument is PR 9 GLOBAL_EXCLUSION_BRIDGE.md §1.

**Sharpness.**
1. A complete biclique of smaller side a+t has σ=0, D_a=t(1−t) for small t>0 (symmetric difference of the two cuts), Δ=t(c−t). Thus the density coefficient 1/c cannot decrease.
2. For p=a+t, y=h₀/p, take K_{p,y} plus isolates of mass e=1−p−y>0. Then h=h₀, σ=h₀e. Any a-side crosses at most ay since the maximum degree is y, attained by choosing it in the p-class. Hence D_a=2ty and D_a/σ=2/(c−t)→2/c. This also rules out replacing the local estimate by the exact linear upper 2σ/c.
3. Take A of mass a, R of mass b−t, X of mass t and Y⊂R of mass a. Put all edges A×R and X×Y, no others. Then h=h₀. On A | (R∪X) one has i_A=0, m=i_B=at and ∫w²=2at². So σ=2at(c−t) and σ/c≤D_a≤2at, giving limit 1/c.
