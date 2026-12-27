"""Every number of A2 part 2 ("Making it move"), computed again. Run:  python3 A2/A2_part2_numbers.py [region]
"region" repeats the 58,000 simulations of the map that went to lecture A6 (about ten seconds)."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import time
from math import cos, pi, sin, sqrt

import mujoco
import numpy as np
from scipy.optimize import brentq

import A2_part2_simulations as S
from A2_part2_arm import *

np.set_printoptions(precision=3, suppress=True)
head = lambda t: print(f'\n=== {t}')
at = lambda o, *ts: [round(float(o.q[round(x / 0.002)]), 1) for x in ts]

head('the arm of today')
print('weight', round(MASS * G, 2), 'N, torque horizontal', round(WEIGHT, 2), 'Nm; at 60 deg below', round(WEIGHT * cos(rad(60)), 2), 'lever', C * cos(rad(60)))
print('torque for 20 rad/s2:', round(INERTIA * 20, 2), 'total', round(INERTIA * 20 + WEIGHT, 2), 'Nm; share of 12 Nm', round((INERTIA * 20 + WEIGHT) / 12, 2))
print('largest acceleration from the horizontal, upwards', round((LIMIT - WEIGHT) / INERTIA, 1), 'rad/s2; downwards', round((LIMIT + WEIGHT) / INERTIA, 1))
a, b = run(kd=3, ki=40), S.lift(kd=3, ki=40)
print('same controller in both files, largest difference', abs(a.q - b[1]).max(), 'deg')

head('A2.4 UR5e, shoulder torque (Nm)')
m = mujoco.MjModel.from_xml_path(ROOT + '/models/mujoco_menagerie/universal_robots_ur5e/ur5e.xml')
d = mujoco.MjData(m)
links = [m.body(n).id for n in ('upper_arm_link', 'forearm_link', 'wrist_1_link', 'wrist_2_link', 'wrist_3_link')]
print('moving mass with shoulder link', m.body_mass[[m.body('shoulder_link').id] + links].sum().round(2), 'kg; beyond the shoulder joint', m.body_mass[links].sum().round(2), 'kg; limit', m.actuator_forcerange[1])
J = np.zeros((3, m.nv))
for name, q in dict(out=[180, 0, 0, -90, -90, 0], work=[180, -75, 90, -105, -90, 0], up=[180, -90, 0, -90, -90, 0]).items():
    d.qpos[:] = np.radians(q)
    d.qvel[:] = 0
    mujoco.mj_forward(m, d)
    mujoco.mj_jacSite(m, d, J, None, 0)
    alone = d.qfrc_bias.copy()
    bag = -J.T @ [0, 0, -5 * 9.81]  # the bag pulls ON the hand: torque to hold it = - J^T F_external
    com = sum(m.body_mass[i] * d.xipos[i] for i in links) / m.body_mass[links].sum()
    lever = [abs(d.xaxis[1] @ np.cross(p - d.xanchor[1], [0, 0, -1])) for p in (com, d.site_xpos[0])]  # only the distance across the joint axis counts
    print(f'{name:5s} alone {abs(alone[1]):6.2f}  with 5 kg {abs(alone[1] + bag[1]):6.2f}   lever of the centre of mass {lever[0]:.4f} m, of the hand {lever[1]:.3f} m')

head('A2.4 inertia and coupling, two-link arm 0.40/0.30 m, 2.0/1.2 kg, 0.8 kg in the hand')
arm = S.Two()
st, fo = (arm.M(rad(x))[0][0, 0] for x in (0, 150))
print(f'shoulder feels {st:.3f} stretched, {arm.M(pi / 2)[0][0, 0]:.3f} at 90 deg, {fo:.3f} folded (150 deg); ratio {st / fo:.2f}')
print('turned after 1.5 s with 1.5 Nm:', [round(deg(0.5 * 1.5 / x * 1.5**2)) for x in (st, fo)], 'deg')

def elbow_hold(A=rad(38), f=0.5):
    w = 2 * pi * f
    M, h = arm.M(0.0)  # elbow held straight
    t = np.linspace(0, 1 / f, 2001)
    return max(abs(M[1, 0] * -A * w * w * np.sin(w * t)))  # sin(0) = 0: no centrifugal part when straight
print('elbow must hold up to', round(elbow_hold(), 2), 'Nm while the shoulder swings by 38 deg every 2 s')

head('A2.4 simulator')
q, w, h = rad(50), 0.0, 0.1
for k in range(3):
    al = -9.81 * sin(q)
    w += h * al
    q += h * w
    print(f'step {k + 1}: acceleration {al:.2f} rad/s2, speed {w:.2f} rad/s, angle {q:.3f} rad = {deg(q):.1f} deg')
def pend(h, semi, T, L=1.0, q0=rad(50)):
    q, w = q0, 0.0
    E0 = 9.81 * L * (1 - cos(q))
    out = []
    for k in range(round(T / h)):
        al = -9.81 / L * sin(q)
        if semi:
            w += h * al; q += h * w
        else:
            q, w = q + h * w, w + h * al
        out.append((0.5 * L * L * w * w + 9.81 * L * (1 - cos(q))) / E0)
    return np.array(out), q
for h in (0.03, 0.002):
    e, _ = pend(h, False, 10)
    s, _ = pend(h, True, 10)
    print(f'h = {h}: energy explicit after 2, 4, 8 s', [round(100 * e[round(x / h) - 1]) for x in (2, 4, 8)], '%; semi-implicit stays between', round(100 * s.min(), 1), 'and', round(100 * s.max(), 1), '%')
e, _ = pend(0.03, False, 12); need = 2 / (1 - cos(rad(50)))
q, w, k = rad(50), 0.0, 0
while abs(q) < pi: q, w, k = q + 0.03 * w, w - 0.03 * 9.81 * sin(q), k + 1
print('energy needed for the top', round(100 * need), '% , reached after', round(0.03 * (np.argmax(e > need) + 1), 2), 's; passes the top after', round(0.03 * k, 2), 's; at 9 s', round(100 * e[299]), '%, new speed', round(100 * pend(0.03, True, 9)[0][-1]), '%')
s3, _ = pend(0.3, True, 12); print('semi-implicit with h = 0.3 s: energy between', round(100 * s3.min()), 'and', round(100 * s3.max()), '%')
print('the limit 2/omega =', round(2 / sqrt(9.81), 3), 's holds for small swings. Start at 50 deg, 12 s with h = 0.5, 0.55, 0.6 s: largest energy', [round(100 * pend(x, True, 12)[0].max()) for x in (0.5, 0.55, 0.6)], '%, angle at the end', [round(deg(pend(x, True, 12)[1])) for x in (0.5, 0.55, 0.6)], 'deg; start at 2 deg with h = 0.6 s, 600 s: largest energy', round(100 * pend(0.6, True, 600, q0=rad(2))[0].max()), '%')
t0 = time.perf_counter(); n = 200000; q = w = 0.5
for _ in range(n):
    w += -9.81 * sin(q) * 0.002; q += 0.002 * w
print('this loop in plain Python:', round(n / (time.perf_counter() - t0) / 1e6, 1), 'million steps per second on this computer')
exec(open(ROOT + '/A2/A2_part2_code_pendulum.py').read(), {})

head('A2.10 trajectories')
for D in (1.0, 0.1, 0.02, 0.25):
    print('trapezoid', D, 'm, v 0.5, a 1:', round(S.trap(D, 0.5, 1)[1], 3), 's', 'top speed', round(min(0.5, sqrt(D)), 3))
s = np.linspace(0, 1, 100001)
v = 30 * s**2 - 60 * s**3 + 30 * s**4
ac = 60 * s - 180 * s**2 + 120 * s**3
print('minimum jerk: peak speed', v.max(), 'x average, peak acceleration', round(ac.max(), 4), 'D/T^2; in the example', v.max() / 2.5, 'm/s', round(ac.max() / 6.25, 3), 'm/s2')
print('halfway', 10 / 8 - 15 / 16 + 6 / 32, ' share of the way after 10 % of the time', round(10 * 0.1**3 - 15 * 0.1**4 + 6 * 0.1**5, 4))
Tp = 2 * pi * sqrt(0.5 / 9.81)
print('hanging load 0.5 m: small swing takes', round(Tp, 2), 's')
def swing(kind, T=2.5, L=0.5, ramp=0.3):
    dt = 5e-4; th = w = 0.0; late = 0.0; x = vv = 0.0
    vmax = 1 / (T - ramp) if kind == 'trap' else 1 / T
    if kind == 'jump': w = -vmax / L
    for k in range(int(8 / dt)):
        t = k * dt
        if kind == 'jump': a = 0.0; w += (vmax / L * cos(th)) if k == round(T / dt) else 0
        elif kind == 'trap': a = vmax / ramp if t < ramp else (-vmax / ramp if T - ramp <= t < T else 0.0)
        else:
            r = min(1, t / T); a = (60 * r - 180 * r * r + 120 * r**3) / T**2
        w += dt * (-9.81 / L * sin(th) - a / L * cos(th) - 0.02 * w); th += dt * w
        if t > T: late = max(late, abs(th))
    return round(deg(late), 1)
print('swing left after the stop, 1 m in 2.5 s: jump', swing('jump'), ' ramps of 0.3 s', swing('trap'), ' minimum jerk', swing('mj'), ' in 4 s: ramps of 0.3 s', swing('trap', 4.0), ', ramps of one full swing', swing('trap', 4.0, ramp=Tp), ', of half a swing', swing('trap', 4.0, ramp=Tp / 2))
print('   the same for other times (jump, ramps 0.3 s, minimum jerk):', {T: (swing('jump', T), swing('trap', T), swing('mj', T)) for T in (1.5, 2.0, 2.5, 3.0, 3.5)})
L1, L2 = 0.4, 0.3
fk = lambda q: np.array([L1 * cos(q[0]) + L2 * cos(q[0] + q[1]), L1 * sin(q[0]) + L2 * sin(q[0] + q[1])])
def ik(x, y, el=1):
    b = el * math.acos((x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2))
    return np.array([math.atan2(y, x) - math.atan2(L2 * sin(b), L1 + L2 * cos(b)), b])
from scipy.interpolate import CubicSpline
cs = CubicSpline([0, 1, 2, 3], [0, 0.8, 0.9, 0.2], bc_type='clamped')
t = np.linspace(0, 3, 30001)
print('spline: highest', round(cs(t).max(), 3), 'at', round(t[cs(t).argmax()], 2), 's; top speed', round(abs(cs(t, 1)).max(), 2), ' stop at each point: top speed', round(0.8 * 1.875, 2), 'rad/s')

head('A2.5 P alone')
for kp in (20, 40, 50, 100):
    e = brent = 0.0
    for _ in range(100): e = WEIGHT * cos(e) / kp
    print(f'Kp {kp}: formula with the weight at the horizontal {deg(WEIGHT / kp):.1f} deg, exact {deg(e):.2f} deg, simulation {-run(kp=kp, kd=3).q[-1]:.2f}; first top {run(kp=kp).q.max():.1f}, swing after 6 s {facts(run(kp=kp))["swing"]}')
for kp in (20, 40, 100):  # the resting place is the exact one
    e = brentq(lambda e: kp * e - WEIGHT * cos(e), 0, 1)
    print(f'Kp {kp}: overshoot over the resting place {run(kp=kp).q.max() + deg(e):.1f} deg without a brake, {max(0.0, run(kp=kp, kd=3).q.max() + deg(e)):.1f} deg with Kd 3')
print('largest wish at the start', round(20 * pi / 2, 1), 'Nm, the motor gives 12')
head('A2.5 D')
for kd in (0, 1, 2, 3, 3.2, 5, 8):
    o = run(kd=kd, T=8)
    print(f'Kd {kd}: highest {o.q.max():.1f}, ends at {o.q[-1]:.2f}, within 2 deg of its own end after {measure(o.t, o.q, o.q[-1])["settled"]} s')
print('critical Kd', round(2 * sqrt(INERTIA * 20), 2), 'minus the friction of the joint 0.1')
for f in (0, 0.005, 0.01):
    o = run(kd=3, model=1.2, noise=0.05, T=6, tau_filter=f)
    q = run(kd=3, model=1.2, T=3, tau_filter=f)
    print(f'noise 0.05 deg, filter {1000 * f:.0f} ms: torque jitter {o.u[1500:].std():.2f} Nm (std), highest point {q.q.max():.1f}, calculated {3 * sqrt(2) * rad(0.05) / 0.002:.2f}')
head('A2.5 I')
for ki in (0, 10, 40, 120):
    o = run(kd=3, ki=ki)
    print('Ki', ki, facts(o), 'I term at the end', round(o.i[-1], 2))
print('Ki 40, what helps against the overshoot? top with Kd 3, 4, 5, 8:', [facts(run(kd=k, ki=40))['top'] for k in (3, 4, 5, 8)], ' weight known, Kd 3, with Ki 40, 10, 0:', [facts(run(kd=3, ki=k, model=1.2))['top'] for k in (40, 10, 0)], ' Ki 10, weight not known:', facts(run(kd=3, ki=10))['top'])
o = run(kd=3, ki=20, ki_from=1.2)
print('I switched on at 1.2 s, Ki 20:', at(o, 1.2, 1.5, 2, 3, 4, 5), 'I term', [round(float(o.i[round(x / 0.002)]), 2) for x in (1.2, 1.5, 2, 3, 4, 5)])
head('A2.5 windup')
for cl in (False, True):
    print('Ki 120', 'stops adding' if cl else 'keeps adding', facts(run(kd=3, ki=120, clamp=cl)), ' held for 1 s with Ki 40:', facts(run(kd=3, ki=40, clamp=cl, held_until=1.0, T=8)))
o = run(kd=3, ki=40, clamp=False, held_until=1.0, T=8)
j = o.q.argmax()
print(f'keeps adding, held for 1 s, Ki 40: I term at the release {o.i[500]:.1f} Nm, largest {o.i.max():.1f} Nm at {o.t[o.i.argmax()]:.2f} s, at the highest point ({o.q[j]:.0f} deg, {o.t[j]:.2f} s) {o.i[j]:.1f} Nm, smallest after that {o.i[j:].min():.2f}, at the end {o.i[-1]:.2f} Nm')
head('A2.5 four words, Kp 20 Kd 1')
o = run(kd=1)
f = o.q[-1]; way = f + 90
r = [o.t[np.argmax(o.q > -90 + x * way)] for x in (0.1, 0.9)]
settle = measure(o.t, o.q, f, band=2.5)['settled']
print(f'final {f:.2f}, rise time {r[1] - r[0]:.3f} s, highest {o.q.max():.1f} = {o.q.max() - f:.1f} above the final value = {100 * (o.q.max() - f) / way:.0f} % of the way, within 2.5 deg after {settle:.2f} s')
head('A2.5 late answers, weight known, Kp 20 Kd 3')
for ev in (1, 5, 10, 25, 30, 33, 35, 36, 38, 40):
    print(f'{2 * ev} ms', facts(run(kd=3, model=1.2, every=ev)), end=' | ')
print()
wn = sqrt(20 / INERTIA)
print('natural frequency', round(wn, 1), 'rad/s =', round(wn / 2 / pi, 2), 'Hz, one swing', round(2 * pi / wn, 2), 's')

head('A2.6 tracking 40 deg up and down')
for hz in (0.5, 1.0, 2.0):
    ref = lambda t: (rad(40) * sin(2 * pi * hz * t), rad(40) * 2 * pi * hz * cos(2 * pi * hz * t), -rad(40) * (2 * pi * hz) ** 2 * sin(2 * pi * hz * t))
    row = []
    for k in (dict(), dict(ff=True), dict(ff=True, full=True), dict(ff=True, full=True, friction=False), dict(ff=True, full=True, dt=0.001)):  # the last two: the model forgets the friction; a loop that is twice as fast
        t, q, u = S.lift(kp=20, kd=3.0, T=6, q0=0.0, ref=ref, **k)
        e = (q - np.degrees([ref(x)[0] for x in t]))[t > 2]
        row.append(f'{sqrt((e**2).mean()):.2f} (peak torque {abs(u[t > 2]).max():.1f})')
    print(hz, 'Hz, error RMS:', row)
print('wrong mass 0.9 kg:', facts(run(kd=3, model=0.9)), ' exact sag', round(deg((1.2 - 0.9) * G * C / 20), 2))
head('A2.6 cascade, inner loop r times faster')
for r in (10, 4, 3, 1, 0.3):
    z = sqrt(r) / 2
    print('r', r, 'damping ratio', round(z, 3), 'overshoot', 0 if z >= 1 else round(100 * math.exp(-pi * z / sqrt(1 - z * z)), 1), '%')

head('A2.9 two price lists')
for n, Q, R in (('gentle', (1, 10, 1, 1), 10.0), ('hurried', (100, 10, 1, 1), 0.1)):
    K = S.lqr(Q, R)
    X, U = S.cpsim(K, (0, rad(12), 0, 0), T=12)
    print(n, 'K', K, 'force', abs(U).max().round(1), 'N, travel', abs(X[:, 0]).max().round(2), 'm, within 2 cm and 1 deg after', np.where((abs(X[:, 0]) > 0.02) | (abs(X[:, 1]) > rad(1)))[0][-1] * 0.002 + 0.002, 's')
lam = float(np.linalg.eigvals(S.A).real.max())
print('unstable eigenvalue', round(lam, 3), 'doubling time', round(math.log(2) / lam, 3), 's, growth in 1 s', round(math.exp(lam)))

head('A2.G11 and A2.G12: M, C, g of the two-link arm; Newton-Euler gives the same')
tl = S.Two(g=9.81)
def parts(s, q, w):
    M, h = s.M(q[1]); sb = sin(q[1])
    Cm = np.array([[-h * sb * w[1], -h * sb * (w[0] + w[1])], [h * sb * w[0], 0.0]])
    g2 = s.g * (s.m2 / 2 + s.mh) * s.l2 * cos(q[0] + q[1])
    return M, Cm, np.array([s.g * (s.m1 / 2 + s.m2 + s.mh) * s.l1 * cos(q[0]) + g2, g2])
def rne(s, q, w, a):
    """recursive Newton-Euler in the plane: outwards speeds and accelerations, inwards forces; gravity = the base accelerates upwards"""
    x = lambda u: np.array([-u[1], u[0]])  # z x u
    acc = np.array([0.0, s.g]); th = om = al = 0.0; F = []
    for i, (l, m) in enumerate(((s.l1, s.m1), (s.l2, s.m2))):
        th += q[i]; om += w[i]; al += a[i]
        r = l * np.array([cos(th), sin(th)])
        ac = acc + al * x(r / 2) - om**2 * r / 2
        acc = acc + al * x(r) - om**2 * r
        F.append((r, m * ac, m * l * l / 12 * al))
    f = s.mh * acc; n = 0.0; tau = [0, 0]  # the load at the hand is a point
    cr = lambda u, v: u[0] * v[1] - u[1] * v[0]
    for i in (1, 0):
        r, fi, ni = F[i]
        n = n + ni + cr(r / 2, fi) + cr(r, f)
        f = f + fi
        tau[i] = n
    return np.array(tau)
q, w, a = np.array([rad(30), rad(60)]), np.array([1.5, -2.0]), np.array([3.0, 4.0])
M, Cm, g = parts(tl, q, w)
print('q = 30, 60 deg; M', M.round(3).tolist(), ' C w', (Cm @ w).round(3), ' g', g.round(2), ' h', round(tl.M(0)[1], 3), ' tau', (M @ a + Cm @ w + g).round(3), ' Newton-Euler', rne(tl, q, w, a).round(3))
I1, I2 = tl.m1 * L1**2 / 3, tl.m2 * L2**2 / 3 + tl.mh * L2**2
print('M11 = A + 2 h cos(q2), M12 = M21 = D + h cos(q2), M22 = D with A', round(I1 + I2 + (tl.m2 + tl.mh) * L1**2, 3), 'D', round(I2, 3), 'h', round(tl.M(0)[1], 3), 'eigenvalues', np.linalg.eigvalsh(M).round(3))
Md = -2 * tl.M(0)[1] * sin(q[1]) * w[1]; Md = np.array([[Md, Md / 2], [Md / 2, 0]])
print('dM/dt - 2C', (Md - 2 * Cm).round(4).tolist())
print('Newton-Euler columns give M:', np.array([rne(S.Two(), q, [0, 0], e) for e in np.eye(2)]).T.round(3).tolist())
box = lambda m, a, b, c: m / 12 * np.array([b * b + c * c, a * a + c * c, a * a + b * b])
print('inertia of a box 1.2 kg, 0.60 x 0.06 x 0.06 m about its centre', box(1.2, 0.6, 0.06, 0.06).round(5), ' about the end (+ m d^2)', round(box(1.2, 0.6, 0.06, 0.06)[2] + 1.2 * 0.09, 4))
d.qpos[:] = np.radians([180, -75, 90, -105, -90, 0]); d.qvel[:] = 0.5
mujoco.mj_forward(m, d)
full = np.zeros((m.nv, m.nv)); mujoco.mj_fullM(m, d, full)
print('UR5e, working posture: diagonal of M with rotor inertia', np.diag(full).round(2), 'rotor part in the model', m.dof_armature)
out = np.zeros(m.nv); n = 20000
for name, f in (('Newton-Euler incl. kinematics', lambda: (mujoco.mj_kinematics(m, d), mujoco.mj_comPos(m, d), mujoco.mj_comVel(m, d), mujoco.mj_rne(m, d, 1, out))),):
    t0 = time.perf_counter()
    for _ in range(n): f()
    print(name, 'for the UR5e:', round((time.perf_counter() - t0) / n * 1e6, 1), 'microseconds on this computer, called from Python')
print('rotor 3e-5 kg m2 behind a gear of 100:', 3e-5 * 100**2, 'kg m2')

head('A2.G13 explicit and semi-implicit Euler for a linear swing, limit')
om = sqrt(9.81)
print('growth of energy per second, explicit, h 0.03: factor', round((1 + (om * 0.03) ** 2) ** (1 / 0.03), 2), ' h 0.002:', round((1 + (om * 0.002) ** 2) ** (1 / 0.002), 3), ' semi-implicit stable for h <', round(2 / om, 2), 's')

head('A2.G14 polynomials, joints together, time scaling')
print('cubic: peak speed 1.5 D/T, peak acceleration 6 D/T^2; quintic 1.875 and', round(10 / sqrt(3), 3))
print('two joints 90 and 20 deg, v 120 deg/s, a 400 deg/s2:', [round(S.trap(x, 120, 400)[1], 3) for x in (90, 20)], 's')
A_, B_ = (0.62, 0.22), (-0.35, 0.40)
def move(T, load=0.8, grav=9.81):
    s2 = S.Two(g=grav, mh=load); qa, qb = ik(0.55, 0.10), ik(0.10, 0.55)
    o = []
    for t in np.linspace(0, T, 401):
        r = t / T; s_, sd, sdd = 10 * r**3 - 15 * r**4 + 6 * r**5, (30 * r**2 - 60 * r**3 + 30 * r**4) / T, (60 * r - 180 * r**2 + 120 * r**3) / T**2
        q, w, a = qa + (qb - qa) * s_, (qb - qa) * sd, (qb - qa) * sdd
        M, Cm, g = parts(s2, q, w); o.append((M @ a + Cm @ w, g))
    dyn, g = np.array([x[0] for x in o]), np.array([x[1] for x in o])
    return abs(dyn[:, 0]).max().round(2), abs(g[:, 0]).max().round(2), abs((dyn + g)[:, 0]).max().round(2)
def peak(T):
    qa, qb = ik(0.55, 0.10), ik(0.10, 0.55); o = []
    for r in np.linspace(0, 1, 4001):
        s_, sd, sdd = 10 * r**3 - 15 * r**4 + 6 * r**5, (30 * r**2 - 60 * r**3 + 30 * r**4) / T, (60 * r - 180 * r**2 + 120 * r**3) / T**2
        M, Cm, g = parts(tl, qa + (qb - qa) * s_, (qb - qa) * sd); o.append(M @ (qb - qa) * sdd + Cm @ (qb - qa) * sd + g)
    return abs(np.array(o)).max(0)
print('shortest time with 30 Nm at the shoulder', round(brentq(lambda T: peak(T)[0] - 30, 0.45, 0.6), 4), 's; largest torques at 0.51 and 0.52 s', peak(0.51).round(2), peak(0.52).round(2))
print('hand from (0.55, 0.10) to (0.10, 0.55): largest shoulder torque for motion, for weight, together; T = 1, 0.5 s:', move(1.0), move(0.5))

head('A2.G15 gains from the model')
for kp in (20, 40, 100):
    wn = sqrt(kp / INERTIA)
    print('Kp', kp, 'wn', round(wn, 1), 'rad/s; critical Kd', round(2 * sqrt(kp * INERTIA) - FRICTION, 2), '; damping ratio for Kd 3:', round((3 + FRICTION) / 2 / sqrt(kp * INERTIA), 2), ', for Kd 1:', round((1 + FRICTION) / 2 / sqrt(kp * INERTIA), 2))
print('largest Ki before the loop swings by itself (Routh), Kp 20 Kd 3:', round((3 + FRICTION) * 20 / INERTIA))
o = run(kp=51.2, kd=5.02, start=-9, model=1.2, T=2)
print('Kp 51.2, Kd 5.02 from -9 deg: largest wish', round(abs(o.wish).max(), 2), 'Nm, below 0.18 deg after', round(np.where(abs(o.q) > 0.18)[0][-1] * 0.002 + 0.002, 3), 's, highest', round(o.q.max(), 3))
e = brentq(lambda e: 51.2 * e + WEIGHT * cos(e) - 12, 0, 1)
print('motor limit reached at', round(deg(e), 2), 'deg below the line with the weight, at', round(deg(12 / 51.2), 2), 'deg for P alone')
print('Ki 120 without a motor limit: highest', facts(run(kd=3, ki=120, limit=1e9, clamp=False))['top'], 'deg')
def radius(h, kp=20, kd=3, late=False):
    """largest eigenvalue of the loop: arm exact over one step with constant torque, speed from two angles. State: angle, speed, last angle"""
    lam_ = FRICTION / INERTIA; E = math.exp(-lam_ * h); k1 = (1 - E) / lam_
    Ad = np.array([[1, k1], [0, E]]); Bd = np.array([(h - k1) / lam_, k1]) / INERTIA
    F = np.zeros((3, 3)); F[:2, :2] = Ad; F[2, 0] = 1
    F[:2] += np.outer(Bd, [-kp - kd / h, 0, kd / h])
    return abs(np.linalg.eigvals(F)).max()
lo, hi = 0.002, 0.2
for _ in range(50):
    mid = (lo + hi) / 2; lo, hi = (mid, hi) if radius(mid) < 1 else (lo, mid)
print('longest loop time that still comes to rest, weight known:', round(1000 * lo, 1), 'ms (linear model); radius at 2, 50, 80 ms', [round(radius(x), 3) for x in (0.002, 0.05, 0.08)])

head('A2.G16 three ways to stop the windup, Kp 20 Ki 120 Kd 3')
for n, k in dict(none=dict(clamp=False), conditional=dict(), back10=dict(clamp=False, back=0.1), back50=dict(clamp=False, back=0.05), back200=dict(clamp=False, back=0.02)).items():
    print(f'{n:12s}', facts(run(kd=3, ki=120, **k)), ' held 1 s', facts(run(kd=3, ki=120, held_until=1.0, T=8, **k)))
ns = {}
exec(open(ROOT + '/A2/A2_part2_code_pid_class.py').read(), ns)
pid = ns['PID'](20, 40, 3, 12); q, w = -pi / 2, 0.0; log = []
for k in range(3000):
    u = pid.step(0.0, q, 0.002)
    for _ in range(4):
        w += 0.0005 * (u - FRICTION * w - WEIGHT * cos(q)) / INERTIA; q += 0.0005 * w
    log.append(deg(q))
print('class PID: final error', round(-np.mean(log[-250:]), 2), 'highest', round(max(log), 1))

head('A2.G17 circle of the two-link hand, radius 0.12 m')
def circle(mode, per=1.0, kp=(60, 20), kd=(6, 2), T=4.0, believed=None, r=0.12, c=(0.45, 0.10)):
    mdl = believed or tl; dt = 0.001; n = int(T / dt)
    ts = np.arange(-2, n + 3) * dt
    R = np.array([ik(c[0] + r * cos(2 * pi * t / per), c[1] + r * sin(2 * pi * t / per)) for t in ts])
    V = np.gradient(R, dt, axis=0); A = np.gradient(V, dt, axis=0); R, V, A = R[2:-2], V[2:-2], A[2:-2]
    q, w = R[0].copy(), V[0].copy(); P = []; U = []; kp, kd = np.array(kp, float), np.array(kd, float)
    for k in range(n):
        e, ed = R[k] - q, V[k] - w
        M, Cm, g = parts(mdl, q, w)
        if mode == 'pd': u = kp * e + kd * ed
        elif mode == 'pd+g': u = kp * e + kd * ed + g
        elif mode == 'feedforward':
            Mr, Cr, gr = parts(mdl, R[k], V[k]); u = Mr @ A[k] + Cr @ V[k] + gr + kp * e + kd * ed
        else: u = M @ (A[k] + 100 * e + 20 * ed) + Cm @ w + g
        for _ in range(4):
            w = w + tl.acc(q, w, u) * dt / 4; q = q + w * dt / 4
        P.append(fk(q)); U.append(u)
    P = np.array(P); D = np.array([[c[0] + r * cos(2 * pi * k * dt / per), c[1] + r * sin(2 * pi * k * dt / per)] for k in range(1, n + 1)])
    return P, D, np.hypot(*(P - D).T) * 1000, np.array(U)
if __name__ == '__main__':
    for per in (2.0, 1.0):
        for mode in ('pd', 'pd+g', 'feedforward', 'computed torque'):
            P, D, e, U = circle(mode, per)
            print(per, 's', mode, 'mean error', e[2000:].mean().round(2), 'mm, largest', e[2000:].max().round(2), ', torque', abs(U).max(0).round(1))
    for mode in ('feedforward', 'computed torque'):
        P, D, e, U = circle(mode, 1.0, believed=S.Two(mh=0.4, g=9.81))
        print('program believes 0.4 kg instead of 0.8 kg in the hand:', mode, 'mean', e[2000:].mean().round(1), 'mm, between', e[2000:].min().round(1), 'and', e[2000:].max().round(1), 'mm')

head('check yourself')
print('Kp 50:', round(deg(WEIGHT / 50), 2), 'deg; 2 cm with a = 1:', round(2 * sqrt(0.02), 3), 's; 2.4 kg at 0.25 m:', round(2.4 * 9.81 * 0.25, 2), 'Nm')
if 'region' in sys.argv:
    head('A6: region of attraction'); sys.stdout.flush(); os.system(f'DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib "{sys.executable}" A2/A2_part2_animations_3d.py region')
