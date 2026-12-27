"""Every number of the deck B4 and of its chapter, computed again.   .venv/bin/python B4/B4_numbers.py [block ...]
Results of the simulated robot are not here: B4_webots_experiments.py and B4_webots_checks.py measure them.
Also writes the data of the charts: B4/B4_chart_data.json"""

import json
import math
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
G = 9.81
which = sys.argv[1:]
OUT = {}


def do(name):
    if which and name not in which:
        return False
    print('\n==', name)
    return True


# the robot and the door of the exercise "Through the door"
M, AXLE, Z, L, REACH, COMFORT, FOLLOW = 40.0, 0.20, 1.0, 0.45, 0.86, 0.60, 4.0
HINGE, R, BAR, LANE, START = 0.45, 0.80, 0.06, -0.06, -0.66


def bar(a):
    return np.array([R * math.sin(a) - BAR * math.cos(a), HINGE - R * math.cos(a) - BAR * math.sin(a)])


if do('circle'):
    e = bar(math.pi / 2) - bar(0)
    print(f'way of the handle for 90 degrees: {R * math.pi / 2:.2f} m, {e[0]:.2f} m deeper and {e[1]:.2f} m to the side')
    for a in (16, 60):
        q = math.radians(a)
        print(f'at {a} degrees: the bar is {100 * (bar(q) - bar(0))[0]:.0f} cm further ahead, {100 * (R * math.cos(q) + BAR * math.sin(q)) / math.hypot(R, BAR):.0f}% of its speed point forwards')
    for a in (0, 90):
        q = bar(math.radians(a))
        print(f'wheels keep the bar 60 cm ahead: at {a} degrees it is {100 * math.hypot(0.60, q[1] - LANE):.0f} cm from the shoulder')
    s = np.array([START, LANE])
    for name, reach in (('0.86 m (limit of the program)', 0.86), ('0.90 m (both links in one line)', 0.90)):
        a = next(k for k in np.radians(np.arange(0, 91, 0.1)) if np.linalg.norm(bar(k) - s) > reach)
        print(f'arm alone, shoulder at {START}: reach {name} ends at {math.degrees(a):.0f} degrees')
    for a in (15, 30, 45, 90):
        p = bar(math.radians(a)) - bar(0)
        print(f'{a:3d} degrees: handle moves {100 * p[0]:5.1f} cm forwards and {100 * p[1]:5.1f} cm to the left')
    print(f'work against the closer for 90 degrees: 30 N: {30 * R * math.pi / 2:.0f} J, 90 N: {90 * R * math.pi / 2:.0f} J')
    print(f'interior door, 5 lbf = 22.2 N; 22.2 N is the weight of {22.2 / G:.1f} kg')
    for f in (30, 60, 90):
        print(f'{f} N is the weight of {f / G:.1f} kg')

if do('comfort'):
    q = np.radians(np.arange(0, 181, 1))
    w, d = L * L * np.sin(q), 2 * L * np.cos(q / 2)
    k = int(np.argmax(w))
    print(f'manipulability is largest at an elbow of {math.degrees(q[k]):.0f} degrees: the hand is {d[k]:.2f} m from the shoulder')
    for x in (0.40, 0.60, 0.64, 0.80, 0.86, 0.90):
        qq = 2 * math.acos(min(1, x / (2 * L)))
        J = np.array([[-L * math.sin(qq / 2) + L * math.sin(-qq / 2) * -1 * 0, 0], [0, 0]])
        print(f'hand at {x:.2f} m: elbow {math.degrees(qq):.0f} degrees, manipulability {L * L * math.sin(qq) / (L * L) * 100:.0f}% of the largest')
    OUT['comfort'] = {'x': [round(float(v), 3) for v in d[::-1]], 'w': [round(float(v), 3) for v in (w / (L * L))[::-1]]}
    for reach in (0.55, 0.60, 0.66):
        print(f'hand {100 * reach:.0f} cm in front of the shoulder: wheels {FOLLOW * (reach - COMFORT):+.2f} m/s')
    # how quickly the rule removes an error of 6 cm while the hand stands still: the formula alone, and with the limits of the program
    for name, most, gain in (('rule alone', 1e9, 1e9), ('with at most 0.5 m/s and 0.6 m/s^2', 0.5, 0.6)):
        e, v, dt = 0.06, 0.0, 0.004
        for i in range(1, int(1 / dt) + 1):
            want = max(-most, min(most, FOLLOW * e))
            v += max(-gain * dt, min(gain * dt, want - v))
            e -= v * dt
            if i in (62, 125, 188, 250):
                print(f'   {name}: after {i * dt:.2f} s {100 * e / 0.06:.0f}% of the error are left')


