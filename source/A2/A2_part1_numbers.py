import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np, math
from scipy.spatial.transform import Rotation as Rot

c, s = np.cos, np.sin
rad = np.radians
fk = lambda q, l=(0.4, 0.3): np.array([l[0] * c(q[0]) + l[1] * c(q[0] + q[1]), l[0] * s(q[0]) + l[1] * s(q[0] + q[1])])
J = lambda q, l=(0.4, 0.3): np.array(
    [[-l[0] * s(q[0]) - l[1] * s(q[0] + q[1]), -l[1] * s(q[0] + q[1])], [l[0] * c(q[0]) + l[1] * c(q[0] + q[1]), l[1] * c(q[0] + q[1])]]
)
q = rad([30, 45.0])
h = fk(q)
print('fk', h.round(3), 'J', J(q).round(3), 'det', np.linalg.det(J(q)).round(4))
x, y = 0.424, 0.490
d2 = x * x + y * y
c2 = (d2 - 0.25) / 0.24
q2 = math.acos(c2)
for e in (1, -1):
    qq = e * q2
    q1 = math.atan2(y, x) - math.atan2(0.3 * math.sin(qq), 0.4 + 0.3 * math.cos(qq))
    print(
        'ik',
        e,
        np.degrees([q1, qq]).round(1),
        fk([q1, qq]).round(3),
        'd2',
        round(d2, 4),
        'c2',
        round(c2, 4),
        'atan2',
        np.degrees([math.atan2(y, x), math.atan2(0.3 * math.sin(qq), 0.4 + 0.3 * math.cos(qq))]).round(1),
    )
print(
    'rot 30', Rot.from_euler('z', 30, degrees=True).as_matrix().round(3)[:2, :2], 'p', (Rot.from_euler('z', 30, degrees=True).as_matrix() @ [2, 1, 0]).round(2)
)
print(
    'quat 90z',
    Rot.from_euler('z', 90, degrees=True).as_quat().round(3),
    'quat 120 about 111',
    Rot.from_rotvec(np.array([1, 1, 1]) / 3**0.5 * rad(120)).as_quat(),
)
v = J(q) @ [0.5, 0]
print('v', v)
qd = np.linalg.solve(J(q), [0, -0.1])
print('straight down .1 m/s -> qd deg/s', np.degrees(qd).round(1))
print('qd rad', qd.round(3))
F = np.array([0, -2 * 9.81])
print('tau hold 2kg', (J(q).T @ -F).round(2))
for e in (0.01, 0.05, 0.1, 0.5, 1):
    print('err deg', e, 'mm at .85', round(850 * rad(e), 2))
print('UR5e .03mm equals deg', np.degrees(0.03 / 850))
print('dist to stretch mm | qd2 exact deg/s | dls qd2 | hand speed reached m/s  (v=.1 outwards, lam=.05)')
for dd in (100, 50, 20, 10, 5, 2, 1, 0.5):
    r = 0.7 - dd / 1000
    cc = (r * r - 0.25) / 0.24
    b = math.acos(cc)
    a = -math.atan2(0.3 * s(b), 0.4 + 0.3 * c(b))
    Jq = J([a, b])
    ve = np.array([0.1, 0])
    e = np.linalg.solve(Jq, ve)
    g = Jq.T @ np.linalg.solve(Jq @ Jq.T + 0.05**2 * np.eye(2), ve)
    print(dd, np.degrees(np.abs(e)).round(0), np.degrees(np.abs(g)).round(0), (Jq @ g).round(3), 'sv', np.linalg.svd(Jq, compute_uv=False).round(3))

# ---------------------------------------------------------------- numbers of the reworked deck
from scipy.spatial.transform import Slerp
from scipy.linalg import expm
import mujoco

print('\n== worked example, piece by piece:', 0.4 * c(rad(30)), 0.3 * c(rad(75)), 0.4 * s(rad(30)), 0.3 * s(rad(75)))
print('same angle, wrong formula cos(q2) instead of cos(q1+q2):', 0.4 * c(rad(30)) + 0.3 * c(rad(45)))
print('one degree in the shoulder at 0.85 m:', 850 * rad(1), 'mm; 1 rad in degrees', np.degrees(1))

