"""Every number of lecture C2, part 1. Run all:  .venv/bin/python C2/C2_part1_numbers.py      one block:  ... C2_part1_numbers.py ball time
Data of the charts go to C2/C2_part1_chart_data.json. Speeds were measured on one core of an Apple M5 Pro, December 2026."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math, platform, time
import numpy as np
import mujoco
from mujoco import rollout

MEN = ROOT + '/models/mujoco_menagerie/'
GT = mujoco.mjtGeom
JF = ROOT + '/C2/C2_part1_chart_data.json'
J = json.load(open(JF)) if os.path.exists(JF) else {}
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]
G = 9.81
r = lambda v, n=3: round(float(v), n)


# ─────────────── C2.1 the falling ball, by hand
def fall(dt, T, explicit=False, G=10.0):
    """lowest point of the ball, 1 m above the floor; first the speed, then the place (or the other way round). On the slides g = 10"""
    z, v, out = 1.0, 0.0, [(0.0, 0.0, 1.0)]
    for i in range(int(round(T / dt))):
        if explicit:
            z, v = z + v * dt, v - G * dt
        else:
            v -= G * dt
            z += v * dt
        out.append(((i + 1) * dt, v, z))
    return out


if do('ball'):
    print('\nBALL falls 1 m: by hand', r(math.sqrt(2 / G)), 's, speed at the floor', r(math.sqrt(2 * G)), 'm/s')
    print('table, step 0.1 s:', [(r(t, 1), r(v, 2), r(z, 2)) for t, v, z in fall(0.1, 0.4)])
    exact = 1 - 10 * 0.4**2 / 2
    print('height after 0.4 s with g = 10: exact', r(exact))
    for dt in (0.1, 0.02, 0.004):
        z = fall(dt, 0.4)[-1][2]
        print(f'  step {dt}: {z:.3f} m, error {100 * (z - exact):.1f} cm, steps {round(0.4 / dt)}')


# ─────────────── C2.1 the ball of the exercise (the same lines as controllers/duel/duel.py)
def duel(semi=False, dt=0.004, K=2000.0, D=0.0, v0=0.0, floor=10.0, T=6.0, clamp=False, z0=1.1):
    """The orange ball as the referee of the exercise sees it: 6 seconds, "late" = the last 2 seconds of the clock. The grey ball exists only in Webots."""
    z, v, Z, pushed = z0, v0, [], False
    for _ in range(int(round(T / dt))):
        f, depth = -G, 0.1 - z
        if 0 < depth < floor + 0.1:
            c = K * depth - D * v
            f += max(0, c) if clamp else c
            pushed = True
        if semi:
            v += dt * f
            z += dt * v
        else:
            z, v = z + dt * v, v + dt * f
        Z.append(z - 0.1)
    Z = np.array(Z)
    if not (Z <= 0).any():
        return 'never reached the height of the floor'
    hit = int(np.argmax(Z <= 0))
    if not (Z[hit:] > 0).any():
        return (f'above the floor {Z[hit - 1]:+.4f} m at {hit * dt:.3f} s, {Z[hit]:+.4f} m at {(hit + 1) * dt:.3f} s, '
                + ('the floor pushed, ' if pushed else 'the floor NEVER pushed, ') + f'falls on, end {Z[-1]:.0f} m')
    jumps, up = [], hit + int(np.argmax(Z[hit:] > 0))
    while up is not None:                                       # highest point of every jump; the last one may not be over
        below = np.flatnonzero(Z[up:] <= 0)
        jumps.append(Z[up : up + below[0]].max() if len(below) else Z[up:].max())
        back = np.flatnonzero(Z[up + below[0] :] > 0) if len(below) else []
        up = up + below[0] + back[0] if len(back) else None
    late = Z[(np.arange(len(Z)) + 1) * dt > T - 2 + 1e-9].max()
    return (f'reaches the floor at {(hit + 1) * dt:.3f} s, first jump {jumps[0]:.2f} m, deepest {-1000 * Z.min():.0f} mm, highest in the last 2 s {max(0, late):.2f} m'
            f' | jumps {[r(q) for q in jumps[:7]]}')


if do('duel'):
    print('\nEXERCISE')
    for name, k in (
        ('1 as delivered', {}),
        ('2 semi', dict(semi=True)),
        ('3a K=20000', dict(semi=True, K=2e4)),
        ('3b K=300000', dict(semi=True, K=3e5)),
        ('4 K=300000 dt=0.0005', dict(semi=True, K=3e5, dt=0.0005)),
        ('5 D=20', dict(semi=True, K=2e4, D=20)),
        ('5 D=100', dict(semi=True, K=2e4, D=100)),
        ('5 D=48', dict(semi=True, K=2e4, D=48)),
        ('5 D=48, contact cannot pull', dict(semi=True, K=2e4, D=48, clamp=True)),
        ('6a throw, thin floor', dict(semi=True, K=3e5, floor=0.02, v0=-40)),
        ('6b throw, 0.5 ms', dict(semi=True, K=3e5, floor=0.02, v0=-40, dt=0.0005)),
        ('3b from 1 mm lower', dict(semi=True, K=3e5, z0=1.099)),
        ('3b from 1 mm higher', dict(semi=True, K=3e5, z0=1.101)),
        ('4 from 1 mm lower', dict(semi=True, K=3e5, dt=0.0005, z0=1.099)),
        ('4 from 1 mm higher', dict(semi=True, K=3e5, dt=0.0005, z0=1.101)),
        ('K=300000 dt=0.002', dict(semi=True, K=3e5, dt=0.002)),
        ('K=300000 dt=0.001', dict(semi=True, K=3e5, dt=0.001)),
        ('K=300000 dt=0.0036', dict(semi=True, K=3e5, dt=0.0036)),
    ):
        print(f'  {name:32s}', duel(**k))
    # chart: the hard floor (K = 300000) with two steps, one point every 0.02 s
    J['hard'] = {'t': [r(0.02 * i, 2) for i in range(111)]}
    for name, dt in (('4', 0.004), ('0.5', 0.0005)):
        z, v, Z = 1.0, 0.0, [1.0]
        for i in range(int(round(2.2 / dt))):
            v += dt * (-G + (3e5 * -z if z < 0 else 0))
            z += dt * v
            Z.append(z)
        J['hard'][name] = [r(q) for q in Z[:: int(round(0.02 / dt))]]
        print('  chart, step', name, 'ms: highest', r(max(Z[200:]), 2) if name == '4' else r(max(Z[1000:]), 2))
    print('limit of the step 2/sqrt(K/m): K=2000', r(2000 / math.sqrt(2e3), 1), ' K=20000', r(2000 / math.sqrt(2e4), 1), ' K=300000', r(2000 / math.sqrt(3e5), 2), 'ms;  K=80000, 2 kg', r(2000 / math.sqrt(4e4), 1), 'ms')
    print('a ball at rest sinks in by m g / K: ', [(K, r(1000 * G / K, 2)) for K in (2e3, 2e4, 3e5)], 'mm;  10 kg', [(K, r(98100 / K, 2)) for K in (2e3, 2e4, 1e6)])
    print('throw: by hand', r(1600 / (2 * G) + 1, 1), 'm')


# ─────────────── C2.1 two pendulums
def pend(meth, dt, T, th=1.0, w=0.0):
    acc = lambda q: -G * math.sin(q)
    n = int(round(T / dt))
    A = np.empty((n + 1, 2))
    A[0] = th, w
    for i in range(n):
        if meth == 'explicit':
            th, w = th + dt * w, w + dt * acc(th)
        elif meth == 'semi':
            w += dt * acc(th)
            th += dt * w
        elif meth == 'rk4':
            k1 = w, acc(th)
            k2 = w + dt / 2 * k1[1], acc(th + dt / 2 * k1[0])
            k3 = w + dt / 2 * k2[1], acc(th + dt / 2 * k2[0])
            k4 = w + dt * k3[1], acc(th + dt * k3[0])
            th += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            w += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        A[i + 1] = th, w
    return A


en = lambda A: 0.5 * A[:, 1] ** 2 + G * (1 - np.cos(A[:, 0]))
if do('pend'):
    print('\nPENDULUM 1 m, start 57.3 degrees, energy in percent of the start')
    for m, dt, T in (('explicit', 0.01, 20), ('explicit', 0.001, 20), ('semi', 0.01, 20), ('semi', 0.01, 3600), ('rk4', 0.01, 3600)):
        e = en(pend(m, dt, T))
        e = 100 * e / e[0]
        print(f'  {m:9s} dt {dt} s, {T} s: end {e[-1]:.4f}, min {e.min():.4f}, max {e.max():.4f}')
    e = en(pend('explicit', 0.01, 20))
    k = int(round(20 / 160 / 0.01))
    print('  animation: last frame at', 159 * k * 0.01, 's, energy', r(100 * e[159 * k] / e[0], 1), '%')
    ref = pend('rk4', 0.0001, 2)[-1, 0]
    print('  error of the angle after 2 s, degrees (explicit, semi, rk4):')
    J['order'] = {}
    for dt in (0.02, 0.01, 0.005, 0.0025):
        er = [abs(math.degrees(pend(m, dt, 2)[-1, 0] - ref)) for m in ('explicit', 'semi', 'rk4')]
        J['order'][str(dt)] = er
        print('   ', dt, [f'{x:.2e}' for x in er])


# ─────────────── C2.1 friction, tunnelling, pairs
def slide(cone, dt, mu=0.3, v=2.0, ang=0.0):
    m = mujoco.MjModel.from_xml_string(
        f'<mujoco><option timestep="{dt}" cone="{cone}"/><worldbody><geom type="plane" size="5 5 .1" friction="{mu} 0 0"/><body pos="0 0 .05"><freejoint/><geom type="box" size=".1 .1 .05" mass="1" friction="{mu} 0 0"/></body></worldbody></mujoco>'
    )
    d = mujoco.MjData(m)
    for _ in range(int(0.2 / dt)):
        mujoco.mj_step(m, d)
    p0 = d.qpos[:2].copy()
    d.qvel[:2] = v * math.cos(ang), v * math.sin(ang)
    for _ in range(int(2 / dt)):
        mujoco.mj_step(m, d)
    return float(np.linalg.norm(d.qpos[:2] - p0))


if do('friction'):
    print('\nFRICTION: angles by hand', [r(math.degrees(math.atan(q)), 1) for q in (0.25, 0.5, 0.75, 0.6)])
    print('  braking distance v^2/(2 mu g), 2 m/s, mu 0.3:', r(4 / (0.6 * G)), 'MuJoCo', {(c, dt): r(slide(c, dt)) for c in ('pyramidal', 'elliptic') for dt in (0.002, 0.005)}, 'Webots: C2_part1_webots_tests, world slide.wbt')
    x, v, dt = 0.0, 2.0, 0.002
    while v > 0:
        v -= dt * 0.3 * G
        x += dt * max(v, 0)
    print('  own loop, 2 ms:', r(x))
    print('  1 m/s:', [(mu, r(1 / (2 * mu * G))) for mu in (0.8, 0.2, 0.05)])
    print('TUNNEL way per step at 40 m/s:', [(dt, r(40 * dt * 100, 1)) for dt in (0.016, 0.004, 0.0005)], 'cm; ball 10 + wall 2 = 12 cm; chance at 4 ms', 12 / 16)
    print('  15 m/s, 8 ms:', 15 * 0.008 * 100, 'cm, ball 4 + wall 3 = 7 cm')
    print('PAIRS', [(n, n * (n - 1) // 2) for n in (14, 50, 70, 100, 1000)])


# ─────────────── C2.1 the robot dog: size of the state, speed, where the time goes
def dog(mesh=False):
    """Unitree Go2, motors as position servos, so that it stands. The original model has torque motors and falls down without a controller."""
    s = mujoco.MjSpec.from_file(MEN + 'unitree_go2/scene.xml')
    for a in s.actuators:
        a.gainprm[0], a.biastype, a.ctrllimited = 60, mujoco.mjtBias.mjBIAS_AFFINE, False
        a.biasprm[1], a.biasprm[2] = -60, -2
    if mesh:
        for g_ in s.geoms:
            if g_.type == GT.mjGEOM_MESH:
                g_.contype = g_.conaffinity = 1
            elif g_.type != GT.mjGEOM_PLANE and g_.name not in ('FL', 'FR', 'RL', 'RR'):
                g_.contype = g_.conaffinity = 0
    m = s.compile()
    d = mujoco.MjData(m)
    mujoco.mj_resetDataKeyframe(m, d, 0)
    d.ctrl[:] = m.key_qpos[0][7:]
    for _ in range(1500):
        mujoco.mj_step(m, d)
    return m, d


def bowl():
    """the 70 objects of the opener picture"""
    from C2_part1_scenes import bowl_spec

    m = bowl_spec().compile()
    d = mujoco.MjData(m)
    for _ in range(1656):
        mujoco.mj_step(m, d)
    return m, d


def speed(m, d, n):
    st = np.zeros((1, mujoco.mj_stateSize(m, mujoco.mjtState.mjSTATE_FULLPHYSICS)))
    mujoco.mj_getState(m, d, st[0], mujoco.mjtState.mjSTATE_FULLPHYSICS)
    u = np.tile(d.ctrl, (1, n, 1)) if m.nu else None
    out = []
    for _ in range(9):
        t = time.perf_counter()
        rollout.rollout(m, d, st, u, nstep=n)
        out.append(n / (time.perf_counter() - t))
    return np.median(out)


def budget(m, d, n):
    mujoco.set_mjcb_time(time.perf_counter)
    A = []
    for _ in range(9):
        d.timer.duration[:] = 0
        for _ in range(n):
            mujoco.mj_step(m, d)
        T = {mujoco.mjtTimer(i).name[8:]: float(d.timer.duration[i]) for i in range(mujoco.mjtTimer.mjNTIMER)}
        A.append({k: 100 * v / T['STEP'] for k, v in T.items()})
    mujoco.set_mjcb_time(None)
    t = {k: float(np.median([a[k] for a in A])) for k in A[0]}
    out = {
        'finding contacts': t['POS_COLLISION'],
        'forces of contacts': t['CONSTRAINT'] + t['POS_MAKE'] + t['POS_PROJECT'],
        'places and masses': t['POS_KINEMATICS'] + t['POS_INERTIA'],
        'speeds and motors': t['VELOCITY'] + t['ACTUATION'],
        'the step': t['ADVANCE'],
    }
    out['rest'] = 100 - sum(out.values())
    return {k: round(v, 1) for k, v in out.items()}


if do('time'):
    print('\nTIME on', platform.machine(), 'MuJoCo', mujoco.__version__)
    m, d = dog()
    print('  dog: nq', m.nq, 'nv', m.nv, 'sum', m.nq + m.nv, 'triangles', m.nmeshface, 'collision shapes', int(((m.geom_contype | m.geom_conaffinity) > 0).sum()) - 1, '+ floor, stands at', r(d.qpos[2]), 'contacts', d.ncon)
    a = speed(m, d, 30000)
    print('  steps/s', round(a), ' times real time', round(a * m.opt.timestep), ' one hour takes', r(1.8e6 / a, 1), 's')
    J['dog'] = budget(m, d, 5000)
    print('  share of the time', J['dog'])
    m, d = dog(True)
    floor = [g_ for g_ in range(m.ngeom) if m.geom_type[g_] == GT.mjGEOM_PLANE]
    placed = [int(m.mesh_facenum[m.geom_dataid[g_]]) for g_ in range(m.ngeom) if m.geom_type[g_] == GT.mjGEOM_MESH]
    print('  dog with meshes: steps/s', round(speed(m, d, 5000)), 'contacts', d.ncon, 'of them with the floor', sum(c.geom1 in floor or c.geom2 in floor for c in d.contact[: d.ncon]), 'stands at', r(d.qpos[2]))
    print('  triangles: ', m.nmeshface, 'stored,', sum(placed), 'drawn in', len(placed), 'places (the four legs use the same shapes)')
    m, d = bowl()
    print('  bowl: numbers of the state', m.nq + m.nv, 'contacts', d.ncon, 'steps/s', round(speed(m, d, 600)))
    g_ = [q for q in range(m.ngeom) if m.geom_bodyid[q] > 0]
    H_ = np.array([abs(d.geom_xmat[q].reshape(3, 3)) @ m.geom_aabb[q][3:] for q in g_])
    C_ = d.geom_xpos[g_]
    print('  bowl: pairs of objects', len(g_) * (len(g_) - 1) // 2, ' frames overlap', sum(bool((abs(C_[a] - C_[b]) < H_[a] + H_[b]).all()) for a in range(len(g_)) for b in range(a)))
    J['bowl'] = budget(m, d, 200)
    print('  share of the time', J['bowl'])
    m, d = dog()
    R = mujoco.Renderer(m, 480, 640)
    [(R.update_scene(d), R.render()) for _ in range(20)]
    t = time.perf_counter()
    [(R.update_scene(d), R.render()) for _ in range(200)]
    print('  one picture 640 x 480 (drawn and copied back):', r((time.perf_counter() - t) / 200 * 1000, 1), 'ms')
    n = 4096 * 24 * 1500
    print('  Rudin et al.: 4096 x 24 x 1500 =', n, 'steps of 0.02 s =', n * 0.02 / 86400, 'days')


# ─────────────── C2.4 mass, inertia, tests
if do('inertia'):
    a = math.radians(12)
    print('\nROLLERS 1.5 m, 12 degrees: solid', r(math.sqrt(2 * 1.5 * 1.5 / (G * math.sin(a))), 2), 's; hollow (k = 0.95)', r(math.sqrt(2 * 1.5 * 1.95 / (G * math.sin(a))), 2), 's')
    box = lambda m, x, y, z: (m / 12 * (y * y + z * z), m / 12 * (x * x + z * z), m / 12 * (x * x + y * y))
    I = box(2.5, 0.34, 0.24, 0.07)
    print('  body of the cart 2.5 kg, 0.34 x 0.24 x 0.07:', [r(q, 4) for q in I], ' 1 / Iz =', r(1 / I[2], 1), ' box of 2.5 kg with Iz = 1: factor', r(math.sqrt(1 / I[2]), 2), '->', r(0.34 * math.sqrt(1 / I[2]), 2), 'x', r(0.24 * math.sqrt(1 / I[2]), 2), 'm')
    print('  triangle rule: Ix + Iy =', r(I[0] + I[1], 4), '>= Iz', r(I[2], 4), ' sizes back from the inertia:', [r(math.sqrt(6 / 2.5 * (sum(I) - 2 * q)), 2) for q in I])
    # battery of 1.2 kg placed 0.10 m from the centre: parallel axis
    print('  battery 1.2 kg, 0.12 x 0.09 x 0.04, 0.10 m away: own Iz', r(box(1.2, 0.12, 0.09, 0.04)[2], 5), 'plus m d^2', r(1.2 * 0.01, 4))
    print('  drive 1 m: 6 rad/s x 0.055 m =', r(6 * 0.055, 2), 'm/s, time', r(1 / 0.33, 2), 's')

json.dump(J, open(JF, 'w'), default=float, indent=0)
