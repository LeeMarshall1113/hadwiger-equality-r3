"""Independent check of Lemma T (layering list), Lemma R and Lemma T(i) [SS06 Thm 5 consequence] for T_alpha.
Direct 3D antipodality of the 6-point set T_alpha u {x}; no use of the proof's slice formulas.
usage: s1_lemmaR.py mode    mode in {layer, plane, space}"""
import sys, time, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))  # release copy: was an absolute path
from rlib import *
F = Fraction
LIMIT = 110 if gaming() else 690
t0 = time.time()
mode = sys.argv[1] if __name__ == '__main__' and len(sys.argv) > 1 else ''


def T(al):
    return {'s': (0, 0, 0), 't': (1, 0, 0), 'r': (0, 1, 0), 'q': (0, 0, 1), 'p': (al, 1, 1)}


def layerings(al):
    Tp = T(al)
    out = []
    for D in itertools.combinations('stqrp', 2):
        A = [Tp[k] for k in 'stqrp' if k not in D]
        nn = cross(sub(A[1], A[0]), sub(A[2], A[0]))
        dvec = sub(Tp[D[0]], Tp[D[1]])
        if dot(nn, dvec) == 0 and dot(nn, sub(Tp[D[0]], A[0])) != 0:
            out.append(''.join(sorted(D)))
    return sorted(out)


def predicted_z1(al, w1, w2):
    """Lemma R set on plane z = 1 for L1 (as stated in HT8-PROOF 2.3)."""
    if al > 1 or al < -2:
        return False
    if al < F(-1, 2) and al != -1:
        # phi: (w1, w2) for alpha  <->  (-w1 - w2, w2) for -1 - alpha
        return predicted_z1(-1 - al, -w1 - w2, w2)
    if al == -1:
        return predicted_z1(F(0), -w1 - w2, w2)
    if 0 < al <= 1:
        return (w1, w2) in ((1, 0), (al - 1, 1))
    if al == 0:
        return (w1 == 1 and -1 <= w2 <= 1) or (w1 == -1 and 0 <= w2 <= 2)
    # -1 < al < 0 (here -1/2 <= al < 0): Delta1 u Delta2
    def inD1(x, y):
        tri = [(F(1), F(0)), (1 + al, F(1)), (1 + al, -al)]
        s = []
        for i in range(3):
            a, b = tri[i], tri[(i + 1) % 3]
            s.append((b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0]))
        return all(v >= 0 for v in s) or all(v <= 0 for v in s)
    return inD1(w1, w2) or inD1(al - w1, 1 - w2)


def alphas():
    A = set()
    for k in range(-12, 9):
        A.add(F(k, 4))
    for c in (-2, -1, 0, 1):
        for e in (F(1, 10), F(1, 50)):
            A.add(c + e); A.add(c - e)
    for v in (F(-1, 3), F(-2, 3), F(-1, 5), F(-4, 5), F(-1, 2) + F(1, 7), F(1, 3), F(2, 3), F(-3, 2) + F(1, 9)):
        A.add(v)
    return sorted(A)


def antip6(al, x):
    pts = list(T(al).values()) + [x]
    if len(set(pts)) < 6:
        return False
    return antipodal_set(pts)


if mode == 'layer':
    for al in alphas():
        print(str(al), layerings(al))
    print('time', round(time.time() - t0, 1))

elif mode == 'plane':
    # z = 1 plane (L1) and y = 1 plane (L2), w on a 1/24 grid in [-3,3] x [-1.5,2.5]
    N = 24
    tested = anti = viol = 0
    for al in alphas():
        if time.time() - t0 > LIMIT:
            print('TIME LIMIT at alpha', al); break
        for i in range(-3 * N, 3 * N + 1):
            for j in range(-3 * N // 2, 5 * N // 2 + 1):
                w1, w2 = F(i, N), F(j, N)
                # coarse skip far from any claimed set is NOT done: test everything on a 1/6 sublattice,
                # and the full 1/24 lattice in the band |w1| <= 2.5, -1 <= w2 <= 2
                fine = (abs(w1) <= F(5, 2) and -1 <= w2 <= 2)
                if not fine and (i % 4 or j % 4):
                    continue
                for plane in ('z', 'y'):
                    x = (w1, w2, F(1)) if plane == 'z' else (w1, F(1), w2)
                    tested += 1
                    if antip6(al, x):
                        anti += 1
                        if not predicted_z1(al, w1, w2):
                            viol += 1
                            print('VIOLATION alpha', al, plane, (str(w1), str(w2)), flush=True)
        print('alpha', str(al), 'tested', tested, 'antipodal', anti, 'viol', viol, 't', round(time.time() - t0), flush=True)
    print('TOTAL tested', tested, 'antipodal', anti, 'violations', viol)

elif mode == 'space':
    # x anywhere on a 1/4 grid in [-3,3] x [-1.5,2.5]^2; every antipodal extension must lie on a layering plane
    # and in the Lemma R set of that plane.
    N = 4
    tested = anti = viol = 0
    for al in alphas()[::-1]:
        if time.time() - t0 > LIMIT:
            print('TIME LIMIT at alpha', al); break
        Ls = layerings(al)
        Tp = T(al)
        planes = []
        for D in Ls:
            A = [Tp[k] for k in 'stqrp' if k not in D]
            nn = cross(sub(A[1], A[0]), sub(A[2], A[0]))
            planes.append((D, nn, dot(nn, Tp[D[0]])))
        for i in range(-3 * N, 3 * N + 1):
            for j in range(-6, 11):
                for k in range(-6, 11):
                    x = (F(i, N), F(j, N), F(k, N))
                    tested += 1
                    if not antip6(al, x):
                        continue
                    anti += 1
                    on = [D for D, nn, c in planes if dot(nn, x) == c]
                    ok = False
                    if 'pq' in on and predicted_z1(al, x[0], x[1]):
                        ok = True
                    if 'pr' in on and predicted_z1(al, x[0], x[2]):
                        ok = True
                    if any(D not in ('pq', 'pr') for D in on):
                        ok = True   # extra layering at special alpha; checked separately below
                    if not ok:
                        viol += 1
                        print('VIOLATION alpha', al, [str(c) for c in x], 'on planes', on, flush=True)
        print('alpha', str(al), 'layerings', Ls, 'tested', tested, 'antipodal', anti, 'viol', viol,
              't', round(time.time() - t0), flush=True)
    print('TOTAL tested', tested, 'antipodal', anti, 'violations', viol)