def arm_jacobian(q1, q2):
    a, b = q1, q1 + q2
    return np.array([[-L * math.sin(a) - L * math.sin(b), -L * math.sin(b)], [L * math.cos(a) + L * math.cos(b), L * math.cos(b)]])


def inverse(dx, dy):
    """Elbow to the right (as in the exercise): q1 < 0, q2 > 0."""
    d2 = dx * dx + dy * dy
    q2 = math.acos((d2 - 2 * L * L) / (2 * L * L))
    return math.atan2(dy, dx) - math.atan2(L * math.sin(q2), L + L * math.cos(q2)), q2


if do('three answers'):
    # wish: the hand moves with 0.25 m/s straight ahead. Motors: wheels (m/s), shoulder, elbow (rad/s)
    p = bar(0) - np.array([START, LANE])
    q1, q2 = inverse(*p)
    J = np.hstack([np.array([[1.0], [0.0]]), arm_jacobian(q1, q2)])
    want = np.array([0.25, 0.0])
    print(f'hand {p.round(3)} from the shoulder, shoulder {math.degrees(q1):.0f}, elbow {math.degrees(q2):.0f} degrees')
    print('Jacobian (wheels, shoulder, elbow):\n', J.round(3))
    print('only the wheels:', [0.25, 0, 0], '->', (J @ [0.25, 0, 0]).round(3))
    a = np.linalg.solve(J[:, 1:], want)
    print('only the arm: shoulder %.2f, elbow %.2f rad/s = %.0f and %.0f degrees/s' % (*a, *np.degrees(a)), '->', (J[:, 1:] @ a).round(3))
    half = np.array([0.125, *(a / 2)])
    print('half and half: wheels 0.125 m/s, shoulder %.0f, elbow %.0f degrees/s ->' % tuple(np.degrees(half[1:])), (J @ half).round(3))
    for name, W in (('wheels cheap (weight 1)', 1.0), ('wheels expensive (weight 25)', 25.0)):
        Wi = np.diag([1 / W, 1, 1])
        x = Wi @ J.T @ np.linalg.solve(J @ Wi @ J.T, want)
        print(f'smallest effort, {name}: wheels {x[0]:.3f} m/s, shoulder {math.degrees(x[1]):.0f}, elbow {math.degrees(x[2]):.0f} degrees/s, hand {(J @ x).round(3)}')
    # one direction that does not move the hand
    n = np.linalg.svd(J)[2][-1]
    n = n / n[0] * -0.10
    print('hand stays, wheels -0.10 m/s: shoulder %.0f, elbow %.0f degrees/s' % tuple(np.degrees(n[1:])), 'hand', (J @ n).round(6))

