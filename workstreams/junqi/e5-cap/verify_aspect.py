"""Replay all weighted grids, then enclose each entire interval in the cut size."""
from fractions import Fraction as Q
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

assert __debug__
S = 10**6
H = Q(".24013")
h0 = Q(".24007")
B = Q(".0437272")  # strict lower bound from BIPARTITE_OPTIMUM.md
D = Q(".0313")
# Aspect, maximum missing fraction, upper mean, expected upper rounded up.
# Input columns use millionths. Last column uses 10^-8.
nodes = [
    (454100, 178000, 32000, 21205448),
    (455000, 178000, 40000, 21158612),
    (460000, 180000, 40000, 20840949),
    (470000, 190000, 40000, 20327911),
    (480000, 200000, 40000, 20095635),
    (500000, 200000, 40000, 19258684),
    (454100, 150000, 40000, 21081537),
    (460000, 150000, 40000, 20685631),
]
source = Path(__file__).resolve().with_name("aspect.cpp")
with TemporaryDirectory() as tmp:
    exe = Path(tmp) / "grid"
    run(["g++", "-std=c++17", "-Wall", "-Wextra", "-Werror", "-O3",
         "-fsanitize=undefined", "-fno-sanitize-recover=all",
         str(source), "-o", str(exe)], check=True)
    data = "".join(f"{a} {k} 31300 {m}\n" for a, k, m, _ in nodes)
    result = run([str(exe)], input=data, text=True, capture_output=True, check=True)
lines = result.stdout.splitlines()
assert len(lines) == 4 * len(nodes)
for j, (a, k, m, rounded) in enumerate(nodes):
    row = -((-S * a) // (S - a))
    col = -((-S * (S - a)) // a)
    title = (f"aspect (scale {S}) k={k}, D=31300, M={m}, weights {row} {col}, "
             "blocks 1600 1600 100")
    assert lines[4*j] == title and lines[4*j+1].startswith("weighted upper ")
    w = Q(lines[4*j+1].split()[-1])
    assert rounded-1 < w * 10**8 <= rounded
    print(f"a={a}/{S}, k={k}/{S}, M={m}/{S}, weights={row},{col}, W<={rounded}/10^8")


def z(a):
    return a * (1 - a)


def endpoint(node):
    a, _, _, w = node
    area = z(Q(a, S))
    return H * area - H**2 / 2 + area**2 * Q(w, 10**8)


def upper(left, right, cap):
    l, r = Q(left[0], S), Q(right[0], S)
    assert Q(".4541") <= l < r <= Q(1, 2)
    assert cap <= min(left[1], right[1])
    assert D <= 1 - H / z(l)
    assert 1 - h0 / z(r) <= Q(min(left[2], right[2]), S)
    # For a path polynomial the lower second derivative is -13/20.
    # Maximize the interpolant plus its exact quadratic error envelope.
    c = Q(13, 40) * (r - l)**2
    u, v = endpoint(left), endpoint(right)
    t = min(1, max(0, (v - u + c) / (2 * c)))
    return (1 - t) * u + t * v + c * t * (1 - t)


a0 = Q(".4541")
assert 2 - 12*a0 + 12*a0**2 < 0
assert -2 * H + (-6 + 18*a0 - 12*a0**2) / 2 >= -Q(13, 20)
rows = [
    ([6, 7, 3, 4, 5], 150000, 760),
    ([0, 1, 2, 3, 4, 5], 178000, 8),
    ([2, 3, 4, 5], 180000, 500),
    ([3, 4, 5], 190000, 900),
    ([4, 5], 200000, 1000),
]
for path, cap, gain in rows:
    assert nodes[path[-1]][0] == S//2
    worst = max(upper(nodes[i], nodes[j], cap) for i, j in zip(path, path[1:]))
    assert worst < B - Q(gain, 10**7)
    print(f"from a={nodes[path[0]][0]}/{S}, cap={cap}/{S}, upper={worst}, gain>{gain}/10^7")
print("All eight grids and all interpolated comparisons passed.")
