# M11 · Exact retained budget

Use the unordered-mass convention per squared vertex count. On a
probability space take $A_0,X,U,Y,V$ of respective masses
$.010,.022,.438,.022,.508$, $A=A_0\cup X\cup U$, $B=Y\cup V$.
Delete only biregular bands of masses $.00374,.00374,.00152$ on
$XV,UY,UV$ respectively. Biregular means constant omitted degree
within each row and column population of each rectangle. Their
relative densities are $85/254,85/219,190/27813$. In each rectangle
one may take a cyclic stripe of this width in uniform coordinates.
Common-denominator subdivisions with cyclically adjacent cells give
finite realizations, preserving rational class proportions and these
degrees. The arguments allow arbitrary dependence among the bands.

Delete $X,Y$ only. In whole units the retained masses are
$u=.448,v=.508,c=.956,e=.044$, with $D_C=.00152$,
$H_C=uv-D_C=.226064$. On the normalized core the smaller side
is $u/c\in[.42,.5]$. The maximal relative omissions are
$D_C/(.438v)=190/27813$ and $D_C/(uv)=95/14224$, both below .01.
Thus the [directional theorem](../refinement/asymmetric_caps.md)
applies to the induced order without any claim about what the
outside contacts do. With $Q_C$ normalized on the retained population,
$$
 c^4 Q_C\le c^4 U_C=c^4 F(u/c)-D_C^2/2-D_C^3/(6u^2).
$$
Indeed normalized holes are $D_C/c^2$ and the smaller side denominator
in the cubic is $(u/c)^2$. The displayed bound uses limiting scores.
For finite post-state scores the retained correction in whole units
is $H_C/(2N^2)$.

The [rational receipt](light_checks/profile.py) evaluates the
[split series](../../effective-local-radius/SPLIT_CURVATURE.md) and
rounds outward, giving
$$
\begin{aligned}
 .0434346345020721&\le U_C\le .0434346345020722,\\
 .0362800385976416&\le c^4 U_C\le .0362800385976417,\\
 .0074472556237993&\le B_*-c^4U_C\le .0074472556237994.
\end{aligned}
$$
The final interval bounds a sufficient external allowance. The
[successful path proof](FIVE_CLASS_THEOREM.md) controls the full
score jointly and does not require that the external contribution
alone fall below this allowance.