if do('balance'):
    W = M * G
    print(f'weight {W:.0f} N')
    for name, b in (('hand folded, upright', 0.2109), ('hand on the handle, upright', 0.2129), ('... leans 5 cm', 0.2361), ('... leans 10 cm', 0.2593), ('... leans 15 cm', 0.2826), ('pull, upright', 0.1871), ('pull, leans 15 cm', 0.2569)):
        print(f'{name:30s} centre {100 * b:.1f} cm from the edge: tips at {W * b / Z:.0f} N')
    print(f'middle of the robot (20 cm): {W * 0.20 / Z:.1f} N, with a reserve of 10%: {0.9 * W * 0.20 / Z:.0f} N')
    print(f'leaning by 15 cm moves the centre by {100 * (0.2826 - 0.2129):.1f} cm; 18.8 of 40 kg move: {15 * 18.8 / 40:.1f} cm')
    print(f'1 N at 1 m moves the centre of pressure by {1000 * Z / W:.2f} mm; 1 cm needs {W * 0.01 / Z:.1f} N')
    print(f'41 N: {41 * Z / W * 100:.1f} cm, 77 N: {77 * Z / W * 100:.1f} cm, 98 N: {98 * Z / W * 100:.1f} cm')
    for mu in (0.05, 0.10, 0.15, 0.25, 0.8):
        print(f'grip {mu:.2f}: slides at {mu * W:.0f} N')
    print(f'simple model, slow push through the middle: tips before it slides if the grip is above b / z = {0.2129 / Z:.2f}')
    # height of the centre of mass
    parts = [(18, 0.2), (2, 0.08), (18, 0.65), (2, 1.0)]
    zc = sum(m * z for m, z in parts) / sum(m for m, _ in parts)
    print(f'speeding up with 0.6 m/s^2 moves the centre of pressure by {0.6 / G * zc * 100:.1f} cm')
    print(f'height of the centre of mass: {zc:.2f} m')
    for z in (0.6, 1.0, 1.4):
        print(f'handle at {z} m: tips at {W * 0.2129 / z:.0f} N')
    # paper and pencil: robot of 60 kg, half length 25 cm, handle 1.1 m
    print(f'paper and pencil: 60 kg, 25 cm, 1.1 m: {60 * 10 * 0.25 / 1.1:.0f} N (g = 10); with 9.81: {60 * G * 0.25 / 1.1:.0f} N; leans by 10 cm with all its mass: {60 * 10 * 0.35 / 1.1:.0f} N')
    # a load in the hand, far in front of the robot
    # the arm is stretched to 0.8 m: upper arm 1.0 kg at 1/4, forearm 0.6 kg at 3/4, hand 0.4 kg at the end
    arm = (1.0 * 0.25 + 0.6 * 0.75 + 0.4) * 0.8
    for m in (0, 2, 5, 10):
        x = (arm + m * 0.8) / (M + m)
        h = (sum(k * z for k, z in parts) + m * 1.0) / (M + m)
        print(f'load of {m} kg, 0.8 m in front of the middle: centre {100 * x:.1f} cm in front of the middle, {100 * (0.20 - x):.1f} cm left to the front wheels, may brake with {(0.20 - x) * G / h:.1f} m/s^2')

if do('person'):
    m, z, h, foot = 60.0, 1.0, 0.9, 0.25
    om = math.sqrt(G / h)
    print(f'person of {m:.0f} kg, foot {100 * foot:.0f} cm, centre of mass {h} m high: omega {om:.2f} 1/s')
    for F in (22.2, 40, 60, 80):
        print(f'pull of {F:.0f} N at {z} m: lean back by {100 * F * z / (m * G):.1f} cm')
    print(f'without leaning: at most {m * G * foot / 2 / z:.0f} N (centre of pressure at the end of the foot)')
    x0 = 60 * z / (m * G)
    x40 = 40 * z / (m * G)
    print(f'the same with a pull of 40 N: {100 * x40:.1f} cm behind the middle, {1000 * math.log(foot / 2 / x40) / om:.0f} ms until the capture point leaves the foot')
    for t in (0.0, 0.05, 0.1, 0.15, 0.2, 0.3):
        print(f'the door comes free, {t:.2f} s later: capture point {100 * x0 * math.exp(om * t):.1f} cm behind the middle of the foot (heel at {50 * foot:.1f} cm)')
    print(f'time until the capture point leaves the foot, centre of pressure held in the middle of the foot: {math.log(foot / 2 / x0) / om * 1000:.0f} ms')
    t = np.arange(0, 0.41, 0.01)
    OUT['free'] = {'t': [round(float(v), 2) for v in t], 'cm': [round(float(100 * x0 * math.exp(om * v)), 2) for v in t]}

