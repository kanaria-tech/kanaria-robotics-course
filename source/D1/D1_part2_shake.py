"""The shaking test of D1.3: a hand with two fingers closes on a bottle, lifts nothing, and shakes it. MuJoCo.
Used by D1_part2_numbers.py shake (400 random grasps) and by D1_part2_title_picture_and_animations_grasps_3d.py shake (twelve of them as pictures).

Times: from 0.05 s a motor pulls each finger with 16 N. Until 0.60 s gravity is off, the bottle floats, and its movement is braked (its speed
times 0.98 in every millisecond), so that the first touch does not throw it away. 0.60 s gravity on, by the clock: run() returns the forces of the
pads at this moment (closed_with). 0.90 to 2.30 s shaking. 2.80 s end.
Held: at the end both fingers touch the bottle, and since the end of the closing it has moved by less than 20 mm and turned by less than 25 degrees in the hand."""
import math

import mujoco
import numpy as np

OPEN = 0.085  # width of the open hand
MU, PUSH = 0.45, 16.0  # friction, push of each finger in newton
RADIUS, HALF = 0.029, 0.060  # body of the bottle
CONE = math.degrees(math.atan(MU))
COM = (0.03 * 0.086 + 0.01 * 0.116) / 0.64  # heavy middle above the middle of the body
T_GRAV, T_SHAKE, T_END = 0.60, 0.90, 2.80


def frame(tilt):
    x = np.array([math.cos(tilt), 0, math.sin(tilt)])  # closing direction
    z = np.array([0, 1.0, 0])  # approach
    return np.stack([x, np.cross(z, x), z], 1)


def spec(par, look=None):
    """look: function that adds the parts that are only drawn"""
    zc, off, tilt = par
    R = frame(tilt)
    sp = mujoco.MjSpec()
    sp.option.timestep = 0.001
    sp.option.cone = mujoco.mjtCone.mjCONE_ELLIPTIC
    sp.option.impratio = 10
    sp.option.gravity = [0, 0, 0]
    G = mujoco.mjtGeom

    def geo(b, ty, size, pos, mass, rgba):
        x = b.add_geom(type=ty, size=size, pos=pos, rgba=rgba)
        x.mass, x.friction, x.condim, x.solref = mass, [MU, 0.01, 0.0002], 4, [0.004, 1]
        return x

    bo = sp.worldbody.add_body(name='bottle')
    bo.add_freejoint()
    geo(bo, G.mjGEOM_CYLINDER, [RADIUS, HALF, 0], (0, 0, 0), 0.60, (0.18, 0.55, 0.36, 1))
    geo(bo, G.mjGEOM_CYLINDER, [0.0115, 0.026, 0], (0, 0, 0.086), 0.03, (0.85, 0.88, 0.90, 1))
    geo(bo, G.mjGEOM_CYLINDER, [0.014, 0.008, 0], (0, 0, 0.116), 0.01, (0.89, 0.34, 0.18, 1))
    q = np.zeros(4)
    mujoco.mju_mat2Quat(q, R.ravel())
    h = sp.worldbody.add_body(name='hand', pos=(0, -off, zc), quat=q)
    h.add_joint(name='sx', type=mujoco.mjtJoint.mjJNT_SLIDE, axis=R.T @ [1.0, 0, 0])
    h.add_joint(name='sz', type=mujoco.mjtJoint.mjJNT_SLIDE, axis=R.T @ [0, 0, 1.0])
    x = h.add_geom(type=G.mjGEOM_BOX, size=[0.058, 0.018, 0.012], pos=(0, 0, -0.085), contype=0, conaffinity=0, rgba=(0.62, 0.67, 0.73, 1))
    x.mass = 2
    for s, n in ((-1, 'L'), (1, 'R')):
        f = h.add_body(name=n, pos=(s * OPEN / 2, 0, 0))
        f.add_joint(name='j' + n, type=mujoco.mjtJoint.mjJNT_SLIDE, axis=(-s, 0, 0), damping=100)
        x = f.add_geom(type=G.mjGEOM_BOX, size=[0.005, 0.010, 0.038], pos=(s * 0.0145, 0, -0.036), contype=0, conaffinity=0, rgba=(0.10, 0.13, 0.17, 1))
        x.mass = 0.1
        geo(f, G.mjGEOM_BOX, [0.0045, 0.010, 0.014], (s * 0.0045, 0, 0), 0.05, (0.05, 0.55, 0.55, 1)).name = 'pad' + n
    for n in ('sx', 'sz'):
        a = sp.add_actuator(name=n, target=n, trntype=mujoco.mjtTrn.mjTRN_JOINT)
        a.gainprm[0] = 4e4
        a.biastype = mujoco.mjtBias.mjBIAS_AFFINE
        a.biasprm[1] = -4e4
        a.biasprm[2] = -600
        a.gaintype = mujoco.mjtGain.mjGAIN_FIXED
    for n in 'LR':
        sp.add_actuator(name='f' + n, target='j' + n, trntype=mujoco.mjtTrn.mjTRN_JOINT)
    e = sp.add_equality()
    e.type, e.name1, e.name2, e.objtype = mujoco.mjtEq.mjEQ_JOINT, 'jL', 'jR', mujoco.mjtObj.mjOBJ_JOINT
    e.data[1] = 1
    if look:
        look(sp, bo, h)
    return sp


