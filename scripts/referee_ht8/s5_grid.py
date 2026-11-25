"""Exhaustive search over 8-point subsets of a grid in convex position with I >= 7 possible.
Pruning (both valid, proved in the referee note): for Y' subset Y in convex position with conv Y' full-dimensional,
(1) a pair co-lightable in conv Y' stays co-lightable in conv Y, (2) a set lit in conv Y' stays lit in conv Y.
So partial sets whose co-lightability graph has matching number >= 2, or that contain a lit triple, are cut
(I <= 8 - matching, I <= 6 with a lit triple).  Translation reduction: the first point has x = 0.
usage: s5_grid.py X Y Z  (grid {0..X} x {0..Y} x {0..Z})"""
import sys, time, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))  # release copy: was an absolute path
from rlib import *
LIMIT = 110 if gaming() else 700
t0 = time.time()
X, Y, Z = map(int, sys.argv[1:4])
G = sorted((x, y, z) for x in range(X + 1) for y in range(Y + 1) for z in range(Z + 1))
nG = len(G)
stats = {}
nodes = [0] * 9
pat = 0
pat_kind = {}
timed_out = [False]


def ok_partial(S):
    """returns False if S can be pruned."""
    if len(S) < 4:
        return True
    Q = Poly(S)
    if not Q.ok:
        # planar: require no point in the convex hull of others along a line -- cheap check: no 3 collinear
        for a, b, c in itertools.combinations(S, 3):
            if cross(sub(b, a), sub(c, a)) == (0, 0, 0):
                return False
        return True
    if not Q.allvert:
        return False
    Q.colight()
    if not Q.matching_le1():
        return False
    co = Q.co
    if len(S) == 8:
        return Q
    for a, b, c in itertools.combinations(range(Q.n), 3):
        if co[a] >> b & 1 and co[a] >> c & 1 and co[b] >> c & 1 and Q.lit((1 << a) | (1 << b) | (1 << c)):
            return False
    return Q


def dfs(S, start):
    if timed_out[0]:
        return
    if time.time() - t0 > LIMIT:
        timed_out[0] = True; return
    nodes[len(S)] += 1
    if len(S) == 8:
        Q = Poly(S); Q.colight()
        I = Q.illum(); nu = Q.antip_clique()
        global pat
        stats[(I, nu)] = stats.get((I, nu), 0) + 1
        nco = sum(bin(c).count('1') for c in Q.co) // 2
        if nco == 3:
            # triangle?
            e = [(i, j) for i in range(8) for j in range(i + 1, 8) if Q.co[i] >> j & 1]
            if len({v for ed in e for v in ed}) == 3:
                pat += 1
                k = ('prismatoid' if Q.prismatoid() else 'NON-prismatoid')
                pat_kind[k] = pat_kind.get(k, 0) + 1
        if I >= 7 and nu < I:
            print('COUNTEREXAMPLE', S, I, nu, flush=True)
        return
    for i in range(start, nG):
        if not S and G[i][0] != 0:
            break
        T = S + [G[i]]
        if ok_partial(T) is False:
            continue
        dfs(T, i + 1)


dfs([], 0)
print('grid', X, Y, Z, 'complete' if not timed_out[0] else 'TIMED OUT (partial)', 'nodes by size', nodes)
print('8-sets surviving pruning, (I, nu):', sorted(stats.items()))
print('8-sets with co-light graph exactly a triangle (HT8 antipodality pattern):', pat, pat_kind,
      '(counted only when no lit triple already appeared in a 7-point subset)')
print('time', round(time.time() - t0))