if do('g1'):
    import mujoco
    m = mujoco.MjModel.from_xml_path(str(HERE.parent / 'models/mujoco_menagerie/unitree_g1/g1.xml'))
    d = mujoco.MjData(m)
    mujoco.mj_resetDataKeyframe(m, d, 0)
    mujoco.mj_forward(m, d)
    mass = m.body_subtreemass[0]
    feet = [i for i in range(m.ngeom) if m.geom_contype[i] and 'ankle_roll' in m.body(m.geom_bodyid[i]).name]
    pts = np.array([d.geom_xpos[i] for i in feet])
    rad = m.geom_size[feet[0]][0]
    c = d.subtree_com[0]
    print(f'model of the G1 in MuJoCo Menagerie: {mass:.1f} kg, {m.nu} motors, {m.nv} speeds, of them 6 without a motor')
    print('centre of mass', c.round(3), 'contact points', pts.round(3).tolist(), 'radius', rad)
    back, front = pts[:, 0].min(), pts[:, 0].max()
    print(f'feet side by side: contact from {back:.3f} to {front:.3f} m = {100 * (front - back):.0f} cm long; centre {100 * (c[0] - back):.1f} cm in front of the back edge, {100 * (front - c[0]):.1f} cm behind the front edge')
    for z in (0.9, 1.0):
        print(f'push at {z} m, upright: tips backwards at {mass * G * (c[0] - back) / z:.0f} N; pull: tips forwards at {mass * G * (front - c[0]) / z:.0f} N')
    # one foot 40 cm further back: the support area is the hull of both feet. How far does it reach back, straight behind the centre of mass?
    from scipy.spatial import ConvexHull
    step = pts[:, :2].copy()
    step[step[:, 1] > 0, 0] -= 0.40
    hull = step[ConvexHull(step).vertices]
    for name, y in (('weight between the feet', c[1]), ('weight moved sideways over the line of the back foot', pts[pts[:, 1] > 0, 1].mean())):
        cuts = [p[0] + (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1]) for p, q in zip(hull, np.roll(hull, -1, 0)) if min(p[1], q[1]) <= y <= max(p[1], q[1]) and p[1] != q[1]]
        print(f'one foot 40 cm further back, {name}: {100 * (c[0] - min(cuts)):.1f} cm of support behind the centre of mass, tips at {mass * G * (c[0] - min(cuts)):.0f} N')
    mm = np.zeros((m.nv, m.nv))
    mujoco.mj_fullM(m, d, mm) if mujoco.__version__ < '3.4' else None
    # inertia of the whole body about its centre of mass, about the axis to the left (y)
    I = 0.0
    for b in range(1, m.nbody):
        Rb = d.ximat[b].reshape(3, 3)
        Ib = Rb @ np.diag(m.body_inertia[b]) @ Rb.T
        r = d.xipos[b] - c
        I += Ib[1, 1] + m.body_mass[b] * (r[0] ** 2 + r[2] ** 2)
    print(f'inertia of the whole body about its centre of mass (pitch): {I:.2f} kg m^2')
    legs = sum(1 for i in range(m.nu) if any(k in m.actuator(i).name for k in ('hip', 'knee', 'ankle')))
    arms = sum(1 for i in range(m.nu) if any(k in m.actuator(i).name for k in ('shoulder', 'elbow', 'wrist')))
    print(f'motors: legs {legs}, arms {arms}, waist {m.nu - legs - arms}')

if do('wishes'):
    # one number has to be chosen: the push f. Wish A: 110 N (door). Wish B: 60 N (far from tipping). Limit: 83.5 N
    for wa, wb in ((1, 1), (3, 1), (1, 3)):
        f = (wa * 110 + wb * 60) / (wa + wb)
        print(f'weights door {wa}, balance {wb}: {f:.1f} N')
    print('limit first, then the door: 75 N (90% of 83.5 N)', 0.9 * 83.5)
    # wheels and body share one wish: hand speed 0.30 m/s = wheels + arm. The arm may move with at most 0.10 m/s, the wheels with 0.25
    print('hand 0.30 = wheels + arm, arm at most 0.10: wheels 0.20; if the wheels may only do 0.15: hand 0.25')

