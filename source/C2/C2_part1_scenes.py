"""Scenes that are used by the numbers AND by the animations of lecture C2, part 1."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from room import *

CAP = GT.mjGEOM_CAPSULE
COL = [(0.05, 0.54, 0.56, 1), (0.36, 0.32, 0.72, 1), (0.89, 0.34, 0.18, 1), (0.95, 0.66, 0.23, 1), (0.55, 0.62, 0.68, 1)]


def solid(b, t, sz, pos=(0, 0, 0), rgba=(0.5, 0.5, 0.5, 1), quat_=(1, 0, 0, 0), mu=0.6, mass=None, density=400, **k):
    """a shape that can touch others"""
    x = b.add_geom(type=t, size=sz, pos=pos, rgba=rgba, quat=quat_)
    x.friction = [mu, 0.005, 0.0001]
    x.group = 0
    if mass:
        x.mass = mass
    else:
        x.density = density
    for a, v in k.items():
        setattr(x, a, v)
    return x


def free(sp, name, pos, q=(1, 0, 0, 0)):
    b = sp.worldbody.add_body(name=name, pos=pos, quat=q)
    b.add_freejoint()
    return b


def bowl_spec(shift=0.0):
    """70 objects above a bowl. shift: the first object starts so many metres further to the side"""
    r = np.random.default_rng(3)
    sp = mujoco.MjSpec()
    sp.option.timestep = 0.004
    w = sp.worldbody
    solid(w, GT.mjGEOM_PLANE, [3, 3, 0.1], rgba=(0, 0, 0, 0))
    n = 16
    for i in range(n):
        a = 2 * pi * i / n
        solid(w, BX, [0.012, 0.158, 0.16], (0.72 * c_(a), 0.72 * s_(a), 0.17), (0.62, 0.70, 0.76, 0.32), quat(rz(a) @ ry(-0.35)))
    for i in range(70):
        p = [r.uniform(-0.38, 0.38), r.uniform(-0.38, 0.38), 0.55 + 0.115 * i]
        if i == 0:
            p[0] += shift
        b = free(sp, f'o{i}', p, quat(Rot.random(random_state=i).as_matrix()))
        c = COL[i % 5]
        k = i % 4
        s = r.uniform(0.055, 0.085)
        if k == 0:
            solid(b, BX, [s, s * 0.8, s * 0.7], rgba=c)
        elif k == 1:
            solid(b, SP, [s * 0.95, 0, 0], rgba=c)
        elif k == 2:
            solid(b, CAP, [s * 0.6, s * 0.8, 0], rgba=c)
        else:
            solid(b, CY, [s * 0.9, s * 0.6, 0], rgba=c)
    return sp
