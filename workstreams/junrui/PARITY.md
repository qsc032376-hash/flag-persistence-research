# A conditional characteristic-two bound

This note extends the [odd-characteristic projection argument](WINDING.md) to a combinatorial implication for the remaining characteristic. It concerns individual orders, and makes no assumption about which orders maximize persistence.

**Unconditional implication.** If $\Delta_n(2)\ge\eta n^4$ for a fixed $\eta>0$ along an infinite sequence, then for some fixed $a,c>0$ there are graphs on those n vertices, for all sufficiently large terms, whose edge sets partition into at least $n^a$ induced matchings, each of size at least $cn$.

**Conditional conclusion.** Under the hypothesis that for every fixed $c>0$ the number of such linear induced matchings in a partition is $n^{o(1)}$, we obtain $\Delta_n(2)=o(n^4)$. This is an explicit additional hypothesis. For terminology see [Fox, Huang and Sudakov on linear-size induced matchings](https://people.math.ethz.ch/~sudakovb/linear-induced-matchings.pdf). We do not need to assume it for any finite exclusion or for the lower constructions.

## Proof

Some stage has a triangle-matrix rank gap at least $\eta n^2$, by averaging. Use the projection in WINDING.md with removal budget $\eta n^2/4$. The additional sampled rows cost $o(n^2)$, and heavy rows with unit columns cost no gap. At least $\eta n^2/2$ gap remains. Let F be the surviving edge coordinates, a triangle-free subgraph of G. All original triangle columns are retained with their surviving coordinates, even when the projected column is zero.

Make a relation graph on F by adjoining a link between $xy$ and $x'y$ whenever $xx'$ belongs to G. The edge $xx'$ is necessarily outside F. Mark a vertex when it has a singleton column. Writing left-kernel coordinates as antisymmetric values on directed edges, each link requires
$$
 z(x,y)=z(x',y),\qquad z(y,x)=z(y,x').
$$
A marked component contributes no freedom. On an unmarked component the binary kernel has dimension one. The rational kernel has dimension one unless some oriented edge can be moved to its reverse by a sequence of these moves, in which case it has dimension zero. Indeed, propagate one starting sign along links and use antisymmetry for reversed orientations. A contradictory return is exactly such a reversal. Thus there are at least $\eta n^2/2$ distinct reversing components. Choose a constant $K>4/\eta$. At least $\eta n^2/4$ have size at most K, since there are fewer than $n^2$ coordinates in total.

For each small reversing component choose one edge $xy$ and a shortest path of directed moves from $(x,y)$ to $(y,x)$. Its length is less than $2K$ by the number of directed states. Call a move changing x to $x'$ with y fixed an occurrence of the base edge $xx'$ at y, and use the same convention when changing the second coordinate. Each vertex x is incident with at most $2Kn$ occurrences counting multiplicity. Indeed, each component contributing such an occurrence contains some coordinate incident with x. Distinct components use disjoint coordinates, and each chosen path has length less than $2K$.

Set $\alpha=1/(4K)$ and call a base edge frequent if it has at least $n^{1-\alpha}$ occurrences. The frequent graph has maximum degree at most $2Kn^\alpha$. If a path uses only frequent edges, tracking its first coordinate gives a frequent-graph walk from x to y of length at most $2K$. There are at most $O_K(n^{1+2K\alpha})=O_K(n^{3/2})$ such ordered pairs. Starting edges in distinct components are distinct, so after dropping these components there are still $\Omega_\eta(n^2)$ paths. Select just one infrequent occurrence from each remaining path.

Group the selected base edges by fixed endpoint y into sets $M_y$. Each is an induced matching in G. Sharing an endpoint would share a coordinate incident with y. A G edge between endpoints of two different selected pairs would give a triangle through y linking two distinct components. Both are impossible. The sets have total size $\Omega_\eta(n^2)$, so at least $\gamma n$ have size at least $\gamma n$ for some fixed $\gamma>0$. A base edge occurs in fewer than $n^{1-\alpha}$ of these matchings.

Choose $t=\lfloor n^{\alpha/2}\rfloor$ large matchings uniformly without replacement. For any chosen matching and one of its edges the conditional probability of another chosen matching using that edge is at most $t n^{1-\alpha}/(\gamma n-1)=o(1)$. Hence the expected total number of incidences removed by deleting every repeated edge from all chosen sets is $o(tn)$. Some choice retains at least half the sets with at least $\gamma n/2$ edges each. Pass to the graph formed by their union. Inducedness persists, and these sets partition its edges. Taking for instance $a=\alpha/3$ proves the implication.

The [projection check](parity.py) compares the reversal formula against signed rational and modular ranks for 43,168 valid five-vertex projections, the cycle squares of orders 7 through 21 with cycle edges retained, and 1,000 seeded projections. See [parity.log](parity.log). It checks the rank identity only. The asymptotic induced-matching implication is a written proof.