if do('priorities'):
    # the exercise robot, four motors: wheels, lean (m/s), shoulder, elbow (rad/s). Task 1: velocity of the hand (2 numbers). Task 2: no motion of wheels and body
    p = bar(0) - np.array([START, LANE])
    q1, q2 = inverse(*p)
    A = arm_jacobian(q1, q2)
    J1 = np.hstack([np.array([[1.0, 1.0], [0.0, 0.0]]), A])
    print('Jacobian (wheels, lean, shoulder, elbow):\n', J1.round(3))
    v1 = np.array([0.25, 0.0])
    # stretched arm: the hand is asked to go 0.25 m/s forwards, the wheels are asked to stand still, joint speeds are penalised a little
    for name, dist in (('comfortable arm', 0.60), ('arm almost stretched', 0.893)):
        a1, a2 = inverse(dist, 0.0)
        Jh = np.hstack([np.array([[1.0], [0.0]]), arm_jacobian(a1, a2)])
        J2, v2 = np.array([[1.0, 0, 0]]), np.array([0.0])
        lam = 0.05
        rows = []
        for w in (1, 10, 100, 1000):
            H = w * Jh.T @ Jh + J2.T @ J2 + lam ** 2 * np.eye(3)
            x = np.linalg.solve(H, w * Jh.T @ v1 + J2.T @ v2)
            rows.append((w, float(np.linalg.norm(Jh @ x - v1) * 1000), float(x[0]), float(np.degrees(np.abs(x[1:])).max())))
        Jp = np.linalg.pinv(Jh)
        N = np.eye(3) - Jp @ Jh
        x = Jp @ v1
        x = x + np.linalg.pinv(J2 @ N, rcond=1e-6) @ (v2 - J2 @ x)
        rows.append(('strict', float(np.linalg.norm(Jh @ x - v1) * 1000), float(x[0]), float(np.degrees(np.abs(x[1:])).max())))
        print(name, f'{dist} m')
        for r in rows:
            print(f'   weight of the hand {r[0]!s:>6s}: hand is wrong by {r[1]:6.2f} mm/s, wheels {r[2]:.3f} m/s, fastest joint {r[3]:.0f} degrees/s')

if do('qp'):
    from scipy.optimize import minimize
    # exercise robot, one cycle. x = (push f, lean s). Wishes: f = 100 N, s = 0. Limits: tipping f z <= M g (b0 + k s), 0 <= s <= 0.15, f <= 150
    b0, k = 0.2129, (0.2826 - 0.2129) / 0.15
    Wt = M * G
    for want in (60, 100, 120):
        def cost(x):
            return ((x[0] - want) / 100) ** 2 + 0.01 * (x[1] / 0.15) ** 2
        c = [{'type': 'ineq', 'fun': lambda x: 0.9 * Wt * (b0 + k * x[1]) - x[0] * Z}]
        r = minimize(cost, [0, 0], bounds=[(0, 150), (0, 0.15)], constraints=c, method='SLSQP', options={'ftol': 1e-12})
        print(f'door needs {want} N: push {r.x[0]:.1f} N, lean {100 * r.x[1]:.1f} cm, limit reached: {abs(c[0]["fun"](r.x)) < 1e-4}')
    # size of the problem for a humanoid: 29 motors + 6, two feet with 4 points and 3 forces each
    print('humanoid with 29 motors: 35 accelerations + 24 contact forces =', 35 + 24, 'unknowns, 6 equations of the floating base, 4 x 8 =', 32, 'friction limits,', 8, 'normal forces, 58 limits of the motors')

