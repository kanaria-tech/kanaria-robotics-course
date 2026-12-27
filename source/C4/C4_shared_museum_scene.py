import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path[:0] = [(ROOT + '/C4'), (ROOT + '/lib')]
from room import *
import C4_shared_slam_2d as SL
from trimesh import creation as TC2

CP = GT.mjGEOM_CAPSULE
WH = (0.90, 0.905, 0.90, 1)


def cone_():
    return TC2.cone(radius=1, height=1, sections=40)


def pyr():
    return trimesh.Trimesh([[-1, -1, 0], [1, -1, 0], [1, 1, 0], [-1, 1, 0], [0, 0, 1.3]], [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4], [0, 2, 1], [0, 3, 2]])


def vase_():
    z = np.linspace(0, 1, 30)
    r = 0.10 + 0.17 * np.sin(np.clip(z * 1.25, 0, 1) * pi) ** 1.3 + 0.05 * z**6 + 0.02
    return TC2.revolve(np.column_stack([np.r_[0, r, 0], np.r_[0, z, 1]]), sections=40)


def cap(b, p, q, r, col, **k):
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    L = np.linalg.norm(d)
    z = d / L
    a = np.cross([0, 0, 1], z)
    n = np.linalg.norm(a)
    an = math.atan2(n, z[2])
    R_ = Rot.from_rotvec(a / n * an if n > 1e-9 else [0, 0, 0]).as_matrix()
    return g(b, CP, [r, L / 2, 0], tuple((p + q) / 2), col, quat(R_), **k)


def dino(b, x, y, s=1.0, col=(0.20, 0.55, 0.42, 1), dk=(0.13, 0.40, 0.31, 1)):
    P = lambda a, z, c=0: (x + c * s, y + a * s, z * s)
    g(b, EL, [0.34 * s, 0.62 * s, 0.36 * s], P(0, 0.98), col)
    chain = [(0.45, 1.10, 0.21), (0.78, 1.55, 0.15), (0.95, 2.02, 0.115), (1.05, 2.32, 0.10)]
    for (a, z, r), (a2, z2, r2) in zip(chain[:-1], chain[1:]):
        cap(b, P(a, z), P(a2, z2), (r + r2) / 2 * s, col)
    g(b, EL, [0.10 * s, 0.19 * s, 0.10 * s], P(1.16, 2.38), col)
    g(b, SP, [0.022 * s, 0, 0], P(1.22, 2.43, 0.085), DARK)
    g(b, SP, [0.022 * s, 0, 0], P(1.22, 2.43, -0.085), DARK)
    t = [(-0.5, 1.0, 0.19), (-0.85, 0.82, 0.13), (-1.15, 0.66, 0.08), (-1.45, 0.58, 0.045)]
    for (a, z, r), (a2, z2, r2) in zip(t[:-1], t[1:]):
        cap(b, P(a, z), P(a2, z2), (r + r2) / 2 * s, col)
    for a in (-0.33, 0.36):
        for c in (-0.21, 0.21):
            cap(b, P(a, 0.85, c), P(a, 0.12, c), 0.105 * s, dk)
            g(b, EL, [0.125 * s, 0.14 * s, 0.07 * s], P(a + 0.02, 0.07, c), dk)
    for k in range(6):
        g(b, EL, [0.05 * s, 0.055 * s, 0.09 * s], P(-0.45 + 0.18 * k, 1.33 - 0.012 * (k - 2.5) ** 2 * 2), (0.93, 0.62, 0.22, 1))


def picture(b, p, w, h, axis, seed):
    """a painting on the wall: axis 'x' = wall runs along x"""
    r = np.random.default_rng(seed)
    pal = [
        (0.89, 0.34, 0.18, 1),
        (0.05, 0.54, 0.56, 1),
        (0.36, 0.32, 0.72, 1),
        (0.95, 0.66, 0.23, 1),
        (0.13, 0.19, 0.24, 1),
        (0.85, 0.87, 0.88, 1),
        (0.18, 0.62, 0.36, 1),
    ]
    n = int(p[3]) if len(p) > 3 else 1

    def bx(u, v, su, sv, d, col):
        g(
            b,
            BX,
            ([su, 0.004, sv] if axis == 'x' else [0.004, su, sv]),
            ((p[0] + u, p[1] + n * d, p[2] + v) if axis == 'x' else (p[0] + n * d, p[1] + u, p[2] + v)),
            col,
        )

    bx(0, 0, w / 2 + 0.04, h / 2 + 0.04, 0.012, (0.13, 0.17, 0.21, 1))
    bx(0, 0, w / 2, h / 2, 0.020, pal[r.integers(7)])
    for k in range(7):
        su, sv = r.uniform(0.05, 0.28) * w, r.uniform(0.05, 0.28) * h
        bx(r.uniform(-w / 2 + su, w / 2 - su), r.uniform(-h / 2 + sv, h / 2 - sv), su, sv, 0.026 + 0.003 * k, pal[r.integers(7)])


