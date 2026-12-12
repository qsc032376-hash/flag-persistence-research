"""Check the prescribed-cut rounding lemma on every simple graph up to five vertices."""
from itertools import combinations, product


def verify(n):
    pairs = list(combinations(range(n), 2))
    assignments = []
    for p in product(range(3), repeat=n):
        # Edge crosses between two clone classes of size 2. Numerators count
        # cross edges before dividing by n^2 times the clone size squared.
        weights = tuple(p[i]*(2-p[j]) + p[j]*(2-p[i]) for i, j in pairs)
        assignments.append((sum(p), p.count(1) <= 1, weights))
    tested = 0
    for graph in range(1 << len(pairs)):
        indices = [i for i in range(len(pairs)) if graph & (1 << i)]
        best = [-1] * (2*n+1)
        rounded = best.copy()
        for mass, extreme, weights in assignments:
            crosses = sum(weights[i] for i in indices)
            best[mass] = max(best[mass], crosses)
            if extreme:
                rounded[mass] = max(rounded[mass], crosses)
            tested += 1
        assert best == rounded
    print(f"n={n}  simple_graphs={1 << len(pairs)}  half_integral_cut_checks={tested}")


if __name__ == '__main__':
    for n in range(1, 6):
        verify(n)