if do('momentum'):
    # G1 in the air, no gravity, everything at rest: both arms swing forwards by 90 degrees. The total momentum stays zero, so the body has to turn back
    import mujoco
    m = mujoco.MjModel.from_xml_path(str(HERE.parent / 'models/mujoco_menagerie/unitree_g1/g1.xml'))
    d = mujoco.MjData(m)
    mujoco.mj_resetDataKeyframe(m, d, 0)
    arms = [m.jnt_dofadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, f'{s}_shoulder_pitch_joint')] for s in ('left', 'right')]
    knee = [m.jnt_dofadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, f'{s}_hip_pitch_joint')] for s in ('left', 'right')]

    def momentum(v):
        d.qvel[:] = v
        mujoco.mj_fwdPosition(m, d)
        mujoco.mj_fwdVelocity(m, d)
        mujoco.mj_subtreeVel(m, d)
        return np.concatenate([d.subtree_linvel[1] * m.body_subtreemass[1], d.subtree_angmom[1]])

    def swing(dofs, total, steps=400):
        mujoco.mj_resetDataKeyframe(m, d, 0)
        c0 = None
        for _ in range(steps):
            A = np.column_stack([momentum(np.eye(m.nv)[i]) for i in range(6)])
            u = np.zeros(m.nv)
            u[dofs] = total / steps
            u[:6] = -np.linalg.solve(A, momentum(u))
            if c0 is None:
                c0 = d.subtree_com[1].copy()
            assert np.linalg.norm(momentum(u)) < 1e-9
            mujoco.mj_integratePos(m, d.qpos, u, 1.0)
        mujoco.mj_forward(m, d)
        q = d.qpos[3:7]
        pitch = math.degrees(math.asin(2 * (q[0] * q[2] - q[3] * q[1])))
        return pitch, np.linalg.norm(d.subtree_com[1] - c0)

    for name, dofs, total in (('both arms forwards by 90 degrees', arms, -math.pi / 2), ('both arms, one full turn', arms, -2 * math.pi), ('both legs forwards by 60 degrees', knee, -math.pi / 3)):
        pitch, moved = swing(dofs, total)
        print(f'{name}: the body turns by {pitch:+.1f} degrees (plus = forwards), centre of mass moves by {1000 * moved:.2f} mm')

if do('support'):
    # seen from the side, everything at rest: how far in front of the toes may the centre of mass be, if one hand presses against a frame in front of the body?
    from scipy.optimize import linprog
    for name, mass, back, front, zh, xh in (('person', 60.0, -0.125, 0.125, 1.2, 0.45), ('G1', 33.3, -0.053, 0.117, 0.9, 0.35)):
        W = mass * G
        for N in (0, 10, 20, 50, 100):
            # unknowns: x (centre of mass), foot forces at the back and front edge (Fz each, Fx total), hand: pushes with n <= N against the frame, the frame pushes back
            # frame force on the body: (-n, t), |t| <= 0.4 n. Floor: (fx, a + b), |fx| <= 0.6 (a + b)
            #      x   a   b   fx   n   t
            Aeq = [[0, 0, 0, 1, -1, 0], [0, 1, 1, 0, 0, 1], [-W, back, front, 0, zh, xh]]   # moment about (0, 0): a, b, hand (-n at height zh gives +n zh backwards turning)
            beq = [0, W, 0]
            Aub = [[0, 0, 0, 0, -0.4, 1], [0, 0, 0, 0, -0.4, -1], [0, -0.6, -0.6, 1, 0, 0], [0, -0.6, -0.6, -1, 0, 0]]
            r = linprog([-1, 0, 0, 0, 0, 0], A_ub=Aub, b_ub=[0] * 4, A_eq=Aeq, b_eq=beq, bounds=[(None, None), (0, None), (0, None), (None, None), (0, N), (None, None)])
            Aub0 = [[0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, -1]] + Aub[2:]
            r0 = linprog([-1, 0, 0, 0, 0, 0], A_ub=Aub0, b_ub=[0] * 4, A_eq=Aeq, b_eq=beq, bounds=[(None, None), (0, None), (0, None), (None, None), (0, N), (None, None)])
            print(f'{name}: hand presses with at most {N:3d} N: centre of mass up to {100 * (r.x[0] - front):.1f} cm in front of the toes (hand without friction {100 * (r0.x[0] - front):.1f} cm)')