# G2: drift of a product of rotations in 32-bit numbers
rng = np.random.default_rng(0)
A = np.eye(3, dtype=np.float32)
marks = [100, 1000, 10_000, 100_000, 1_000_000]
steps = Rot.from_rotvec(rng.normal(0, 0.02, (1000, 3))).as_matrix().astype(np.float32)
print('drift: number of products, |R^T R - 1|')
for k in range(1, marks[-1] + 1):
    A = A @ steps[k % 1000]
    if k in marks:
        E = A.astype(float)
        U, _, Vt = np.linalg.svd(E)
        Q = U @ np.diag([1, 1, np.linalg.det(U @ Vt)]) @ Vt
        print(k, '%.1e' % np.abs(E.T @ E - np.eye(3)).max(), 'length of an arrow', np.linalg.norm(E, axis=0).round(5), 'after repair %.0e' % np.abs(Q.T @ Q - np.eye(3)).max())
hat = lambda w: np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]])
n, th = np.array([1, 2, 2]) / 3, rad(50)
rod = np.eye(3) + s(th) * hat(n) + (1 - c(th)) * hat(n) @ hat(n)
print('Rodrigues = expm = SciPy:', np.abs(rod - expm(hat(n) * th)).max(), np.abs(rod - Rot.from_rotvec(n * th).as_matrix()).max())
Ra, Rb = Rot.from_euler('ZYX', [70, 50, 40], degrees=True).as_matrix(), Rot.from_euler('XYZ', [40, 50, 70], degrees=True).as_matrix()
print('angle between two rotations from the trace', np.degrees(math.acos((np.trace(Ra.T @ Rb) - 1) / 2)))
for a in (5, 10, 20, 40):
    X_, Y_ = Rot.from_euler('ZYX', [a, a, a], degrees=True), Rot.from_euler('XYZ', [a, a, a], degrees=True)
    print('two conventions, all angles', a, 'differ by', np.degrees((X_.inv() * Y_).magnitude()).round(2))

# G4: UR5e, DH table against the simulator model and against the product of exponentials
ROOT_ = ROOT + '/models/mujoco_menagerie/universal_robots_ur5e/ur5e.xml'
m = mujoco.MjModel.from_xml_path(ROOT_)
d = mujoco.MjData(m)
A_, D_, AL = [0, -0.425, -0.3922, 0, 0, 0], [0.1625, 0, 0, 0.1333, 0.0997, 0.0996], [math.pi / 2, 0, 0, math.pi / 2, -math.pi / 2, 0]


def dh(q, A_=A_, upto=6):
    T = np.eye(4)
    for t, a, dd, al in list(zip(q, A_, D_, AL))[:upto]:
        T = T @ np.array([[c(t), -s(t) * c(al), s(t) * s(al), a * c(t)], [s(t), c(t) * c(al), -c(t) * s(al), a * s(t)], [0, s(al), c(al), dd], [0, 0, 0, 1]])
    return T


def pose_(q):
    d.qpos[:] = q
    mujoco.mj_forward(m, d)
    return d.site_xpos[0].copy(), d.site_xmat[0].reshape(3, 3).copy()


Z = np.zeros(6)
M0 = dh(Z)
screws = []
for i in range(6):
    T = dh(Z, upto=i)
    w, p = T[:3, 2], T[:3, 3]
    screws.append((w.round(12) + 0, np.cross(p, w).round(5) + 0))
print('screw axes (omega, v) in the base frame, all joints at zero')
for i, (w, v_) in enumerate(screws):
    print(i + 1, w, v_)
print('M: position', M0[:3, 3].round(4), 'rotation', M0[:3, :3].round(0).tolist())


def poe(q):
    T = np.eye(4)
    for (w, v_), a in zip(screws, q):
        X_ = np.zeros((4, 4))
        X_[:3, :3], X_[:3, 3] = hat(w), v_
        T = T @ expm(X_ * a)
    return T @ M0


err = max(np.abs(poe(q_) - dh(q_)).max() for q_ in rng.uniform(-math.pi, math.pi, (200, 6)))
mj = max(np.linalg.norm(pose_(q_)[0] - dh(q_)[:3, 3]) for q_ in rng.uniform(-math.pi, math.pi, (200, 6)))
print('product of exponentials against DH, 200 postures: %.1e' % err, '| DH against the simulator model, mm: %.2f' % (1000 * mj))
q6 = rad([30, -60, 80, -110, -90, 0])
print('example posture', poe(q6)[:3, 3].round(3))
bad = [0, -0.4255, -0.3922, 0, 0, 0]
print('upper arm 0.5 mm longer: hand moves by mm', 1000 * np.linalg.norm(dh(q6, bad)[:3, 3] - dh(q6)[:3, 3]))
print('hand pose for the angles on slide 3:', dh(rad([172, -59, 102, -133, -90, -98]))[:3, 3].round(3), 'with ROS axes (-x, -y):', pose_(rad([172, -59, 102, -133, -90, -98]))[0].round(3))

