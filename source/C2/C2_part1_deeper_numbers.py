"""Numbers and chart data of "Go deeper", C2.G1 to C2.G10. Run all, or one block:  .venv/bin/python C2/C2_part1_deeper_numbers.py g1 g4"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math, time
import numpy as np
import mujoco

JF = ROOT + '/C2/C2_part1_chart_data.json'
J = json.load(open(JF)) if os.path.exists(JF) else {}
do = lambda n: __name__ == '__main__' and (len(sys.argv) < 2 or n in sys.argv[1:])
G = 9.81
r = lambda v, n=3: round(float(v), n)
xml = mujoco.MjModel.from_xml_string

# ═══════════════ G1 integration and stability
if do('g1'):
    print('\nG1')

    # (a) largest stable step of the semi-implicit method, m = 1, damping computed from the old speed
    def grows(hw, zeta):
        A = np.array([[1 - hw * hw, hw * (1 - 2 * zeta * hw)], [-hw, 1 - 2 * zeta * hw]])  # x and v / omega
        return max(abs(np.linalg.eigvals(A))) > 1 + 1e-9

    J['limit'] = {'zeta': [], 'num': [], 'formula': []}
    for z in np.arange(0, 1.51, 0.1):
        lo, hi = 0.0, 3.0
        for _ in range(50):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if grows(mid, z) else (mid, hi)
        J['limit']['zeta'].append(r(z, 1))
        J['limit']['num'].append(r(lo))
        J['limit']['formula'].append(r(2 * (math.sqrt(z * z + 1) - z)))
    print('  largest h*omega, by eigenvalues', J['limit']['num'][::5], 'formula 2(sqrt(1+z^2)-z)', J['limit']['formula'][::5], 'zeta', J['limit']['zeta'][::5])
    w = math.sqrt(3e5)
    print('  K = 300000, m = 1: omega', r(w, 1), ' limit without damping', r(2000 / w, 2), 'ms, critically damped', r(1000 * 0.828427 / w, 2), 'ms')

    # (b) three methods on the spring, K = 300000, m = 1, step 4 ms: factor of the energy per step
    h = 0.004
    print('  4 ms: h*omega =', r(h * w, 2), ' explicit: energy x', r(1 + (h * w) ** 2, 2), 'per step; implicit Euler: x', r(1 / (1 + (h * w) ** 2), 2))
    for dt in (0.0005,):
        print('  0.5 ms: implicit Euler keeps', r(1 / (1 + (dt * w) ** 2), 3), 'of the energy per step')

    # (c) one bounce of the ball (K = 20000, no damping): error of the height 0.30 s after the first touch
    def bounce(meth, dt, K=2e4, T=0.75):
        f = lambda z: -G + (K * -z if z < 0 else 0)
        z, v = 1.0, 0.0
        for _ in range(int(round(T / dt))):
            if meth == 'semi':
                v += dt * f(z)
                z += dt * v
            else:
                k1 = v, f(z)
                k2 = v + dt / 2 * k1[1], f(z + dt / 2 * k1[0])
                k3 = v + dt / 2 * k2[1], f(z + dt / 2 * k2[0])
                k4 = v + dt * k3[1], f(z + dt * k3[0])
                z += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
                v += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        return z

    ref = bounce('rk4', 1e-6)
    print('  height at 0.75 s, reference', r(ref, 5))
    for dt in (0.005, 0.0025, 0.00125, 0.000625, 0.0003125):
        print('   ', dt, 'error mm semi', r(1000 * abs(bounce('semi', dt) - ref), 4), 'rk4', r(1000 * abs(bounce('rk4', dt) - ref), 4))

    # (d) MuJoCo: joint with strong damping, five integrators, largest step that stays finite
    def joint(integ, dt, kd=2.0, kp=0.0):
        m = xml(f'<mujoco><option timestep="{dt}" integrator="{integ}" gravity="0 0 -9.81"/><worldbody><body pos="0 0 1"><joint name="j" type="hinge" axis="0 1 0"/><geom type="capsule" size=".01" fromto="0 0 0 .2 0 0" mass=".1"/></body></worldbody><actuator><position joint="j" kp="{kp}" kv="{kd}"/></actuator></mujoco>')
        d = mujoco.MjData(m)
        for _ in range(int(2 / dt)):
            mujoco.mj_step(m, d)
            if not np.isfinite(d.qpos).all() or abs(d.qvel[0]) > 1e4:
                return False
        return bool(abs(d.qvel[0]) < 50)

    I = 0.1 * 0.2**2 / 3
    print('  link inertia of a thin rod', r(I, 5), 'kg m2, servo kv 2: explicit limit about 2 I / kv =', r(2000 * I / 2, 2), 'ms; the capsule of the test has a little more inertia')
    for integ in ('Euler', 'RK4', 'implicit', 'implicitfast', 'discrete'):
        try:
            ok = [dt for dt in (0.0005, 0.001, 0.0012, 0.0013, 0.00138, 0.0014, 0.0015, 0.0017, 0.0019, 0.002, 0.005, 0.01, 0.02, 0.05) if joint(integ, dt)]
            print('   ', integ, 'stable at', [1000 * q for q in ok], 'ms')
        except Exception as e:
            print('   ', integ, 'error', str(e)[:80])

# ═══════════════ G2 contact models
if do('g2'):
    print('\nG2')
    K, D, m = 2e4, 48.0, 1.0
    w = math.sqrt(K / m)
    z = D / (2 * math.sqrt(K * m))
    e = math.exp(-math.pi * z / math.sqrt(1 - z * z))
    T = math.pi / (w * math.sqrt(1 - z * z))
    print('  K 20000, D 48: omega', r(w, 1), 'zeta', r(z), 'bounce factor e', r(e), 'e^2', r(e * e), 'contact time', r(1000 * T, 1), 'ms =', r(T / 0.004, 1), 'steps of 4 ms')

    # force over depth during one impact with 4.43 m/s, linear damper and Hunt-Crossley, tiny steps
    v0 = math.sqrt(2 * G)

    def impact(kind, par):
        x, v, h, X, F = 0.0, v0, 1e-6, [], []
        while True:
            f = K * x + D * v if kind == 'linear' else K * x * (1 + 1.5 * par * v)
            X.append(1000 * x)
            F.append(f)
            v -= h * f / m
            x += h * v
            if x < 0:
                return np.array(X), np.array(F), -v / v0

    XL, FL, eL = impact('linear', 0)
    lo, hi = 0.0, 1.0
    for _ in range(30):
        a = (lo + hi) / 2
        if impact('hc', a)[2] > eL:
            lo = a
        else:
            hi = a
    XH, FH, eH = impact('hc', a)
    print('  linear: force at the first touch', r(FL[0], 0), 'N, at the end', r(FL[-1], 0), 'N, largest', r(FL.max(), 0), 'deepest', r(XL.max(), 1), 'mm, e', r(eL))
    print('  Hunt-Crossley with alpha', r(a), 's/m: start', r(FH[0], 1), 'end', r(FH[-1], 1), 'largest', r(FH.max(), 0), 'deepest', r(XH.max(), 1), 'mm, e', r(eH))
    pick = lambda A: [r(q, 2) for q in A[np.linspace(0, len(A) - 1, 60).astype(int)]]
    J['loop'] = dict(xl=pick(XL), fl=pick(FL), xh=pick(XH), fh=pick(FH))
    print('  hard contact: impulse of the ball', r(v0, 2), 'N s; as a force over one step of 4 ms', r(v0 / 0.004, 0), 'N')

    # MuJoCo: how deep does a ball at rest sink in, default settings
    for mass in (1, 10, 100):
        for sr in ('0.02 1', '0.004 1'):
            mm = xml(f'<mujoco><option timestep=".002"/><worldbody><geom type="plane" size="2 2 .1" solref="{sr}"/><body pos="0 0 .1"><freejoint/><geom type="sphere" size=".1" mass="{mass}" solref="{sr}"/></body></worldbody></mujoco>')
            d = mujoco.MjData(mm)
            for _ in range(2000):
                mujoco.mj_step(mm, d)
            print('  MuJoCo ball', mass, 'kg, solref', sr, ': sinks in by', r(1000 * (0.1 - d.qpos[2]), 4), 'mm')

    # creep on a slope below the friction angle
    def creep(cone, imp, noslip=0, ang=15, mu=0.6, T=10.0):
        a = math.radians(ang)
        mm = xml(f'<mujoco><option timestep=".002" cone="{cone}" impratio="{imp}" noslip_iterations="{noslip}" gravity="{G*math.sin(a)} 0 {-G*math.cos(a)}"/><worldbody><geom type="plane" size="5 5 .1" friction="{mu} 0 0"/><body pos="0 0 .05"><freejoint/><geom type="box" size=".1 .1 .05" mass="1" friction="{mu} 0 0"/></body></worldbody></mujoco>')
        d = mujoco.MjData(mm)
        for _ in range(500):
            mujoco.mj_step(mm, d)
        x = d.qpos[0]
        for _ in range(int(T / 0.002)):
            mujoco.mj_step(mm, d)
        return 1000 * (d.qpos[0] - x) / T

    for c, i, n in (('pyramidal', 1, 0), ('elliptic', 1, 0), ('elliptic', 10, 0), ('elliptic', 100, 0), ('elliptic', 1, 3)):
        print(f'  creep on a slope of 15 degrees, mu 0.6 (holds up to 31): cone {c}, impratio {i}, noslip {n}: {creep(c, i, n):.4f} mm/s')

# ═══════════════ G3 cones and solvers
if do('g3'):
    print('\nG3')

    def slide(cone, ang, mu=0.3, v=2.0):
        mm = xml(f'<mujoco><option timestep=".002" cone="{cone}"/><worldbody><geom type="plane" size="5 5 .1" friction="{mu} 0 0"/><body pos="0 0 .05"><freejoint/><geom type="cylinder" size=".1 .05" mass="1" friction="{mu} 0 0"/></body></worldbody></mujoco>')
        d = mujoco.MjData(mm)
        for _ in range(100):
            mujoco.mj_step(mm, d)
        p = d.qpos[:2].copy()
        d.qvel[:2] = v * math.cos(ang), v * math.sin(ang)
        way = 0.0
        for _ in range(1000):
            q = d.qpos[:2].copy()
            mujoco.mj_step(mm, d)
            way += float(np.linalg.norm(d.qpos[:2] - q))       # the way is a curve, if the friction turns the object
        x, y = d.qpos[:2] - p
        return r(way, 4), r(math.hypot(x, y), 4), r(math.degrees(math.atan2(y, x)), 1)

    print('  braking distance 2 m/s, mu 0.3, formula', r(4 / (0.6 * G)), ' measured: (length of the way, distance from the start, direction seen from the start)')
    for c in ('pyramidal', 'elliptic'):
        print('   ', c, {a: slide(c, math.radians(a)) for a in (0, 22.5, 45, 67.5, 90)})
    print('    formula with mu / sqrt 2 along the diagonal', r(4 / (0.6 / math.sqrt(2) * G)))

    def tower(solver, it, n=10, top=1.0, dt=0.002, T=2.0, tol=0):
        b = ''.join(f'<body pos="0 0 {0.05 + 0.1 * i}"><freejoint/><geom type="box" size=".1 .1 .05" mass="{top if i == n - 1 else 1}"/></body>' for i in range(n))
        mm = xml(f'<mujoco><option timestep="{dt}" solver="{solver}" iterations="{it}" tolerance="{tol}"/><worldbody><geom type="plane" size="2 2 .1"/>{b}</worldbody></mujoco>')
        d = mujoco.MjData(mm)
        t = time.perf_counter()
        for _ in range(int(T / dt)):
            mujoco.mj_step(mm, d)
        t = (time.perf_counter() - t) / (T / dt) * 1e6
        mujoco.mj_resetData(mm, d)                             # a second run, only to measure the depth of the contacts
        deep = 0.0
        for _ in range(int(T / dt)):
            mujoco.mj_step(mm, d)
            deep = max([deep] + [-1000 * c.dist for c in d.contact[: d.ncon]])
        return deep, 1000 * (0.05 + 0.1 * (n - 1) - d.qpos[7 * (n - 1) + 2]), t, d.solver_niter[0]

    ref = tower('Newton', 100)
    print('  tower of 10 boxes, 1 kg each: Newton: deepest overlap', r(ref[0], 3), 'mm, top lower by', r(ref[1], 2), 'mm,', r(ref[2], 1), 'us per step')
    J['pgs'] = {}
    for it in (1, 3, 10, 30, 100, 300):
        g_ = tower('PGS', it)
        J['pgs'][it] = g_[1]
        print('    PGS', it, 'sweeps: deepest', r(g_[0], 3), 'mm, top lower by', r(g_[1], 2), 'mm,', r(g_[2], 1), 'us per step')
    for top in (1, 10, 100):
        print('  heavy box on top', top, 'kg: Newton', [r(q, 2) for q in tower('Newton', 100, top=top)[:3]], 'PGS 10', [r(q, 2) for q in tower('PGS', 10, top=top)[:3]], 'PGS 100', [r(q, 2) for q in tower('PGS', 100, top=top)[:3]])


# ═══════════════ G4 finding collisions
def cup_xml(pieces):
    """a cup for a ball: one mesh (used as its convex hull) or a floor and 16 flat walls"""
    R, H_, n = 0.05, 0.10, 16
    if pieces:
        body = f'<geom type="cylinder" size="{R} .004" pos="0 0 .004"/>' + ''.join(
            f'<geom type="box" size=".003 {R*math.tan(math.pi/n)+.001} {H_/2}" pos="{R*math.cos(2*math.pi*k/n)} {R*math.sin(2*math.pi*k/n)} {H_/2}" euler="0 0 {360*k/n}"/>' for k in range(n))
        asset = ''
    else:
        v = [(q * math.cos(2 * math.pi * k / n), q * math.sin(2 * math.pi * k / n), z) for q, z in ((R + 0.003, 0), (R + 0.003, H_), (R - 0.003, H_), (R - 0.003, 0.008)) for k in range(n)]
        f = []
        for ring in range(3):
            for k in range(n):
                a, b = ring * n + k, ring * n + (k + 1) % n
                f += [(a, b, b + n), (a, b + n, a + n)]
        f += [(0, k + 1, k) for k in range(1, n - 1)] + [(3 * n, 3 * n + k, 3 * n + k + 1) for k in range(1, n - 1)]
        asset = '<asset><mesh name="cup" inertia="shell" vertex="%s" face="%s"/></asset>' % (' '.join(f'{q:.5f}' for p in v for q in p), ' '.join(str(q) for t in f for q in t))
        body = '<geom type="mesh" mesh="cup"/>'
    return f'<mujoco>{asset}<worldbody><body>{body}</body><body pos="0.004 0 .2"><freejoint/><geom type="sphere" size=".02" mass=".02"/></body></worldbody></mujoco>'


if do('g4'):
    print('\nG4')
    for p in (False, True):
        m = xml(cup_xml(p))
        d = mujoco.MjData(m)
        z = None
        for _ in range(3000):
            mujoco.mj_step(m, d)
            if d.time < 0.4:
                z = d.qpos[2]
        print('  ball above a cup,', 'floor and 16 walls' if p else 'one mesh (hull)', ': height of the ball after 0.4 s', r(z), ' after 6 s', r(d.qpos[2]), 'sideways', r(math.hypot(*d.qpos[:2])))
    # fast ball (10 cm, 1 kg, 40 m/s), thin wall (2 cm), 20 starting places. The balls that pass, in three classes:
    # never in contact / first seen when the middle was already behind the middle of the wall / seen in front of it, but the contact was too weak
    for name, sr in (('contact as hard as possible (time constant 2 steps)', None), ('default contact (time constant 20 ms)', '0.02 1')):
        for spec in (False, True):
            out = []
            for dt in (0.016, 0.004, 0.0005):
                fl = '<flag speculative="enable"/>' if spec else ''
                q = sr or f'{2 * dt} 1'
                never = behind = weak = stopped = 0
                for k in range(20):
                    m = xml(f'<mujoco><option timestep="{dt}" gravity="0 0 0">{fl}</option><worldbody><geom type="box" size=".01 1 1" solref="{q}"/><body pos="{-1.5 - 40 * dt * k / 20} 0 0"><freejoint/><geom type="sphere" size=".05" mass="1" solref="{q}"/></body></worldbody></mujoco>')
                    d = mujoco.MjData(m)
                    d.qvel[0] = 40
                    seen = None                                 # place of the middle at the first contact
                    for _ in range(int(0.12 / dt)):
                        x = d.qpos[0]
                        mujoco.mj_step(m, d)
                        if seen is None and d.ncon:
                            seen = x
                    through = d.qpos[0] > 0
                    stopped += not through
                    never += through and seen is None
                    behind += through and seen is not None and seen > 0
                    weak += through and seen is not None and seen <= 0
                out.append((never + behind + weak, f'{never} never in contact, {behind} seen behind the middle, {weak} seen in front, {stopped} stopped'))
            print('  wall passed in ... of 20 starts,', 'looking ahead' if spec else 'without', '|', name)
            for dt, q in zip((16, 4, 0.5), out):
                print(f'      step {dt} ms: {q[0]:2d}   ({q[1]})')
    # sort and sweep: 1000 boxes in a room of 10 x 10 x 3 m
    g_ = np.random.default_rng(1)
    n = 1000
    P, S = g_.uniform(0, 1, (n, 3)) * [10, 10, 3], g_.uniform(0.05, 0.15, (n, 3))
    lo, hi = P - S, P + S
    o = np.argsort(lo[:, 0])
    near = both = 0
    for a in range(n):
        i = o[a]
        for b in range(a + 1, n):
            j = o[b]
            if lo[j, 0] > hi[i, 0]:
                break
            near += 1
            both += bool((lo[j, 1:] < hi[i, 1:]).all() and (lo[i, 1:] < hi[j, 1:]).all())
    print('  1000 boxes: all pairs', n * (n - 1) // 2, ' neighbours on the sorted x axis', near, ' pairs of boxes overlap on all axes', both, ' (sides 0.10 to 0.30 m)')

# ═══════════════ G5 joint coordinates and maximal coordinates
if do('g5'):
    print('\nG5')

    def chain(n, maximal, dt=0.001, T=5.0, tc=0.02):
        """n links of 0.2 m, 0.1 kg, start level, 5 s, steps of 1 ms; hinges about y. maximal: every link is a free body, held by equations"""
        L = 0.2
        geo = f'<geom type="box" size="{L / 2} .02 .01" pos="{L / 2} 0 0" mass=".1" contype="0" conaffinity="0"/>'
        if maximal:
            b = ''.join(f'<body name="b{i}" pos="{L * i} 0 0"><freejoint/>{geo}</body>' for i in range(n))
            two = lambda i, o: ''.join(f'<connect body1="b{i}" {o} anchor="0 {y} 0" solref="{tc} 1"/>' for y in (-0.02, 0.02))
            e = '<equality>' + two(0, '') + ''.join(two(i, f'body2="b{i-1}"') for i in range(1, n)) + '</equality>'
        else:
            b, e = '', ''
            for i in range(n):
                b += f'<body pos="{L if i else 0} 0 0"><joint type="hinge" axis="0 1 0"/>{geo}'
            b += '</body>' * n
        m = xml(f'<mujoco><option timestep="{dt}"/><worldbody>{b}</worldbody>{e}</mujoco>')
        d = mujoco.MjData(m)
        times = []
        for _ in range(5):                                     # time: only the steps, the middle one of five runs
            mujoco.mj_resetData(m, d)
            t = time.perf_counter()
            for _ in range(int(T / dt)):
                mujoco.mj_step(m, d)
            times.append((time.perf_counter() - t) / (T / dt) * 1e6)
        t = float(np.median(times))
        mujoco.mj_resetData(m, d)                              # gap: distance of the two points that should coincide
        gap = []
        for _ in range(int(T / dt)):
            mujoco.mj_step(m, d)
            if maximal:
                gap.append(np.linalg.norm(d.efc_pos[: d.nefc].reshape(-1, 3), axis=1).max())
        assert not d.warning[mujoco.mjtWarning.mjWARN_BADQACC].number, (n, maximal, tc)
        return m.nv, d.nefc, 1000 * max(gap) if gap else 0.0, t

    for n in (1, 5, 20, 60):
        a, b, c = chain(n, False), chain(n, True), chain(n, True, tc=0.005)
        print(f'  chain of {n} links: joints: {a[0]} speeds, {a[3]:.1f} us per step;  separate bodies: {b[0]} speeds, {b[1]} equations, largest gap in a joint {b[2]:.2f} mm (time constant 20 ms), {c[2]:.3f} mm (5 ms), {b[3]:.1f} us per step')
    print('  dog: 13 bodies x 6 =', 13 * 6, ' minus 12 joints x 5 =', 60, '->', 78 - 60)

# ═══════════════ G6 inertia: what MuJoCo refuses
if do('g6'):
    print('\nG6')
    for I in ('0.013 0.0251 0.0361', '1 1 1', '0.01 0.01 0.05'):
        try:
            xml(f'<mujoco><worldbody><body><freejoint/><inertial pos="0 0 0" mass="2.5" diaginertia="{I}"/><geom size=".1"/></body></worldbody></mujoco>')
            q = [float(v) for v in I.split()]
            print('  ', I, 'accepted; sizes of the box with this inertia:', [r(math.sqrt(max(0, 6 / 2.5 * (sum(q) - 2 * v))), 2) for v in q])
        except Exception as e:
            print('  ', I, 'refused:', str(e).splitlines()[0])

# ═══════════════ G7 sensors
if do('g7'):
    print('\nG7 stereo depth, f = 600 px, b = 0.05 m, disparity error 0.1 px (example values):', [(z, r(1000 * z * z * 0.1 / (600 * 0.05), 1)) for z in (0.5, 1, 2, 3, 4)], 'mm')
    J['depth'] = dict(z=[r(q, 2) for q in np.arange(0.3, 4.01, 0.1)], s=[r(1000 * q * q * 0.1 / 30, 2) for q in np.arange(0.3, 4.01, 0.1)])
    N, dt = 0.01, 0.01                                         # N: angle random walk, = noise density of the data sheet / sqrt(2), see A3.G2
    print('  gyro, N = 0.01 deg/sqrt(s), data sheet', r(N * math.sqrt(2), 4), 'deg/s/sqrt(Hz): one value at 100 Hz', r(N / math.sqrt(dt), 2), 'deg/s; angle after 1 h', r(N * math.sqrt(3600), 2), 'deg; a bias of 0.01 deg/s gives', 36, 'deg')
    g_ = np.random.default_rng(0)
    A = np.cumsum(g_.normal(0, N / math.sqrt(dt), (400, 360000)) * dt, axis=1)[:, -1]
    print('  simulated: spread of the angle after 1 h', r(A.std(), 2), 'deg')
    print('  delay 0.1 s at 1 m/s:', 0.1, 'm')

# ═══════════════ G8 motors
if do('g8'):
    print('\nG8')

    def step_response(torque_limit=False, rotor=False, friction=False, delay=0.0, T=0.6, h=1e-4):
        link, reflected = 0.05, 4e-5 * 50**2                   # kg m2; rotor 4e-5 kg m2 behind a gear 1:50
        kp, kd, tmax, wmax = 100.0, 4.5, 20.0, 12.0
        q = w = 0.0
        n = int(round(delay / h))
        Q, W, out = [0.0] * (n + 1), [0.0] * (n + 1), [0.0]
        for i in range(round(T / h)):
            tau = kp * (1.0 - Q[-1 - n]) - kd * W[-1 - n]
            if torque_limit:
                top = tmax * max(0.0, 1 - w / wmax)            # torque falls with the speed
                low = -tmax * max(0.0, 1 + w / wmax)
                tau = min(max(tau, max(low, -tmax)), min(top, tmax))
            if friction:
                tau -= 1.0 * math.tanh(w / 0.05) if abs(w) > 1e-6 or abs(tau) > 1.0 else tau
            w += h * tau / (link + (reflected if rotor else 0))
            q += h * w
            Q.append(q)
            W.append(w)
            if i % 60 == 59:                                   # every 6 ms for the chart
                out.append(r(q))
        t90 = next(i for i in range(1, len(Q)) if Q[i] >= 0.9) - n
        return out, t90 * h, max(Q)

    J['motor'] = dict(t=[r(i * 0.006) for i in range(101)])
    for name, k in (
        ('ideal', {}),
        ('limit', dict(torque_limit=True)),
        ('rotor', dict(torque_limit=True, rotor=True)),
        ('all', dict(torque_limit=True, rotor=True, friction=True, delay=0.02)),
    ):
        o, t90, high = step_response(**k)
        J['motor'][name] = o
        print(f'  {name:6s} 90 percent after {1000 * t90:.1f} ms, highest {high:.3f} rad, at 0.6 s {o[-1]:.3f} rad')
    print('  reflected inertia 50^2 x 4e-5 =', 4e-5 * 2500, 'kg m2, link 0.05')

# ═══════════════ G9 measuring the gap: eight braking programs in two simulated worlds
if do('g9'):
    print('\nG9')
    g_ = np.random.default_rng(3)
    start = np.array([0.10, 0.14, 0.18, 0.22, 0.26, 0.32, 0.40, 0.50])       # brake at this distance from the wall

    def rate(mu, spread, n=2000):
        """share of runs that stop between 0 and 0.15 m before the wall, speed 1 m/s"""
        out = []
        for s in start:
            m_ = mu * np.exp(g_.normal(0, spread, n))
            rest = s + g_.normal(0, 0.02, n) - 1 / (2 * m_ * G)
            out.append(float(((rest > 0) & (rest < 0.15)).mean()))
        return np.array(out)

    def mmrv(real, sim):
        """as in equation 1 of Li et al.: the order is wrong if (sim i < sim j) differs from (real i < real j); equal values count as "not smaller"."""
        n = len(real)
        return float(np.mean([max((abs(real[i] - real[j]) if (sim[i] < sim[j]) != (real[i] < real[j]) else 0) for j in range(n)) for i in range(n)]))

    A, B, C = rate(0.8, 0.15), rate(0.25, 0.15), rate(0.6, 0.15)
    for name, S in (('sim, friction 0.80', B), ('sim, friction 0.60', C)):
        pass
    print('  "world" friction 0.60:', C.round(2), '\n  simulator 0.80:', A.round(2), 'pearson', r(np.corrcoef(A, C)[0, 1], 2), 'MMRV', r(mmrv(C, A), 2), '\n  simulator 0.25:', B.round(2), 'pearson', r(np.corrcoef(B, C)[0, 1], 2), 'MMRV', r(mmrv(C, B), 2))
    J['gap'] = dict(real=C.tolist(), good=A.tolist(), bad=B.tolist())

# ═══════════════ G10 repeating a run, small differences
if do('g10'):
    from C2_part1_scenes import bowl_spec

    print('\nG10')
    m = bowl_spec().compile()

    def run(shift, T=8.0):
        d = mujoco.MjData(m)
        d.qpos[0] += shift
        out = [d.qpos.copy()]
        for i in range(int(T / 0.004)):
            mujoco.mj_step(m, d)
            if i % 25 == 24:
                out.append(d.qpos.copy())
        return np.array(out)

    a, b, c = run(0), run(0), run(1e-9)
    pos = lambda Q: np.stack([Q[:, 7 * i : 7 * i + 3] for i in range(70)], 1)
    print('  the same run twice: largest difference', abs(a - b).max())
    dif = np.linalg.norm(pos(a) - pos(c), axis=2)
    J['chaos'] = dict(t=[r(0.1 * i, 1) for i in range(len(dif))], mean=[float(q) for q in dif.mean(1)], max=[float(q) for q in dif.max(1)])
    for t in (0, 1, 2, 3, 4, 6, 8):
        print(f'  first object moved by 1e-9 m: after {t} s mean difference {dif[10 * t].mean():.2e} m, largest {dif[10 * t].max():.2e} m')

if __name__ == '__main__':
    json.dump(J, open(JF, 'w'), default=float, indent=0)