if do('hinge'):
    # the hand feels its own way: fit a circle to the first degrees of the handle's path. Noise of the measured hand position: 1 mm
    rng = np.random.default_rng(4)

    def circle(x, y):
        k = np.linalg.lstsq(np.column_stack([x, y, np.ones_like(x)]), -(x * x + y * y), rcond=None)[0]
        return -k[0] / 2, -k[1] / 2, math.sqrt(max(k[0] ** 2 / 4 + k[1] ** 2 / 4 - k[2], 0))
    # line or circle? The error that remains after fitting a line, in units of the noise of the hand. Over 1.5: a hinge. Under 1.25 after 40 cm: a slide
    own = np.random.default_rng(7)
    for noise in (0.001, 0.003):
        for way in (0.2, 0.3, 0.4):
            text = []
            for radius in (0.6, 0.8, 1.2, None):
                k = []
                for _ in range(1000):
                    q = np.linspace(0, way, 60)
                    x, y = (q, 0 * q) if radius is None else (radius * np.sin(q / radius), radius * np.cos(q / radius))
                    a = np.column_stack([x, y]) + own.normal(0, noise, (60, 2))
                    k.append(np.linalg.svd(a - a.mean(0), compute_uv=False)[1] / math.sqrt(60) / noise)
                k = np.array(k)
                name = 'sliding door' if radius is None else f'radius {100 * radius:.0f} cm'
                text.append(f'{name} {np.median(k):.2f} (over 1.5: {100 * np.mean(k > 1.5):.0f}%, under 1.25: {100 * np.mean(k < 1.25):.0f}%)')
            print(f'noise {1000 * noise:.0f} mm, way {100 * way:.0f} cm, error of the line / noise:', '; '.join(text))
    line = [circle(np.linspace(0, 0.2, 60) + rng.normal(0, 0.001, 60), rng.normal(0, 0.001, 60))[2] for _ in range(2000)]
    print(f'sliding door, 20 cm of straight motion, noise 1 mm: the circle fit gives a radius of {100 * np.median(line):.0f} cm (median)')
    for noise in (0.001, 0.003):
        for upto in (5, 10, 20, 30):
            rad, off = [], []
            for _ in range(2000):
                a = np.radians(np.linspace(0, upto, 60))
                x = R * np.sin(a) + rng.normal(0, noise, a.size)
                y = -R * np.cos(a) + rng.normal(0, noise, a.size)
                a0, b0, r0 = circle(x, y)
                rad.append(r0)
                off.append(math.hypot(a0, b0))
            rad = np.array(rad)
            print(f'noise {1000 * noise:.0f} mm, door opened {upto:2d} degrees: radius {100 * np.median(rad):.0f} cm, 90% between {100 * np.quantile(rad, 0.05):.0f} and {100 * np.quantile(rad, 0.95):.0f} cm; hinge wrong by less than {100 * np.quantile(off, 0.9):.1f} cm in 90% of the tries')

if do('chain'):
    print('door study: 38 of 40 = %.0f%%' % (100 * 38 / 40))
    from scipy.stats import beta
    for k, n in ((38, 40), (20, 20), (18, 20), (11, 11), (12, 12), (32, 32), (10, 10), (9, 10)):
        lo = 0 if k == 0 else beta.ppf(0.025, k, n - k + 1)
        hi = 1 if k == n else beta.ppf(0.975, k + 1, n - k)
        print(f'{k} of {n}: 95% interval from {100 * lo:.0f}% to {100 * hi:.0f}%')
    print('0.95 for one door, five doors in a row:', round(0.95 ** 5, 2), '; 0.83:', round(0.83 ** 5, 2))

if do('example'):
    I = 30 * 0.9 ** 2 / 3
    print(f'door leaf of 30 kg, 0.90 m wide: inertia about the hinge {I:.1f} kg m^2; at the handle it feels like {I / 0.64:.1f} kg')
    runs = json.load(open(HERE / 'B4_webots_results.json'))
    for closer, job in ((30, '2 both'), (60, '4 closer 60'), (90, '5 closer 90 lean')):
        p = [r['push'] for r in runs if r['job'] == job and r['try'] > 0]
        print(f'{job}: largest push minus closer, average of {len(p)} tries: {np.mean(p) - closer:+.0f} N')
    F = 70 + 17
    b = F / 0.9 / (40 * 9.81)
    print(f'closer 70 N: expected push {F} N; upright limit 84 N; with a reserve of 10% the centre must be {100 * b:.1f} cm from the back wheels: lean {100 * (b - 0.213) / 0.465:.1f} cm')
    m = json.load(open(HERE / 'B4_webots_maps.json'))
    for lean in ('0.0', '0.05', '0.1', '0.15'):
        e = [r['end'] for r in m if r['job'].split()[0] == 'lean' and float(r['job'].split()[1]) == float(lean) and r['job'].split()[2] == '70']
        print('map, closer 70 N, lean', lean, ':', sum(k == 'through' for k in e), 'of', len(e), 'through')

if OUT and not which:
    (HERE / 'B4_chart_data.json').write_text(json.dumps(OUT))