# G5: steps with and without a limit
T_ = np.array([0.24, 0.50])
for lim in (None, 0.15, 0.17):
    q_, e_ = rad([-22.0, 38.0]), []
    for _ in range(15):
        dx = T_ - fk(q_)
        e_.append(1000 * np.linalg.norm(dx))
        q_ = q_ + np.linalg.inv(J(q_)) @ (dx * (1 if lim is None else min(1, lim / np.linalg.norm(dx))))
    print('steps, limit', lim, np.round(e_, 2), 'joint angles at the end', np.degrees(q_).round(0))

# G7: the matrix between angle rates and angular velocity
for p_ in (0, 45, 60, 80, 85, 89):
    E = np.array([[c(rad(p_)), 0, 0], [0, 1, 0], [-s(rad(p_)), 0, 1.0]])
    rates = np.linalg.solve(E, [10, 0, 0])  # body turns with 10 deg/s about the fixed x axis, yaw is zero
    print('pitch', p_, 'det', np.linalg.det(E).round(3), 'needed rates of roll, pitch, yaw', rates.round(1))

# G9: axis x lever against the model, power, twist of the hand
q_ = rad([180, -40, 60, -110, -90, 0])
x_, R_ = pose_(q_)
Jp, Jr = np.zeros((3, 6)), np.zeros((3, 6))
mujoco.mj_jacSite(m, d, Jp, Jr, 0)
Jg = np.column_stack([np.r_[np.cross(d.xaxis[i], x_ - d.xanchor[i]), d.xaxis[i]] for i in range(6)])
print('J from axis x lever against the simulator: %.1e' % np.abs(Jg - np.vstack([Jp, Jr])).max())
S6 = lambda T: np.block([[T[:3, :3], np.zeros((3, 3))], [hat(T[:3, 3]) @ T[:3, :3], T[:3, :3]]])  # adjoint, order (omega, v)
Js, Tacc = np.zeros((6, 6)), np.eye(4)
for i, (w, v_) in enumerate(screws):
    Js[:, i] = S6(Tacc) @ np.r_[w, v_]
    X_ = np.zeros((4, 4))
    X_[:3, :3], X_[:3, 3] = hat(w), v_
    Tacc = Tacc @ expm(X_ * q_[i])
Tbh = dh(q_)
Jb = np.linalg.inv(S6(Tbh)) @ Js
h_ = 1e-6
num = np.column_stack([(dh(q_ + h_ * np.eye(6)[i])[:3, 3] - dh(q_ - h_ * np.eye(6)[i])[:3, 3]) / 2 / h_ for i in range(6)])
print('body Jacobian turned into base axes = derivative of the position: %.1e' % np.abs(Tbh[:3, :3] @ Jb[3:] - num).max())
qd_ = rng.normal(size=6)
Fb = rng.normal(size=6)  # wrench in the hand frame (moment, force)
Fs = np.linalg.inv(S6(Tbh)).T @ Fb
print('power is the same in both frames:', (Jb @ qd_) @ Fb, (Js @ qd_) @ Fs, 'torques equal: %.1e' % np.abs(Jb.T @ Fb - Js.T @ Fs).max())

# G10: singular values
for nm, qq in (('ordinary', [20, -95, 95, -90, -90, 0]), ('elbow', [20, -62, 0, -118, -90, 0]), ('wrist', [20, -95, 95, -90, 0, 0]), ('shoulder', [20, -150.95706683, 110, -90, -90, 0])):
    pose_(rad(qq))
    mujoco.mj_jacSite(m, d, Jp, Jr, 0)
    print('UR5e', nm, 'all six', np.linalg.svd(np.vstack([Jp, Jr]), compute_uv=False).round(5), 'metres only', np.linalg.svd(Jp, compute_uv=False).round(5))
