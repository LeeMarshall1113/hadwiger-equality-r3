import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from rlib import illum, to_int_points
T0 = time.time()
cube = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
tests = {
    "cube(8)": cube,
    "X_0(7)": [p for p in cube if p != (0, 1, 0)],
    "X_1/2(7)": [p for p in cube if p not in ((0, 0, 0), (0, 1, 0))] + [(0, Fr(1, 2), 0)],
    "tetra(4)": [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)],
    "octa(6)": [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)],
    "triprism(6)": [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 1), (0, 1, 1)],
    "sqpyr(5)": [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (Fr(1, 2), Fr(1, 2), 1)],
    "cube+cap(?)": cube + [(Fr(1, 2), Fr(1, 2), 2)],
    "Q-c0 cut by plane x+y+z>=1/2 (7)": [p for p in cube if p != (0, 0, 0)] + [(Fr(1, 2), 0, 0), (0, Fr(1, 2), 0), (0, 0, Fr(1, 2))],
}
for k, p in tests.items():
    ip, L = to_int_points([tuple(Fr(c) for c in q) for q in p])
    I, verts, facets, inc = illum(ip)
    print(k, "I =", I, "verts", len(verts), "facets", len(facets))
# odd prisms over near-regular pentagon via rational points on circle
import math
def ratcirc(m):
    pts = []
    for k in range(m):
        t = Fr(round(math.tan(math.pi * k / m) * 1000), 1000) if k != m // 2 or m % 2 else None
        th = math.pi * 2 * k / m
        # stereographic rational approx
        tt = Fr(round(math.tan(th / 2) * 10000), 10000) if abs(math.cos(th / 2)) > 1e-9 else None
        if tt is None: pts.append((Fr(-1), Fr(0)))
        else: pts.append(((1 - tt * tt) / (1 + tt * tt), 2 * tt / (1 + tt * tt)))
    return pts
for m in (5, 7):
    c = ratcirc(m)
    pr = [(x, y, Fr(0)) for x, y in c] + [(x, y, Fr(1)) for x, y in c]
    ip, L = to_int_points(pr)
    I, verts, facets, inc = illum(ip)
    print("prism", m, "I =", I, "verts", len(verts))
print("time", round(time.time() - T0, 2))
