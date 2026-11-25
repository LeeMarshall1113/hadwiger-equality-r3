# Section 9 remark: are odd prisms vertex-critical at threshold 6?  Rationalised regular m-gon prisms.
import sys, time, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rc_lib import Hull, Lighting

T0 = time.time()
for m in (5, 7, 9):
    for R in (1000, 100000):
        top = [(round(R*math.cos(2*math.pi*k/m)), round(R*math.sin(2*math.pi*k/m)), R) for k in range(m)]
        bot = [(x, y, 0) for x, y, _ in top]
        V = top + bot
        L = Lighting(Hull(V))
        I = L.I()
        Hm = Hull(V[1:])
        Im = Lighting(Hm).I()
        print('m=%d R=%d  I(prism)=%d  I(prism minus a top vertex)=%d  (%.0fs)' % (m, R, I, Im, time.time()-T0))
        sys.stdout.flush()
        if time.time() - T0 > 300:
            sys.exit()
