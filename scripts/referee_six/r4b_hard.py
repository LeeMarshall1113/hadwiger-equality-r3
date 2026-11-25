# Adversarial continuous search (floats, pure Python): minimise a violation measure of "all 15 pairs antipodal"
# over 6-point sets, subject to staying a distance >= s0 away from every 3+3 split on parallel planes.
# viol(x, y) = min over candidate unit n of [max_v n.v - n.x] + [n.y - min_v n.v]  (= 0 iff the pair is antipodal;
# candidates = normalised cross products of the constraint vectors, which contain the extreme rays of the witness
# cone, so the measure is exactly 0 on antipodal pairs and > 0 otherwise). Everything is divided by the minimal
# width of X (so flattening does not help). S(X) = min over the 10 splits A|B of the distance of B from a plane
# parallel to aff A, divided by the minimal width.
# usage: python r4_adversarial.py seed time_limit
import sys, time, random, math
seed = int(sys.argv[1]); TL = float(sys.argv[2]); rnd = random.Random(seed); T0 = time.time()
from itertools import combinations
def sub(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def dot(a, b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def unit(a):
    r = math.sqrt(dot(a, a)); return None if r < 1e-14 else (a[0]/r, a[1]/r, a[2]/r)
SPL = [(A, tuple(i for i in range(6) if i not in A)) for A in combinations(range(6), 3) if 0 in A]

def width_min(X):
    best = 1e18
    for i, j, k in combinations(range(6), 3):
        n = unit(cross(sub(X[j], X[i]), sub(X[k], X[i])))
        if n is None: continue
        vals = [dot(n, v) for v in X]
        w = max(vals) - min(vals)
        best = min(best, w)
    return best

def pair_viol(X, i, j):
    x, y = X[i], X[j]
    W = [sub(x, v) for k, v in enumerate(X) if k != i] + [sub(v, y) for k, v in enumerate(X) if k != j]
    best = 1e18
    for a in range(len(W)):
        for b in range(a+1, len(W)):
            n = unit(cross(W[a], W[b]))
            if n is None: continue
            for s in (1, -1):
                m = (s*n[0], s*n[1], s*n[2])
                vals = [dot(m, v) for v in X]
                f = (max(vals) - vals[i]) + (vals[j] - min(vals))
                if f < best: best = f
    return best

def measures(X):
    th = width_min(X)
    if th < 1e-9: return 1e9, 0, th
    v = sum(pair_viol(X, i, j) for i in range(6) for j in range(i+1, 6)) / th
    S = 1e18
    for A, B in SPL:
        n = unit(cross(sub(X[A[1]], X[A[0]]), sub(X[A[2]], X[A[0]])))
        if n is None: S = 0; continue
        d = abs(dot(n, sub(X[B[1]], X[B[0]]))) + abs(dot(n, sub(X[B[2]], X[B[0]])))
        S = min(S, d / th)
    return v, S, th

def start():
    u = rnd.random()
    if u < 0.4:  # perturbed regular octahedron
        base = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
        e = rnd.choice((0.05, 0.2, 0.5))
        return [tuple(c + rnd.gauss(0, e) for c in p) for p in base]
    if u < 0.7:  # normal-form frame with c, c' random
        al, be, al2, be2 = [rnd.uniform(-1, 1) for _ in range(4)]
        return [(-1,-1,-1),(1,1,-1),(-1,1,1),(1,-1,1),(al, be, 3 + abs(al-be) + rnd.uniform(0, 2)),
                (al2, be2, -(3 + abs(al2+be2) + rnd.uniform(0, 2)))]
    return [tuple(rnd.gauss(0, 1) for _ in range(3)) for _ in range(6)]

results = {}
S0S = (0.02, 0.05, 0.1, 0.2, 0.4)
nstart = 0
while time.time() - T0 < TL:
    s0 = S0S[nstart % len(S0S)]; nstart += 1
    X = start()
    while measures(X)[1] < s0: X = start()
    def J(X):
        v, S, th = measures(X)
        return (v if S >= s0 else 1e9), v, S
    cur, cv, cS = J(X)
    sig = 0.1
    for it in range(2500):
        if time.time() - T0 > TL: break
        Y = [list(p) for p in X]
        if rnd.random() < 0.5:
            k = rnd.randrange(6); c = rnd.randrange(3); Y[k][c] += rnd.gauss(0, sig)
        else:
            for p in Y:
                for c in range(3): p[c] += rnd.gauss(0, sig / 3)
        Y = [tuple(p) for p in Y]
        val, v, S = J(Y)
        if val < cur:
            X, cur, cv, cS = Y, val, v, S; sig = min(0.5, sig * 1.3)
        else:
            sig = max(1e-7, sig * 0.97)
    rec = results.setdefault(s0, [])
    rec.append((cv if cS >= s0 * 0.999 else None, cS, cv))
    if cS >= s0 * 0.999 and cv < 1e-6:
        print('CANDIDATE (viol < 1e-6 with S >= s0):', s0, cv, cS, X, flush=True)

print('seed', seed, 'starts', nstart, 'time', round(time.time() - T0, 1))
for s0 in S0S:
    rec = results.get(s0, [])
    feas = sorted(r[0] for r in rec if r[0] is not None)
    print('s0', s0, 'starts', len(rec), 'feasible ends', len(feas), 'best viol', feas[:3] if feas else None,
          'median', feas[len(feas)//2] if feas else None)
