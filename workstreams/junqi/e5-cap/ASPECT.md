# Focused density bounds for every suffix order

Let $H$ be a triangle-free designated prefix on $n$ vertices, with
$h=e(H)/n^2\in[.24007,.24013]$. Suppose there is a cut with proportions
$a\le b=1-a$ such that **every vertex misses at most a fraction $k$ of its
opposite side** among the original edges. Let $Q$ sum the counts of originals
present and in no triangle after each insertion, through any interleaving.

**Theorem.** Each row gives
$$
             Q/n^4\le B_* - \eta + h/(2n^2)
$$
throughout its indicated range. Each leading bound holds for the limiting
order model as well.

| Range of $a$ | Cap $k$ | Loss $\eta$ |
|---|---:|---:|
| $[.4541,.5]$ | $.15$ | $.000076$ |
| $[.4541,.5]$ | $.178$ | $.0000008$ |
| $[.46,.5]$ | $.18$ | $.00005$ |
| $[.47,.5]$ | $.19$ | $.00009$ |
| $[.48,.5]$ | $.20$ | $.00010$ |

In particular these comparisons need no stationarity assumption. The split
floor $.4541$ follows automatically if the focused moment constraint
$\sigma\ge.007576368$ is imposed, by [the two-side variance calculation](CAP.md#4-applying-the-bound-at-a-global-maximizer).
The missing-degree hypothesis remains essential to this argument. The
[separate stationarity test](CAP.md) allows a $.195$ cap throughout the
focused range for a global maximizer.

## The same ordering at several possible weights

Since $k<1/2$, two vertices on the same side have a common opposite
original neighbor. There can be no internal original. Normalize each side
to mass one, put $z=ab$ and let $d=1-h/z$ be the mean missing fraction.
For the given order let $L_A,L_B$ denote its normalized internal integrals
$\int\ell x\,dx,\int\ell y\,dy$ and $C$ its fill debit
$\int(1-d-\ell)\,df$ in [the weighted bound](CAP.md#1-weighted-statement-for-arbitrary-orders).
Then $0\le L_A,L_B\le1/2$ and $C\ge0$.
By that bound's score identity the leading score is at most
$$
       zh-h^2/2+a^3b L_A+ab^3 L_B-z^2 C .
$$
Use $H_+=.24013$ in place of $h$ in the first two terms since $z>H_+$.
For an auxiliary variable $s$ in the same range put $z_s=s(1-s)$ and form
the polynomial
$$
 G(s)=z_s H_+-H_+^2/2+s^3(1-s)L_A+s(1-s)^3L_B-z_s^2 C .
$$
We only need the score comparison at $s=a$. The same three integrals are
held fixed for the entirety of this polynomial. At a grid point $s$ the
weighted program with weights $s/(1-s),(1-s)/s$ bounds
$$
        G(s)\le z_s H_+-H_+^2/2+z_s^2 W_{\rm upper}(s).
$$
The program is independent of the actual aspect. In particular it remains
applicable even if the input order's density would change under a
hypothetical reweighting.

## Endpoint inputs and interpolation

The lower bound $D=.0313$ on $d$ holds throughout because
$1-H_+/z_{.4541}>D$. We have $d\le .04$ throughout and
$d\le .032$ for $a\le .455$ from $h\ge .24007$. Use the following
eight endpoint bounds from [the exact replay](aspect.log). The integer
driver rounds both weights upwards to the nearest millionth and uses
the same $1600,1600,100$ chronological blocks as the
[weighted program](CAP.md#3-three-counts-in-chronological-order).

| Index | $s$ | Input cap | Upper mean $M$ | $W_{\rm upper}$ |
|---:|---:|---:|---:|---:|
| 0 | .4541 | .178 | .032 | .21205448 |
| 1 | .455 | .178 | .04 | .21158612 |
| 2 | .46 | .18 | .04 | .20840949 |
| 3 | .47 | .19 | .04 | .20327911 |
| 4 | .48 | .20 | .04 | .20095635 |
| 5 | .5 | .20 | .04 | .19258684 |
| 6 | .4541 | .15 | .04 | .21081537 |
| 7 | .46 | .15 | .04 | .20685631 |

For the $.15$ row use the indices $6,7,3,4,5$. For the other rows start at
index $0,2,3,4$ respectively and continue consecutively through index $5$.
On each interval both endpoint cap hypotheses hold for the entire interval,
and both mean ranges contain its possible values of $d$.

On $[.4541,.5]$ we have $G''\ge-13/20$. Indeed $(z_s^2)''$ is negative,
$(s^3(1-s))''\ge0$, and $(s(1-s)^3)''=-6+18s-12s^2$ is increasing.
Consequently a lower bound is
$-2H_++(-6+18\cdot .4541-12\cdot .4541^2)/2>-13/20$.
If $l,r$ are consecutive endpoint aspects and $u,v$ their respective
uppers on $G$, convexity of $G(s)+13s^2/40$ gives, for $t=(a-l)/(r-l)$,
$$
      G(a)\le(1-t)u+tv+c t(1-t),\qquad c=13(r-l)^2/40 .
$$
Take the maximum at $(v-u+c)/(2c)$ clipped to $[0,1]$. Comparing these
rational maxima with $B_*>.0437272$ gives the claimed losses. This
calculation pays the interpolation error on each fixed order before
maximizing over orders.

The finite correction follows by [equal blow-up](../e5-biregular/README.md#4-sparse-inputs-and-passage-to-finite-orders).
Every original and event pair with distinct edges retains all credits in
the two expanded blocks. For an original at its own insertion the normalized
loss is at most $1/(2n^4)$, giving the stated correction after summation.
The masses and all missing fractions are preserved exactly.

## Replay

Run from this directory with Python 3.10 or newer and a C++17 compiler.

~~~sh
python3 -BS verify_aspect.py | diff - aspect.log
~~~

The [aspect driver](aspect.cpp) includes the [weighted code](focused_cap.cpp)
directly. The [checker](verify_aspect.py) compiles with undefined-behavior
checks, verifies the inputs and upward roundings of the eight path values
and checks all interval bounds using rational arithmetic. This is a
mathematical and computer-assisted proof. No Lean verification is claimed.
