"""Which test finds which mistake in a robot file? A small courier robot as URDF, eleven planted mistakes, seven tests.

    .venv/bin/python A5/A5_part2_robot_file_tests.py          # table, also written to A5_part2_robot_file_tests.json

The tests are the ones of the slides A5.6, done by a program instead of a person. MuJoCo reads the URDF. A test "finds" a
mistake if its number leaves the range that is known for this robot (written next to each test).
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import json, math, struct, tempfile
import numpy as np
import mujoco as mj

TMP = tempfile.mkdtemp()


def box_stl(path, sx, sy, sz):
    """a box as STL file, 12 triangles"""
    p = np.array([[x, y, z] for x in (-sx, sx) for y in (-sy, sy) for z in (-sz, sz)]) / 2
    q = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    tri = [(p[a], p[b], p[c]) for a, b, c, d in q] + [(p[a], p[c], p[d]) for a, b, c, d in q]
    with open(path, 'wb') as f:
        f.write(b'\0' * 80 + struct.pack('<I', len(tri)))
        for a, b, c in tri:
            n = np.cross(b - a, c - a)
            n = n / (np.linalg.norm(n) + 1e-12)
            f.write(struct.pack('<12fH', *n, *a, *b, *c, 0))


box_stl(TMP + '/body.stl', 0.60, 0.40, 0.30)
box_stl(TMP + '/body_mm.stl', 600, 400, 300)


def cube_inertia(m, x, y, z):
    return [m * (y * y + z * z) / 12, m * (x * x + z * z) / 12, m * (x * x + y * y) / 12]


def urdf(mistake=''):
    I = lambda v: f'<inertia ixx="{v[0]:.6g}" iyy="{v[1]:.6g}" izz="{v[2]:.6g}" ixy="0" ixz="0" iyz="0"/>'
    body = cube_inertia(30, 0.6, 0.4, 0.3)
    lid = cube_inertia(2, 0.6, 0.4, 0.02)
    if mistake == 'inertia 1 1 1':
        lid = [1, 1, 1]
    if mistake == 'inertia in kg mm2':
        body = [v * 1e6 for v in body]
    if mistake == 'impossible inertia':
        lid = [0.01, 0.01, 0.06]
    mesh = 'body_mm.stl' if mistake == 'drawing in millimetres' else 'body.stl'
    mbody = 3 if mistake == 'mass 3 instead of 30 kg' else 30
    if mbody == 3:
        body = cube_inertia(3, 0.6, 0.4, 0.3)
    s = f'<robot name="courier"><mujoco><compiler meshdir="{TMP}" discardvisual="false" fusestatic="false"/></mujoco>\n'
    s += f'<link name="body"><inertial><mass value="{mbody}"/>{I(body)}</inertial>'
    s += f'<visual><geometry><mesh filename="{mesh}"/></geometry></visual><collision><geometry><box size="0.6 0.4 0.3"/></geometry></collision></link>\n'
    w = cube_inertia(2, 0.2, 0.05, 0.2)
    for n, x, y in (('fl', 0.2, 0.24), ('fr', 0.2, -0.24), ('bl', -0.2, 0.24), ('br', -0.2, -0.24)):
        col = '<collision><origin rpy="1.5708 0 0"/><geometry><cylinder radius="0.1" length="0.05"/></geometry></collision>'
        if (mistake == 'one wheel without collision shape' and n == 'fl') or mistake == 'all wheels without collision shape':
            col = ''
        z = -0.15 + (0.03 if mistake == 'wheel 3 cm too high' and n == 'fl' else 0)
        ax = '0 -1 0' if mistake == 'axis points the wrong way' and n in ('fl',) else '0 1 0'
        parent = 'boddy' if mistake == 'name written wrongly' and n == 'fl' else 'body'
        s += f'<link name="wheel_{n}"><inertial><mass value="2"/>{I(w)}</inertial><visual><origin rpy="1.5708 0 0"/><geometry><cylinder radius="0.1" length="0.05"/></geometry></visual>{col}</link>\n'
        s += f'<joint name="wheel_{n}_joint" type="continuous"><origin xyz="{x} {y} {z}"/><parent link="{parent}"/><child link="wheel_{n}"/><axis xyz="{ax}"/></joint>\n'
    hi = '90' if mistake == 'limit in degrees' else '1.57'
    side = '0 1 0' if mistake == 'lid opens downwards' else '0 -1 0'
    s += f'<link name="lid"><inertial><origin xyz="0.3 0 0"/><mass value="2"/>{I(lid)}</inertial>'
    s += '<visual><origin xyz="0.3 0 0"/><geometry><box size="0.6 0.4 0.02"/></geometry></visual></link>\n'
    s += f'<joint name="lid_joint" type="revolute"><origin xyz="-0.3 0 0.17"/><parent link="body"/><child link="lid"/><axis xyz="{side}"/><limit lower="0" upper="{hi}" effort="20" velocity="2"/></joint>\n'
    return s + '</robot>'


def load(text):
    spec = mj.MjSpec.from_string(text)
    b = spec.body('body')
    b.add_freejoint()
    b.pos = [0, 0, 0.27]
    spec.worldbody.add_geom(type=mj.mjtGeom.mjGEOM_PLANE, size=[20, 20, 0.1])
    for n in ('fl', 'fr', 'bl', 'br'):
        a = spec.add_actuator(name=n, target=f'wheel_{n}_joint', trntype=mj.mjtTrn.mjTRN_JOINT)
        a.gainprm[0] = 1
    return spec.compile()


SIZE = np.array([0.60, 0.53, 0.43])  # m, the robot of the drawing: length, width over the wheels, height with the lid


def drawn_size(m, d):
    """length, width, height of everything that is drawn, all parts in their places"""
    lo, hi = np.full(3, np.inf), np.full(3, -np.inf)
    for g in range(m.ngeom):
        if m.geom_type[g] == mj.mjtGeom.mjGEOM_PLANE or m.geom_contype[g]:
            continue
        R = d.geom_xmat[g].reshape(3, 3)
        c = d.geom_xpos[g] + R @ m.geom_aabb[g][:3]
        h = np.abs(R) @ m.geom_aabb[g][3:]
        lo, hi = np.minimum(lo, c - h), np.maximum(hi, c + h)
    return hi - lo


def tests(text):
    """returns {test: (number, passed)}"""
    try:
        m = load(text)
    except Exception as e:
        return {'1 load': (str(e).strip().splitlines()[0][:90], False)}
    out = {'1 load': ('ok', True)}
    d = mj.MjData(m)
    mj.mj_forward(m, d)
    # 2 look: size of the whole drawing against the drawing on paper, 5%
    z = drawn_size(m, d)
    out['2 look'] = (f'{z[0]:.2f} x {z[1]:.2f} x {z[2]:.2f} m', bool((abs(z / SIZE - 1) < 0.05).all()))
    # 3 move: +0.3 rad must bring the top of every wheel forward; the lid goes to both limits, 0 and 90 degrees,
    # and its middle must rise by 0.30 m (half its length), from 0.17 to 0.47 m above the middle of the body
    ways = []
    for n in ('fl', 'fr', 'bl', 'br'):
        q = mj.MjData(m)
        a = m.jnt_qposadr[mj.mj_name2id(m, mj.mjtObj.mjOBJ_JOINT, f'wheel_{n}_joint')]
        w = mj.mj_name2id(m, mj.mjtObj.mjOBJ_BODY, f'wheel_{n}')
        q.qpos[:] = d.qpos
        q.qpos[a] = 0.3
        mj.mj_forward(m, q)
        ways.append(float((q.xmat[w].reshape(3, 3) @ [0, 0, 0.1])[0]))
    lim = np.degrees(m.jnt_range[mj.mj_name2id(m, mj.mjtObj.mjOBJ_JOINT, 'lid_joint')])
    lid, high = mj.mj_name2id(m, mj.mjtObj.mjOBJ_BODY, 'lid'), []
    for a in m.jnt_range[mj.mj_name2id(m, mj.mjtObj.mjOBJ_JOINT, 'lid_joint')]:
        q.qpos[:] = d.qpos
        q.qpos[m.jnt_qposadr[mj.mj_name2id(m, mj.mjtObj.mjOBJ_JOINT, 'lid_joint')]] = a
        mj.mj_forward(m, q)
        high.append(float(q.xipos[lid][2] - q.xpos[mj.mj_name2id(m, mj.mjtObj.mjOBJ_BODY, 'body')][2]))
    good = all(a > 0 for a in ways) and abs(lim[0]) < 3 and abs(lim[1] - 90) < 3 and abs(high[0] - 0.17) < 0.01 and abs(high[1] - 0.47) < 0.01
    out['3 move joints'] = (f'top of the wheels {[round(100 * a, 1) for a in ways]} cm, lid {lim[0]:.0f} to {lim[1]:.0f} deg, its middle at {high[0]:.2f} and {high[1]:.2f} m', good)
    # 4 let it stand: fall from 5 cm, wait 3 s. Tilt and height
    d.qpos[2] = 0.30
    for _ in range(int(3 / m.opt.timestep)):
        mj.mj_step(m, d)
    b = mj.mj_name2id(m, mj.mjtObj.mjOBJ_BODY, 'body')
    R = d.xmat[b].reshape(3, 3)
    tilt = math.degrees(math.acos(min(1, R[2, 2])))
    out['4 let it stand'] = (f'tilt {tilt:.1f} deg, height {d.xpos[b][2]:.3f} m', bool(tilt < 1 and abs(d.xpos[b][2] - 0.25) < 0.01 and not d.warning.number.any()))
    # 5 scales, 5%
    M = m.body_mass.sum()
    out['5 add the masses'] = (f'{M:.1f} kg', bool(abs(M / 40 - 1) < 0.05))
    # 6 box of the inertia
    worst = 0.0
    for i in range(1, m.nbody):
        Ix, Iy, Iz = m.body_inertia[i]
        k = 6 / m.body_mass[i]
        worst = max(worst, math.sqrt(k * max(Iy + Iz - Ix, Ix + Iz - Iy, Ix + Iy - Iz)))
    out['6 box of the inertia'] = (f'longest box {worst:.2f} m', worst < 0.78)
    # 7 drive: the same torque at all wheels for 2 s. Expected: a = 4 T / (r (M + 4 Iw / r^2)), Iw about the axle
    d = mj.MjData(m)
    d.qpos[2] = 0.25
    for _ in range(int(0.5 / m.opt.timestep)):
        mj.mj_step(m, d)
    x0, y0 = d.xpos[b][:2].copy()
    d.ctrl[:] = 0.5
    for _ in range(int(2 / m.opt.timestep)):
        mj.mj_step(m, d)
    s = math.hypot(*(d.xpos[b][:2] - (x0, y0)))
    Iw = cube_inertia(2, 0.2, 0.05, 0.2)[1]
    want = 0.5 * 4 * 0.5 / 0.1 / (40 + 4 * Iw / 0.01) * 4
    out['7 drive'] = (f'{s:.2f} m, expected {want:.2f} m', bool(abs(s / want - 1) < 0.05 and abs(d.xpos[b][1] - y0) < 0.05))
    return out


MISTAKES = [
    '',
    'name written wrongly',
    'impossible inertia',
    'drawing in millimetres',
    'axis points the wrong way',
    'limit in degrees',
    'all wheels without collision shape',
    'one wheel without collision shape',
    'wheel 3 cm too high',
    'mass 3 instead of 30 kg',
    'inertia 1 1 1',
    'inertia in kg mm2',
]
LATER = 'lid opens downwards'  # not in the table of the slide: a first version of test 3 looked only at the limits of the lid and missed it


def swing(text, f=1.0):
    """seconds that the open lid needs to fall shut from 80 degrees; the body is held"""
    m = mj.MjSpec.from_string(text).compile()
    m.body_inertia[mj.mj_name2id(m, mj.mjtObj.mjOBJ_BODY, 'lid')] *= f
    d = mj.MjData(m)
    a = m.jnt_qposadr[mj.mj_name2id(m, mj.mjtObj.mjOBJ_JOINT, 'lid_joint')]
    d.qpos[a] = math.radians(80)
    while d.qpos[a] > 0.02 and d.time < 20:
        mj.mj_step(m, d)
    return d.time


if __name__ == '__main__':
    J = {}
    print('lid falls shut from 80 degrees: right', round(swing(urdf()), 2), 's; with inertia 1 1 1', round(swing(urdf('inertia 1 1 1')), 2), 's')
    print('   with 20 % too little and too much inertia', [round(swing(urdf(), f), 3) for f in (0.8, 1.0, 1.2)], 's')
    for k in MISTAKES:
        z = tests(urdf(k))
        J[k or 'correct file'] = {a: [str(v), bool(p)] for a, (v, p) in z.items()}
        print('\n' + (k or 'correct file').upper())
        for a, (v, p) in z.items():
            print('   ', a, '->', 'ok   ' if p else 'FOUND', v)
    K = ['1 load', '2 look', '3 move joints', '4 let it stand', '5 add the masses', '6 box of the inertia', '7 drive']
    print('\nfound by each test:', {k: sum(k in z and not z[k][1] for z in J.values()) for k in K})
    print('found by 1, 5 or 6:', sum(any(k in z and not z[k][1] for k in (K[0], K[4], K[5])) for z in J.values()), 'of', len(J) - 1)
    print('\nnot in the table, ' + LATER.upper())
    for a, (v, p) in tests(urdf(LATER)).items():
        print('   ', a, '->', 'ok   ' if p else 'FOUND', v)
    json.dump(J, open(ROOT + '/A5/A5_part2_robot_file_tests.json', 'w'), indent=1)
