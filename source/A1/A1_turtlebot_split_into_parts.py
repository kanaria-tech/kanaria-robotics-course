import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import trimesh, numpy as np, os

S = ROOT + '/models/turtlebot3/turtlebot3_description/meshes/'
O = ROOT + '/A1/tb3/'
os.makedirs(O, exist_ok=True)
m = trimesh.load(S + 'bases/burger_base.stl')
m.merge_vertices()
g = {}
for c in m.split(only_watertight=False):
    e = np.sort(c.extents)[::-1]
    z = c.bounds.mean(0)[2]
    x, y = c.bounds.mean(0)[:2]
    ex = c.extents
    L = 1 if z < 38 else 2 if z < 88 else 3 if z < 134 else 4
    if ex[0] > 70 and ex[1] > 130:
        k = 'plate'
    elif ex[0] > 80 and 20 < ex[2] < 35:
        k = 'battery'
    elif ex[2] > 25 and ex[0] > 40 and abs(y) > 40:
        k = 'motor'
    elif ex[2] <= 3 and ex[0] * ex[1] > 3000:
        k = 'board'
    elif L == 2 and 50 < z < 75 and ex[2] < 30:
        k = 'chip'
    elif L == 3 and 96 < z < 125 and ex[2] < 30:
        k = 'chip'
    elif ex[2] > 38:
        k = 'post'
    else:
        k = 'bracket'
    g.setdefault((L, k), []).append(c)
for (L, k), v in sorted(g.items()):
    t = trimesh.util.concatenate(v)
    t.apply_scale(0.001)
    if len(t.faces) > 199000:
        t = t.simplify_quadric_decimation(150000)
    t.export(f'{O}{L}_{k}.stl')
    print(L, k, len(v), len(t.faces))
l = trimesh.load(S + 'sensors/lds.stl')
l.apply_scale(0.001)
l.export(O + 'lds.stl')
w = trimesh.load(S + 'wheels/left_tire.stl')
w.apply_scale(0.001)
w.export(O + 'wheel.stl')
w = trimesh.load(S + 'wheels/right_tire.stl')
w.apply_scale(0.001)
w.export(O + 'wheelr.stl')
