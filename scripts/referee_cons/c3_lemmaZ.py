# Lemma 4.5 (Z): test T_al u {(w1,w2,1)} for antipodality directly in 3D (hull + lighting), on a rational grid,
# and compare with the conclusions (a)-(d) and the phi-transferred statements for al <= -1.
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rc_lib import antipodal_set
from fractions import Fraction as Fr

T0 = time.time()
LIMIT = float(sys.argv[1]) if len(sys.argv) > 1 else 600.0
if os.path.exists(os.environ.get('GAMING_FLAG_PATH', '')):
    LIMIT = min(LIMIT, 110.0)
DEN = int(sys.argv[2]) if len(sys.argv) > 2 else 6      # grid step 1/DEN
RANGE = 3


def in_tri(p, A, B, C):
    def cr(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    d1, d2, d3 = cr(A, B, p), cr(B, C, p), cr(C, A, p)
    neg = d1 < 0 or d2 < 0 or d3 < 0
    pos = d1 > 0 or d2 > 0 or d3 > 0
    return not (neg and pos)


def predicted(al, w):
    """True if Lemma 4.5 allows w (necessary-condition region)."""
    w1, w2 = w
    if al > 1:
        return False
    if 0 < al <= 1:
        return w in [(Fr(1), Fr(0)), (al - 1, Fr(1))]
    if -1 < al < 0:
        D1 = [(Fr(1), Fr(0)), (1 + al, Fr(1)), (1 + al, -al)]
        D2 = [(al - a, 1 - b) for a, b in D1]
        return in_tri(w, *D1) or in_tri(w, *D2)
    if al == 0:
        if w1 == 1:
            return -1 <= w2 <= 1
        if w1 == -1:
            return 0 <= w2 <= 2
        return False
    if al < -2:
        return False
    if -2 <= al < -1:
        return w in [(Fr(-1), Fr(0)), (al + 1, Fr(1))]
    if al == -1:
        # phi on z=1: w -> (-w1-w2, w2), maps T_{-1} to T_0
        return predicted(Fr(0), (-w1 - w2, w2))
    raise ValueError


als = sorted(set([Fr(k, DEN) for k in range(-3*DEN, 2*DEN+1)] + [Fr(-2), Fr(-1), Fr(0), Fr(1)]))
stats = {}
fails = []
tested = 0
done = True
for al in als:
    S = DEN * al.denominator
    for i in range(-RANGE*DEN, RANGE*DEN+1):
        for j in range(-RANGE*DEN, RANGE*DEN+1):
            if time.time() - T0 > LIMIT:
                done = False; break
            w = (Fr(i, DEN), Fr(j, DEN))
            pts = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (al, 1, 1), (w[0], w[1], 1)]
            ip = [tuple(int(c*S) for c in p) for p in pts]
            if len(set(ip)) < 6:
                continue
            a, _ = antipodal_set(ip)
            tested += 1
            if a:
                pr = predicted(al, w)
                key = 'al>1' if al > 1 else '0<al<=1' if al > 0 else 'al=0' if al == 0 else '-1<al<0' if al > -1 else 'al=-1' if al == -1 else '-2<=al<-1' if al >= -2 else 'al<-2'
                stats.setdefault(key, [0, 0])
                stats[key][0] += 1
                if not pr:
                    stats[key][1] += 1
                    fails.append((al, w))
        if not done:
            break
    if not done:
        break
print('grid step 1/%d, range [-%d,%d]^2, al values %d, tested %d, finished=%s' % (DEN, RANGE, RANGE, len(als), tested, done))
for k, v in sorted(stats.items()):
    print('  %-10s antipodal extensions %6d   outside Lemma 4.5 region: %d' % (k, v[0], v[1]))
for f in fails[:20]:
    print('  FAIL', f)
print('time %.0fs' % (time.time()-T0))
