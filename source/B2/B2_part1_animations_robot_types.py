import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
import warnings

warnings.filterwarnings('ignore')
from B2_shared_arm_kinematics import *

do = do_(sys.argv[1:])
STEEL = (0.70, 0.74, 0.78, 1)
LGT = (0.86, 0.88, 0.90, 1)


def look(sp, w, h, v, fovy=28, amb=0.5):
    R = Robot(spec=sp, w=w, h=h, ss=2, fovy=fovy, amb=amb)
    R.view(*v)
    return R


def aim(R, name, p, q):
    """put a body at p with its z axis towards q"""
    v = np.array(q, float) - p
    z = v / np.linalg.norm(v)
    x = np.cross([0, 1, 0], z)
    x = x if np.linalg.norm(x) > 1e-3 else np.array([1.0, 0, 0])
    x /= np.linalg.norm(x)
    setb(R, name, np.array(p, float), np.column_stack([x, np.cross(z, x), z]))


def floor(sp, s=1.0):
    g(sp.worldbody, BX, [0.62 * s, 0.62 * s, 0.01], (0, 0, -0.0101), FLOOR)


# ------ delta
class Delta:
    Rb, Re, L, l = 0.17, 0.045, 0.30, 0.72

    def __init__(s, sp, H=1.05):
        s.H = H
        w = sp.worldbody
        g(w, CY, [0.23, 0.03, 0], (0, 0, H + 0.035), DARK)
        g(w, CY, [0.03, 0.10, 0], (0, 0, H + 0.16), DARK)
        for i in range(3):
            a = 2 * pi * i / 3
            g(w, CY, [0.042, 0.055, 0], (s.Rb * c_(a), s.Rb * s_(a), H), OC, quat(rz(a) @ rx(pi / 2)))
            b = w.add_body(name=f'u{i}')
            g(b, CP, [0.016, s.L / 2, 0], (0, 0, s.L / 2), OC)
            for k in (0, 1):
                b = w.add_body(name=f'l{i}{k}')
                g(b, CP, [0.0065, s.l / 2, 0], (0, 0, s.l / 2), STEEL)
        b = w.add_body(name='pl')
        g(b, CY, [0.055, 0.010, 0], (0, 0, 0), DARK)
        g(b, CY, [0.010, 0.035, 0], (0, 0, -0.04), VC)

    def set(s, R, p):
        p = np.array(p, float)
        ok = True
        for i in range(3):
            a = 2 * pi * i / 3
            e = np.array([c_(a), s_(a), 0])
            t = np.array([-s_(a), c_(a), 0])
            O = e * s.Rb + [0, 0, s.H]
            W_ = p + e * s.Re
            d = W_ - O
            x, y, z = d @ e, d @ t, d[2]
            ll = s.l**2 - y * y
            K = (x * x + z * z + s.L**2 - ll) / (2 * s.L)
            r = math.hypot(x, z)
            ok &= abs(K) <= r
            th = math.atan2(z, x) + math.acos(np.clip(K / r, -1, 1))
            E = O + s.L * (e * c_(th) + np.array([0, 0, s_(th)]))
            aim(R, f'u{i}', O, E)
            for k, sg in ((0, -1), (1, 1)):
                aim(R, f'l{i}{k}', E + t * sg * 0.03, W_ + t * sg * 0.03)
        setb(R, 'pl', p)
        return ok


def scara(sp, L1=0.30, L2=0.25, sc=1.0):
    w = sp.worldbody
    g(w, CY, [0.055, 0.17, 0], (0, 0, 0.17), DARK)
    a = w.add_body(name='s1', pos=(0, 0, 0.37))
    g(a, BX, [L1 / 2, 0.034, 0.026], (L1 / 2, 0, 0), LGT)
    g(a, CY, [0.05, 0.032, 0], (0, 0, 0), TC)
    g(a, CY, [0.036, 0.03, 0], (L1, 0, 0), TC)
    b = a.add_body(name='s2', pos=(L1, 0, 0.05))
    g(b, BX, [L2 / 2, 0.030, 0.022], (L2 / 2, 0, 0), LGT)
    g(b, CY, [0.038, 0.026, 0], (0, 0, 0), TC)
    g(b, CY, [0.032, 0.05, 0], (L2, 0, 0), DARK)
    c = b.add_body(name='s3', pos=(L2, 0, 0))
    g(c, CY, [0.010, 0.17, 0], (0, 0, -0.10), STEEL)
    g(c, CY, [0.018, 0.012, 0], (0, 0, -0.27), VC)


