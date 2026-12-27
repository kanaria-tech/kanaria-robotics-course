"""A small network that gives marks to grasps: shapes, pictures between the fingers, training. Used by the number scripts of D1, part 2."""
import math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/webots_exercises/D1_2_hold_it/controllers/hold']
import numpy as np
import tools as TT

# ---- a small network that gives marks. Shapes, picture between the fingers and training as in D1_part2_animations_grasps_2d_and_recording.py
def shape(r, kinds=(0, 1, 2)):
    """A random flat shape: up to three boxes, ellipses and triangles, joined. Returns its outline and the list of its real corners.
    The points on the edge of an ellipse are only there because a curve is drawn with straight pieces: they are no corners.
    Real corners are the corners of boxes and triangles, and the points where two edges of different parts meet."""
    from shapely.affinity import rotate, scale, translate
    from shapely.geometry import Point, Polygon, box
    from shapely.ops import unary_union

    while True:
        L, curve = [], set()
        for _ in range(r.integers(1, 4)):
            k = kinds[r.integers(len(kinds))]
            w, h = r.uniform(16, 130), r.uniform(16, 62)
            q = (
                box(-w / 2, -h / 2, w / 2, h / 2)
                if k == 0
                else scale(Point(0, 0).buffer(1, quad_segs=8), w / 2, h / 2) if k == 1 else Polygon([(-w / 2, -h / 2), (w / 2, -h / 2), (r.uniform(-w / 2, w / 2), h / 2)])
            )
            L.append(translate(rotate(q, r.uniform(0, 180)), r.uniform(-32, 32), r.uniform(-32, 32)))
            if k == 1:
                curve |= {(round(x, 6), round(y, 6)) for x, y in L[-1].exterior.coords}
        u = unary_union(L)
        if u.geom_type != 'Polygon' or len(u.interiors) or u.area < 900:
            continue
        c = u.centroid
        p = u.exterior.coords[:-1]
        corners = [(x - c.x, y - c.y) for x, y in p if (round(x, 6), round(y, 6)) not in curve]
        o = [(x - c.x, y - c.y) for x, y in p]
        a = sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(o, o[1:] + o[:1]))
        return (o if a > 0 else o[::-1]), corners


def room(g, corners):
    """mm from the nearer finger to the next real corner; 40 if the shape has none"""
    return min([math.hypot(p[0] - c[0], p[1] - c[1]) for p in (g.a, g.b) for c in corners] or [40.0])


GX, GY = np.meshgrid(np.linspace(-72, 72, 25), np.linspace(-48, 48, 17))


def feats(o, g):
    """what a camera sees between and around the fingers: 25 x 17 pixels, turned with the hand; and the opening of the hand"""
    from matplotlib.path import Path

    x = g.x + GX * math.cos(g.turn) - GY * math.sin(g.turn)
    y = g.y + GX * math.sin(g.turn) + GY * math.cos(g.turn)
    im = Path(np.array(o + [o[0]])).contains_points(np.stack([x.ravel(), y.ravel()], 1)).astype(np.float32)
    return np.r_[im, np.exp(-(((np.linspace(8, 84, 12) - g.width) / 7) ** 2))].astype(np.float32)


def label(g, corners):
    return float(g.angle < 24 and g.arm < 25 and room(g, corners) > 5)


def grasps_on(o, n, seed):
    """n random grasps, or None if too few of the random tries fit into the hand"""
    C = TT.candidates(o, (0, 0), n, seed)
    return C if len(C) == n else None


def dataset(n, seed, kinds=(0, 1, 2), per=20):
    r = np.random.default_rng(seed)
    X, Y = [], []
    while len(X) < n:
        o, corners = shape(r, kinds)
        for g in grasps_on(o, per, int(r.integers(1 << 30))) or []:
            X.append(feats(o, g))
            Y.append(label(g, corners))
    return np.array(X[:n]), np.array(Y[:n])


def new_things(n, seed, kinds=(0, 1, 2), per=60):
    r = np.random.default_rng(seed)
    X, Y, empty = [], [], 0
    while len(X) < n:
        o, corners = shape(r, kinds)
        C = grasps_on(o, per, int(r.integers(1 << 30)))
        if C is None:
            continue
        y = [label(g, corners) for g in C]
        if not sum(y):
            empty += 1
            continue
        X.append([feats(o, g) for g in C])
        Y.append(y)
    return np.array(X), np.array(Y), empty


def fitnet(X, Y, seed, H=64):
    r = np.random.default_rng(seed)
    D = X.shape[1]
    W = [r.normal(size=(D, H)) * 0.05, np.zeros(H), r.normal(size=(H, H)) * 0.12, np.zeros(H), r.normal(size=(H, 1)) * 0.1, np.zeros(1)]
    m, v = [0 * w for w in W], [0 * w for w in W]
    mu, n = X.mean(0), len(X)
    for it in range(int(min(6000, max(700, n * 0.25)))):
        i = r.integers(0, n, 128)
        x, y = X[i] - mu, Y[i][:, None]
        h = np.maximum(0, x @ W[0] + W[1])
        h2 = np.maximum(0, h @ W[2] + W[3])
        p = 1 / (1 + np.exp(-(h2 @ W[4] + W[5])))
        g0 = (p - y) / len(i)
        g2 = (g0 @ W[4].T) * (h2 > 0)
        g1 = (g2 @ W[2].T) * (h > 0)
        Q = [x.T @ g1 + 3e-4 * W[0], g1.sum(0), h.T @ g2 + 3e-4 * W[2], g2.sum(0), h2.T @ g0, g0.sum(0)]
        for k in range(6):
            m[k] = 0.9 * m[k] + 0.1 * Q[k]
            v[k] = 0.999 * v[k] + 0.001 * Q[k] ** 2
            W[k] = W[k] - 0.0015 * (m[k] / (1 - 0.9 ** (it + 1))) / (np.sqrt(v[k] / (1 - 0.999 ** (it + 1))) + 1e-8)
    return W, mu


def out(net, X):
    W, mu = net
    h = np.maximum(0, (X - mu) @ W[0] + W[1])
    h = np.maximum(0, h @ W[2] + W[3])
    return (h @ W[4] + W[5])[..., 0]


def choose(net, X, Y):
    k = np.array([out(net, x).argmax() for x in X])
    return float(Y[np.arange(len(k)), k].mean())
