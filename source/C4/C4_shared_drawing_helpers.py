import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path[:0] = [(ROOT + '/C4'), (ROOT + '/lib')]
from canvas2d import *
from C4_shared_slam_2d import *
import C4_shared_slam_2d as SL, pickle, os

MISc = '/tmp/robotics/C4/'
BOXV = (-0.5, -0.5, 16.5, 10.5)


def crop(G, box=BOXV):
    c = G.c
    i0, i1 = int(round((box[0] - G.b[0]) / c)), int(round((box[2] - G.b[0]) / c))
    j0, j1 = int(round((G.b[3] - box[3]) / c)), int(round((G.b[3] - box[1]) / c))
    return i0, i1, j0, j1


class View:
    """map picture in a canvas: world box -> pixels"""

    def __init__(s, x, y, w, box=BOXV):
        s.x, s.y, s.w, s.b = x, y, w, box
        s.k = w / (box[2] - box[0])
        s.h = int(round((box[3] - box[1]) * s.k))

    def __call__(s, p):
        return (s.x + (p[0] - s.b[0]) * s.k, s.y + (s.b[3] - p[1]) * s.k)

    def paste(s, a, G, **k):
        i0, i1, j0, j1 = crop(G, s.b)
        im = G.rgb(**k)[j0:j1, i0:i1]
        a[int(s.y) : int(s.y) + s.h, int(s.x) : int(s.x) + int(s.w)] = cv2.resize(im, (int(s.w), s.h), interpolation=cv2.INTER_AREA)


def bot(c, V, p, r=0.25, a=1, col=None):
    x, y = V(p)
    R = r * V.k
    c.circ(x, y, R, fill=col or INK, a=a)
    c.circ(x + R * 0.5 * c_(p[2]), y - R * 0.5 * s_(p[2]), R * 0.32, fill=ACT if col is None else WHITE, a=a)


def walls(c, V, col=INK, w=3, seg=None, a=1):
    [c.line([V(p), V(q)], col, w, a) for p, q in (seg or SEG)]


def canvas(W, H, panels):
    """panels: list of (x,w,title,sub)"""
    c = Cv(W, H)
    [panel(c, x, w, H, t, u) for x, w, t, u in panels]
    return c


def cheap(seed=5, step=16, bias=1.0):
    """the cheap laser: 3.5 m, 90 rays, 5 cm noise"""
    ang = np.radians(np.arange(-180, 180, 4.0))
    T = path()
    r = np.random.default_rng(seed)
    K = T[::step]
    S = [cast(p, ang, None, 3.5) for p in K]
    S = [s + r.normal(size=len(s)) * 0.05 for s in S]
    Of = odometry(T, bias=math.radians(bias))
    O = Of[::step]
    g = [rel(a, b) for a, b in zip(O[:-1], O[1:])]
    F, Z = frontend(K, S, g, ang)
    return T, K, S, O, F, Z, ang, Of