for b in (28, 90, 135):
    print('two links, elbow', b, 'half axes', np.linalg.svd(J(rad([0, b])), compute_uv=False).round(3), 'product', (0.12 * s(rad(b))).round(3), 'N at 10 Nm', (10 / np.linalg.svd(J(rad([0, b])), compute_uv=False)).round(0))
print('5 kg at 0.85 m', 5 * 9.81 * 0.85)
# G1: Unity (x right, y up, z forward, left hand) to ROS (x forward, y left, z up, right hand)
C_ = np.array([[0, 0, 1], [-1, 0, 0], [0, 1, 0.0]])
Ru = Rot.random(random_state=1)
qx, qy, qz, qw = Ru.as_quat()
same = Rot.from_matrix(C_ @ Ru.as_matrix() @ C_.T).as_quat()
print('Unity to ROS: det', np.linalg.det(C_).round(3), 'quaternion (z, -x, y, -w) agrees:', np.allclose(same, [qz, -qx, qy, -qw]) or np.allclose(same, [-qz, qx, -qy, qw]))
# G4: a simulated calibration. True arm = table + small errors, 40 measured hand positions with 0.05 mm noise
rng = np.random.default_rng(4)
P0 = np.r_[A_, D_, AL, np.zeros(6)]


def dhp(q, p):
    a, dd, al, off = p[:6], p[6:12], p[12:18], p[18:]
    T = np.eye(4)
    for i in range(6):
        t = q[i] + off[i]
        T = T @ np.array([[c(t), -s(t) * c(al[i]), s(t) * s(al[i]), a[i] * c(t)], [s(t), c(t) * c(al[i]), -c(t) * s(al[i]), a[i] * s(t)], [0, s(al[i]), c(al[i]), dd[i]], [0, 0, 0, 1]])
    return T[:3, 3]


true = P0 + np.r_[rng.uniform(-0.0005, 0.0005, 12), rad(rng.uniform(-0.1, 0.1, 12))]
Qm, Qt = rng.uniform(-2.5, 2.5, (40, 6)), rng.uniform(-2.5, 2.5, (500, 6))
Ym = np.array([dhp(q_, true) for q_ in Qm]) + rng.normal(0, 0.00005, (40, 3))
p_ = P0.copy()
for _ in range(8):
    r_ = (Ym - np.array([dhp(q_, p_) for q_ in Qm])).ravel()
    Jc = np.column_stack([(np.array([dhp(q_, p_ + h_ * e_) for q_ in Qm]) - np.array([dhp(q_, p_ - h_ * e_) for q_ in Qm])).ravel() / 2 / h_ for e_ in np.eye(24)])
    p_ = p_ + np.linalg.pinv(Jc, rcond=1e-6) @ r_
for nm, pp in (('before', P0), ('after', p_)):
    e_ = 1000 * np.linalg.norm([dhp(q_, true) - dhp(q_, pp) for q_ in Qt], axis=1)
    print('calibration', nm, 'mean error mm %.2f, largest %.2f' % (e_.mean(), e_.max()))
# G8: slerp with the wrong sign
Sa, Sb = Rot.identity(), Rot.from_euler('ZYX', [100, 80, 150], degrees=True)
dot = abs(np.dot(Sa.as_quat(), Sb.as_quat()))
print('slerp: short way', np.degrees(2 * math.acos(dot)).round(1), 'long way with the other sign', np.degrees(2 * math.acos(-dot)).round(1))
# time for one forward kinematics of the UR5e
import time

t0 = time.perf_counter()
for _ in range(100_000):
    mujoco.mj_kinematics(m, d)
print('one forward kinematics (all bodies), microseconds: %.1f' % ((time.perf_counter() - t0) * 10))

# ---------------------------------------------------------------- checks after the audit
print('\n== force: F is the force of the hand on its surroundings, torque = J^T F')
q_ = rad([2, 28])  # any posture; the bag of 2 kg hangs at the hand
for nm, qq in (('far', None), ('elbow 28', q_)):
    if qq is None:
        qq = rad([-10.0, 0.0]) + 0  # replaced below: hand 0.69 m beside the shoulder
        qq = np.array([-math.acos(0.69 / 0.7), 0.0])
    up = np.array([0, 2 * 9.81])
    print(nm, 'hand lifts the bag with +19.6 N, torques', (J(qq).T @ up).round(2), '| force ON the hand', (-up).round(1), 'gives J^T F', (J(qq).T @ -up).round(2), '-> the motors must hold the opposite')
