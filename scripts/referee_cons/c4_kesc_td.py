# Theorem 8.3 (k-ESC) and Lemma 8.1 (TD): exact illumination numbers by set cover over lit vertex sets.
import sys, time, random, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rc_lib import Hull, Lighting
from fractions import Fraction as Fr

T0 = time.time()
LIMIT = float(sys.argv[1]) if len(sys.argv) > 1 else 600.0
MODE = sys.argv[2] if len(sys.argv) > 2 else 'kesc'
SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 1
if os.path.exists(os.environ.get('GAMING_FLAG_PATH', '')):
    LIMIT = min(LIMIT, 110.0)
random.seed(SEED)
SC = 12   # all rationals have denominator dividing 12


def sc(p): return tuple(int(Fr(c)*SC) for c in p)


def rq(lo, hi):   # random rational with denominator 4 or 6 in [lo,hi]
    d = random.choice([2, 3, 4, 6])
    return Fr(random.randint(int(lo*d), int(hi*d)), d)


def outside_Q(p): return any(c < 0 or c > 1 for c in p)


def kesc_instance(residual):
    s = random.choice([Fr(1, 3), Fr(1, 2), Fr(2, 3), Fr(1, 4)]) if residual else random.choice([Fr(0), Fr(1, 3), Fr(1, 2), Fr(1), Fr(1, 4)])
    X = [(0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 1), (0, s, 0), (1, 0, 0), (1, 1, 0)]
    K = list(X)
    if not residual:
        for c in [(0, 0, 0), (0, 1, 0)]:
            if random.random() < 0.3:
                K.append(c)
    for _ in range(random.choice([0, 0, 1, 2])):
        p = (rq(0, 1), rq(0, 1), rq(0, 1))
        if residual and p[0] == 0 and p[2] == 0:
            continue
        # optionally near the missing edge
        K.append(p)
    S = []
    k = random.choice([1, 1, 2, 2, 3])
    while len(S) < k:
        if residual:
            p = (rq(-1, 2), rq(0, 1), rq(-1, 2))
        else:
            p = (rq(-1, 2), rq(-1, 2), rq(-1, 2))
        if outside_Q(p):
            S.append(p)
    return s, K, S


def run_kesc():
    stats = {}
    fails = 0; n = 0; tight = 0
    while time.time() - T0 < LIMIT:
        residual = random.random() < 0.4
        s, K, S = kesc_instance(residual)
        Kp = [sc(p) for p in K]; Sp = [sc(p) for p in S]
        HK = Hull(Kp)
        M = [c for c in [(0, 0, 0), (0, SC, 0)] if not HK.contains(c)]
        allp = list(dict.fromkeys(Kp + Sp))
        H = Hull(allp)
        if not H.ok:
            continue
        Vpts = [H.pts[v] for v in H.verts]
        Sprime = [p for p in dict.fromkeys(Sp) if p in Vpts]
        if not Sprime:
            continue
        L = Lighting(H)
        I = L.I()
        tau = L.tau([H.verts[Vpts.index(p)] for p in Sprime])
        eps = 1 if (len(M) == 2 and all(0 <= p[1] <= SC for p in Sprime)) else 0
        bound = 4 + tau + eps
        key = ('res' if eps else ('M2' if len(M) == 2 else 'M%d' % len(M)), len(Sprime), I, tau)
        stats[key] = stats.get(key, 0) + 1
        n += 1
        if I == bound:
            tight += 1
        if I > bound:
            fails += 1
            print('FAIL', s, K, S, 'I', I, 'tau', tau, 'eps', eps); sys.stdout.flush()
        # ESC (one point): I<=5, or <=6 in residual
        if len(Sprime) == 1 and len(S) == 1:
            esc_b = 6 if eps else 5
            if I > esc_b:
                print('ESC FAIL', s, K, S, I); sys.stdout.flush()
    print('k-ESC instances %d, failures %d, bound attained %d, time %.0fs' % (n, fails, tight, time.time()-T0))
    agg = {}
    for (cls, k, I, tau), v in stats.items():
        agg.setdefault(cls, {}).setdefault((k, I, tau), 0)
        agg[cls][(k, I, tau)] += v
    for cls in sorted(agg):
        print('  %s  (|S\'|, I, tau): count  %s' % (cls, dict(sorted(agg[cls].items()))))


def run_td():
    n = 0; fails = 0; pairs = 0; eq = 0; strict = 0
    while time.time() - T0 < LIMIT:
        m = random.randint(7, 11)
        kind = random.random()
        if kind < 0.5:
            pts = [(random.randint(-6, 6), random.randint(-6, 6), random.randint(-6, 6)) for _ in range(m)]
        else:   # points near a cube / prism-like, more antipodality
            base = [(x, y, z) for x in (0, 6) for y in (0, 6) for z in (0, 6)]
            random.shuffle(base)
            pts = base[:random.randint(4, 8)] + [(random.randint(-2, 8), random.randint(-2, 8), random.randint(-2, 8)) for _ in range(random.randint(1, 4))]
        pts = list(dict.fromkeys(pts))
        H = Hull(pts)
        if not H.ok:
            continue
        V = [H.pts[v] for v in H.verts]
        if len(V) < 6:
            continue
        HP = Hull(V); LP = Lighting(HP)
        IP = LP.I()
        n += 1
        for v in range(len(V)):
            rest = V[:v] + V[v+1:]
            Hr = Hull(rest)
            if not Hr.ok:
                continue
            Lr = Lighting(Hr)
            Ir = Lr.I()
            t = LP.tau([u for u in HP.verts if u != v])
            pairs += 1
            if t > Ir or IP > Ir + 1:
                fails += 1
                print('TD FAIL', V, v, 'tau', t, 'I(P-v)', Ir, 'I(P)', IP); sys.stdout.flush()
            if t == Ir:
                eq += 1
            else:
                strict += 1
            if time.time() - T0 > LIMIT:
                break
    print('TD: polytopes %d, (P,v) pairs %d, failures %d, tau_P(V-v) = I(P-v) in %d, < in %d, time %.0fs' %
          (n, pairs, fails, eq, strict, time.time()-T0))


if MODE == 'kesc':
    run_kesc()
else:
    run_td()
