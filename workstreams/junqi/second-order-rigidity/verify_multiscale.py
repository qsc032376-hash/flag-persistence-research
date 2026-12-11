"""Rational sign checks for the marginal, multiscale and weighted charging bounds."""
from fractions import Fraction as F


def check(condition):
    if not condition:
        raise ArithmeticError("rational certificate failed")


def main():
    alo, ahi, blo, bhi = map(F, (".432", ".433", ".567", ".568"))
    for t, maximum in [(F("0.125"), bhi), (F(".25"), F(".05"))]:
        gamma = (F(".4")-t)*3*(1-2*ahi)/16
        margin = gamma - maximum*t*t/2
        check(margin > 0 and F(".4") < 3*blo/4)
        print("marginal cutoff", t, "maximum row mass", maximum, "inversion slack", margin)
    e, s, kappa = F("1e-22"), F(1, 8), F("1e-8")
    x0, y0, y1 = map(F, (".005", ".49", ".52"))
    den_a = F(".02")*(blo-y0)-2*e-kappa
    den_b = F(".98")*(alo-x0)-2*s-kappa
    check(den_a > 0 and den_b > 0)
    check(e/(2*den_a)+s/(2*den_b) < F(".374"))
    check(F(".161")+e/(2*(blo-y1-2*e-kappa)) < F(".171"))
    check(2*bhi*e < F("2e-11")**2 and y1*y1-2*bhi*e > F(".5199")**2)
    early, middle, late = map(F, (".374", ".171", "1.44"))
    b1 = early*(x0*x0+y0*y0)/2
    b2 = middle*(ahi*ahi+y1*y1-y0*y0)/2
    b3 = late*(ahi*ahi+bhi*bhi-F(".31")**2-y1*y1)/2
    check(early*(x0+y0)/2 < min(alo-s-kappa,blo-e-kappa))
    check(b1+b2 < F(".064") < (alo-s-kappa)*y0)
    check(b1+b2+b3 < F(".167") < (alo-kappa)*F(".5199"))
    check((s*e+ahi*kappa)/128 + F("1e-11") < F("1e-8"))
    print("weighted cumulative fill charges", b1, b1+b2, b1+b2+b3)
    check(F(".24")*F(".1")*F(".9")**3/6 > F(".002"))
    check(F(".24")**2/F(".52") > F(".1"))
    check(F(".14")**3/6 < (3*blo/4-F(".14"))*3*(1-2*ahi)/16)
    print("diffuse-core coefficient and short-column sharpness checks passed")


if __name__ == "__main__":
    main()
