# sanity tests of rs_lib on configurations whose status is known by hand
import sys
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from rs_lib import *
cube = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
print('cube antipodal', is_antipodal(cube), 'ppd', is_parallelepiped(cube))
oct_ = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
print('regular octahedron antipodal', is_antipodal(oct_), '3+3', is_3plus3(oct_) is not None)
F, E, adj, v = hull_graph(oct_); print('octa degrees', [len(adj[i]) for i in range(6)], 'par facets', opposite_parallel_facets_octa(oct_, adj))
X0 = [p for p in cube if p != (1,1,1)]
print('cube minus vertex antipodal', is_antipodal(X0), 'Xs', is_Xs(X0))
Xs = [p for p in cube if p not in ((0,0,0),(0,1,0))] + [(0,1,0)]
Xs = [(2*a,2*b,2*c) for (a,b,c) in cube if (a,b,c) not in ((0,0,0),(0,1,0))] + [(0,1,0)]
print('X_1/2 antipodal', is_antipodal(Xs), 'Xs', is_Xs(Xs))
bad7 = [(2*a,2*b,2*c) for (a,b,c) in cube if (a,b,c) not in ((0,0,0),(0,1,0))] + [(0,1,1)]
print('cube minus edge plus face-centre-ish point antipodal', is_antipodal(bad7), 'nonantip pairs', nonantipodal_pairs(bad7)[:4])
tet = [(0,0,0),(3,0,0),(0,5,0),(1,1,7)]
print('tetrahedron antipodal', is_antipodal(tet))
print('square antipodal', is_antipodal([(0,0,0),(1,0,0),(0,1,0),(1,1,0)]), 'trapezoid', is_antipodal([(0,0,0),(3,0,0),(0,1,0),(1,1,0)]))
print('collinear triple', is_antipodal([(0,0,0),(1,1,1),(2,2,2)]))
prism = [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,0,1),(0,1,1)]
print('triangular prism antipodal', is_antipodal(prism), '3+3', is_3plus3(prism) is not None)
F, E, adj, v = hull_graph(prism); print('prism degrees', [len(adj[i]) for i in range(6)], 'facets', len(F))
# square pyramid + apex below: bipyramid over a square = octahedron with planar link
print('point in face', all_vertices([(0,0,0),(2,0,0),(0,2,0),(1,1,0),(0,0,1)]))
# DEG3 on a tetrahedron-type vertex in prism
print('deg3 prism', deg3_check(prism, adj))
# skew prism (SIMP7 type 2): square + e=(0,p,1), f=(1,q,1)
sk = [(0,0,0),(4,0,0),(0,4,0),(4,4,0),(0,1,4),(4,3,4)]
F, E, adj, v = hull_graph(sk)
print('skew prism antipodal', is_antipodal(sk), 'degrees', [len(adj[i]) for i in range(6)], '3+3', is_3plus3(sk))
