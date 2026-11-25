# D4 (Prop 2.19) and DG3 degree step: exhaustive antipodal sets in {0..2}^3, random antipodal 6-sets in {0..3}^3.
import sys, time, random, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rc_lib import Hull, antipodal_set, sub, cross, dot
from itertools import combinations, product

T0 = time.time()
LIMIT = float(sys.argv[1]) if len(sys.argv) > 1 else 660.0
GAMING = os.path.exists(os.environ.get('GAMING_FLAG_PATH', ''))
if GAMING:
    LIMIT = min(LIMIT, 110.0)


def ok_small(S):
    """antipodality for sets of size <= 4 (planar allowed)."""
    if len(S) <= 2:
        return True
    if len(S) == 3:
        return cross(sub(S[1], S[0]), sub(S[2], S[0])) != (0, 0, 0)
    a, b, c, d = S
    if dot(cross(sub(b, a), sub(c, a)), sub(d, a)) != 0:
        return all(ok_small(T) for T in combinations(S, 3))
    # planar: must be a parallelogram
    return (a[0]+b[0] == c[0]+d[0] and a[1]+b[1] == c[1]+d[1] and a[2]+b[2] == c[2]+d[2] and
            ok_small((a, b, c)) and ok_small((a, b, d))) or \
           (a[0]+c[0] == b[0]+d[0] and a[1]+c[1] == b[1]+d[1] and a[2]+c[2] == b[2]+d[2] and ok_small((a, b, c)) and ok_small((a, c, d))) or \
           (a[0]+d[0] == b[0]+c[0] and a[1]+d[1] == b[1]+c[1] and a[2]+d[2] == b[2]+c[2] and ok_small((a, b, d)) and ok_small((a, b, c)))


def is_anti(S):
    if len(S) <= 4:
        return ok_small(S), None
    return antipodal_set(S)


def maxdeg(H):
    return max(H.degree(v) for v in H.verts)


def exhaustive(grid):
    P = list(grid)
    n = len(P)
    counts = {}
    bad = []
    degmax = {}
    stack = [((i,),) for i in range(n)]
    stack = [(i,) for i in range(n)]
    while stack:
        if time.time() - T0 > LIMIT:
            return counts, bad, degmax, False
        S = stack.pop()
        k = len(S)
        counts[k] = counts.get(k, 0) + 1
        if k >= 6:
            pts = [P[i] for i in S]
            H = Hull(pts)
            md = maxdeg(H)
            degmax[k] = max(degmax.get(k, 0), md)
            if md > 4:
                bad.append(pts)
        if k == 8:
            continue
        for j in range(S[-1]+1, n):
            T = [P[i] for i in S] + [P[j]]
            a, _ = is_anti(T)
            if a:
                stack.append(S + (j,))
    return counts, bad, degmax, True


g2 = list(product(range(3), repeat=3))
counts, bad, degmax, done = exhaustive(g2)
print('grid {0..2}^3 exhaustive done=%s counts=%s maxdeg by size=%s violations=%d time=%.0fs' %
      (done, dict(sorted(counts.items())), degmax, len(bad), time.time()-T0))
for b in bad[:5]:
    print('  VIOLATION', b)
sys.stdout.flush()

# random antipodal 6-sets in {0..3}^3
g3 = list(product(range(4), repeat=3))
random.seed(20261125)
found = set(); tested = 0; viol = 0; deghist = {}
while time.time() - T0 < LIMIT:
    order = g3[:]
    random.shuffle(order)
    S = []
    for p in order:
        T = S + [p]
        a, _ = is_anti(T)
        if a:
            S = T
            if len(S) == 6:
                break
    if len(S) < 6:
        continue
    key = tuple(sorted(S))
    if key in found:
        continue
    found.add(key)
    H = Hull(S)
    md = maxdeg(H)
    deghist[md] = deghist.get(md, 0) + 1
    if md > 4:
        viol += 1
        print('  VIOLATION {0..3}^3', S)
print('grid {0..3}^3 random: %d distinct antipodal 6-sets, max-degree histogram %s, violations %d, time %.0fs' %
      (len(found), dict(sorted(deghist.items())), viol, time.time()-T0))