sv_u, sv_s, _ = np.linalg.svd(J(q_))
u_ = fk(q_) / np.linalg.norm(fk(q_))
print('elbow 28: largest force on the main axis', (10 / sv_s[1]).round(1), 'N; exactly along shoulder-hand', (10 / np.linalg.norm(J(q_).T @ u_)).round(1), 'N; angle between them', np.degrees(math.acos(abs(u_ @ sv_u[:, 1]))).round(2))

print('\n== near the folded arm: tangential and radial motion of the hand at 0.25 m/s')
from math import atan2


def ik2(x, y):
    k = max(-1, min(1, (x * x + y * y - 0.25) / 0.24))
    b = math.acos(k)
    return np.array([atan2(y, x) - atan2(0.3 * s(b), 0.4 + 0.3 * c(b)), b])


for y_ in (0.1035, 0.1001, 0.10001):
    w_ = [abs(np.degrees(np.linalg.solve(J(ik2(x, y_)), [0.25, 0])[0])) for x in np.linspace(-0.3, 0.3, 20001) if abs(x) > 1e-6]
    print('line at', y_, 'm: largest shoulder speed', round(max(w_), 1), 'deg/s (finite)')
for r_ in (0.12, 0.105, 0.101, 0.1001):
    print('straight towards the shoulder, still', round(1000 * (r_ - 0.1), 1), 'mm before the fold:', np.degrees(np.linalg.solve(J(ik2(r_, 0)), [-0.25, 0])).round(0), 'deg/s')

print('\n== wrist singularity of the UR5e: rank of J', end=' ')
pose_(rad([20, -95, 95, -90, 0, 0]))
mujoco.mj_jacSite(m, d, Jp, Jr, 0)
print(np.linalg.matrix_rank(np.vstack([Jp, Jr]), 1e-9), 'speed rows', np.linalg.matrix_rank(Jp, 1e-9), 'turning rows', np.linalg.matrix_rank(Jr, 1e-9), '| joints 4 and 6: same axis', np.allclose(d.xaxis[3], d.xaxis[5]), 'but the hand moves differently by', np.linalg.norm(Jp[:, 3] - Jp[:, 5]).round(3), 'm/rad')
U_, S_, Vt_ = np.linalg.svd(np.vstack([Jp, Jr]))
print('impossible mixture (speed, turning):', U_[:, 5].round(2), '| joint motion that the hand does not notice:', Vt_[5].round(2))
pose_(rad([20, -150.95706683, 110, -90, -90, 0]))
T5 = dh(rad([20, -150.95706683, 110, -90, -90, 0]), upto=5)
print('shoulder singularity: distance of the crossing point of axes 5 and 6 from the axis of joint 1:', np.hypot(*dh(rad([20, -150.957, 110, -90, -90, 0]), upto=5)[:2, 3]).round(4), 'm = d4, the smallest possible')

print('\n== rotations')
Rx_ = Ra.T @ Rb
a_ = np.array([Rx_[2, 1] - Rx_[1, 2], Rx_[0, 2] - Rx_[2, 0], Rx_[1, 0] - Rx_[0, 1]])
print('logarithm with atan2(|a|, trace - 1):', np.degrees(atan2(np.linalg.norm(a_), np.trace(Rx_) - 1)).round(4))
print('diag(2, 0.5, 1): determinant', np.linalg.det(np.diag([2, 0.5, 1.0])), 'but it stretches')
print('overhead camera, fixed x y z angles:', Rot.from_matrix([[0, -1, 0], [-1, 0, 0], [0, 0, -1]]).as_euler('xyz', degrees=True))
e_ = np.radians([150, 80, 100])
Rs = [Rot.from_euler('xyz', e_ * u) for u in np.linspace(0, 1, 20001)]
nose = np.array([r_.as_matrix()[:, 0] for r_ in Rs])
sl = Slerp([0, 1], Rot.concatenate([Rs[0], Rs[-1]]))(np.linspace(0, 1, 20001))
nos2 = sl.as_matrix()[:, :, 0]
ang = lambda v: np.degrees(np.linalg.norm(np.diff(v, axis=0), axis=1).sum())
print('whole turning: averages of the angles', sum(np.degrees((Rs[i].inv() * Rs[i + 1]).magnitude()) for i in range(20000)).round(1), 'slerp', np.degrees((Rs[0].inv() * Rs[-1]).magnitude()).round(1), '| path of the nose', ang(nose).round(1), ang(nos2).round(1))
p_ = np.cross([0.3, -0.5, 0.9], n)
print('perpendicular point: cos p + sin n x p agrees', np.allclose(Rot.from_rotvec(n * th).apply(p_), c(th) * p_ + s(th) * np.cross(n, p_)))

