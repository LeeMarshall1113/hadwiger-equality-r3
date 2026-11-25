# self-test of rc_lib on bodies with known I
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rc_lib import Hull, Lighting, antipodal_set
cube = [(x, y, z) for x in (0, 2) for y in (0, 2) for z in (0, 2)]
X0 = [p for p in cube if p != (0, 2, 0)]
Xh = [(0, 0, 2), (2, 0, 2), (0, 2, 2), (2, 2, 2), (0, 1, 0), (2, 0, 0), (2, 2, 0)]
tri = [(0, 0, 0), (4, 0, 0), (0, 4, 0), (0, 0, 4), (4, 0, 4), (0, 4, 4)]
tet = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
octa = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
for name, P, exp in [('cube', cube, 8), ('X_0', X0, 7), ('X_1/2', Xh, 7), ('tri prism', tri, 6), ('tetra', tet, 4), ('octa', octa, None)]:
    L = Lighting(Hull(P))
    print(name, 'I =', L.I(), 'expected', exp, 'antipodal set:', antipodal_set(P)[0])
