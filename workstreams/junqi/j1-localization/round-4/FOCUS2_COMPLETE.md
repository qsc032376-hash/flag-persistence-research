# H22 · Focus 2 has a smaller, nonempty remainder

**PARTIAL.** The arbitrary-order upper on the whole chart improves by [the combined price](FOCUSED_HISTORY.md) to
$.044925594230780495$, above the benchmark. The new results below are
uniform strict exclusions on subdomains. See the
[exact coverage list](focus2_domains.csv) and [partition](FOCUS2_PARTITION.md).
All refer to designated prefix scores.

* Apply the two stronger full-degree tail tests in
  [M16](FOCUS1_ROUND4.md). They use only the common density and
  defect interval. The larger thresholds are $.00060$ and $.000175$.
* Use [H21](FIVE_CLASS_THEOREM.md) on an actual retained cut. This
  includes the simultaneous two-tail example left by H17. Apply
  [the reattachment bounds](FIVE_CLASS_NEIGHBORHOOD.md) to arbitrary
  exterior structure of the stated mass. For T, B and N the deletion
  limits are $.0011,.00036,.00036$ respectively.
* The following fourth profile S imposes no tail-mass constraint.
  The orientation is essential. On a retained cut require
  $a\in[.4687,.4750]$, $\kappa\in[.0357,.0378]$,
  smaller-side relative omission at most $149/300$ and larger-side
  relative omission at most $.04$. Then the retained upper is
  $.04370122329648385101$. Indeed take
  $$(300,68,149,12,4687,4750,357,378,149,12,299,1)$$
  in the [signed comparison](SEVEN_REGION_CLOCKS.md).
  Since both ordinary caps equal the maxima, both exceptional
  populations may be empty. The [receipt](focus2_coverage.log)
  gives the terminal potential. Use the left-end series ceiling for
  B and the same $z_\pm,D_-$ as there. For arbitrary deleted mass
  at most $.00028$ apply the same $.2632$ star estimate to obtain
  $.04372598$. Both conclusions include endpoints and the same
  finite corrections as H21. For the original pivot cut when
  $15/32\le a\le.475$, the stated caps imply independence and
  hence $\kappa=1-h/[a(1-a)]$ automatically belongs to this band.
  This strict extension of the earlier .36/.04 result covers
  the orientation with high omission on the smaller side on this
  aspect range only.

## Realized cases, including an obstruction to covering the whole row

In addition to the five-class construction consider masses
$a=.47,b=.53$ with a full row class of mass $r=.01$.
Give a row group of mass $t$ degree $d$, the remaining rows degree
$u=(.2401-rb-td)/(a-r-t)$ and each column degree $v=.2401/b$.
Within each row group take a cyclic band to the columns of relative
width equal to the degree divided by $b$. This realizes the rational
data, with finite approximations as in M11. The maximizing pivot sees
all columns and $p=b$, $D=.009$, $I=0$. Here are two exact tests.

| $t,d$ | $\sigma$ | outcome |
|---|---|---|
| .025, .3096 | $2191598381/288187500000$ | S with no deletion |
| .0127, .225 | $3606766607/474138000000$ | outside all thirteen tests |

The [arithmetic](focus2_coverage.py) checks the strict density and
defect constraints and the original tests. The prescribed crossing
mass is bounded by $rb+(\alpha_* - r)u$ by degree ordering,
attained by a subset of the independent row side. Nobody has
degree below $.10$. For any deletion at most $.0011$, the retained
columns still share neighbors pairwise since $2v-a>.0011$. All
retained rows have positive degree. A proper cut therefore coincides
with the retained original sides up to swapping, also on a fractional
pullback. In particular the 10% test with no deletion fails. In the
second example a positive mass of low rows must remain, with omission
at least $1-.225/(.53-.0011)>1/2$. This rules out every retained
profile above, independently of how the small set was deleted.
The example establishes a genuine gap in the coverage. No maximizing
order or violation of the benchmark is claimed.
