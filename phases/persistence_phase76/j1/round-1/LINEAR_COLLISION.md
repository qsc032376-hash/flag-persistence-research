# J1: high-degree collisions and an improved small-defect exclusion

Use the normalization of PR 9, revision 7c808e7, workstreams/junqi/E5_E6.md. Let \(a=\alpha_*, b=1-a, \gamma=1/2-a\). Write \(D_*\) for minimum edge-edit mass to a spanning complete bipartite graph with prescribed smaller side \(a\). Work on atomless graphons, including blow-ups of finite graphs. Degrees, areas and unordered edge masses use whole-population units.

## 1. Strengthened global cut comparison

This part uses e6-joint/LINEAR.md (1) and effective-local-radius/SPLIT_CURVATURE.md from that revision as inputs. It concerns a triangle-free designated prefix and arbitrary completion in the limit. No stationarity hypothesis or exceptional-root cap is imposed. Write \(q\) for its score, \(h\) for original edge mass, \(f\) for degree and \(\sigma=h-\mathbb E f^2\). Then
\[
 q\le B_*-\frac15\max\left\{(\sqrt{1/4-h-\sigma}-\gamma)^2,(D_*-3\sigma)_+^2\right\}
 +\left(\frac{161}6-\frac{553}{12}h\right)\sigma-\frac{245}4\sigma^2 .
\]
Indeed use the independent neighborhood of a uniform vertex as one side of a cut of mass \(f\). Write \(t=f(1-f)\), \(i\) for internal originals and \(D\) for absent cross pairs. Its expected crossing mass is \(\mathbb E f^2\), by length-two walks, so \(\mathbb E i=\sigma,\mathbb E D=2\sigma\). For a fractional graphon one can sample finite triangle-free graphs first and pass to the limit, or split each vertex with its probability of adjacency to the pivot. The useful improvement is to keep the aspect weight \(1-2t\) rather than replace it by one. Since \(t=h+D-i\) and \(0\le i\le h\),
\[
\mathbb E(tD)=2h\sigma+\mathbb E(D-i/2)^2-\mathbb E i^2/4
 \ge (7h\sigma+9\sigma^2)/4 .
\]
Consequently the expectation of \(i/2-D^2/2+(79/6)(1-2t)D\) is at most the two error terms displayed above. The curvature loss is at least \(\mathbb E(|f-1/2|-\gamma)^2/5\). Reverse triangle inequality gives its first bound. For the second, changing a mass \(z=|\min(f,1-f)-a|\) of side memberships toggles only \(z(1-z)\) pairs, so \(D_*\le i+D+z\); use Jensen. This proves the assertion. The finite estimate has the additional \(1/(8n^2)\) from the input when using the atomless blow-up to define the target.

For \(0<\rho\le 1/2\), \(D_*\ge\rho\) and \(\sigma\le\rho^2/k\), one has
\[
 B_*-q\ge\left[\frac{(1-3/(2k))^2}{5}-
 \frac{161/6-553h/12}{k}\right]\rho^2>\rho^2/10
\]
for \(k=275\) everywhere, or \(k=185\) on \(h\ge .1945\). This enlarges the PR 9 cutoff \(\rho^2/1000\); it does not exclude the remaining region. The Betti transfer, when needed, concerns the full free graph and is not a fixed-prefix Betti upper.

## 2. A linear obstruction even among connected high-degree bipartite prefixes

Take a complete core \(X,Y\) of masses \(x,y\), and two mutually nonadjacent independent root groups \(L,H\) of masses \(\ell,r\), where \(\ell+r=e=1-x-y\). Each root group has total edge mass \(t_0\) to exactly one core side, with a constant probability on that rectangle (total edge mass divided by rectangle area). Its individual degrees are \(d_L=t_0/\ell,d_H=t_0/r\). Use two choices:

* P: \(L\) sees \(Y\), \(H\) sees \(X\).
* Q: \(H\) sees \(Y\), \(L\) sees \(X\).

Degrees on \(X,Y\) are \(y+t_0/x,x+t_0/y\), regardless of the choice. Hence the entire degree law, not just finitely many moments, coincides. Both supports are connected and bipartite. For an \(a\)-cut with internal mass \(i\), its edit cost is \(ab-h+2i\).

