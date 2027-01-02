# H83 companion. Six actual arbitrary-retention obstruction boxes

**PARTIAL for Focus 2.** We retain the circular construction,
chart notation, and rational closed-box convention of
[H78_ESCAPE](../round-15/H78_ESCAPE.md), but change the core
parameters below. These examples escape *all* S/T retained
profiles of H73/H78, including every permitted arbitrary
deletion and alternative cut. They are not certified to
escape every older H68 structural gate or to have any
stationary benchmark suffix.

| Parameter | Center | Parameter | Center |
|---|---:|---|---:|
| h | .24007511 | r | .010 |
| x | .01868120 | t | .00235868 |
| w | .00636 | y | .02090081 |
| m1 | .3987 | m2 | .23768662 |
| n0 | .2111 | n1 | .10115610 |
| v | .01316334 | dm | .32305992 |

At each of p=.4999,.5001 choose the three variants
(delta,I)=(0,0),(.0002,0),(0,t²/40). As usual
a=1-p-delta,b=p+delta,z=x-t,U=a-r-x-v,c=b-w-y,
d_i=b-m_i,u_i=a-n_i,e=p/b. Define
(G=Uc-[h-I-rp-td_1-zd_2-vd_m-w(u_0-re)-y(u_1-re)]).
With row cells of masses r,t,z,v,U and column cells w,y,c,
the binary circular interval crossed densities are

```
e              e              e
0              0              d1/c
0              0              d2/c
0              0              dm/c
(u0-r*e)/U     (u1-r*e)/U     1-G/(U*c)
```

As in H78, use the local uniform circle coordinate on each
cell; connect exactly when column minus row coordinate is
in [0,density). In the odd variant add originals at circular
distance in [19/40,1/2) inside the t row. This contributes
internal degree t/20, unordered mass I=t²/40. The row's
crossed density d1/c<19/40 forbids a shared column neighbor
for adjacent internal labels, and three such internal
neighbors cannot form a triangle (three circular gaps
would exceed one). All other internal originals are absent.
Thus the prefix is binary triangle-free. Rational centers
also admit the inherited finite cyclic-bin realization
by the least common multiple of denominators and 40.
That arithmetic checks the exact density levels, not a
finite optimization over chronology.

High row and column degrees are
(d_3=(h-I-rp-td_1-zd_2-vd_m)/U),
(g_3=(h-I-wu_0-yu_1)/c).
The original degrees are p,f1=d1+2I/t,d2,dm,d3,u0,u1,g3.
The first row is a genuine maximum-degree pivot; every
density belongs to [0,1], and G>0 over all boxes. The
pivot chart (I_{chart}=(h\delta+pI)/b),
(D_{chart}=I_{chart}-h+p(1-p)) satisfies the inherited
chart constraints. The exact reader tests six independent
closed radius 10^-7 boxes in the displayed parameters
and p (nonzero delta varies likewise, exact zeros and
I=t²/40 remain identities). It gives the following
integer outward sigma=h−∫f² enclosures.

| pivot | variant | signature | 10^12 sigma enclosure |
|---|---|---|---:|
| .4999 | proper | L0L | 7612411871–7614622119 |
| .4999 | offset | L1L | 7611414325–7613928000 |
| .4999 | odd | L1L | 7612628181–7614838493 |
| .5001 | proper | H0L | 7611542058–7613752631 |
| .5001 | offset | H1L | 7610466558–7612980565 |
| .5001 | odd | H1L | 7611758259–7613968896 |

## All retained S/T cuts fail by exact inequalities

Apply H83 with the stronger envelope D=.037. The low
row union X has mass x and largest full degree d2;
both are below the universal max-cap required degree
.580*.488*(1-.037). Thus X is necessarily absent.
Indeed the reader checks f1<d2<.27256752. Every pair
of original columns has shared row-neighbor mass at
least 2u0-a>.037, by the original column degree
minimum u0. Every row outside X has cross degree at
least min(p,dm,d3)>.037. This certifies the surviving
proper coloring is forced for ANY original deletion
or atomless-tag-dependent deletion up to .037.
All surviving rows must be on the smaller side since
a−x<.505*(1−.037). Each row in the medium row block
has total degree dm<.665*.505*(1−.037)=.323399475.
That block must also be absent under S or T,
regardless of the exceptions allowed. But the resulting
row width is at most a−x−v<.468256, less than the
necessary .488*(1−.037)=.469944. These strict bounds
are simultaneous exact rational interval inequalities.
The obstruction uses no assumption about how columns
or high rows were deleted, and no matching-search failure.

The entire block X∪M_A and its alternative X∪M_B both
exceed .021. Both medium orientations have original mass
>.002 and degrees in [.288,.4), so the corresponding
H63/H67 small-removal obstacles remain. However the
new u1 violates the older H68 gate u1<.8*(a−.050)
(and its b counterpart), and we do not infer all other
earlier arbitrary-deletion obstructions from the H78
reader. The previously published H78 family still
demonstrates successful partial retention; this new
family is separate, and its failure of an earlier
screen hypothesis is explicitly recorded. We neither
claim the older corresponding theorem actually
excludes these boxes nor claim that they pass it.

There is no suffix order exhibiting simultaneous
actual time/rank stationarity, shared-resource packing,
or recovery conditions. The conclusion is strictly
that the H73/H78 S/T retention arguments cannot close
these actual chart boxes. Further work must revisit
the earlier indexed structural restrictions and obtain
a common chronological witness or a proof excluding
it. The exact command python focus16.py checks all
six rational centers and all six closed boxes.
