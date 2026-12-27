"""Bookworm, the robot of lecture E8, as a 3D model of our own for the pictures (MuJoCo draws it, nothing is simulated here).
Metres, origin in the middle of the axle, x forwards. The same sizes as in the exercise "Build before you buy"."""

import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/E8']
import start  # noqa: E402,F401
import mujoco  # noqa: E402
import numpy as np  # noqa: E402

INK, TEAL, ORG, AMB, VIO, GREY, WHITE = ('0.13 0.19 0.24', '0.04 0.54 0.56', '0.89 0.34 0.18', '0.95 0.66 0.23', '0.36 0.32 0.72', '0.62 0.67 0.72', '0.94 0.95 0.96')
RED, GRN, BLUE, BLACK = '0.80 0.18 0.16', '0.18 0.62 0.36', '0.20 0.42 0.62', '0.05 0.06 0.07'
R = 0.04


def box(x, y, z, sx, sy, sz, c, extra=''):
    return f'<geom type="box" pos="{x} {y} {z}" size="{sx / 2} {sy / 2} {sz / 2}" rgba="{c} 1" {extra}/>'


def tube(x, y, z, r, h, c, axis='z'):
    e = {'z': '0 0 0', 'y': '90 0 0', 'x': '0 90 0'}[axis]
    return f'<geom type="cylinder" pos="{x} {y} {z}" size="{r} {h / 2}" euler="{e}" rgba="{c} 1"/>'


def ball(x, y, z, r, c):
    return f'<geom type="sphere" pos="{x} {y} {z}" size="{r}" rgba="{c} 1"/>'


def cable(points, c, r=0.0013, sag=0.0, n=14):
    """A bent cable through the points."""
    p = [np.array(q, float) for q in points]
    out, path = '', []
    for a, b in zip(p, p[1:]):
        for t in np.linspace(0, 1, n):
            path.append(a + (b - a) * t + np.array([0, 0, sag * 4 * t * (1 - t)]))
    for a, b in zip(path, path[1:]):
        if np.linalg.norm(b - a) > 1e-5:
            out += f'<geom type="capsule" fromto="{" ".join(f"{v:.5f}" for v in (*a, *b))}" size="{r}" rgba="{c} 1"/>'
    return out


def plate(z, c=WHITE):
    s = box(-0.018, 0, z, 0.235, 0.135, 0.004, c)
    for x in (-0.128, 0.092):
        for y in (-0.06, 0.06):
            s += tube(x, y, z + 0.0022, 0.0045, 0.002, GREY)
    return s


def wheel(side):
    y = side * 0.09
    s = tube(0, y, 0, R, 0.022, INK, 'y') + tube(0, y + side * 0.0112, 0, 0.027, 0.002, ORG, 'y') + tube(0, y + side * 0.0126, 0, 0.006, 0.003, GREY, 'y')
    for k in range(5):
        a = 2 * math.pi * k / 5
        s += tube(0.016 * math.cos(a), y + side * 0.0124, 0.016 * math.sin(a), 0.0045, 0.0015, INK, 'y')
    for k in range(24):
        a = 2 * math.pi * k / 24
        s += f'<geom type="box" pos="{R * math.cos(a):.5f} {y} {R * math.sin(a):.5f}" size="0.0022 0.0112 0.0012" euler="0 {-math.degrees(a) - 90:.2f} 0" rgba="0.08 0.12 0.16 1"/>'
    return s


def motor(side):
    y = side
    return (tube(0, y * 0.062, 0, 0.0125, 0.020, GREY, 'y') + tube(0, y * 0.036, 0, 0.012, 0.032, ORG, 'y') + tube(0, y * 0.017, 0, 0.011, 0.005, TEAL, 'y')
            + tube(0, y * 0.078, 0, 0.002, 0.014, '0.80 0.82 0.84', 'y') + box(0, y * 0.062, 0.0135, 0.018, 0.012, 0.004, GREY))


BOOK = lambda x, y, z, sx, sy, sz, c, e: (box(x, y, z, sx, sy, sz, c, f'euler="0 0 {e}"') + box(x + 0.002, y - 0.0012, z, sx - 0.002, sy + 0.0012, sz - 0.007, WHITE, f'euler="0 0 {e}"')
                                          + box(x, y + sy / 2 - 0.001, z, sx, 0.004, sz, c, f'euler="0 0 {e}"') + box(x, y, z + sz / 2 + 0.0004, sx * 0.55, sy * 0.30, 0.0006, WHITE, f'euler="0 0 {e}"'))

def driver(x):
    return box(x, -0.040, 0.0215, 0.024, 0.024, 0.0025, ORG) + box(x, -0.040, 0.0238, 0.010, 0.010, 0.0025, INK) + box(x, -0.0295, 0.0245, 0.018, 0.003, 0.005, INK)