def museum(sp, wall=2.6, front=True, pics=True, floor=True):
    b = sp.worldbody
    mesh(sp, 'mcone', cone_())
    mesh(sp, 'mpyr', pyr())
    mesh(sp, 'mvase', vase_())
    if floor:
        g(b, BX, [8.05, 5.05, 0.03], (8, 5, -0.035), (0.66, 0.63, 0.58, 1))
        for i in range(16):
            for j in range(10):
                if (i + j) % 2:
                    g(b, BX, [0.49, 0.49, 0.002], (i + 0.5, j + 0.5, -0.003), (0.60, 0.565, 0.515, 1))
    W_ = wall / 2
    w = lambda x0, y0, x1, y1, c=WH: g(b, BX, [abs(x1 - x0) / 2, abs(y1 - y0) / 2, W_], ((x0 + x1) / 2, (y0 + y1) / 2, W_), c)
    if front:
        w(-0.1, -0.1, 16.1, 0)
    w(-0.1, 10, 16.1, 10.1)
    w(-0.1, 0, 0, 10, (0.86, 0.875, 0.875, 1))
    w(16, 0, 16.1, 10, (0.86, 0.875, 0.875, 1))
    g(b, BX, [3, 1.4, W_], (8, 5, W_), (0.83, 0.85, 0.86, 1))
    for x in (5, 11):
        for y0, y1 in ((0, 0.9), (2.7, 3.6), (6.4, 7.3), (9.1, 10)):
            w(x - 0.08, y0, x + 0.08, y1, (0.80, 0.82, 0.84, 1))
    dino(b, 1.05, 6.4, 1.12)
    x, y = SL.CENTER['globe']
    g(b, CY, [0.30, 0.12, 0], (x, y, 0.12), DARK)
    g(b, SP, [0.55, 0, 0], (x, y, 0.85), (0.16, 0.45, 0.72, 1))
    [
        g(b, EL, [0.30, 0.22, 0.18], (x + 0.36 * c_(a) * c_(e), y + 0.36 * s_(a) * c_(e), 0.85 + 0.36 * s_(e)), (0.25, 0.62, 0.35, 1))
        for a, e in ((0.6, 0.3), (2.2, -0.2), (3.6, 0.5), (5.0, -0.4), (1.4, 1.0))
    ]
    x, y = SL.CENTER['rocket']
    g(b, CY, [0.28, 0.80, 0], (x, y, 1.05), (0.93, 0.94, 0.95, 1))
    g(b, meshname='mcone', pos=(x, y, 1.85 + 0.17), rgba=(0.89, 0.34, 0.18, 1)).size if 0 else None
    q = g(b, EL, [0.28, 0.28, 0.55], (x, y, 1.85), (0.89, 0.34, 0.18, 1))
    [g(b, BX, [0.16, 0.02, 0.26], (x + 0.36 * c_(a), y + 0.36 * s_(a), 0.34), (0.89, 0.34, 0.18, 1), quat(rz(a))) for a in (0.4, 1.97, 3.54, 5.11)]
    g(b, CY, [0.10, 0.02, 0], (x - 0.27, y - 0.03, 1.45), (0.16, 0.45, 0.72, 1), quat(ry(pi / 2)))
    x, y = SL.CENTER['vase']
    g(b, CY, [0.28, 0.40, 0], (x, y, 0.40), (0.80, 0.82, 0.84, 1))
    g(b, meshname='mvase', pos=(x, y, 0.80), rgba=(0.89, 0.34, 0.18, 1))
    x, y = SL.CENTER['pyramid']
    a = g(b, BX, [0.80, 0.80, 0.08], (x, y, 0.08), (0.80, 0.82, 0.84, 1), quat(rz(0.6)))
    for k in range(7):
        s = 0.72 * (1 - k / 7)
        g(b, BX, [s, s, 0.075], (x, y, 0.235 + 0.15 * k), (0.86, 0.70, 0.42, 1) if k % 2 else (0.78, 0.61, 0.34, 1), quat(rz(0.6)))
    x, y = SL.CENTER['statue']
    g(b, BX, [0.33, 0.33, 0.40], (x, y, 0.40), (0.80, 0.82, 0.84, 1), quat(rz(0.3)))
    V_ = (0.42, 0.38, 0.78, 1)
    cap(b, (x - 0.09, y, 0.85), (x - 0.07, y, 1.25), 0.07, V_)
    cap(b, (x + 0.09, y, 0.85), (x + 0.07, y, 1.25), 0.07, V_)
    g(b, EL, [0.17, 0.12, 0.28], (x, y, 1.52), V_)
    g(b, SP, [0.12, 0, 0], (x, y, 1.93), V_)
    cap(b, (x - 0.17, y, 1.66), (x - 0.42, y, 2.05), 0.045, V_)
    cap(b, (x + 0.17, y, 1.66), (x + 0.36, y, 1.35), 0.045, V_)
    x, y = SL.CENTER['bench']
    g(b, BX, [0.24, 0.80, 0.04], (x, y, 0.44), WOOD)
    [g(b, BX, [0.20, 0.04, 0.20], (x, y + d, 0.20), DARK) for d in (-0.6, 0.6)]
    g(b, CY, [0.07, 0.22, 0], (5.35, 9.84, 0.62), (0.85, 0.10, 0.08, 1))
    g(b, CY, [0.03, 0.05, 0], (5.35, 9.84, 0.90), DARK)
    g(b, BX, [0.14, 0.004, 0.14], (5.35, 9.985, 1.35), (0.85, 0.10, 0.08, 1))  # fire extinguisher
    if pics:
        for k, (x, w_) in enumerate(((2.8, 1.0), (6.6, 0.9), (9.5, 1.1), (12.6, 1.0))):
            picture(b, (x, 10, 1.45, -1), w_, 0.75, 'x', k)
        for k, (x, w_) in enumerate(((3.3, 0.9), (6.3, 1.0), (9.7, 0.9), (12.8, 1.1))):
            picture(b, (x, 0, 1.45, 1), w_, 0.75, 'x', 10 + k) if front else None
        for k, (y, w_) in enumerate(((3.6, 1.1), (8.9, 0.8))):
            picture(b, (0, y, 1.45, 1), w_, 0.8, 'y', 20 + k)
        for k, (y, w_) in enumerate(((3.9, 0.9), (6.9, 1.0))):
            picture(b, (16, y, 1.45, -1), w_, 0.8, 'y', 30 + k)
        for k, (x, w_) in enumerate(((6.2, 1.1), (8.1, 0.8), (9.8, 1.0))):
            picture(b, (x, 3.6, 1.45, -1), w_, 0.75, 'x', 40 + k)
            picture(b, (x, 6.4, 1.45, 1), w_, 0.75, 'x', 50 + k)
        for k, y in enumerate((4.3, 5.6)):
            picture(b, (5, y, 1.45, -1), 0.8, 0.8, 'y', 60 + k)
            picture(b, (11, y, 1.45, 1), 0.8, 0.8, 'y', 70 + k)


