# Random exact rational octahedra in (and around) the frame of AR-NINE 1.6, biased to the boundary cases of
# Lemma O: coordinates at +-1, at +-(1 - eps), c or c' over a corner, gamma/Gamma at or near 3 + |..|, links
# nearly planar (al ~ -be), c and c' nearly on a common side plane; also points OUTSIDE the box (A), (B).
# Tests with own exact code: full antipodality; any antipodal set that is not 3+3 is a counterexample to S6;
# antipodal sets violating (A)/(B) refute AR-NINE 1.6; the four closed forms of Lemma F (both directions)
# are compared with the direct pair test whenever (A), (B) hold.
# usage: python r3_octa.py seed time_limit
import sys, time, random
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from rs_lib import *
seed = int(sys.argv[1]); TL = float(sys.argv[2]); rnd = random.Random(seed); T0 = time.time()
a, ap, b, bp = (-1, -1, -1), (1, 1, -1), (-1, 1, 1), (1, -1, 1)

def co():
    u = rnd.random()
    if u < 0.35: return Fr(rnd.choice((-1, 1)))
    if u < 0.50: return rnd.choice((-1, 1)) * (1 - Fr(1, rnd.choice((7, 50, 1000, 10**6))))
    if u < 0.55: return Fr(0)
    if u < 0.85: q = rnd.randint(1, 12); return Fr(rnd.randint(-q, q), q)
    return Fr(rnd.randint(-110, 110), 100)

def dl():
    u = rnd.random()
    if u < 0.35: return Fr(0)
    if u < 0.50: return Fr(rnd.choice((-1, 1)), rnd.choice((50, 1000, 10**6)))
    if u < 0.85: return Fr(rnd.randint(0, 36), 12)
    return Fr(rnd.randint(-100, 0), 100)

st = dict(samples=0, antipodal=0, anti_3p3=0, anti_NOT3p3=0, anti_violates_AB=0, AB_hold=0,
          F_compare=0, F_mismatch=0, anti_simp_octa=0, anti_nonsimp=0, anti_other=0, mode_counts={})
bad = []
def AB(al, be, ga, al2, be2, Ga):
    return (-1 <= al <= 1 and -1 <= be <= 1 and ga >= 3 + abs(al - be) and
            -1 <= al2 <= 1 and -1 <= be2 <= 1 and Ga >= 3 + abs(al2 + be2))

while time.time() - T0 < TL:
    mode = rnd.choice(('free', 'corner_c', 'corner_cp', 'planarlink', 'commonside', 'conclusion_near'))
    al, be, al2, be2 = co(), co(), co(), co()
    if mode == 'corner_c': al, be = Fr(rnd.choice((-1, 1))), Fr(rnd.choice((-1, 1)))
    if mode == 'corner_cp': al2, be2 = Fr(rnd.choice((-1, 1))), Fr(rnd.choice((-1, 1)))
    if mode == 'planarlink':
        e = rnd.choice((0, Fr(1, 1000), Fr(-1, 50)))
        be = -al + e; be2 = al2 + e
    if mode == 'commonside':
        al = Fr(rnd.choice((-1, 1))); al2 = al * (1 - Fr(rnd.choice((0, 1, 1)), rnd.choice((100, 10**4))))
    if mode == 'conclusion_near':
        s = rnd.choice((-1, 1)); al = Fr(s); al2 = -s * (1 - Fr(rnd.choice((0, 1)), rnd.choice((1000, 10**6))))
    ga = 3 + abs(al - be) + dl(); Ga = 3 + abs(al2 + be2) + dl()
    c = (al, be, ga); cp = (al2, be2, -Ga)
    X = [a, ap, b, bp, c, cp]
    if len(set(X)) < 6: continue
    st['samples'] += 1; st['mode_counts'][mode] = st['mode_counts'].get(mode, 0) + 1
    ab = AB(al, be, ga, al2, be2, Ga)
    if ab:
        st['AB_hold'] += 1
        A1, A2, B1, B2 = 1 - al, 1 + al, 1 - be, 1 + be
        A1p, A2p, B1p, B2p = 1 - al2, 1 + al2, 1 - be2, 1 + be2
        gp = ga - 3 + al - be; gm = ga - 3 - al + be; hp = ga - 1 + al + be; hm = ga - 1 - al - be
        Gp = Ga - 1 - al2 + be2; Gm = Ga - 1 + al2 - be2; Hp = Ga - 3 - al2 - be2; Hm = Ga - 3 + al2 + be2
        forms = {
            (4, 2): (gp*A2p - Gp*A1 >= 0) or (gp*B1p - Gp*B2 >= 0),      # (c, b)
            (4, 3): (gm*A1p - Gm*A2 >= 0) or (gm*B2p - Gm*B1 >= 0),      # (c, b')
            (5, 1): (hp*A2p - Hp*A1 <= 0) or (hp*B2p - Hp*B1 <= 0),      # (c', a')
            (5, 0): (hm*A1p - Hm*A2 <= 0) or (hm*B1p - Hm*B2 <= 0)}      # (c', a)
        for (i, j), f in forms.items():
            direct = pair_witness(X, X[i], X[j]) is not None
            st['F_compare'] += 1
            if direct != f:
                st['F_mismatch'] += 1
                key = 'F_mismatch_antipodal_but_form_false(=>FAILS)' if direct else 'F_mismatch_form_true_not_antipodal(<=only)'
                st[key] = st.get(key, 0) + 1
                if len(bad) < 20: bad.append(('LemmaF mismatch', (i, j), direct, f, X))
    if not is_antipodal(X): continue
    st['antipodal'] += 1
    if not ab:
        st['anti_violates_AB'] += 1; bad.append(('antipodal but (A)/(B) fail', X))
    if is_3plus3(X): st['anti_3p3'] += 1
    else: st['anti_NOT3p3'] += 1; bad.append(('COUNTEREXAMPLE: antipodal, not 3+3', X))
    F, E, adj, verts = hull_graph(X)
    if all(len(on) == 3 for (_, _, on) in F):
        if sorted(len(adj[i]) for i in range(6)) == [4]*6:
            st['anti_simp_octa'] += 1
            if not opposite_parallel_facets_octa(X, adj): bad.append(('octa without parallel facets', X))
        else: st['anti_other'] += 1
    else: st['anti_nonsimp'] += 1

print('seed', seed, 'time', round(time.time() - T0, 1))
for k, v in st.items(): print(k, v)
print('bad', len(bad))
for x in bad[:20]: print('  ', x)
