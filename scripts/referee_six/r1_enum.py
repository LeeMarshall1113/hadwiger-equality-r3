# Exhaustive orderly enumeration (up to the 48 symmetries of the cube grid) of ALL antipodal subsets of size <= 8
# of the grid {0..n-1}^3, exact integer arithmetic, own code (rs_lib). Pruning used: only "subsets of antipodal sets
# are antipodal" (immediate from the definition) and lex-min orderly generation (hereditary, proof in the note).
# For every antipodal set of size 6: all points are vertices, 3-dimensional, 3+3 on two parallel planes, hull type,
# max degree <= 4 (D4), DEG3 and DEG3+ at every degree-3 vertex, octahedra: parallel opposite facets.
# Size 7: affinely X_s. Size 8: parallelepiped.
# usage: python r1_enum.py n time_limit_seconds [restrict_dims]
import sys, time
from itertools import permutations, product
sys.path.insert(0, __file__.rsplit('\\', 1)[0] if '\\' in __file__ else '.')
from rs_lib import *

n = int(sys.argv[1]); TL = float(sys.argv[2])
dims = tuple(int(c) for c in sys.argv[3].split(',')) if len(sys.argv) > 3 else (n, n, n)
T0 = time.time()
P = [(x, y, z) for x in range(dims[0]) for y in range(dims[1]) for z in range(dims[2])]
N = len(P); index = {p: i for i, p in enumerate(P)}
G = []
for perm in permutations(range(3)):
    for fl in product((0, 1), repeat=3):
        img = []
        ok = True
        for p in P:
            q = []
            for k in range(3):
                c = p[perm[k]]
                if fl[k]: c = dims[perm[k]] - 1 - c
                q.append(c)
            q = tuple(q)
            if q not in index: ok = False; break
            img.append(index[q])
        if ok: G.append(img)
G = [g for g in G]
orbit_min = [min(g[i] for g in G) for i in range(N)]
print('grid', dims, 'points', N, 'group order', len(G), flush=True)

count = {k: 0 for k in range(1, 9)}
orbit_total = {k: 0 for k in range(1, 9)}
stats = {'6_3p3': 0, '6_not3p3': 0, '6_nonvertex': 0, '6_planar': 0, '6_maxdeg_gt4': 0, 'deg3_vertices': 0,
         'deg3_fail': 0, 'type_nonsimp': 0, 'type_octa': 0, 'type_stacked': 0, 'type_other': 0,
         'octa_parallel': 0, 'octa_noparallel': 0, 'octa_nonplanarlink': 0,
         '7_Xs': 0, '7_notXs': 0, '7_nonvertex': 0, '8_ppd': 0, '8_notppd': 0}
bad = []
timed_out = False

def canonical(S):
    for g in G:
        img = sorted(g[i] for i in S)
        if img < S: return 0
    st = sum(1 for g in G if sorted(g[i] for i in S) == S)
    return st

def check6(X):
    if not all_vertices(X): stats['6_nonvertex'] += 1; bad.append(('nonvertex6', X)); return
    if not is_3d(X): stats['6_planar'] += 1; bad.append(('planar6', X)); return
    if is_3plus3(X): stats['6_3p3'] += 1
    else: stats['6_not3p3'] += 1; bad.append(('NOT 3+3', X))
    F, E, adj, verts = hull_graph(X)
    degs = sorted(len(adj[i]) for i in range(6))
    if degs[-1] > 4: stats['6_maxdeg_gt4'] += 1; bad.append(('deg>4', X, degs))
    fl, nd3 = deg3_check(X, adj)
    stats['deg3_vertices'] += nd3
    if fl: stats['deg3_fail'] += 1; bad.append(('DEG3', X, fl[:2]))
    simp = all(len(on) == 3 for (_, _, on) in F)
    if not simp: stats['type_nonsimp'] += 1
    elif degs == [4] * 6:
        stats['type_octa'] += 1
        if opposite_parallel_facets_octa(X, adj): stats['octa_parallel'] += 1
        else: stats['octa_noparallel'] += 1; bad.append(('octa no parallel facets', X))
        # non-planar link?
        for c in range(6):
            L = [X[i] for i in adj[c]]
            if dot(cross(sub(L[1], L[0]), sub(L[2], L[0])), sub(L[3], L[0])) != 0:
                stats['octa_nonplanarlink'] += 1; break
    elif degs == [3, 3, 4, 4, 5, 5]: stats['type_stacked'] += 1; bad.append(('stacked', X))
    else: stats['type_other'] += 1; bad.append(('other type', X, degs))

def check7(X):
    if not all_vertices(X): stats['7_nonvertex'] += 1; bad.append(('nonvertex7', X)); return
    if is_Xs(X): stats['7_Xs'] += 1
    else: stats['7_notXs'] += 1; bad.append(('NOT Xs', X))

def check8(X):
    if is_parallelepiped(X): stats['8_ppd'] += 1
    else: stats['8_notppd'] += 1; bad.append(('NOT parallelepiped', X))

ROOTS = [int(a) for a in sys.argv[4].split(',')] if len(sys.argv) > 4 and sys.argv[4] != 'all' else None
LO = int(sys.argv[5]) if len(sys.argv) > 5 else 0
HI = int(sys.argv[6]) if len(sys.argv) > 6 else 10**9

def dfs(S, wit):
    global timed_out
    k = len(S)
    s0 = S[0]
    rng = range(max(S[-1] + 1, LO), min(N, HI)) if k == 1 else range(S[-1] + 1, N)
    for p in rng:
        if k == 1: print('  second', p, P[p], round(time.time() - T0, 1), {kk: count[kk] for kk in range(5, 9)}, flush=True)
        if orbit_min[p] < s0: continue
        S2 = S + [p]
        st = canonical(S2)
        if not st: continue
        X = [P[i] for i in S2]
        newp = P[p]
        wit2 = {}
        ok = True
        # new pairs first (most likely to fail)
        for i in range(k):
            w = pair_witness(X, X[i], newp)
            if w is None: ok = False; break
            wit2[(i, k)] = w
        if not ok: continue
        for (i, j), w in wit.items():
            x, y = X[i], X[j]
            t = dot(w, newp)
            if dot(w, x) >= t >= dot(w, y): wit2[(i, j)] = w; continue
            w2 = pair_witness(X, x, y)
            if w2 is None: ok = False; break
            wit2[(i, j)] = w2
        if not ok: continue
        k2 = k + 1
        count[k2] += 1; orbit_total[k2] += len(G) // st
        if k2 == 6: check6(X)
        elif k2 == 7: check7(X)
        elif k2 == 8: check8(X)
        if k2 < 8: dfs(S2, wit2)
        if time.time() - T0 > TL: timed_out = True; return

roots_done = 0
roots = [s for s in range(N) if orbit_min[s] == s]
if ROOTS is not None: roots = [s for s in roots if s in ROOTS]
for s in roots:
    count[1] += 1; orbit_total[1] += len(G) // canonical([s])
    dfs([s], {})
    if timed_out: break
    roots_done += 1
    print('root', s, P[s], 'done', round(time.time() - T0, 1), 's; counts', {k: count[k] for k in range(4, 9)}, flush=True)

print('TIMED OUT' if timed_out else 'COMPLETE', 'roots done', roots_done, 'of', len(roots))
print('reps by size', count)
print('labelled sets by size (orbit sums)', orbit_total)
print('stats', stats)
print('bad', len(bad))
for b in bad[:30]: print('  ', b)
print('time', round(time.time() - T0, 1))
