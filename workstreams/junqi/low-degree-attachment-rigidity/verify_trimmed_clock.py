"""Check the rational envelopes used in the strengthened fill receipt (2)."""

from fractions import Fraction as Q

a_min, a_max = Q(".432"), Q(".433")
b_min, b_max = 1 - a_max, 1 - a_min
eps, s = Q(1, 10**52), Q(1, 8)
x_early = Q(".005")
y_early, y_late = Q(".49"), Q(".52")
x_late = Q(".31")
u_min, v_min = a_min - x_early, b_min - y_early

# These inequalities retain the stated witness and weighted support slack.
assert Q(".02") * v_min - eps >= Q(".01") * v_min
assert Q(".98") * u_min - Q("1.5") * s >= Q(".1") * u_min
assert Q(".98") - Q(".8") >= Q(".1")
assert 1 + s / (Q(".8") * u_min - s) < Q("1.58")
assert 2 * Q("1.58") < Q("3.3")
assert 2 * eps / (b_min - y_late - eps) < Q(".001")

row_rank_gap = Q(".491") * (b_min - Q(".491")) - 3 * a_max**2 / 16
assert row_rank_gap * Q(".001") > Q(".000002")
assert Q(".256") * eps < Q(".000002") / 2

early_multiplier = Q("1.65") * (x_early + 6 * eps)
assert min(a_min - 2 * s, b_min - 2 * eps) - early_multiplier > 2 * Q(".004")
early_bill = Q("1.65") * (x_early**2 + (6 * eps)**2)
middle_bill = early_bill + Q("1.18") * (a_max**2 + y_late**2 - y_early**2) / 2
late_bill = (
    early_bill
    + Q("1.18") * (x_late**2 + y_late**2 - y_early**2) / 2
    + Q("1.44") * (a_max**2 - x_late**2 + b_max**2 - y_late**2) / 2
)
assert middle_bill < Q(".14")
assert late_bill < Q(".19")
assert Q(".20") - max(middle_bill, late_bill) > Q(".004")
print("Verified early support and trimming slack using exact rational arithmetic.")
print("Verified preserved positive-row inversion cost and fill reserve 1/250.")
print("Middle fill bill < 14/100, late fill bill < 19/100.")
