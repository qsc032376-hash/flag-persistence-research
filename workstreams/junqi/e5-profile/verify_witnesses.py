"""Exact hypotheses for the two positive-defect projections of JOINT_BUDGETS."""
from collections import Counter
from fractions import Fraction as F

H = F(".2401")
SIGMA = F(".007606368")


def cyclic_witness():
    lengths = [0] * 226 + [104] * 3 + [103] * 9
    for delta in (58, 10, 2, 1, 1, 1):
        lengths.extend((103 - delta, 103 + delta))
    assert len(lengths) == 250
    missing = [0] * 250
    position = 0
    for row, length in enumerate(lengths):
        for _ in range(length):
            missing[position % 250] |= 1 << row
            position += 1
    columns = [250 - mask.bit_count() for mask in missing]
    rows = [250 - width for width in lengths]
    assert F(sum(columns), 500**2) == F(sum(rows), 500**2) == H
    assert H - F(sum(d*d for d in columns + rows), 500**3) == SIGMA
    assert min(columns) == 240

    # Each possible nonempty row set of an empty rectangle appears in
    # the holes of any one of its columns. Count all containing columns.
    hits = Counter()
    for mask in missing:
        selected = mask
        while selected:
            hits[selected] += 1
            selected = (selected - 1) & mask
    best = [0]*11
    for mask, count in hits.items():
        size = mask.bit_count()
        best[size] = max(best[size], count)
    assert best[1:] == [161, 113, 102, 88, 83, 70, 66, 44, 41, 27]
    maximum = F(max(i*v for i, v in enumerate(best)), 500**2)
    assert maximum == F(".001848") < F(".002")
    print("cyclic, maximum column counts by number of rows", best[1:])
    print("cyclic, maximum empty area", maximum)
    # The consecutive gaps of lengths 161 and 93 cover all 250 columns.
    # Joining those rows gives a triangle-free nonbipartite example.
    i = lengths.index(161)
    assert lengths[i+1] == 93 and rows[0] == 250
    assert all(mask & (3 << i) for mask in missing)
    assert min(rows[i:i+2]) > 0
    h = H + F(1, 500**2)
    sigma = SIGMA + F(500-2*(rows[i]+rows[i+1]+1), 500**3)
    assert h == F(".240104") and sigma == F(".007606416")
    print("cyclic with one internal edge, h and sigma", h, sigma)


def fractional_witness():
    u, p = F(12005, 24406), F(12203, 12500)
    assert u*p/2 == H and H-u*(p/2)**2-(u*p)**2/2 == SIGMA
    assert u*p > F(".48")
    assert F(1, 2)-u < F(".0085")
    print("fractional, min column degree", u*p, "and inactive row mass", F(1, 2)-u)


if __name__ == "__main__":
    cyclic_witness()
    fractional_witness()
