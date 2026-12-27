"""Numbers of deck B2_2 that need the model of the Franka arm (MuJoCo Menagerie) -> B2_part2_robot_numbers.json

Sign convention: F is the force of the HAND ON ITS SURROUNDINGS, tau = J^T F. F_ext = -F is the force on the hand.
Run: .venv/bin/python B2/B2_part2_robot_numbers.py
"""

import os, sys, json, math, warnings

warnings.filterwarnings('ignore')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # noqa: F401
from B2_shared_arm_kinematics import *  # MEN, mujoco, np, Rot

JP = ROOT + '/B2/B2_part2_robot_numbers.json'
r = lambda a, n=2: [round(float(x), n) for x in np.asarray(a).ravel()]
O = {}
QH = np.array([0, -0.35, 0, -2.1, 0, 1.75, 0.785])  # work posture: hand points down in front of the arm
QS = np.array([0, 0.75, 0, -0.75, 0, 1.50, 0.785])  # arm far forward, hand points down


def model(tool=0.0):
    sp = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda_nohand.xml')
    [sp.delete(k) for k in list(sp.keys)]
    [sp.delete(a) for a in list(sp.actuators)]
    if tool:
        b = sp.body('link7').add_body(name='tool', pos=[0, 0, 0.107 + 0.06])
        b.add_geom(type=mujoco.mjtGeom.mjGEOM_SPHERE, size=[0.03, 0, 0], mass=tool, contype=0, conaffinity=0)
    m = sp.compile()
    m.opt.timestep = 0.001
    m.dof_damping[:] = 1.0
    m.dof_frictionloss[:] = 0
    return m


def state(m, q):
    d = mujoco.MjData(m)
    d.qpos[:7] = q
    mujoco.mj_forward(m, d)
    sid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, 'attachment_site')
    Jp, Jr = np.zeros((3, 7)), np.zeros((3, 7))
    mujoco.mj_jacSite(m, d, Jp, Jr, sid)
    M = np.zeros((7, 7))
    mujoco.mj_fullM(m, d, M)
    return d, sid, Jp, Jr, M


m = model()
# ── G12: the hand presses 15 N down
d, sid, Jp, Jr, M = state(m, QH)
R = d.site_xmat[sid].reshape(3, 3)
print('hand at', d.site_xpos[sid].round(3), 'tool axis', R[:, 2].round(3), 'armature', m.dof_armature[:7])
F = np.array([0, 0, -15.0])
O['press'] = dict(pos=r(d.site_xpos[sid], 3), tau=r(Jp.T @ F, 2), gravity=r(d.qfrc_bias[:7], 2), hold=r(d.qfrc_bias[:7] + Jp.T @ F, 2))
print('tau for 15 N down', O['press'])
# check by balance: the table pushes with +15 N on the hand, the arm must stay at rest
d.qfrc_applied[:7] = d.qfrc_bias[:7] + Jp.T @ F + Jp.T @ (-F)
mujoco.mj_forward(m, d)
print('   acceleration of the joints with table force', np.abs(d.qacc).max().round(9))
O['press']['twist'] = r(Jp.T @ np.array([15.0, 0, 0]), 2)

# ── G14: inertia of the hand
for name, q in (('work', QH), ('far', QS)):
    d, sid, Jp, Jr, M = state(m, q)
    Li = Jp @ np.linalg.solve(M, Jp.T)
    L = np.linalg.inv(Li)
    w, V = np.linalg.eigh(L)
    eff = 1 / np.diag(Li)
    a = Li @ np.array([10.0, 0, 0])
    J6 = np.vstack([Jp, Jr])
    L6 = np.linalg.inv(J6 @ np.linalg.solve(M, J6.T))
    O['lambda_' + name] = dict(pos=r(d.site_xpos[sid], 3), eff=r(eff, 1), eig=r(w, 1), main_dir=r(V[:, 2], 2), a10x=r(a, 2), angle=round(float(np.degrees(np.arccos(a[0] / np.linalg.norm(a)))), 0), F_needed=r(L @ np.array([1.0, 0, 0]), 1), Mdiag=r(np.diag(M), 2), tool_axis=r(d.site_xmat[sid].reshape(3, 3)[:, 2], 2))
    # ellipse of accelerations for 10 N in the x-z plane
    th = np.radians(np.arange(0, 360, 10))
    A = np.array([Li @ np.array([10 * math.cos(t), 0, 10 * math.sin(t)]) for t in th])
    O['lambda_' + name]['ellipse'] = [r(A[:, 0], 3), r(A[:, 2], 3)]
    print('lambda', name, {k: v for k, v in O['lambda_' + name].items() if k != 'ellipse'})

