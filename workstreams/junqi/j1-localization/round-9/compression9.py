"""Finite regression for the Fubini identity (2) of H45 with both spoke types."""
from itertools import combinations, permutations, product

if not __debug__:
    raise RuntimeError("assertions required")

a, b, ext = (0, 1), (2, 3), (4, 5)
core = set(product(a, b))
spokes = {(0, 4), (2, 5)}
outside = spokes | {(4, 5)}
original = core | outside
events = sorted(set(combinations(range(6), 2))-original)
interior = {(0, 1), (2, 3)}
assert interior <= set(events)
legs = {g: [(tuple(sorted((x, z))), tuple(sorted((y, z))))
            for z in range(6) if z not in g]
        for g in original for x, y in [g]}
h, h0, P = len(original), len(core), len(outside)
seen = set()
checks = tied = nonzero = 0
for suffix in permutations(events):
    time = {g: 0 for g in original}
    time.update({f: j for j, f in enumerate(suffix, 1)})
    death = {g: min(max(time[f], time[k]) for f, k in legs[g]) for g in original}
    assert min(death.values()) >= 1
    r = sorted(original, key=lambda g: (death[g], g))
    price = {f: sum(d <= time[f] for d in death.values()) for f in time}
    assert all(i <= max(price[f], price[k]) for i, g in enumerate(r, 1)
               for f, k in legs[g])
    # The compressed subrank is computed independently from the ordered list.
    chi = [0]
    for g in r:
        chi.append(chi[-1]+(g in core))
    p0 = {f: chi[price[f]] for f in time}
    v = {g: chi[i] for i, g in enumerate(r, 1)}
    T = {i: max(v[g] for g in core if i in g) for i in a+b}
    K0 = sum(max(T[i], T[j]) for i, j in interior)
    Xi = sum(p0[g] for g in interior)-K0
    assert Xi >= 0
    Kext = sum(p0[i, z] for z in ext for i in a+b)
    Cee = p0[4, 5]
    R = {g: sum(price[f] < j for f in suffix) for j, g in enumerate(r, 1)}
    assert all(R[g] == death[g]-1 for g in original)
    for g in spokes:
        earned = sum(time[f] < death[g] for f in interior)
        assert earned*h0**2 <= len(interior)*v[g]**2
    full = h*h + 2*sum(d-1 for d in death.values())
    compressed = h0*h0 + 2*h0*(len(time)-h0) - 2*(K0+Xi+Kext+Cee)
    compressed += P*P + 2*sum(R[g] for g in outside)
    assert full == compressed
    checks += 1
    tied += len(set(death.values())) < h
    nonzero += bool(Xi)
    seen.add(tuple(R[g] for g in sorted(outside)))

assert checks == 40320 and tied and len(seen) > 1
print("Finite Fubini controls", checks, "tied", tied, "excess cap", nonzero)
print("Exterior receipt vectors", len(seen), "two directions and one internal original")