def gantry(sp):
    w = sp.worldbody
    for sy in (-1, 1):
        g(w, BX, [0.44, 0.02, 0.02], (0, sy * 0.40, 0.62), DARK)
        [g(w, BX, [0.02, 0.02, 0.31], (sx * 0.42, sy * 0.40, 0.31), DARK) for sx in (-1, 1)]
    b = w.add_body(name='g1', pos=(0, 0, 0.67))
    g(b, BX, [0.03, 0.42, 0.028], (0, 0, 0), OC)
    c = b.add_body(name='g2')
    g(c, BX, [0.055, 0.05, 0.05], (0, 0, 0), TC)
    d = c.add_body(name='g3')
    g(d, BX, [0.018, 0.018, 0.24], (0.05, 0, 0), STEEL)
    g(d, CY, [0.02, 0.014, 0], (0.05, 0, -0.25), VC)


def big(sp):
    """an industrial 6-axis arm of our own"""
    w = sp.worldbody
    g(w, CY, [0.13, 0.05, 0], (0, 0, 0.05), DARK)
    a = w.add_body(name='a1', pos=(0, 0, 0.10))
    g(a, CY, [0.11, 0.06, 0], (0, 0, 0.06), OC)
    g(a, BX, [0.09, 0.07, 0.09], (0.02, 0, 0.14), OC)
    b = a.add_body(name='a2', pos=(0.06, 0.0, 0.19))
    g(b, CY, [0.075, 0.10, 0], (0, 0, 0), DARK, quat(rx(pi / 2)))
    g(b, BX, [0.045, 0.045, 0.20], (0, 0, 0.20), OC)
    c = b.add_body(name='a3', pos=(0, 0, 0.42))
    g(c, CY, [0.065, 0.09, 0], (0, 0, 0), DARK, quat(rx(pi / 2)))
    g(c, BX, [0.10, 0.06, 0.055], (-0.02, 0, 0.05), OC)
    g(c, CY, [0.042, 0.15, 0], (0.20, 0, 0.05), OC, quat(ry(pi / 2)))
    e = c.add_body(name='a5', pos=(0.37, 0, 0.05))
    g(e, CY, [0.035, 0.045, 0], (0, 0, 0), DARK, quat(rx(pi / 2)))
    g(e, CY, [0.026, 0.04, 0], (0.05, 0, 0), STEEL, quat(ry(pi / 2)))
    g(e, CY, [0.04, 0.012, 0], (0.10, 0, 0), VC, quat(ry(pi / 2)))


