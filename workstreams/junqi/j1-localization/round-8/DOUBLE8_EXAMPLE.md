# H39 · Positive double witnesses can be compulsory

**Counterexample to universal cleanup at a fixed prefix.** Let the
originals be exactly $P\times Q$ with masses $a,b>0$, and let $Z$
be isolated of mass $e=1-a-b>0$. Use the proper cut $P\mid Q\cup Z$.
Put $h=ab$. Assume
$$
              a/b\le1/40,\qquad (a^2+b^2)/(2ea)\le .03 .      \tag{5}
$$
For example take $a=.00002$, $b=.001$. At **every joint optimum**,
including a secondary optimum minimizing advance, a mass greater
than $h/64$ of originals admits both types of [forward single-leg
witness](../round-7/RIGHT7.md). Thus $\int z_2\,d\gamma>h/64$.
These sparse prefixes are far from unrestricted attainment since
$q\le h/2<B_*$. The placement of isolates is part of the assertion.

## Excluding a whole class of expensive contacts by strict exchange

Write $T_i$ for the essential last rank at a core vertex and
$K=\int_E p$. Give $P$ uniform coordinates in $[0,a]$ and use
trial ranks $r_{ij}=bx_i$ on $P\times Q$. Price isolate contacts
to $i\in P$ at $bx_i$, use zero on $QZ$ and $ZZ$, and price
internal core events at the larger last rank. This is feasible. Hence
$$
             K\le h[ea/2+(a^2+b^2)/2]\le .53eah .              \tag{6}
$$
At a joint optimum, prices within $P$ equal $\max(T_i,T_{i'})$
a.e. since every $Q$ vertex gives the other original leg and
clipping to this cap works. The same holds on $Q$. On $ZZ$
prices vanish. Both core $T$ laws have no atoms, as a positive
atom would produce a positive price atom, and zero is impossible
by uniform ranks. Use [H38 §1](../round-7/RANK7.md).

For an isolate $z$ put $\phi_i=p_{iz}$. Almost every profile
satisfies $r_{ij}\le\max(\phi_i,\phi_j)$ for a.e. core original
and $\phi_i\le T_i$ by clipping. Its integral is a.e. constant
over $z$. Otherwise copy a cheaper than average profile to all
isolates. No constraint has two isolate labels. Thus for a.e.
$z$ copying its profile to **every** isolate retains joint
optimality at the old $r,K$. Use this copy for the next test.

Let $R=\{j\in Q:\phi_j>h/2\}$. Take $Z\times R$ as $X$ in
[the joint exchange](DOUBLE8.md) on $(h/4,h)$, ignoring null
endpoint levels. The forced set lies in $P\times R$, since a
leg of $X$ has to touch the original. By (2) the saving is at least
$$
 e|R|h/4-a|R|\,|\{p>h/4\}|
 \ \ge\ e|R|h\big[1/4-2.12a/b\big].
$$
Here $|\{p>h/4\}|\le4K/h$. The bracket is positive, so $|R|=0$.
This holds for a.e. copied profile, so the **original** optimizer
satisfies $p_{jz}\le h/2$ on $QZ$ a.e.

## Double mass at the remaining prices

For almost every $i\in P$ with $T_i>h/2$ we now have
$p_{iz}=T_i$ for almost every $z$, by taking the essential
supremum in the constraint with the other price at most $h/2$.
Put $U(t)=|\{i\in P:T_i>t\}|$, $V(t)=|\{j\in Q:T_j>t\}|$,
and $A(t),B(t)$ the corresponding masses with $\phi>t$ for a
good isolate. The uniform rank marginal gives
$$
 h-t\le U(t)V(t),\quad h-t\le bA(t)+aB(t),\quad
 \int_0^h(A+B)\le K/e\le .53ah .
$$
Thus $A+B$ lies above the line $a(1-t/h)$ with area excess
at most $.03ah$. By monotonicity, if $A(7h/8)\ge3a/8$ then
on $[5h/8,7h/8]$ alone the excess is at least $ah/32$,
impossible. Since $A=U$ above $h/2$,
$U(h/2)\ge a/2$ and $U(7h/8)<3a/8$. Also $V(7h/8)\ge b/8$.

Take $h/2<T_i\le7h/8<T_j$. Then $r_{ij}=T_i$ a.e.
Indeed for every type of third label at least one price is at
least $T_i$ by the internal formulas and the isolate conclusion.
Use the essential-infimum identity of [H38 (2)](../round-7/RANK7.md)
and $r_{ij}\le T_i$. For almost every such $i$ there is positive
mass of $i'\in P$ with $T_{i'}<T_i$ by nonatomicity. This gives
an internal leg priced exactly $T_i$ with the other leg original.
Almost every $z$ gives a crossing leg at $T_i$ with the other
leg priced strictly below. Inverting the optimal price clock gives
precisely the two forward tests, including when time is singular.
Here attainment has been **proved** on positive fibers. It does
not follow just from an essential infimum. Multiplication of the
two population bounds gives the strict mass. Whether positive
double mass is possible at unrestricted attainment stays open.
