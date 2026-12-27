"""stand-in for Webots: same bed, same meshes, own small renderer for the camera (cv2)"""

import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # the main folder of this package
import re, math, numpy as np, cv2, os, json

WORLD = os.environ.get('E5_WORLD', (ROOT + '/webots_exercises/E5_which_weed/worlds/bed.wbt'))
_c = {}


def load(w):
    if w in _c:
        return _c[w]
    s = open(w).read()
    G = {}
    for m in re.finditer(r'DEF (LET\d|WEE\d) IndexedFaceSet \{ coord Coordinate \{ point \[ (.*?) \] \} coordIndex \[ (.*?) \]', s):
        V = np.array([list(map(float, q.split())) for q in m[2].split(',')])
        F = np.array([list(map(int, q.split()))[:4] for q in m[3].split(',')])[::2]
        G[m[1]] = (V, F)
    P = []
    for m in re.finditer(
        r'DEF ([LW]\d+) Transform \{ translation (\S+) (\S+) 0 rotation 0 0 1 (\S+) scale (\S+) \S+ (\S+) children .*?baseColor (\S+) (\S+) (\S+) .*?USE (\w+)',
        s,
    ):
        n = m[1]
        x, y, a, r, h = map(float, m.groups()[1:6])
        c = np.array(list(map(float, m.groups()[6:9])))
        V, F = G[m[10]]
        ca, sa = math.cos(a), math.sin(a)
        X = np.column_stack([x + r * (V[:, 0] * ca - V[:, 1] * sa), y + r * (V[:, 0] * sa + V[:, 1] * ca), h * V[:, 2]])
        q = X[F]
        nn = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0])
        nn /= np.linalg.norm(nn, axis=1)[:, None] + 1e-9
        sh = 0.62 + 0.38 * np.clip(nn @ np.array([-0.2, -0.45, 0.87]), 0, 1)
        P.append((n, x, y, r, X, F, sh, c))
    _c[w] = P
    return P


CAMN = 0


def picture(P, cx, w=160, h=120, ss=4, cz=1.06, rng=None):
    f = w / 2 / math.tan(1.085 / 2) * ss
    im = np.full((h * ss, w * ss, 3), (0.225 * 255, 0.305 * 255, 0.415 * 255), np.float32).astype(np.uint8)
    for n, x, y, r, X, F, sh, c in P:
        if abs(x - cx) > 0.75:
            continue
        z = cz - X[:, 2]
        u = w * ss / 2 - (X[:, 1]) / z * f
        v = h * ss / 2 - (X[:, 0] - cx) / z * f
        U = np.column_stack([u, v])
        for i in np.argsort(X[F][:, :, 2].mean(1)):
            cv2.fillConvexPoly(im, np.int32(np.round(U[F[i]] * 8)), tuple(float(k) for k in (c * sh[i] * 255 * 1.05).clip(0, 255)[::-1]), cv2.LINE_AA, 3)
    im = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
    rng = rng or np.random.default_rng(int(cx * 1000) & 0xFFFF)
    im += rng.normal(0, 0.015 * 255, im.shape)
    return im.clip(0, 255).astype(np.uint8)


class _F:
    def __getattr__(s, k):
        return lambda *a, **k: s


class Supervisor:
    SIMULATION_MODE_PAUSE = 0
    log = None

    def __init__(s):
        s.t = 0
        s.x = 0
        s.v = 0
        s.P = load(WORLD)
        s.cam = None

    def getBasicTimeStep(s):
        return 20

    def getWorldPath(s):
        return WORLD

    def step(s, dt):
        s.t += 1
        s.x += s.v * 0.02 if s.t > 1 else 0
        return 0

    def getDevice(s, n):
        return dict(drive=_M(s), position=_S(s), camera=_C(s)).get(n, _D())

    def getFromDef(s, n):
        return _F()

    def simulationSetMode(s, m):
        pass


class _M:
    def __init__(s, r):
        s.r = r

    def setVelocity(s, v):
        s.r.v = v

    def setPosition(s, p):
        pass


class _S:
    def __init__(s, r):
        s.r = r

    def enable(s, d):
        pass

    def getValue(s):
        return s.r.x


class _C:
    def __init__(s, r):
        s.r = r

    def enable(s, d):
        pass

    def getImage(s):
        im = picture(s.r.P, s.r.x - 1.2 + 0.45)
        return np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).tobytes()


class _D:
    BGRA = 0

    def __getattr__(s, k):
        return lambda *a, **k: s