# ── G18: elbow wish: two projections. The hand is held by a spring; how far does the hand move?
def elbow(proj, K=400.0, T=4.0, want=1.2, comp=False):
    """wish: the first joint swings between +want and -want (sine, 2 s). comp: add the force for the changing Jacobian"""
    m = model()
    m.dof_damping[:] = 0
    d, sid, Jp, Jr, M = state(m, QH)
    Jo = None
    x0, R0 = d.site_xpos[sid].copy(), d.site_xmat[sid].reshape(3, 3).copy()
    Dm = 2 * 0.8 * math.sqrt(K * 4)
    X, E = [], []
    for i in range(int(T * 1000)):
        t = i * 0.001
        mujoco.mj_forward(m, d)
        mujoco.mj_jacSite(m, d, Jp, Jr, sid)
        mujoco.mj_fullM(m, d, M)
        J_ = np.vstack([Jp, Jr])
        x = d.site_xpos[sid]
        er = Rot.from_matrix(R0 @ d.site_xmat[sid].reshape(3, 3).T).as_rotvec()
        f = np.r_[K * (x0 - x) - Dm * (Jp @ d.qvel), 40 * er - 6 * (Jr @ d.qvel)]
        qd = QH.copy()
        qd[0] = want * math.sin(math.pi * t)  # wish: turn the first joint, the elbow swings
        t0 = 30 * (qd - d.qpos[:7]) - 6 * d.qvel[:7]
        if proj == 'static':
            N = np.eye(7) - J_.T @ np.linalg.pinv(J_.T)
        elif proj == 'dynamic':
            Mi = np.linalg.inv(M)
            Lam = np.linalg.inv(J_ @ Mi @ J_.T)
            N = np.eye(7) - J_.T @ Lam @ J_ @ Mi
        else:
            N = np.eye(7)
        if comp:
            Jd = np.zeros_like(J_) if Jo is None else (J_ - Jo) / 0.001
            f = f - Lam @ Jd @ d.qvel[:7]
            Jo = J_.copy()
        d.qfrc_applied[:7] = d.qfrc_bias[:7] + J_.T @ f + N @ t0
        X.append(1000 * np.linalg.norm(x - x0))
        E.append(d.xpos[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, 'link4')].copy())
        mujoco.mj_step(m, d)
    E = np.array(E)
    span = max(np.linalg.norm(E - e, axis=1).max() for e in E[::100])
    return dict(hand_max=round(max(X), 2), hand_mean=round(float(np.mean(X)), 2), elbow=round(100 * float(span), 1), hand=r(X[::40], 2))


def at_rest(proj):
    d, sid, Jp, Jr, M = state(m, QH)
    J_, Mi, t0 = np.vstack([Jp, Jr]), np.linalg.inv(M), np.array([10.0, 0, 0, 0, 0, 0, 0])
    if proj == 'static':
        N = np.eye(7) - J_.T @ np.linalg.pinv(J_.T)
    else:
        N = np.eye(7) - J_.T @ np.linalg.inv(J_ @ Mi @ J_.T) @ J_ @ Mi
    a = J_ @ Mi @ N @ t0
    return dict(acc=round(float(np.linalg.norm(a[:3])), 3))


O['null_rest'] = {k: at_rest(k) for k in ('static', 'dynamic')}
print('10 Nm wish at joint 1, arm at rest', O['null_rest'])
O['null'] = {k: elbow(k) for k in ('none', 'static', 'dynamic')}
O['null']['dynamic_comp'] = elbow('dynamic', comp=True)
O['null']['t'] = r(np.arange(100) * 0.04, 2)
for k in ('none', 'static', 'dynamic', 'dynamic_comp'):
    print('null', k, {a: b for a, b in O['null'][k].items() if a != 'hand'})

# ── guiding: the program does not know the tool (0.7 kg): how fast does the hand sink?
m0, mt = model(), model(0.7)
d, sid, Jp, Jr, M = state(mt, QH)
db = mujoco.MjData(m0)
z0, Z = d.site_xpos[sid][2], []
for i in range(3000):
    db.qpos[:7], db.qvel[:7] = d.qpos[:7], d.qvel[:7]
    mujoco.mj_forward(m0, db)
    d.qfrc_applied[:7] = db.qfrc_bias[:7] - 9 * d.qvel[:7]
    mujoco.mj_step(mt, d)
    Z.append(100 * (d.site_xpos[sid][2] - z0))
O['tool'] = dict(kg=0.7, cm=[round(Z[int(1000 * t) - 1], 1) for t in (0.5, 1, 2, 3)], shoulder=round(float((state(mt, QH)[0].qfrc_bias[1] - state(m0, QH)[0].qfrc_bias[1])), 1))
print('unknown tool', O['tool'])
# ── fall without torque
d, sid, *_ = state(m0, QH)
z = []
for i in range(1500):
    d.qfrc_applied[:7] = -1.0 * d.qvel[:7]
    mujoco.mj_step(m0, d)
    z.append(d.site_xpos[sid][2])
z = np.array(z)
lo = z.min()
O['fall'] = dict(z0=round(float(z[0]), 2), t30=round(float(np.argmax(z < z[0] - 0.3)) / 1000, 2), lowest=round(float(lo), 2), z_half=round(float(z[499]), 2))
print('fall', O['fall'])
json.dump(O, open(JP, 'w'), indent=0)