class Mus:
    def __init__(s, w, h, fovy, ss=2, spec=None, amb=0.55, **k):
        sp = spec or mujoco.MjSpec()
        museum(sp, **k)
        sp.visual.map.znear = 0.02
        sp.visual.map.zfar = 80
        s.R = Robot(spec=sp, w=w, h=h, ss=ss, fovy=fovy, amb=amb)
        s.m, s.d = s.R.m, s.R.d
        s.w, s.h, s.ss, s.fovy = w, h, ss, fovy

    look = Room.look
    rgb = Room.rgb
    depth = Room.depth

    def cam(s, p, z=1.0, pitch=0.0):
        e = np.array([p[0], p[1], z])
        return s.look(e, e + np.array([c_(p[2]), s_(p[2]), math.tan(pitch)]))


if __name__ == '__main__':
    M = Mus(960, 600, 40, 1)
    M.look(np.array([8, -9.0, 11.0]), np.array([8, 4.6, 0.3]))
    a = M.rgb((255, 255, 255))
    I = [a]
    M2 = Mus(960, 600, 58, 1)
    for p in ((3.4, 3.2, 2.2), (11.6, 3.0, 0.0), (12.4, 5.5, 0.9), (3.2, 8.2, -2.6), (8, 2.2, -1.5)):
        I.append(M2.cam(p, 1.1).rgb())
    cv2.imwrite('/tmp/robotics/C4/m.jpg', np.vstack([np.hstack(I[k : k + 3]) for k in (0, 3)])[..., ::-1])
