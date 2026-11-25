"""Independent grid check of SS06 Thm 5 (as used: every 6-point antipodal set in R^3 lies on two parallel planes,
3 + 3).  DFS over antipodal subsets of a grid (antipodality passes to subsets, so it prunes).
usage: s6_ss06.py X Y Z"""
import sys, time, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))  # release copy: was an absolute path
from rlib import *
LIMIT = 110 if gaming() else 600
t0 = time.time()
X, Y, Z = map(int, sys.argv[1:4])
G = sorted((x, y, z) for x in range(X + 1) for y in range(Y + 1) for z in range(Z + 1))
nG = len(G)
cnt = {}
bad = 0
full6 = 0
to = [False]


def three_three(S):
    for a, b, c in itertools.combinations(S, 3):
        n = cross(sub(b, a), sub(c, a))
        if n == (0, 0, 0):
            continue
        vals = [dot(n, p) for p in S]
        vs = set(vals)
        if len(vs) == 2 and all(vals.count(v) == 3 for v in vs):
            return True
    return False


def dfs(S, start):
    global bad, full6
    if to[0]:
        return
    if time.time() - t0 > LIMIT:
        to[0] = True; return
    cnt[len(S)] = cnt.get(len(S), 0) + 1
    if len(S) == 6:
        if rank([sub(p, S[0]) for p in S[1:]]) == 3:
            full6 += 1
            if not three_three(S):
                bad += 1; print('SS06 FAIL', S, flush=True)
        return
    for i in range(start, nG):
        if not S and G[i][0] != 0:
            break
        T = S + [G[i]]
        # new point must be antipodal with every old one in conv T, and old pairs must stay antipodal
        if len(T) >= 2 and not antipodal_set(T):
            continue
        dfs(T, i + 1)


dfs([], 0)
print('grid', X, Y, Z, 'complete' if not to[0] else 'TIMED OUT (partial)', 'antipodal subsets by size', sorted(cnt.items()))
print('full-dimensional 6-point antipodal sets:', full6, 'not 3+3:', bad, 'time', round(time.time() - t0))
