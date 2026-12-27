"""Runs the code of the "Go deeper" slides and of the book chapter of C4, part 1, and calculates the answers of "Check yourself" again.
python3 C4/C4_part1_check_code_on_slides.py"""

import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_shared_slam_2d import *
from scipy.spatial import cKDTree

read = lambda f: open(f, encoding='utf8').read()
slides = re.findall(r'`(import numpy as np\n.*?)`', read(ROOT + '/C4/C4_part1_deck_slides_c.js'), re.S)
book = re.findall(r'\\begin\{lstlisting\}\n(import numpy as np\n.*?)\\end\{lstlisting\}', read(ROOT + '/../book/chapters/C4_1.tex'), re.S)

for name, codes in (('slides', slides), ('book', book)):
    code = {}
    for c in codes:
        exec(c, code)
    step, draw = code['step'], code['draw_again']

    # one step, repeated, must give the same movement as the program of the figures
    r = np.random.default_rng(0)
    T = path()
    a, b = T[100], T[116]
    scan = lambda p: pts(cast(p, ANG, None, 6) + r.normal(size=360) * 0.01, ANG)
    A, B = scan(a), scan(b)
    guess = rel(a, b) + np.array([0.1, -0.1, 0.1])
    K = cKDTree(A)
    q = A[K.query(A, k=5)[1]]
    q = q - q.mean(1, keepdims=True)
    N = np.linalg.eigh(np.einsum('nij,nik->njk', q, q))[1][:, :, 0]
    p = guess.copy()
    for it in range(25):
        c, s = math.cos(p[2]), math.sin(p[2])
        turned = B @ np.array([[c, s], [-s, c]])
        moved = turned + p[:2]
        d, j = K.query(moved)
        k = d < max(0.93**it, 0.12)
        p = p + step(moved[k], turned[k], A[j[k]], N[j[k]])
    own = icp(B, A, guess, dmax=1.0)
    print(name, 'step: result', p.round(3), 'true', rel(a, b).round(3), 'program of the figures', np.round(own, 3))
    assert np.abs(p - rel(a, b)).max() < 0.02

    # drawing again: the number of copies is the weight times 10, rounded up or down
    r = np.random.default_rng(1)
    G = np.arange(30).reshape(10, 3)
    w = np.array([0, 0, 0.28, 0.17, 0.05, 0.01, 0.04, 0.24, 0.19, 0]) / 0.98
    C = np.array([np.bincount(draw(G, w, r)[:, 0] // 3, minlength=10) for _ in range(5000)])
    print(name, 'draw_again: copies', C.min(0), 'to', C.max(0), 'mean', C.mean(0).round(2))
    assert (C.min(0) >= np.floor(10 * w)).all() and (C.max(0) <= np.ceil(10 * w)).all()
    assert len(draw(G[:1], np.array([1.0]), r)) == 1  # one guess
    assert len(draw(np.zeros((100001, 3)), np.full(100001, 0.9999999 / 100001), r)) == 100001  # rounding error in the sum

# make_pose of the chapter: with the messages of ROS 2 if they are installed, otherwise with a copy that has the same fields
import types

code = next(c for c in re.findall(r'\\begin\{lstlisting\}\n(.*?)\\end\{lstlisting\}', read(ROOT + '/../book/chapters/C4_1.tex'), re.S) if 'def make_pose' in c)
try:
    import geometry_msgs.msg

    kind = 'messages of ROS 2'
    stamp = geometry_msgs.msg.PoseStamped().header.stamp
except ImportError:
    kind, stamp = 'a copy of the message', 0
    S = types.SimpleNamespace
    m = types.ModuleType('geometry_msgs.msg')
    m.PoseStamped = lambda: S(header=S(frame_id='', stamp=0), pose=S(position=S(x=0.0, y=0.0, z=0.0), orientation=S(x=0.0, y=0.0, z=0.0, w=1.0)))
    sys.modules |= {'geometry_msgs': types.ModuleType('geometry_msgs'), 'geometry_msgs.msg': m}
g = {'nav': types.SimpleNamespace(get_clock=lambda: types.SimpleNamespace(now=lambda: types.SimpleNamespace(to_msg=lambda: stamp)))}
exec(code, g)
for x, y, yaw in ((2.6, 1.9, 0.0), (2.4, 6.6, 3.14), (13.4, 7.9, 0.53)):
    m = g['make_pose'](x, y, yaw)
    o = m.pose.orientation
    assert m.header.frame_id == 'map' and (m.pose.position.x, m.pose.position.y) == (x, y) and abs(2 * math.atan2(o.z, o.w) - yaw) < 1e-9
print('book make_pose: right, with', kind)

print('Check yourself: 1', round(80 / 0.05) * round(40 / 0.05), '| 2', round(2 * 0.85 - 5 * 0.4, 2), round(100 / (1 + math.exp(0.3))), '% | 5', round(4 * math.radians(9), 2), 'm | 7', round(252 * math.exp(-5 * 0.2), 1), 'stored as', int(252 * math.exp(-5 * 0.2)))