# name: (how it looks, where it goes in the exploded picture)
PARTS = {
    'lower plate': (plate(0.0155), (0, 0, 0.0)),
    'motor left': (motor(1), (0, 0.0, -0.075)),
    'motor right': (motor(-1), (0, 0.0, -0.075)),
    'wheel left': (wheel(1), (0, 0.075, -0.075)),
    'wheel right': (wheel(-1), (0, -0.075, -0.075)),
    'caster': (ball(-0.115, 0, -0.0275, 0.0125, '0.80 0.82 0.84') + tube(-0.115, 0, -0.010, 0.015, 0.022, GREY) + box(-0.115, 0, 0.007, 0.036, 0.036, 0.012, GREY), (0, 0, -0.075)),
    'battery': (box(-0.060, 0.0, 0.0285, 0.070, 0.057, 0.020, AMB) + box(-0.060, 0.0, 0.0389, 0.044, 0.030, 0.0006, WHITE) + box(-0.0245, 0.012, 0.0285, 0.004, 0.012, 0.010, INK), (-0.02, 0, 0.085)),
    'switch': (box(-0.120, -0.042, 0.026, 0.018, 0.022, 0.016, INK) + tube(-0.120, -0.042, 0.036, 0.0065, 0.006, RED), (-0.05, 0, 0.075)),
    'fuse': (tube(-0.105, 0.045, 0.0235, 0.005, 0.028, GRN, 'x') + tube(-0.119, 0.045, 0.0235, 0.0058, 0.006, INK, 'x') + tube(-0.091, 0.045, 0.0235, 0.0058, 0.006, INK, 'x'), (-0.05, 0, 0.075)),
    'converter': (box(-0.005, 0.043, 0.0205, 0.024, 0.018, 0.0025, BLUE) + box(-0.007, 0.043, 0.0245, 0.009, 0.009, 0.006, INK), (0.0, 0.03, 0.085)),
    'driver': (driver(-0.002), (0.0, -0.03, 0.085)),                       # one board for each motor
    'driver 2': (driver(0.036), (0.0, -0.03, 0.085)),
    'computer': (box(0.052, 0, 0.0245, 0.054, 0.024, 0.0022, VIO) + box(0.050, 0, 0.0268, 0.011, 0.011, 0.002, INK) + box(0.071, 0, 0.0268, 0.010, 0.010, 0.002, '0.80 0.82 0.84')
                 + box(0.052, 0.0105, 0.0268, 0.048, 0.0022, 0.0045, INK) + box(0.052, -0.0105, 0.0268, 0.048, 0.0022, 0.0045, INK) + box(0.0262, 0, 0.0265, 0.006, 0.008, 0.003, GREY), (0.03, 0, 0.085)),
    'sonar': (box(0.1015, 0, 0.034, 0.003, 0.050, 0.022, TEAL) + tube(0.107, 0.013, 0.034, 0.008, 0.010, '0.80 0.82 0.84', 'x') + tube(0.107, -0.013, 0.034, 0.008, 0.010, '0.80 0.82 0.84', 'x')
              + tube(0.1124, 0.013, 0.034, 0.0062, 0.001, INK, 'x') + tube(0.1124, -0.013, 0.034, 0.0062, 0.001, INK, 'x'), (0.075, 0, 0.0)),
    'strip': (box(0.085, 0, -0.030, 0.012, 0.060, 0.004, TEAL) + ''.join(box(0.085, 0.022 * k / 2, -0.0325, 0.005, 0.005, 0.002, INK) for k in range(-2, 3)) + tube(0.085, 0.02, -0.008, 0.0022, 0.044, GREY) + tube(0.085, -0.02, -0.008, 0.0022, 0.044, GREY), (0.06, 0, -0.07)),
    'cables': (cable([(-0.022, 0.012, 0.0285), (-0.02, 0.05, 0.026), (-0.075, 0.052, 0.022), (-0.088, 0.045, 0.0235)], RED, 0.0016) + cable([(-0.122, 0.045, 0.0235), (-0.130, 0.0, 0.024), (-0.124, -0.031, 0.026)], RED, 0.0016)
               + cable([(-0.112, -0.052, 0.024), (-0.05, -0.054, 0.022), (-0.016, -0.046, 0.024)], RED, 0.0016) + cable([(-0.022, 0.006, 0.0285), (-0.014, -0.010, 0.022), (-0.012, -0.029, 0.026)], BLACK, 0.0016)
               + cable([(0.004, 0.040, 0.024), (0.018, 0.022, 0.028), (0.034, 0.0115, 0.030)], RED) + cable([(0.004, 0.047, 0.024), (0.024, 0.030, 0.028), (0.042, 0.0115, 0.030)], BLACK)
               + cable([(0.004, -0.030, 0.027), (0.018, -0.020, 0.032), (0.034, -0.0115, 0.030)], VIO) + cable([(0.036, -0.030, 0.027), (0.041, -0.021, 0.033), (0.046, -0.0115, 0.030)], VIO)
               + cable([(0.008, -0.047, 0.024), (0.017, -0.048, 0.027), (0.026, -0.047, 0.024)], RED) + cable([(0.008, -0.043, 0.024), (0.017, -0.042, 0.028), (0.026, -0.043, 0.024)], BLACK)
               + cable([(0.066, 0.0115, 0.030), (0.086, 0.020, 0.036), (0.100, 0.016, 0.038)], TEAL) + cable([(0.066, -0.0115, 0.030), (0.086, -0.020, 0.036), (0.100, -0.016, 0.038)], TEAL), (0, 0, 0.085)),
    'posts': (''.join(tube(x, y, 0.041, 0.0035, 0.047, GREY) for x in (-0.128, 0.092) for y in (-0.06, 0.06)), (0, 0, 0.170)),
    'upper plate': (plate(0.0665), (0, 0, 0.215)),
    'books': (BOOK(-0.02, 0, 0.0830, 0.190, 0.130, 0.028, BLUE, 0) + BOOK(-0.022, 0.001, 0.1125, 0.172, 0.122, 0.030, '0.70 0.24 0.22', 6), (0, 0, 0.275)),
}
EXTRA = {}