print('\n== hand-eye calibration: A X = X B with a fixed marker')
rnd = lambda: np.block([[Rot.random(random_state=rng.integers(1e9)).as_matrix(), rng.normal(size=(3, 1))], [np.zeros((1, 3)), 1]])
X_t, base_marker, H1, H2 = rnd(), rnd(), rnd(), rnd()
C1, C2 = (np.linalg.inv(H @ X_t) @ base_marker for H in (H1, H2))
print('A = H2^-1 H1, B = C2 C1^-1:', np.allclose(np.linalg.inv(H2) @ H1 @ X_t, X_t @ C2 @ np.linalg.inv(C1)))

print('\n== twists: V_s = (w, pdot - w x p), V_b = (R^T w, R^T pdot), V_s = Ad V_b')
Tq = dh(q_ := rad([180, -40, 60, -110, -90, 0]))
R0, p0 = Tq[:3, :3], Tq[:3, 3]
w0, pd = rng.normal(size=3), rng.normal(size=3)
print(np.allclose(np.r_[w0, pd - np.cross(w0, p0)], S6(Tq) @ np.r_[R0.T @ w0, R0.T @ pd]))
print('straight arm along x, error across it: J^T e, the step direction (the gradient of half the squared error is -J^T e)', J([0, 0]).T @ [0, 0.1], '; error along it', J([0, 0]).T @ [0.1, 0])

# ---------------------------------------------------------------- checks after the second audit
print('\n== classic mistake: cos(q2) and sin(q2) without q1')
wrong = lambda q: np.array([0.4 * c(q[0]) + 0.3 * c(q[1]), 0.4 * s(q[0]) + 0.3 * s(q[1])])
for deg in ([30, 45], [0, 45], [30, 0]):
    print(deg, 'right', fk(rad(deg)).round(3), 'wrong', wrong(rad(deg)).round(3), 'distance in mm', (1000 * np.linalg.norm(fk(rad(deg)) - wrong(rad(deg)))).round(1))

print('\n== angle at the shoulder: keep all digits')
cb = (0.16 + d2 - 0.09) / (2 * 0.4 * d2**0.5)
print('cos', cb.__round__(5), np.degrees(math.acos(cb)).round(2), '| with 0.490 / 0.518:', np.degrees(math.acos(0.490 / 0.518)).round(2), '| elbow', np.degrees(math.acos(c2)).round(2))

print('\n== Newton steps from a nearly straight arm: a start near the target is no guarantee')
for lim in (None, 0.15):
    q_ = ik2(0.69999, 0)
    print('limit', lim, '| start', np.degrees(q_).round(2), '| nearest answer', np.degrees(ik2(0.68999, 0)).round(2), end=' ')
    for k in range(60):
        dx = np.array([0.68999, 0]) - fk(q_)
        if k == 1:
            print('| after one step', np.degrees(q_).round(2), 'distance in m', np.linalg.norm(dx).round(3), end=' ')
        if np.linalg.norm(dx) < 1e-6:
            break
        q_ = q_ + np.linalg.inv(J(q_)) @ (dx * (1 if lim is None else min(1, lim / np.linalg.norm(dx))))
    print('| end after', k, 'steps', np.degrees(q_).round(1))

print('\n== wrist singularity of the UR5e: a whole family of postures with the same hand')
from scipy.optimize import least_squares

