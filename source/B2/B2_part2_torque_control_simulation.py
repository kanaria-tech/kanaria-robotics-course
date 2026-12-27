"""torque-controlled Panda in MuJoCo: virtual spring, hand guiding -> p2_mj.pkl"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
import warnings

warnings.filterwarnings('ignore')
from B2_shared_arm_kinematics import *
import pickle, json

F = ROOT + '/B2/intermediate/p2_mj.pkl'
try:
    P = pickle.load(open(F, 'rb'))
except Exception:
    P = {}
do = do_(sys.argv[1:])


def panda():
    sp = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda_nohand.xml')
    [sp.delete(k) for k in list(sp.keys)]
    [sp.delete(a) for a in list(sp.actuators)]
    return sp


QH = np.array([0, -0.35, 0, -2.1, 0, 1.75, 0.785])


def sim(kind, K=400.0, push=20.0, T=6.0, guide=None, comp=True):
    sp = panda()
    m = sp.compile()
    m.opt.timestep = 0.001
    m.dof_damping[:] = 1.0
    m.dof_frictionloss[:] = 0
    d = mujoco.MjData(m)
    sid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, 'attachment_site')
    d.qpos[:7] = QH
    mujoco.mj_forward(m, d)
    x0 = d.site_xpos[sid].copy()
    R0 = d.site_xmat[sid].reshape(3, 3).copy()
    Jp = np.zeros((3, 7))
    Jr = Jp.copy()
    L = []
    lo, hi = m.jnt_range[:7].T
    D = 2 * 0.8 * math.sqrt(K * 4.0)
    for i in range(int(T / 0.001)):
        t = i * 0.001
        mujoco.mj_forward(m, d)
        mujoco.mj_jacSite(m, d, Jp, Jr, sid)
        x = d.site_xpos[sid]
        Rm = d.site_xmat[sid].reshape(3, 3)
        v = Jp @ d.qvel
        w = Jr @ d.qvel
        tau = d.qfrc_bias.copy() if comp else np.zeros(7)
        fe = np.zeros(3)
        if kind == 'imp':
            if 1.0 < t < 2.6 or 3.6 < t < 5.2:
                s = 1 if t < 3 else -1
                u = (t - 1) / 0.25 if t < 3 else (t - 3.6) / 0.25
                ue = (2.6 - t) / 0.15 if t < 3 else (5.2 - t) / 0.15
                fe = np.array([0, s * push * float(np.clip(min(u, ue), 0, 1)), 0])
            er = Rot.from_matrix(R0 @ Rm.T).as_rotvec()
            Fc = np.r_[K * (x0 - x) - D * v, 40 * er - 6 * w]
            J = np.vstack([Jp, Jr])
            tau += J.T @ Fc
            N = np.eye(7) - J.T @ np.linalg.pinv(J.T)
            tau += N @ (10 * (QH - d.qpos[:7]) - 3 * d.qvel)
            L.append((t, d.qpos[:7].copy(), x.copy(), fe.copy()))
        else:
            tau -= (9.0 if comp else 1.0) * d.qvel
            if guide is not None:
                g_, on = guide(t, x0)
                fe = (150 * (g_ - x) - 25 * v) if on else np.zeros(3)
                n = np.linalg.norm(fe)
                fe *= min(1, 30 / max(n, 1e-9))
            lim = 60 * np.minimum(0, hi - 0.05 - d.qpos[:7]) + 60 * np.maximum(0, lo + 0.05 - d.qpos[:7])
            tau += lim
            L.append((t, d.qpos[:7].copy(), x.copy(), fe.copy()))
        d.qfrc_applied[:] = tau + Jp.T @ fe
        mujoco.mj_step(m, d)
    return L[::20], x0


if do('imp'):
    for K in (400.0, 2000.0):
        L, x0 = sim('imp', K)
        X = np.array([l[2] for l in L])
        print(K, 'max shift y cm', (100 * np.abs(X - x0).max(0)).round(2), 'at 2.5 s', (100 * (X[125] - x0)).round(2))
        P[f'imp{int(K)}'] = (L, x0)
if do('grav'):

    def guide(t, x0):
        k = [(0, (0, 0, 0)), (0.6, (0, 0, 0)), (1.8, (0.05, 0.28, -0.12)), (3.0, (0.12, 0.05, -0.28)), (4.2, (-0.05, -0.28, 0.05))]
        for (a, p), (b, q) in zip(k, k[1:]):
            if t < b:
                return x0 + np.array(p) + (np.array(q) - p) * quintic((t - a) / (b - a)), t > 0.6
        if t < 4.9:
            return x0 + np.array((-0.05, -0.28, 0.05)), True
        return x0, False

    L, x0 = sim('g', guide=guide, T=6.2)
    X = np.array([l[2] for l in L])
    F_ = np.array([np.linalg.norm(l[3]) for l in L])
    i = int(5.0 / 0.02)
    print('force mean', F_[30:210].mean().round(1), 'max', F_.max().round(1), 'drift after release cm', 100 * np.linalg.norm(X[-1] - X[i]))
    P['guide'] = (L, x0)
    L, x0 = sim('g', comp=False, T=1.6)
    X = np.array([l[2] for l in L])
    print('without: height', X[::10, 2].round(2))
    P['fall'] = (L, x0)
pickle.dump(P, open(F, 'wb'))