def by_line(par):
    """what the formula says: angle of the line between the middles of the pads to the surface, and its distance from the heavy middle.
    None if the line does not go through the round side of the body on both sides"""
    zc, off, tilt = par
    if abs(off) >= RADIUS:
        return None
    x = math.sqrt(RADIUS**2 - off**2)
    if abs(zc) + x * math.tan(abs(tilt)) > HALF - 0.002:
        return None
    crooked = math.degrees(math.acos(x / RADIUS * math.cos(tilt)))
    u = np.array([math.cos(tilt), 0, math.sin(tilt)])
    return crooked, 1000 * float(np.linalg.norm(np.cross(np.array([0, off, COM - zc]), u)))


def touching(m, d):
    """for each finger that touches the bottle: angle between the closing direction and the surface at the place of contact"""
    out = {}
    u = d.xmat[m.body('hand').id].reshape(3, 3)[:, 0]
    for c in d.contact[: d.ncon]:
        for a in (c.geom1, c.geom2):
            n = m.geom(int(a)).name
            if n.startswith('pad'):
                out.setdefault(n[3], []).append(math.degrees(math.acos(min(1, abs(float(c.frame[:3] @ u))))))
    return out


def pad_forces(m, d):
    """push of the pads L and R on the bottle, at a right angle to the surface, in newton"""
    out, w = {'L': 0.0, 'R': 0.0}, np.zeros(6)
    for i in range(d.ncon):
        for a in (d.contact[i].geom1, d.contact[i].geom2):
            n = m.geom(int(a)).name
            if n.startswith('pad'):
                mujoco.mj_contactForce(m, d, i, w)
                out[n[3]] += float(w[0])
    return out['L'], out['R']


def run(m, d, each=None):
    """returns None if the open hand already touches the bottle. each(step) is called before every step"""
    b, h = m.body('bottle').id, m.body('hand').id
    m.opt.gravity[2] = 0
    mujoco.mj_forward(m, d)
    if d.ncon:
        return None
    first, start = {}, (d.xpos[b] - d.xpos[h], d.xmat[b].copy())
    turn = lambda A, B: math.degrees(math.acos(np.clip((A @ B - 1) / 2, -1, 1)))
    for i in range(int(T_END * 1000)):
        t = i * 0.001
        d.ctrl[2:] = PUSH if t > 0.05 else 0
        if t < T_GRAV:
            d.qvel[:6] *= 0.98
            for k, v in touching(m, d).items():
                first.setdefault(k, min(v))
        elif m.opt.gravity[2] == 0:
            closed, force, speed = (d.xpos[b] - d.xpos[h], d.xmat[b].copy()), pad_forces(m, d), 1000 * float(abs(d.qvel[-2:]).max())
            m.opt.gravity[2] = -9.81
            m.dof_damping[-2:] = 4
        d.ctrl[0] = 0.028 * math.sin(2 * math.pi * 2.2 * (t - T_SHAKE)) if T_SHAKE < t < T_SHAKE + 1.4 else 0
        d.ctrl[1] = 0.02 * math.sin(2 * math.pi * 3.1 * (t - T_SHAKE - 0.6)) if T_SHAKE + 0.6 < t < T_SHAKE + 1.4 else 0
        if each:
            each(i)
        mujoco.mj_step(m, d)
    moved, turned = 1000 * float(np.linalg.norm(d.xpos[b] - d.xpos[h] - closed[0])), turn(closed[1], d.xmat[b])
    both = len(touching(m, d)) == 2
    return dict(held=bool(both and moved < 20 and turned < 25), moved=moved, turned=turned, first=max(first.values()) if len(first) == 2 else None,
                closing_moved=1000 * float(np.linalg.norm(closed[0] - start[0])), closing_turned=turn(start[1], closed[1]), closed_with=force, finger_speed=speed)


def one(par):
    m = spec(par).compile()
    return run(m, mujoco.MjData(m))


def random_grasps(seed=3):
    """endless: random places and turns whose line goes through the round side of the bottle. The start is checked in run()"""
    r = np.random.default_rng(seed)
    while True:
        par = (r.uniform(-0.055, 0.055), r.uniform(-0.028, 0.028), r.uniform(-0.7, 0.7))
        if by_line(par):
            yield par


if __name__ == '__main__':
    import itertools
    from multiprocessing import get_context

    P = list(itertools.islice(random_grasps(), 40))
    with get_context('fork').Pool(4) as p:
        for a, b in zip(P, p.map(one, P)):
            print([round(v, 3) for v in a], [round(v) for v in by_line(a)], b and {k: (v if isinstance(v, bool) or v is None else round(v, 1)) for k, v in b.items()})
