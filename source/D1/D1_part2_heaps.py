"""Heaps in a box, for D1_part2_numbers.py reach. The same things, box and test as in D1_part2_title_picture_and_animations_grasps_3d.py clut,
in a module of its own so that several heaps can be calculated at the same time."""
import math

import mujoco
import numpy as np

GT = mujoco.mjtGeom


def geo(b, ty, size, pos, mass, mu):
    x = b.add_geom(type=ty, size=size, pos=pos)
    x.mass = mass
    x.friction = [mu, 0.01, 0.0002]
    x.condim = 4
    x.solref = [0.004, 1]


def build(n, seed):
    r = np.random.default_rng(seed)
    sp = mujoco.MjSpec()
    sp.option.timestep = 0.002
    b = sp.worldbody
    for sz, ps in (([0.17, 0.13, 0.006], (0, 0, -0.006)), ([0.17, 0.005, 0.05], (0, 0.135, 0.05)), ([0.17, 0.005, 0.05], (0, -0.135, 0.05)), ([0.005, 0.14, 0.05], (0.175, 0, 0.05)), ([0.005, 0.14, 0.05], (-0.175, 0, 0.05))):
        geo(b, GT.mjGEOM_BOX, sz, ps, 0, 0.5)
    for i in range(n):
        q = r.normal(size=4)
        o = b.add_body(name=f'o{i}', pos=(r.uniform(-0.09, 0.09), r.uniform(-0.06, 0.06), 0.10 + 0.055 * i), quat=q / np.linalg.norm(q))
        o.add_freejoint()
        ty, sz = ((GT.mjGEOM_BOX, [0.030, 0.020, 0.016]), (GT.mjGEOM_CYLINDER, [0.018, 0.030, 0]), (GT.mjGEOM_CAPSULE, [0.013, 0.030, 0]), (GT.mjGEOM_SPHERE, [0.021, 0, 0]))[i % 4]
        geo(o, ty, sz, (0, 0, 0), 0.1, 0.6)
    return sp.compile()


def reach(m, d, n, res=0.002):
    X, Y = np.arange(-0.165, 0.166, res), np.arange(-0.125, 0.126, res)
    hm, own = np.zeros((len(Y), len(X))), np.full((len(Y), len(X)), -1)
    gi = np.array([-1], np.int32)
    first = m.body('o0').id
    for iy, y in enumerate(Y[::2]):
        for ix, x in enumerate(X[::2]):
            t = mujoco.mj_ray(m, d, np.array([x, y, 0.9]), np.array([0, 0, -1.0]), None, 1, -1, gi)
            hm[iy * 2 : iy * 2 + 2, ix * 2 : ix * 2 + 2] = 0.9 - t if t > 0 else 0
            own[iy * 2 : iy * 2 + 2, ix * 2 : ix * 2 + 2] = m.geom_bodyid[gi[0]] - first if t > 0 else -1
    ok = []
    for i in range(n):
        pt = np.argwhere(own == i)
        if len(pt) < 60:
            continue
        top = np.percentile(hm[own == i], 90)
        cy, cx = pt.mean(0)
        for a in np.linspace(0, math.pi, 12, endpoint=False):
            u = np.array([math.cos(a), math.sin(a)])
            q = (pt[:, ::-1] - [cx, cy]) @ u
            w = (q.max() - q.min()) * res
            if w > 0.075:
                continue
            mid, free = (q.max() + q.min()) / 2, True
            for sg in (-1, 1):
                c0 = np.array([cx, cy]) + u * (mid + sg * ((w / 2 + 0.009) / res))
                for e in (-0.005, 0, 0.005):
                    for f in (-0.009, 0, 0.009):
                        p = c0 + (u * e + np.array([-u[1], u[0]]) * f) / res
                        x, y = int(round(p[0])), int(round(p[1]))
                        if not (0 <= x < hm.shape[1] and 0 <= y < hm.shape[0]) or hm[y, x] > top - 0.022:
                            free = False
            if free:
                ok.append(i)
                break
    return ok


def heap(job):
    n, seed = job
    m = build(n, seed)
    d = mujoco.MjData(m)
    for _ in range(int((0.8 + 0.06 * n) / 0.002)):
        mujoco.mj_step(m, d)
    ok = reach(m, d, n)
    z = [d.body(f'o{i}').xpos[2] for i in range(n)]
    return len(ok), int(int(np.argmax(z)) in ok)
