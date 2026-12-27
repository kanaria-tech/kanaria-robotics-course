"""3D figures of module E2 with MuJoCo: people from capsules, the book cart, shelves"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from E2_drawing_helpers import *

W4 = (0.95, 0.95, 0.94, 1)
D4 = (0.13, 0.19, 0.24, 1)
WD4 = (0.62, 0.44, 0.28, 1)
CAPS = GT.mjGEOM_CAPSULE
BOX = GT.mjGEOM_BOX
SPH = GT.mjGEOM_SPHERE
CYL = GT.mjGEOM_CYLINDER
ELL = GT.mjGEOM_ELLIPSOID
BC = [
    (0.043, 0.541, 0.561, 1),
    (0.357, 0.318, 0.722, 1),
    (0.894, 0.341, 0.18, 1),
    (0.949, 0.663, 0.227, 1),
    (0.18, 0.62, 0.36, 1),
    (0.13, 0.19, 0.24, 1),
    (0.90, 0.91, 0.92, 1),
    (0.75, 0.30, 0.35, 1),
]


def limb(b, p, q, r, c):
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    L = np.linalg.norm(d)
    z = d / L
    R = Rot.align_vectors([z], [[0, 0, 1]])[0].as_quat()
    return g(b, CAPS, [r, L / 2, 0], tuple((p + q) / 2), c, (R[3], R[0], R[1], R[2]))


def person3(
    sp,
    name,
    pos=(0, 0, 0),
    yaw=0.0,
    shirt=BC[1],
    trou=(0.16, 0.20, 0.28, 1),
    skin=(0.90, 0.72, 0.58, 1),
    hair=(0.20, 0.13, 0.09, 1),
    pose='walk',
    ph=0.5,
    bag=None,
    scale=1.0,
    braces=False,
):
    """x is forward; pose: walk, stand, read, point, sit, write. returns the body"""
    b = sp.worldbody.add_body(name=name)
    b.pos = pos
    b.quat = quat(rz(yaw))
    k = scale
    P = lambda x, y, z: (x * k, y * k, z * k)
    hip = 0.90 if pose != 'sit' else 0.52
    sh = hip + 0.50
    sw = math.sin(ph) if pose == 'walk' else 0
    for sd in (1, -1):
        a = 0.46 * sw * sd
        y = 0.10 * sd
        if pose == 'sit':
            kn = (0.44, y, 0.50)
            an = (0.50, y, 0.10)
        else:
            kb = max(0, -a) * 1.1 + (0.18 * (1 - abs(sw)) if (pose == 'walk' and math.cos(ph) * sd < 0) else 0)
            kn = (0.44 * math.sin(a), y, hip - 0.44 * math.cos(a))
            an = (kn[0] + 0.42 * math.sin(a - kb), y, kn[2] - 0.42 * math.cos(a - kb))
        limb(b, P(0, y, hip), P(*kn), 0.082 * k, trou)
        limb(b, P(*kn), P(*an), 0.066 * k, trou)
        g(b, ELL, [0.135 * k, 0.055 * k, 0.05 * k], P(an[0] + 0.06, y, an[2] - 0.02), (0.12, 0.13, 0.16, 1))
        if braces:
            o = 0.105 * sd
            limb(b, P(0, y + o, hip), P(kn[0], y + o, kn[2]), 0.022 * k, BC[2])
            limb(b, P(kn[0], y + o, kn[2]), P(an[0], y + o, an[2]), 0.020 * k, BC[2])
            [g(b, CYL, [0.055 * k, 0.02 * k, 0], P(q[0], y + o, q[1]), D4, (0.7071, 0.7071, 0, 0)) for q in ((0, hip), (kn[0], kn[2]))]
            [
                limb(b, P(q[0], y - 0.09 * 0, q[1]), P(q[0], y + o, q[1]), 0.03 * k, BC[2])
                for q in ((kn[0] * 0.5, (hip + kn[2]) / 2), ((kn[0] + an[0]) / 2, (kn[2] + an[2]) / 2))
            ]
        s_h = (0, 0.215 * sd, sh - 0.04)
        aa = -0.42 * sw * sd
        el, ha = {
            'walk': (
                (0.27 * math.sin(aa), 0.24 * sd, sh - 0.04 - 0.27 * math.cos(aa)),
                (0.27 * math.sin(aa) + 0.25 * math.sin(aa + 0.35), 0.23 * sd, sh - 0.04 - 0.27 * math.cos(aa) - 0.25 * math.cos(aa + 0.35)),
            ),
            'stand': ((-0.02, 0.25 * sd, sh - 0.31), (0.04, 0.24 * sd, sh - 0.56)),
            'read': ((0.10, 0.24 * sd, sh - 0.28), (0.34, 0.12 * sd, sh - 0.16)),
            'point': (
                ((0.22, 0.26 * sd, sh - 0.10), (0.48, 0.28 * sd, sh - 0.02)) if sd > 0 else ((-0.02, 0.25 * sd, sh - 0.31), (0.04, 0.24 * sd, sh - 0.56))
            ),
            'write': ((0.08, 0.25 * sd, sh - 0.28), (0.33, (0.10 if sd > 0 else -0.06) * 1, sh - 0.24)),
            'sit': ((0.05, 0.25 * sd, sh - 0.27), (0.30, 0.23 * sd, sh - 0.26)),
            'sitreach': ((0.18, 0.25 * sd, sh - 0.12), (0.42, 0.16 * sd, sh - 0.02)),
            'talk': (((0.12, 0.25 * sd, sh - 0.24), (0.34, 0.18 * sd, sh - 0.10)) if sd > 0 else ((-0.02, 0.25 * sd, sh - 0.31), (0.05, 0.24 * sd, sh - 0.56))),
        }[pose if not (pose == 'sit' and bag == 'reach') else 'sitreach']
        limb(b, P(*s_h), P(*el), 0.052 * k, shirt)
        limb(b, P(*el), P(*ha), 0.045 * k, shirt)
        g(b, SPH, [0.052 * k, 0, 0], P(*ha), skin)
    g(b, ELL, [0.125 * k, 0.205 * k, 0.33 * k], P(0, 0, hip + 0.24), shirt)
    g(b, CAPS, [0.05 * k, 0.06 * k, 0], P(0, 0, sh + 0.06), skin)
    g(b, ELL, [0.10 * k, 0.092 * k, 0.125 * k], P(0.015, 0, sh + 0.235), skin)
    g(b, ELL, [0.105 * k, 0.10 * k, 0.115 * k], P(-0.022, 0, sh + 0.27), hair)
    if bag and bag != 'reach':
        g(b, BOX, [0.075 * k, 0.14 * k, 0.19 * k], P(-0.19, 0, hip + 0.27), bag)
    if pose == 'read':
        g(b, BOX, [0.012 * k, 0.17 * k, 0.115 * k], P(0.40, 0, sh - 0.10), BC[2], quat(ry(-0.5)))
        g(b, BOX, [0.013 * k, 0.155 * k, 0.10 * k], P(0.387, 0, sh - 0.092), (0.97, 0.96, 0.92, 1), quat(ry(-0.5)))
    if pose == 'write':
        g(b, BOX, [0.10 * k, 0.115 * k, 0.006 * k], P(0.36, 0, sh - 0.27), (0.62, 0.44, 0.28, 1), quat(ry(-0.35)))
        g(b, BOX, [0.088 * k, 0.10 * k, 0.004 * k], P(0.358, 0, sh - 0.258), (0.97, 0.97, 0.96, 1), quat(ry(-0.35)))
    return b


def cart3(sp, name='cart', pos=(0, 0, 0), yaw=0.0, eye=(0.4, 0.95, 0.95, 1)):
    b = sp.worldbody.add_body(name=name)
    b.pos = pos
    b.quat = quat(rz(yaw))
    r = np.random.default_rng(9)
    g(b, BOX, [0.25, 0.21, 0.08], (0, 0, 0.17), D4)
    g(b, BOX, [0.25, 0.21, 0.04], (0, 0, 0.29), W4)
    [g(b, BOX, [0.22, 0.010, 0.31], (-0.02, 0.195 * q, 0.62), W4) for q in (1, -1)]
    g(b, BOX, [0.22, 0.185, 0.010], (-0.02, 0, 0.60), W4)
    g(b, BOX, [0.23, 0.205, 0.015], (-0.02, 0, 0.93), W4)
    for z in (0.33, 0.61):
        for sd in (1, -1):
            x = -0.22
            while x < 0.15:
                w = r.uniform(0.03, 0.06)
                h = r.uniform(0.16, 0.24)
                g(b, BOX, [(w - 0.005) / 2, 0.06, h / 2], (x + w / 2, sd * 0.115, z + h / 2), BC[r.integers(5)])
                x += w
    g(b, BOX, [0.018, 0.025, 0.09], (0.17, 0, 1.02), D4)
    q = quat(ry(-0.15))
    g(b, BOX, [0.025, 0.15, 0.10], (0.19, 0, 1.16), D4, q)
    [g(b, SPH, [0.030, 0, 0], (0.212, 0.062 * s, 1.17), eye) for s in (1, -1)]
    for sd in (1, -1):
        g(b, CYL, [0.07, 0.02, 0], (0, 0.20 * sd, 0.07), (0.10, 0.12, 0.15, 1), (0.7071, 0.7071, 0, 0))
    return b


def shelf3(sp, x0, x1, y, side, h=1.72, seed=1, dark=1.0):
    r = np.random.default_rng(seed)
    n = int(round(h / 0.34))
    c = lambda k: (k[0] * dark, k[1] * dark, k[2] * dark, 1)
    W_ = sp.worldbody
    yb = y + side * 0.16
    g(W_, BOX, [(x1 - x0) / 2, 0.012, h / 2], ((x0 + x1) / 2, y + side * 0.30, h / 2), c((0.36, 0.26, 0.18)))
    for q in range(n + 1):
        g(W_, BOX, [(x1 - x0) / 2, 0.15, 0.014], ((x0 + x1) / 2, yb, 0.03 + q * 0.34), c(WD4))
    x = x0
    while x <= x1 + 0.01:
        g(W_, BOX, [0.018, 0.15, h / 2], (x, yb, h / 2), c(WD4))
        x += 1.0
    for q in range(n):
        x = x0 + 0.03
        while x < x1 - 0.06:
            w = r.uniform(0.028, 0.065)
            hh = r.uniform(0.19, 0.28)
            if r.random() < 0.90 and abs((x - x0 + w) % 1.0) > 0.07:
                g(
                    W_,
                    BOX,
                    [(w - 0.004) / 2, 0.09, hh / 2],
                    (x + w / 2, y + side * 0.13, 0.045 + q * 0.34 + hh / 2),
                    c(BC[r.choice(8, p=[0.16, 0.16, 0.14, 0.12, 0.12, 0.12, 0.10, 0.08])]),
                )
            x += w


def glow(rgb, mask, col, al):
    return rgb * (1 - mask[..., None] * al) + np.array(col, float) * 255 * mask[..., None] * al