For \(0<e\le .01\), set \(x=a-3e/7, y=b-4e/7,\ell=4e/7,r=3e/7,t_0=1.2e/7\). Root degrees are .3 and .4. In Q all originals can cross. In P an optimum takes the entire \(X\) and \(3e/7\) of \(L\); it loses \(.3e/7\). To verify this, if masses \(u,v\) are moved out of \(X\) and into the smaller side from \(Y\), set \(s=u+v\). The lost core mass is \(yu+xv-2uv\). For \(0<s\le .01\) this is at least \((x-s/2)s>.42s\). Restoring the core and readjusting root mass to \(3e/7\) can change at most \(es+.4s\) in root edges, so the displacement cannot help. For \(s\ge .01\), the lost core mass is at least \(.05s\), by checking the bilinear inequality at the four corners of \([0,x]\times[0,a]\). This alone exceeds \(.3e/7\). With core fixed the stated root allocation is optimal. Thus
\[
 D_{*,P}-D_{*,Q}=.6e/7,\qquad D_{*,Q}=ab-xy-2t_0=\Theta(e).
\]
Their common \(\sigma\) is also of order \(e\): for example the .3-degree roots have a positive contact mass per root to ordinary vertices of degree bounded away from .7, and the one-edge triple identity gives a linear lower bound; edit gives the upper. Thus even the full degree law cannot determine \(D_*\) up to \(o(\sigma)\). These are structural examples, not a claim of score equality at quadratic order.

## 3. A collision at the exact released Focus center

Fix \(h=.2401,\sigma=.007606368,Q_2=h-\sigma,x=.42,y=.475,e=.105\) and \(t_0=(h-xy)/2=.0203\). Put \(r=ce,\ell=(1-c)e\), where \(c<1/2\) is the smaller root of
\[
 c(1-c)=\frac{t_0^2}{e[Q_2-x(y+t_0/x)^2-y(x+t_0/y)^2]}.
\]
Then \( .46999436618012<c<.46999436618015\). Both kernels have precisely the stated first two moments and the same higher moments. Their minimum degree exceeds .364. The smaller bipartition masses are respectively \(.47565\ldots,.46934\ldots\); in either graph some root misses more than 22% of its opposite side. These are the unique zero-internal cuts up to swap, by connected complete core and positive root contacts. A cut with every relative omission below one half has zero internal originals by triangle-freeness. Consequently neither the PR 9 smaller-side \(\le .454111\) nor the \(\le17.8\%\) cap criterion applies. No assertion about other score tests follows.

Exact rational enclosures give
\[
 .03677437539<D_{*,P}<.03677437541,\qquad
 .03560213529<D_{*,Q}<.03560213532 .
\]
For clarity, on the four blocks of masses \(m_i\), assign masses \(z_i\) to the \(a\)-side, with \(\sum z_i=a\). The cross credit is \(\sum_{i<j} W_{ij}(m_i z_j+m_j z_i-2z_i z_j)\). Transferring mass between any two fractional coordinates holding their sum fixed gives a convex function, so a maximum occurs with at most one fractional block. The replay checks all 32 choices of pivot and assigned full blocks for each graph, retaining ten feasible candidates each. In both cases the winner is \(X\) plus \(a-x\) from the roots facing \(Y\); every other candidate costs more than .0438. The enclosure for \(a\) is the PR 9 benchmark bracket.

## 4. Replay

Run  `python3 -BS check_linear_collision.py` (standard library, assertions on). It also enumerates 6,228 labeled triangle-free graphs on one through six vertices, checking \(4\mathbb E(tD)\ge7h\sigma+9\sigma^2\) and \(\sigma\le D_{\rm free}\le3\sigma\). For each finite graph the optimal prescribed cut on its equal blow-up is evaluated as above, full vertices plus one fractional vertex. The first degree-law collisions occur at six vertices (four of 32 degree laws). For example the trees with edges \(01,12,23,34,35\) and \(01,12,23,25,34\) share degrees \(1,1,1,2,2,3\), but their maximum cross masses multiplied by 36 are respectively \(7-6a\) and \(2+6a\). This finite check is separate from the uniform proofs above.