def build(w, h, fovy=26, ss=2, world='', amb=0.42, robots=1):
    """A picture maker with one robot (every part is a body of its own) and, if you like, other things around it."""
    import mjr
    xml = '<mujoco><visual><global offwidth="8000" offheight="8000"/></visual><asset/><worldbody>'
    for k in range(robots):
        xml += ''.join(f'<body name="{n}{"" if k == 0 else k}" pos="0 0 0">{g}</body>' for n, (g, _) in PARTS.items())
    xml += world + '</worldbody></mujoco>'
    spec = mujoco.MjSpec.from_string(xml)
    r = mjr.Robot(w=w, h=h, ss=ss, spec=spec, amb=amb, fovy=fovy)
    r.colours = r.m.geom_rgba.copy()
    return r


def place(r, apart=0.0, show=None, at=(0, 0, 0), yaw=0.0, pitch=0.0, spin=0.0, k=0, ghost=()):
    """apart: 0 built, 1 exploded (one number, or one for each part). show: names of the parts that we see. spin: angle of the wheels."""
    c, s = math.cos(yaw), math.sin(yaw)
    q1 = np.array([math.cos(yaw / 2), 0, 0, math.sin(yaw / 2)])
    q2 = np.array([math.cos(pitch / 2), 0, -math.sin(pitch / 2), 0])
    q = np.zeros(4)
    mujoco.mju_mulQuat(q, q1, q2)
    for n, (_, away) in PARTS.items():
        i = mujoco.mj_name2id(r.m, mujoco.mjtObj.mjOBJ_BODY, n + ('' if k == 0 else str(k)))
        a = apart.get(n, 0.0) if isinstance(apart, dict) else apart
        v = np.array(away) * a
        r.m.body_pos[i] = [at[0] + c * v[0] - s * v[1], at[1] + s * v[0] + c * v[1], at[2] + R + v[2]]
        p = q.copy()
        if n.startswith('wheel') and spin:
            mujoco.mju_mulQuat(p, q, np.array([math.cos(spin / 2), 0, math.sin(spin / 2), 0]))
        r.m.body_quat[i] = p
        g = np.where(r.m.geom_bodyid == i)[0]
        seen = show is None or n in show
        r.m.geom_rgba[g] = r.colours[g]
        r.m.geom_group[g] = 0 if seen else 5
        if n in ghost:
            r.m.geom_rgba[g, :3] = 0.35 * r.colours[g, :3] + 0.65 * 0.93


def trim(im, pad=6):
    a = im[..., 3] > 8
    y, x = np.where(a.any(1))[0], np.where(a.any(0))[0]
    return im[max(0, y[0] - pad):y[-1] + pad, max(0, x[0] - pad):x[-1] + pad]


class Cam:
    """The same projection as the camera of the pictures: 3D point to pixel."""

    def __init__(s, look, dist, az, el, fovy, w, h):
        a, e = math.radians(az), math.radians(el)
        f = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
        s.p = np.array(look, float) - dist * f
        right = np.cross(f, [0, 0, 1])
        right /= np.linalg.norm(right)
        s.m = np.array([right, np.cross(right, f), f])
        s.k, s.w, s.h = h / 2 / math.tan(math.radians(fovy) / 2), w, h

    def __call__(s, q):
        x, y, z = s.m @ (np.array(q, float) - s.p)
        return s.w / 2 + s.k * x / z, s.h / 2 - s.k * y / z


if __name__ == '__main__':
    import mjr
    out = os.path.join(ROOT, '../work/tmp/E8')
    r = build(900, 800)
    r.view([-0.01, 0, 0.055], 0.62, 145, -20)
    place(r)
    mjr.save(r.frame(), out + '/bw_built.png')
    r.view([0.0, 0, 0.16], 1.25, 145, -14)
    place(r, 1.0)
    mjr.save(r.frame(), out + '/bw_exploded.png')
    r.view([-0.01, 0, 0.03], 0.50, 140, -42)
    place(r, show=[n for n in PARTS if n not in ('upper plate', 'books', 'posts')])
    mjr.save(r.frame(), out + '/bw_inside.png')