# FIGURE B2_part1_slide06_topic1_types.gif
#        B2, part 1, slide 6 "Six families of arms" | topic B2.1 Arm types | book: Figure 12.1 (page 176)
#        only this one: python3 B2/B2_part1_animations_robot_types.py types
if do('types'):
    PW, PH = 400, 300
    N = 96
    T = []

    def pan(sp, v, f):
        R = look(sp, PW, PH, v)
        o = []
        [(f(R, 2 * pi * k / N), o.append(over(R.frame(), PB))) for k in range(N)]
        R.r.close()
        return o

    sp = mujoco.MjSpec()
    floor(sp)
    big(sp)

    def fa(R, u):
        setb(R, 'a1', R=rz(0.9 * s_(u)))
        setb(R, 'a2', R=ry(0.35 + 0.35 * s_(u + 1)))
        setb(R, 'a3', R=ry(-0.25 - 0.45 * s_(u + 1.2)))
        setb(R, 'a5', R=ry(1.2 + 0.3 * c_(u)))

    T.append(('6 axes', 'goes almost everywhere', pan(sp, ([0.10, 0, 0.42], 2.05, 140, -16), fa)))
    sp = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda_nohand.xml')
    [sp.delete(k) for k in list(sp.keys)]
    floor(sp)
    mp = sp.compile()
    dp = mujoco.MjData(mp)
    sid = mujoco.mj_name2id(mp, mujoco.mjtObj.mjOBJ_SITE, 'attachment_site')
    qh = np.array([0, -0.35, 0, -2.1, 0, 1.75, 0.785])
    dp.qpos[:7] = qh
    mujoco.mj_kinematics(mp, dp)
    p0 = dp.site_xpos[sid].copy()
    R0 = dp.site_xmat[sid].reshape(3, 3).copy()
    Jp = np.zeros((3, mp.nv))
    Jr = Jp.copy()
    QN = []
    for sg in (1, -1):  # self motion: hand still, elbow swings
        q = qh.copy()
        L = [q.copy()]
        for k in range(260):
            dp.qpos[:7] = q
            mujoco.mj_kinematics(mp, dp)
            mujoco.mj_comPos(mp, dp)
            mujoco.mj_jacSite(mp, dp, Jp, Jr, sid)
            J_ = np.vstack([Jp, Jr])[:, :7]
            U, S_, Vt = np.linalg.svd(J_)
            n = Vt[-1]
            n = n * np.sign(n[0]) * sg
            e = np.r_[p0 - dp.site_xpos[sid], Rot.from_matrix(R0 @ dp.site_xmat[sid].reshape(3, 3).T).as_rotvec()]
            q = q + n * 0.006 + np.linalg.pinv(J_) @ e
            L.append(q.copy())
        QN.append(L)
    ALL = QN[1][::-1] + QN[0][1:]
    mid = len(QN[1]) - 1
    print('elbow swing deg q1', np.degrees(ALL[0][0] - ALL[-1][0]))

    def f7(R, u):
        R.d.qpos[:7] = ALL[int(mid + 255 * s_(u))]

    T.append(('7 axes', 'the elbow moves, the hand rests', pan(sp, ([0.14, 0, 0.42], 2.0, 140, -16), f7)))
    np.save((ROOT + '/B2/intermediate/null.npy'), np.array(ALL))
    sp = ursp(False)
    floor(sp)
    qa = np.radians([200, -100, 95, -85, -90, 0])

    def fc(R, u):
        R.d.qpos[:6] = qa + np.radians([40 * s_(u), 14 * s_(u + 1), 24 * s_(u + 1), 10 * s_(u), 0, 0])

    T.append(('cobot', 'light, may work near people', pan(sp, ([0.12, 0, 0.36], 1.95, 140, -16), fc)))
    sp = mujoco.MjSpec()
    floor(sp)
    scara(sp)

    def fs(R, u):
        setb(R, 's1', R=rz(0.9 * s_(u)))
        setb(R, 's2', R=rz(-0.9 - 0.6 * c_(u)))
        setb(R, 's3', (0.25, 0, -0.06 - 0.05 * c_(2 * u)))

    T.append(('SCARA', 'fast and stiff downwards', pan(sp, ([0.16, 0, 0.21], 1.55, 140, -22), fs)))
    sp = mujoco.MjSpec()
    floor(sp, 0.9)
    D = Delta(sp, 1.0)

    def fd(R, u):
        assert D.set(R, (0.20 * s_(u), 0.16 * s_(2 * u), 0.22 + 0.07 * c_(4 * u)))

    T.append(('delta', 'motors stay on the ceiling', pan(sp, ([0, 0, 0.56], 2.7, 140, -12), fd)))
    sp = mujoco.MjSpec()
    floor(sp, 0.9)
    gantry(sp)

    def fg(R, u):
        setb(R, 'g1', (0.28 * s_(u), 0, 0.67))
        setb(R, 'g2', (0, 0.26 * s_(2 * u), 0))
        setb(R, 'g3', (0, 0, -0.08 - 0.10 * c_(4 * u)))

    T.append(('gantry', 'three straight axes, any size', pan(sp, ([0, 0, 0.36], 2.3, 140, -22), fg)))
    fr = []
    for k in range(N):
        im = np.full((772, 1240, 3), 255, np.uint8)
        for i, (a, b, f) in enumerate(T):
            x, y = (i % 3) * 414, (i // 3) * 390
            c = Cv(412, 382)
            c.rrect(1, 1, 410, 380, 16, fill=LT)
            pm = c.arr()
            pm[78:378, 6:406] = f[k]
            c = from_arr(pm)
            c.text(18, 38, a, 34, INK, True)
            c.text(18, 70, b, 25, GRY)
            im[y : y + 382, x : x + 412] = c.arr()
        fr.append(im)
    write_gif(fr, GIF + 'B2_part1_slide06_topic1_types.gif', 16, 160)

# FIGURE B2_part1_slide09_topic1_delta.gif
#        B2, part 1, slide 9 "Delta: leave the motors on the ceiling" | topic B2.1 Arm types
#        only this one: python3 B2/B2_part1_animations_robot_types.py delta
if do('delta'):
    W, H = 1240, 640
    sp = mujoco.MjSpec()
    g(sp.worldbody, BX, [0.55, 0.16, 0.012], (0, 0, 0.0), (0.30, 0.35, 0.40, 1))
    D = Delta(sp, 1.02)
    boxes = []
    for i in range(5):
        b = sp.worldbody.add_body(name=f'k{i}')
        g(b, BX, [0.022, 0.022, 0.012], (0, 0, 0), AC)
    v = ([0.0, 0, 0.52], 2.75, 115, -9)
    R = look(sp, 860, H, v, 28)
    P = Cam(*v, 28, 860, H)
    N = 48
    fr = []
    a, h = 0.1525, 0.025

    def cyc(u):  # out and back 25/305/25 with rounded corners
        def leg(w):
            w = quintic(w)
            s = w * (2 * h + 2 * a)
            return (-a, min(s, h)) if s < h else (-a + (s - h), h) if s < h + 2 * a else (a, h - (s - h - 2 * a))

        return leg(u * 2) if u < 0.5 else leg(2 - u * 2)

    tr = [P((cyc(k / 200)[0], 0, 0.106 + cyc(k / 200)[1] - 0.03)) for k in range(201)]
    for k in range(N):
        u = k / N
        x, z = cyc(u)
        D.set(R, (x, 0, 0.106 + z))
        [setb(R, f'k{i}', (-0.1525 if i == 0 else 0.1525 if i == 1 else 2, 0, 0.024) if not (i == 0 and u < 0.5) else (x, 0, 0.024 + z)) for i in range(5)]
        setb(R, 'k0', (x, 0, 0.024 + z) if u < 0.5 else (a, 0, 0.024))
        setb(R, 'k1', (9, 9, 0))
        im = np.full((H, W, 3), 255, np.uint8)
        im[:, :860] = over(R.frame(), PB)
        c = from_arr(im)
        c.line(tr, ACT, 4, 0.8, [4, 10])
        c.rrect(872, 1, 366, H - 2, 18, fill=LT)
        c.text(894, 52, '25 up, 305 across,', 32, INK, True)
        c.text(894, 90, '25 down, and back', 32, INK, True)
        c.text(894, 128, '(millimetres)', 28, GRY)
        c.text(894, 230, 'one cycle', 28, GRY)
        c.text(894, 290, '0.30 s', 60, ACT, True)
        c.text(894, 330, f'now: {u*.30*1000:.0f} ms', 28, GRY)
        c.text(894, 440, 'per minute', 28, GRY)
        c.text(894, 500, '200 cycles', 60, INK, True)
        c.text(894, 590, 'shown 10 × slower', 28, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'B2_part1_slide09_topic1_delta.gif', 16, 128)

# FIGURE B2_part1_slide05_topic1_opener.gif
#        B2, part 1, slide 5 "Which arm for which job?" | topic B2.1 Arm types
#        only this one: python3 B2/B2_part1_animations_robot_types.py o1
if do('o1'):
    S = 900
    sp = mujoco.MjSpec()
    D = Delta(sp, 1.0)
    v = ([0, 0, 0.60], 3.0, 128, -10)
    R = look(sp, S, S, v)
    N = 80
    fr = []
    P = Cam(*v, 28, S, S)
    f = lambda u: (0.21 * s_(u), 0.17 * s_(2 * u), 0.20 + 0.06 * c_(4 * u))
    tr = [P(np.array(f(2 * pi * k / 160)) - [0, 0, 0.075]) for k in range(161)]
    for k in range(N):
        assert D.set(R, f(2 * pi * k / N))
        c = from_arr(over(R.frame(), DKB))
        c.line(tr, AMB, 4, 0.8, [3, 11])
        fr.append(c.arr())
    write_gif(fr, GIF + 'B2_part1_slide05_topic1_opener.gif', 18, 128)

# FIGURE B2_part1_slide10_topic1_seven.gif
#        B2, part 1, slide 10 "With seven axes, the elbow is free" | topic B2.1 Arm types | book: Figure 12.3 (page 177)
#        only this one: python3 B2/B2_part1_animations_robot_types.py seven
if do('seven'):
    W, H = 1240, 620
    ALL = np.load((ROOT + '/B2/intermediate/null.npy'))
    sp = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda_nohand.xml')
    [sp.delete(k) for k in list(sp.keys)]
    floor(sp)
    b = sp.worldbody.add_body(name='x', pos=(0.3, 0.3, 0.3))
    mp = sp.compile()
    v = ([0.18, 0, 0.42], 2.3, 118, -14)
    R = look(sp, 820, H, v)
    P = Cam(*v, 28, 820, H)
    eb = mujoco.mj_name2id(R.m, mujoco.mjtObj.mjOBJ_BODY, 'link4')
    sid = mujoco.mj_name2id(R.m, mujoco.mjtObj.mjOBJ_SITE, 'attachment_site')
    N = 90
    fr = []
    E = []
    hd = []
    for q in ALL[::6]:
        R.d.qpos[:7] = q
        mujoco.mj_kinematics(R.m, R.d)
        E.append(R.d.xpos[eb].copy())
        hd.append(R.d.site_xpos[sid].copy())
    print('hand moves mm', 1000 * np.ptp(np.array(hd), axis=0).max(), 'elbow moves cm', 100 * np.linalg.norm(E[0] - E[-1]))
    L = [P(e) for e in E]
    for k in range(N):
        u = 2 * pi * k / N
        i = int(260 + 255 * s_(u))
        R.d.qpos[:7] = ALL[i]
        f = over(R.frame(), PB)
        im = np.full((H, W, 3), 255, np.uint8)
        im[:, :820] = f
        c = from_arr(im)
        c.line(L, AMB, 6, 0.9, [4, 12])
        p = P(hd[0])
        c.circ(*p, 15, stroke=ACT, w=6)
        c.rrect(832, 1, 406, H - 2, 18, fill=LT)
        c.text(856, 60, 'The hand', 32, ACT, True)
        c.text(856, 100, 'does not move', 32, INK)
        c.text(856, 190, 'The elbow', 32, INK, True)
        c.text(856, 230, 'swings aside', 32, INK)
        q = np.degrees(ALL[i])
        [
            (
                c.text(856, 300 + i_ * 40, f'joint {i_+1}', 28, GRY),
                c.rrect(960, 280 + i_ * 40, 240, 24, 6, fill=(0.86, 0.89, 0.92)),
                c.rrect(960 + 120 + min(0, q[i_] * 0.66), 280 + i_ * 40, abs(q[i_] * 0.66) + 3, 24, 6, fill=SENSE),
            )
            for i_ in range(7)
        ]
        fr.append(c.arr())
    write_gif(fr, GIF + 'B2_part1_slide10_topic1_seven.gif', 18, 128)
