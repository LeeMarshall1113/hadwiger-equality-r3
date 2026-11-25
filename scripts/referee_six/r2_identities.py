# Symbolic (exact polynomial) re-derivation of the algebra of AR-NINE 1.6 and AR-LEMMA-O 1.1-1.4.
# Own tiny polynomial class over Fractions; no CAS, nothing imported from the authors.
from fractions import Fraction as Fr
from itertools import product

class Poly:
    def __init__(self, d=None): self.d = {k: v for k, v in (d or {}).items() if v != 0}
    @staticmethod
    def const(c): return Poly({(0,)*6: Fr(c)})
    @staticmethod
    def var(i):
        e = [0]*6; e[i] = 1; return Poly({tuple(e): Fr(1)})
    def __add__(s, o):
        o = o if isinstance(o, Poly) else Poly.const(o)
        d = dict(s.d)
        for k, v in o.d.items(): d[k] = d.get(k, 0) + v
        return Poly(d)
    __radd__ = __add__
    def __neg__(s): return Poly({k: -v for k, v in s.d.items()})
    def __sub__(s, o): return s + (-(o if isinstance(o, Poly) else Poly.const(o)))
    def __rsub__(s, o): return Poly.const(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, Poly) else Poly.const(o)
        d = {}
        for k1, v1 in s.d.items():
            for k2, v2 in o.d.items():
                k = tuple(a+b for a, b in zip(k1, k2)); d[k] = d.get(k, 0) + v1*v2
        return Poly(d)
    __rmul__ = __mul__
    def iszero(s): return not s.d

al, be, ga, al2, be2, Ga = [Poly.var(i) for i in range(6)]
A1, A2, B1, B2 = 1 - al, 1 + al, 1 - be, 1 + be
A1p, A2p, B1p, B2p = 1 - al2, 1 + al2, 1 - be2, 1 + be2
gp = ga - 3 + al - be; gm = ga - 3 - al + be; hp = ga - 1 + al + be; hm = ga - 1 - al - be
Gp = Ga - 1 - al2 + be2; Gm = Ga - 1 + al2 - be2; Hp = Ga - 3 - al2 - be2; Hm = Ga - 3 + al2 + be2
nd = {'A+': (A1, A2p), 'B+': (B2, B1p), 'A-': (A2, A1p), 'B-': (B1, B2p)}
lower_fam = {'A+': 'T', 'B+': 'T', 'A-': 'B', 'B-': 'B'}
upper_fam = {'A+': 'R', 'B-': 'R', 'A-': 'L', 'B+': 'L'}
PQ = {'T': (gp, Gp), 'B': (gm, Gm), 'R': (hp, Hp), 'L': (hm, Hm)}
pipi = {('T', 'R'): (B2, B2p), ('T', 'L'): (A1, A1p), ('B', 'R'): (A2, A2p), ('B', 'L'): (B1, B1p)}

def tau(X):
    P_, Q_ = PQ[lower_fam[X]]; n, d = nd[X]; return d*P_ - n*Q_
def sig(Y):
    P_, Q_ = PQ[upper_fam[Y]]; n, d = nd[Y]; return d*P_ - n*Q_
def D(X, Y): return nd[X][0]*nd[Y][1] - nd[Y][0]*nd[X][1]

# check the stated definitions of the eight forms against the formulas written in AR-LEMMA-O 1.1
stated = {'tA+': Gp*0 + gp*A2p - Gp*A1, 'tB+': gp*B1p - Gp*B2, 'tA-': gm*A1p - Gm*A2, 'tB-': gm*B2p - Gm*B1,
          'sA+': hp*A2p - Hp*A1, 'sB-': hp*B2p - Hp*B1, 'sA-': hm*A1p - Hm*A2, 'sB+': hm*B1p - Hm*B2}
ok = True
for X in ('A+', 'B+', 'A-', 'B-'):
    ok &= (tau(X) - stated['t' + X]).iszero()
for Y in ('A+', 'B-', 'A-', 'B+'):
    ok &= (sig(Y) - stated['s' + Y]).iszero()
print('family/table consistency of the eight forms:', ok)