goal, q_ = dh(rad([20, -95, 95, -90, 0, 0])), rad([20, -95, 95, -90, 0, 0])
for q6_ in range(0, 21, 5):
    full = lambda v: np.r_[v[:4], 0.0, rad(q6_)]
    r_ = least_squares(lambda v: (dh(full(v)) - goal)[:3].ravel(), q_[:4], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    q_ = full(r_.x)
    print('joint 6 at', q6_, ':', np.degrees(q_).round(3), 'largest difference %.0e' % np.abs(dh(q_) - goal).max())

print('\n== mean of rotations: 170 and -170 degrees about z')
two = rad([170, -170])
wrap = lambda a: (a + math.pi) % (2 * math.pi) - math.pi
for start_ in (0.0, two[0]):
    m_ = start_
    for _ in range(50):
        m_ = m_ + wrap(two - m_).mean()
    print('start', np.degrees(start_).round(0), '-> mean', np.degrees(m_).round(1), 'sum of squared angles', (np.degrees(wrap(two - m_)) ** 2).sum().round(0))

print('\n== speed and force: the product is the same only on the main axes of the ellipses')
for deg in (28, 90):
    Jq = J(rad([0, deg]))
    u_s, s_s, _ = np.linalg.svd(Jq)
    for nm, u_ in (('main axis 1', u_s[:, 0]), ('main axis 2', u_s[:, 1]), ('halfway', (u_s[:, 0] + u_s[:, 1]) / 2**0.5)):
        speed_, force_ = 1 / np.linalg.norm(np.linalg.solve(Jq, u_)), 10 / np.linalg.norm(Jq.T @ u_)
        print('elbow', deg, nm, 'fastest speed', speed_.round(3), 'm/s, largest force', force_.round(1), 'N, product', (speed_ * force_).round(2), 'W')
print('damping 0.05 at an elbow of 90 degrees: the slow direction keeps', (s_s[1] ** 2 / (s_s[1] ** 2 + 0.05**2)).round(3))

print('\n== the bag of 2 kg: torques with their signs, plus is anticlockwise')
for x_h in (0.16, 0.265, 0.69):
    # elbow above, hand level with the shoulder, as in the animation
    b_ = -math.acos((x_h**2 - 0.25) / 0.24)
    q_ = np.array([-atan2(0.3 * s(b_), 0.4 + 0.3 * c(b_)), b_])
    print('bag', x_h, 'm beside the shoulder: shoulder and elbow', (J(q_).T @ [0, 2 * 9.81]).round(2), 'Nm; bag beside the elbow', (0.3 * c(q_.sum())).round(3), 'm')

print('\n== the hole around the first axis of the UR5e, measured in the simulator model used for the pictures')
pose_(rad([20, -150.95706683, 110, -90, -90, 0]))
a5, a6, o5, o6 = d.xaxis[4], d.xaxis[5], d.xanchor[4], d.xanchor[5]
t5, t6 = np.linalg.lstsq(np.column_stack([a5, -a6]), o6 - o5, rcond=None)[0]
cross5, cross6 = o5 + t5 * a5, o6 + t6 * a6
print('axes 5 and 6 cross, gap %.0e m' % np.linalg.norm(cross5 - cross6), '| distance of this point from the axis of joint 1: %.4f m, in the table of the maker %.4f m' % (np.hypot(*(cross5 - d.xanchor[0])[:2]), D_[3]))

print('\n== reach of the UR5e, with the table of the maker: largest distance from the axis of joint 1')
from scipy.optimize import minimize

for up_, nm in ((3, 'end of link 3'), (4, 'wrist, after d4'), (6, 'flange, end of the last joint')):
    far_ = max(-minimize(lambda v: -np.hypot(*dh(v, upto=up_)[:2, 3]), rng.uniform(-math.pi, math.pi, 6)).fun for _ in range(12))
    print(nm, round(float(far_), 3), 'm')

print('\n== exercise: points without an answer')
heart = lambda a, C: (C[0] + 0.005 * (13 * c(a) - 5 * c(2 * a) - 2 * c(3 * a) - c(4 * a)), C[1] - 0.08 * s(a) ** 3)
for nm, C_h, l_h, n_ in (('drawing 8 cm further away', (0.30, 0), (0.20, 0.15), 1250), ('too long links in the program', (0.30, 0), (0.25, 0.20), 1250), ('too short links in the program', (0.22, 0), (0.15, 0.10), 1250)):
    P_ = np.array([heart(2 * math.pi * k / n_, C_h) for k in range(1, n_ + 1)])
    out = lambda l: int(((np.hypot(*P_.T) > l[0] + l[1] + 1e-12) | (np.hypot(*P_.T) < abs(l[0] - l[1]) - 1e-12)).sum())
    print(nm, ': refused by the program', out(l_h), 'of', n_, '(%.2f%%)' % (100 * out(l_h) / n_), '| out of reach of the real arm', out((0.20, 0.15)))