# (I1) for all 16 lower/upper combinations
nI1 = 0
for X in ('A+', 'B+', 'A-', 'B-'):
    for Y in ('A+', 'B-', 'A-', 'B+'):
        F1, F2 = lower_fam[X], upper_fam[Y]
        pi, pip = pipi[(F1, F2)]
        Q_ = PQ[F1][1]
        lhs = nd[Y][1]*tau(X) - nd[X][1]*sig(Y)
        rhs = -Q_*D(X, Y) - 2*nd[X][1]*(pi*nd[Y][1] + pip*nd[Y][0])
        good = (lhs - rhs).iszero(); nI1 += good
        if not good: print('I1 FAILS', X, Y)
print('(I1) holds in', nI1, 'of 16 combinations')
# (I2)
for X, fams in (('A+', ('T', 'R')), ('B+', ('T', 'L')), ('A-', ('B', 'L')), ('B-', ('B', 'R'))):
    pi, pip = pipi[fams]
    print('(I2)', X, (sig(X) - tau(X) - 2*(pi*nd[X][1] + pip*nd[X][0])).iszero())
print('(I3)', (D('A+', 'B-') + D('A-', 'B+') + D('A+', 'B+') + D('A-', 'B-')).iszero())

# (A): solve b' - b = y1 (a - b) + y2 (a' - b) + y3 (c - b) and check the stated closed forms by substitution
# kappa*y3 = 4, kappa*y2 = kappa - 2(al+1), kappa*y1 = kappa + 2(be-1)
kap = al - be + ga + 1
y1k, y2k, y3k = kap + 2*(be - 1), kap - 2*(al + 1), Poly.const(4)
a = (-1, -1, -1); ap = (1, 1, -1); b = (-1, 1, 1); bp = (1, -1, 1)
cvec = (al, be, ga)
res = []
for i in range(3):
    lhs = kap*(bp[i] - b[i])
    rhs = y1k*(a[i] - b[i]) + y2k*(ap[i] - b[i]) + y3k*(cvec[i] - b[i])
    res.append((lhs - rhs).iszero() if isinstance(lhs - rhs, Poly) else lhs - rhs == 0)
print('(A) solution of the linear system verified:', res)
# the six inequalities times kappa (>0): y_i <= 1, y_i + y_j >= 1
ineq = {'y1<=1 <=> be<=1': kap - y1k - (2*(1 - be)),
        'y2<=1 <=> al>=-1': kap - y2k - (2*(1 + al)),
        'y3<=1 <=> ga>=3-al+be': kap - y3k - (ga - 3 + al - be),
        'y1+y3>=1 <=> be>=-1': y1k + y3k - kap - (2*(1 + be)),
        'y2+y3>=1 <=> al<=1': y2k + y3k - kap - (2*(1 - al)),
        'y1+y2>=1 <=> ga>=3+al-be': y1k + y2k - kap - (ga - 3 - al + be)}
for k, v in ineq.items(): print('  ', k, v.iszero())

# Lemma F, (c,b): the stated dot products
import itertools
def vsub(u, v): return tuple(ui - vi for ui, vi in zip(u, v))
def vdot(u, v):
    s = Poly.const(0)
    for ui, vi in zip(u, v): s = s + ui*vi
    return s
cp = (al2, be2, -1*Ga)
g0 = (1, -1, 1); e1 = (1, 0, 0); me2 = (0, -1, 0)
chk = [(vdot(g0, vsub(cvec, bp)) - gp).iszero(), (vdot(e1, vsub(cvec, bp)) + A1).iszero(), (vdot(me2, vsub(cvec, bp)) + B2).iszero(),
       (vdot(g0, vsub(cp, b)) + Gp).iszero(), (vdot(e1, vsub(cp, b)) - A2p).iszero(), (vdot(me2, vsub(cp, b)) - B1p).iszero()]
print('Lemma F dot products:', chk)
# G+ lower bound: G+ - |al'+be'| = 2 - 2*min(al', -be') ... check G+ = (Ga-3-|s|) + |s| + 2 - al' + be' with s = al'+be'
# for s >= 0: G+ - (Ga - 3 - s) = 2 + 2*be2 ; for s < 0: G+ - (Ga - 3 + s) = 2 - 2*al2
print('G+ - H+ =', (Gp - Hp - (2 + 2*be2)).iszero(), '; G+ - H- =', (Gp - Hm - (2 - 2*al2)).iszero())
