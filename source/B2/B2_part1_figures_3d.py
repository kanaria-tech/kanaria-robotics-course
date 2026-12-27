"""New 3D pictures and animations of deck B2_1. Needs B2_part1_numbers_all.py first (paths, times, torques).
python3 B2/B2_part1_figures_3d.py            all of them
python3 B2/B2_part1_figures_3d.py parts six  only these"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

w_ = sys.argv[1:]
sys.argv = [sys.argv[0], '-']
from B2_part1_motion_planning import *
from B2_part1_animations_robot_types import look, floor, big, scara, gantry, Delta, STEEL, LGT

do = do_(w_)
N_ = json.load(open(ROOT + '/B2/B2_part1_numbers_all.json'))
IM = ROOT + '/B2/intermediate/'
OK_, NO_ = GRN, ACT


def tag(c, p, t, to=None, col=INK, size=33, al='l', bg=(1, 1, 1)):
    """a label with a line to the point it names"""
    k = c.c
    k.select_font_face('Carlito', 0, 1)
    k.set_font_size(size)
    w = k.text_extents(t)[4]
    x = p[0] - (w / 2 if al == 'c' else w if al == 'r' else 0)
    if to is not None:
        ex = min(max(to[0], x), x + w)
        ey = p[1] - size * 0.32
        ex = x - 8 if to[0] < x else x + w + 8 if to[0] > x + w else ex
        ey = ey if ex in (x - 8, x + w + 8) else p[1] + 12 if to[1] > p[1] else p[1] - size
        c.line([(ex, ey), to], col, 3)
        c.circ(*to, 7, fill=col)
    c.rrect(x - 9, p[1] - size * 0.80, w + 18, size * 1.08, 8, fill=bg, a=0.82)
    c.text(x, p[1], t, size, col, True)


def canvas(W, H, im, x=0, y=0):
    a = np.full((H, W, 3), 255, np.uint8)
    a[y : y + im.shape[0], x : x + im.shape[1]] = im
    return from_arr(a)


def wr(c, fn):
    cv2.imwrite(AS + fn, c.arr()[..., ::-1], [1, 93])
    print(fn, c.w, c.h)


def dot(c, p, r, col):
    c.circ(p[0], p[1], r, fill=col, stroke=WHITE, w=3)


# FIGURE B2_part1_topic0_row.jpg
#        B2, part 1, "More than five million robots" (opening): a row of industrial arms along a line, own drawing
#        only this one: python3 B2/B2_part1_figures_3d.py row
if do('row'):
    sp = mujoco.MjSpec()
    w = sp.worldbody
    g(w, BX, [6.0, 3.2, 0.01], (1.2, 0.0, -0.0101), (0.42, 0.48, 0.53, 1))
    g(w, BX, [6.0, 0.30, 0.10], (1.2, 0.0, 0.10), (0.27, 0.32, 0.37, 1))
    for i in range(8):  # car bodies made of simple shapes
        x = -2.4 + i * 1.02
        g(w, BX, [0.36, 0.22, 0.055], (x, 0, 0.27), (0.80, 0.84, 0.87, 1))
        g(w, EL, [0.24, 0.20, 0.13], (x - 0.03, 0, 0.32), (0.88, 0.91, 0.93, 1))
        for sx in (-1, 1):
            g(w, CY, [0.075, 0.232, 0], (x + sx * 0.22, 0, 0.235), DARK, quat(rx(pi / 2)))

    def arm_(x, y, yaw, a, b, c, col):
        B = lambda par, pos, R: par.add_body(pos=pos, quat=quat(R))
        o = B(w, (x, y, 0), rz(yaw))
        g(o, CY, [0.13, 0.05, 0], (0, 0, 0.05), DARK)
        g(o, CY, [0.11, 0.06, 0], (0, 0, 0.16), col)
        g(o, BX, [0.09, 0.07, 0.09], (0.02, 0, 0.24), col)
        p = B(o, (0.06, 0, 0.29), ry(a))
        g(p, CY, [0.075, 0.10, 0], (0, 0, 0), DARK, quat(rx(pi / 2)))
        g(p, BX, [0.045, 0.045, 0.20], (0, 0, 0.20), col)
        q = B(p, (0, 0, 0.42), ry(b))
        g(q, CY, [0.065, 0.09, 0], (0, 0, 0), DARK, quat(rx(pi / 2)))
        g(q, BX, [0.10, 0.06, 0.055], (-0.02, 0, 0.05), col)
        g(q, CY, [0.042, 0.15, 0], (0.20, 0, 0.05), col, quat(ry(pi / 2)))
        e = B(q, (0.37, 0, 0.05), ry(c))
        g(e, CY, [0.035, 0.045, 0], (0, 0, 0), DARK, quat(rx(pi / 2)))
        g(e, CY, [0.026, 0.05, 0], (0.06, 0, 0), STEEL, quat(ry(pi / 2)))
        g(e, CY, [0.04, 0.012, 0], (0.12, 0, 0), VC, quat(ry(pi / 2)))
        g(e, CP, [0.010, 0.04, 0], (0.17, 0, 0), STEEL, quat(ry(pi / 2)))

    r = np.random.default_rng(3)
    for i in range(7):
        for sd in (-1, 1):
            arm_(-2.0 + i * 1.02 + (0.12 if sd > 0 else 0), sd * 0.78, -sd * pi / 2 + r.uniform(-0.35, 0.35), 0.15 + r.uniform(-0.15, 0.30), 0.30 + r.uniform(-0.2, 0.25), 0.7 + r.uniform(-0.3, 0.3), OC if (i + (sd > 0)) % 3 else AC)
    R = look(sp, 1240, 660, ([-0.1, 0.05, 0.36], 4.2, 28, -21), 32)
    cv2.imwrite(AS + 'B2_part1_topic0_row.jpg', over(R.frame(), PB)[..., ::-1], [1, 92])
    R.r.close()

# FIGURE B2_part1_topic1_parts.jpg
#        B2, part 1, "An arm is a chain of joints" | topic B2.1 Arm types
#        only this one: python3 B2/B2_part1_figures_3d.py parts
if do('parts'):
    W, H = 1240, 880
    sp = ursp(True)
    floor(sp, 0.8)
    v = ([0.27, -0.02, 0.36], 1.95, 72, -9)
    R = look(sp, W, H, v)
    P = Cam(*v, 28, W, H)
    q = np.radians([180, -115, 105, -80, -90, 0])
    R.d.qpos[:6] = q
    c = from_arr(over(R.frame(), PB))
    J_ = {n: np.array(P(R.d.joint(n + '_joint').xanchor)) for n in ('shoulder_pan', 'shoulder_lift', 'elbow', 'wrist_1', 'wrist_2', 'wrist_3')}
    off = dict(shoulder_pan=(0, 44), shoulder_lift=(0, -6), elbow=(0, 0), wrist_1=(0, 0), wrist_2=(0, 0), wrist_3=(0, 0))
    print({k: tuple(int(x) for x in v_) for k, v_ in J_.items()})
    fl, b0 = np.array(P(R.d.site('attachment_site').xpos)), np.array(P((0, 0, 0.02)))
    print('flange', fl, 'base', b0)
    J_ = {k: v_ + off[k] for k, v_ in J_.items()}
    ua, fa = (J_['shoulder_lift'] + J_['elbow']) / 2, (J_['elbow'] + J_['wrist_1']) / 2
    lab = lambda p, t, to, al='l': tag(c, tuple(p), t, tuple(to), INK, 36, al)
    lab(b0 + (170, 20), 'base', b0 + (66, 6))
    lab(ua + (100, 96), 'link (upper arm)', ua + (40, 20))
    lab(fa + (0, -110), 'link (forearm)', fa + (0, -26), 'c')
    lab(fl + (110, 6), 'flange', fl + (36, 0))
    lab(fl + (110, 150), 'gripper', fl + (30, 100))
    lab(J_['wrist_3'] + (40, -120), 'wrist: joints 4, 5, 6', J_['wrist_2'] + (16, -34), 'c')
    for i, n in enumerate(J_):
        dot(c, J_[n], 23, SENSE)
        c.text(J_[n][0], J_[n][1] + 12, str(i + 1), 34, WHITE, True, 'c')
    wr(c, 'B2_part1_topic1_parts.jpg')
    R.r.close()

# FIGURE B2_part1_topic1_six.gif
#        B2, part 1, "A hand needs six numbers" | topic B2.1 Arm types
#        only this one: python3 B2/B2_part1_figures_3d.py six
if do('six'):
    W, H, V = 1240, 640, 800
    sp = ursp(True)
    floor(sp)
    b = sp.worldbody.add_body(name='ax', pos=(0.5, 0, 0.3))
    axes(sp, b, 0.17, 0.006)
    v = ([0.30, 0.02, 0.30], 1.95, 128, -20)
    R = look(sp, V, H, v)
    A = Arm(ursp(True), 0.145)
    p0 = np.array([0.50, -0.02, 0.32])
    R0 = DOWN
    q = A.ik(np.radians([185, -95, 95, -90, -90, 5]), p0, R0)
    F = 16
    fr = []
    names = ('x', 'y', 'z', 'about x', 'about y', 'about z')
    cols = [RGBX[i % 3][:3] for i in range(6)]
    for i in range(6):
        for k in range(F):
            s = s_(2 * pi * k / F)
            e = np.eye(3)[i % 3]
            p = p0 + (0.11 * s * e if i < 3 else 0)
            Rr = Rot.from_rotvec(e * math.radians(32) * s).as_matrix() @ R0 if i > 2 else R0
            q2 = A.ik(q, p, Rr)
            assert q2 is not None
            q = q2
            R.d.qpos[:6] = q
            setb(R, 'ax', p, Rr @ DOWN.T)
            im = over(R.frame(), PB)
            c = canvas(W, H, im)
            c.rrect(V + 12, 1, W - V - 14, H - 2, 18, fill=LT)
            for j in range(6):
                if j % 3 == 0:
                    c.text(V + 36, 50 + (j // 3) * 310, ('Where is the hand?', 'How is it turned?')[j // 3], 34, INK, True)
                y = 112 + (j // 3) * 310 + (j % 3) * 70
                c.text(V + 36, y + 11, names[j], 32, cols[j] if j == i else GRY, j == i)
                c.rrect(V + 160, y - 12, 240, 24, 8, fill=(0.86, 0.89, 0.92))
                val = s if j == i else 0
                x0 = V + 280
                c.rrect(min(x0, x0 + 116 * val) - 4, y - 12, abs(116 * val) + 8, 24, 6, fill=cols[j] if j == i else GRY)
            fr.append(c.arr())
    j = 4
    write_gif(fr[j:] + fr[:j], GIF + 'B2_part1_topic1_six.gif', 12, 128)
    R.r.close()

# FIGURE B2_part1_topic1_chains.gif
#        B2, part 1, "Arms made of a chain of turning joints" | topic B2.1 Arm types
# FIGURE B2_part1_topic1_others.gif
#        B2, part 1, "Three special builds" | topic B2.1 Arm types
#        only these: python3 B2/B2_part1_figures_3d.py families
if do('families'):
    PW, PH, N = 480, 400, 72

    def pan(sp, v, f):
        R = look(sp, PW, PH, v)
        o = []
        for k in range(N):
            f(R, 2 * pi * k / N)
            o.append(over(R.frame(), PB))
        R.r.close()
        return o

    def put(T, fn):
        fr = []
        for k in range(N):
            im = np.full((PH + 60, 1460, 3), 255, np.uint8)
            for i, (a, f) in enumerate(T):
                c = Cv(PW + 2, PH + 60)
                c.rrect(1, 1, PW, PH + 58, 16, fill=LT)
                pm = c.arr()
                pm[56 : 56 + PH - 2, 3 : PW - 1] = f[k][: PH - 2, 2 : PW - 2]
                c = from_arr(pm)
                c.text(18, 42, a, 38, INK, True)
                im[:, i * 489 : i * 489 + PW + 2] = c.arr()
            fr.append(im)
        write_gif(fr, GIF + fn, 13, 128)

    T = []
    sp = mujoco.MjSpec()
    floor(sp)
    big(sp)

    def fa(R, u):
        setb(R, 'a1', R=rz(0.9 * s_(u)))
        setb(R, 'a2', R=ry(0.35 + 0.35 * s_(u + 1)))
        setb(R, 'a3', R=ry(-0.25 - 0.45 * s_(u + 1.2)))
        setb(R, 'a5', R=ry(1.2 + 0.3 * c_(u)))

    T.append(('6 axes', pan(sp, ([0.16, 0, 0.42], 2.75, 140, -16), fa)))
    sp = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda_nohand.xml')
    [sp.delete(k) for k in list(sp.keys)]
    floor(sp)
    ALL = np.load(IM + 'null.npy')

    def f7(R, u):
        R.d.qpos[:7] = ALL[int(260 + 255 * s_(u))]

    T.append(('7 axes', pan(sp, ([0.14, 0, 0.42], 2.0, 140, -16), f7)))
    sp = ursp(False)
    floor(sp)
    qa = np.radians([200, -100, 95, -85, -90, 0])

    def fc(R, u):
        R.d.qpos[:6] = qa + np.radians([40 * s_(u), 14 * s_(u + 1), 24 * s_(u + 1), 10 * s_(u), 0, 0])

    T.append(('Cobot', pan(sp, ([0.12, 0, 0.44], 2.35, 140, -16), fc)))
    put(T, 'B2_part1_topic1_chains.gif')
    T = []
    sp = mujoco.MjSpec()
    floor(sp)
    scara(sp)

    def fs(R, u):
        setb(R, 's1', R=rz(0.9 * s_(u)))
        setb(R, 's2', R=rz(-0.9 - 0.6 * c_(u)))
        setb(R, 's3', (0.25, 0, -0.06 - 0.05 * c_(2 * u)))

    T.append(('SCARA', pan(sp, ([0.16, 0, 0.23], 2.0, 140, -22), fs)))
    sp = mujoco.MjSpec()
    floor(sp, 0.9)
    D = Delta(sp, 1.0)

    def fd(R, u):
        assert D.set(R, (0.20 * s_(u), 0.16 * s_(2 * u), 0.22 + 0.07 * c_(4 * u)))

    T.append(('Delta', pan(sp, ([0, 0, 0.56], 2.7, 140, -12), fd)))
    sp = mujoco.MjSpec()
    floor(sp, 0.9)
    gantry(sp)

    def fg(R, u):
        setb(R, 'g1', (0.28 * s_(u), 0, 0.67))
        setb(R, 'g2', (0, 0.26 * s_(2 * u), 0))
        setb(R, 'g3', (0, 0, -0.08 - 0.10 * c_(4 * u)))

    T.append(('Gantry', pan(sp, ([0, 0, 0.32], 2.5, 140, -22), fg)))
    put(T, 'B2_part1_topic1_others.gif')

# FIGURE B2_part1_topic1_stretch.gif
#        B2, part 1, "Payload: the same 5 kg, near and far" | topic B2.1 Arm types
#        only this one: python3 B2/B2_part1_figures_3d.py stretch
if do('stretch'):
    W, H, V = 1240, 640, 800
    sp = ursp(False)
    floor(sp)
    w3 = [b for b in sp.bodies if b.name == 'wrist_3_link'][0]
    g(w3, BX, [0.043, 0.043, 0.043], (0, 0.16, 0), AC)
    v = ([0.36, -0.06, 0.32], 2.15, 98, -10)
    R = look(sp, V, H, v)
    P = Cam(*v, 28, V, H)
    B = Arm(ursp(False), 0.06)
    a5, a0 = (np.array(N_['torque_shoulder'][k]) for k in ('5', '0'))
    q = np.radians([180, -120, 140, -110, -90, 0])
    QS = {}
    for r_ in np.arange(0.30, 0.801, 0.02):
        q = B.ik(q, np.array([r_, -0.133, 0.30]), DOWN)
        QS[round(float(r_), 2)] = q
    rs_ = sorted(QS)
    M = np.array([QS[r_] for r_ in rs_])
    fr = []
    N = 60
    for k in range(N):
        r_ = 0.55 - 0.25 * c_(2 * pi * k / N)
        R.d.qpos[:6] = [np.interp(r_, rs_, M[:, j]) for j in range(6)]
        c = canvas(W, H, over(R.frame(), PB))
        t5, t0 = np.interp(r_, a5[:, 0], a5[:, 1]), np.interp(r_, a0[:, 0], a0[:, 1])
        y = P((0, -0.13, 0))[1] + 26
        x0, x1 = P((0, -0.133, 0.0))[0], P((r_, -0.133, 0.0))[0]
        c.arrow(x0, y, x1, y, INK, 5, 20)
        c.arrow(x1, y, x0, y, INK, 5, 20)
        c.rrect((x0 + x1) / 2 - 62, y - 25, 124, 46, 10, fill=tuple(v_ / 255 for v_ in PB))
        c.text((x0 + x1) / 2, y + 11, f'{100*r_:.0f} cm', 36, INK, True, 'c')
        c.rrect(V + 12, 1, W - V - 14, H - 2, 18, fill=LT)
        c.text(V + 36, 48, 'The shoulder motor holds', 32, INK, True)
        c.text(V + 36, 122, f'{t5:.0f} Nm', 66, ACT, True)
        X, Y0, Y1 = V + 60, 590, 170  # bar: 0..150 Nm
        f = lambda t: Y0 - (Y0 - Y1) * t / 150
        c.rrect(X, Y1, 110, Y0 - Y1, 8, fill=(0.86, 0.89, 0.92))
        if t0 > 0.5:
            c.rrect(X, f(t0), 110, Y0 - f(t0), 4, fill=GRY)
        c.rrect(X, f(t5), 110, f(max(t0, 0)) - f(t5), 4, fill=ACT)
        c.line([(X - 14, Y1), (X + 124, Y1)], INK, 5)
        c.text(X + 136, Y1 + 11, 'max. 150 Nm', 31, INK, True)
        ya, yl = max(min((f(t0) + Y0) / 2, 575), 300) + 10, (f(t5) + f(t0)) / 2 + 10
        yl = min(yl, ya - 42)
        c.text(X + 136, yl, f'load 5 kg: {t5-t0:.0f}', 31, ACT, True)
        c.text(X + 136, ya, f'arm itself: {round(t0) + 0}'.replace('-', '−'), 31, GRY, True)
        fr.append(c.arr())
    j = N // 2
    write_gif(fr[j:] + fr[:j], GIF + 'B2_part1_topic1_stretch.gif', 12, 128)
    R.r.close()

# FIGURE B2_part1_topic2_rough.gif
#        B2, part 1, "First roughly, then exactly" | topic B2.2 Motion planning with MoveIt 2
#        only this one: python3 B2/B2_part1_figures_3d.py rough
if do('rough'):
    W, H, V = 1240, 640, 820
    sp = ursp(True)
    scenery(sp.worldbody, False)
    v = ([0.34, 0.0, 0.32], 2.15, 146, -22)
    R = look(sp, V, H, v)
    P = Cam(*v, 28, V, H)
    m, d = A0.m, A0.d
    G_ = [i for i in range(m.ngeom) if m.geom_contype[i]]
    par = m.body_parentid

    def needed(a, b):
        A, B = m.geom_bodyid[a], m.geom_bodyid[b]
        if A == B or (par[A] == B and A > 0) or (par[B] == A and B > 0):
            return False
        return not (min(A, B) == 0 and max(A, B) <= 2)

    PR = [(a, b) for k, a in enumerate(G_) for b in G_[k + 1 :] if needed(a, b)]
    Q1 = np.array([q0 + (q1 - q0) * quintic(k / 59) for k in range(60)])
    hit = [k for k in range(60) if A0.hit(Q1[k])][0]
    fr = []
    E = [(0, 1), (1, 3), (3, 2), (2, 0), (4, 5), (5, 7), (7, 6), (6, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
    for k in list(range(6, hit + 1)):
        c = canvas(W, H, over((R.d.qpos.__setitem__(slice(0, 6), Q1[k]), R.frame())[1], PB))
        d.qpos[A0.A.qa] = Q1[k]
        mujoco.mj_kinematics(m, d)
        mujoco.mj_comPos(m, d)
        bx = {}
        for i in G_:
            h_ = m.geom_aabb[i][3:]
            Rm = d.geom_xmat[i].reshape(3, 3)
            cc, hh = d.geom_xpos[i] + Rm @ m.geom_aabb[i][:3], np.abs(Rm) @ h_
            bx[i] = (cc - hh, cc + hh)
        left = [(a, b) for a, b in PR if (bx[a][0] <= bx[b][1]).all() and (bx[b][0] <= bx[a][1]).all()]
        red = {i for p in left for i in p}
        for i in G_:
            if m.geom_bodyid[i] == 0 and m.geom_size[i][0] > 0.5:
                continue  # the floor
            lo, hi = bx[i]
            C8 = [P((lo[0] if a else hi[0], lo[1] if b else hi[1], lo[2] if e else hi[2])) for a in (0, 1) for b in (0, 1) for e in (0, 1)]
            for a, b in E:
                c.line([C8[a], C8[b]], ACT if i in red else SENSE, 5 if i in red else 3, 0.95 if i in red else 0.6)
        h = A0.hit(Q1[k])
        c.rrect(V + 12, 1, W - V - 14, H - 2, 18, fill=LT)
        x = V + 34
        c.text(x, 50, '1  Roughly: boxes', 34, INK, True)
        c.text(x, 96, f'{len(PR)} pairs to compare', 30, GRY)
        c.text(x, 176, str(len(left)), 74, ACT if left else GRN, True)
        c.text(x + 60 + 22 * (len(str(len(left))) > 1), 172, 'pairs of boxes overlap', 29, INK)
        c.line([(x, 215), (W - 26, 215)], LINE, 3)
        c.text(x, 270, '2  Exactly: these pairs', 34, INK, True)
        nm = lambda b_: {0: 'scene', 1: 'base', 2: 'shoulder', 3: 'upper arm', 4: 'forearm', 5: 'wrist 1', 6: 'wrist 2', 7: 'wrist 3'}.get(int(b_), str(b_))
        g_n = lambda i: ('tool' if m.geom(i).name == 'tool' else nm(m.geom_bodyid[i] - (m.body('shoulder_link').id - 2)) if m.geom_bodyid[i] else ('floor' if m.geom_size[i][0] > 0.5 else 'top board' if m.geom_size[i][2] < 0.05 else 'wall'))
        for j, (a, b) in enumerate(left[:5]):
            c.text(x, 314 + j * 41, f'{g_n(b)} – {g_n(a)}', 30, GRY)
        c.rrect(x, 520, 350, 84, 14, fill=ACT if h else GRN)
        c.text(x + 175, 575, 'they touch' if h else 'no contact', 38, WHITE, True, 'c')
        fr.append(c.arr())
        if k == hit:
            print('last frame pairs', [(g_n(b), g_n(a)) for a, b in left])
    write_gif(fr, GIF + 'B2_part1_topic2_rough.gif', 6, 144, hold_last=14, hold_first=4)
    R.r.close()

# FIGURE B2_part1_topic2_runs.jpg
#        B2, part 1, "The same question, one hundred answers" | topic B2.2 Motion planning with MoveIt 2
#        only this one: python3 B2/B2_part1_figures_3d.py runs
if do('runs'):
    W, H = 1240, 800
    sp = ursp(True)
    scenery(sp.worldbody, False)
    v = ([0.36, 0.0, 0.40], 2.35, 160, -26)
    R = look(sp, W, H, v)
    P = Cam(*v, 28, W, H)
    R.d.qpos[:6] = q0
    c = from_arr(over(R.frame(), PB))
    R.r.enable_depth_rendering()
    R.r.update_scene(R.d, R.cam, R.opt)
    Z = cv2.resize(R.r.render(), (W, H), interpolation=cv2.INTER_NEAREST)
    R.r.disable_depth_rendering()
    X = pickle.load(open(IM + 'runs100.pkl', 'rb'))
    T_ = [x['t'][2] for x in X]
    a, b = int(np.argmin(T_)), int(np.argmax(T_))

    def draw(x, col, wd, al):
        L = [A0.A.fk(q)[0] for q in dens(x['r'], 0.02)]
        for u, w__ in zip(L, L[1:]):
            p, p2 = P(u), P(w__)
            z = (np.array(w__) - P.c) @ P.f
            i, j = int(np.clip(p2[1], 0, H - 1)), int(np.clip(p2[0], 0, W - 1))
            vis = z < Z[i, j] + 0.02
            c.line([p, p2], col, wd if vis else max(2, wd * 0.5), al if vis else al * 0.22)

    [draw(x, THINK, 2.4, 0.42) for i, x in enumerate(X) if i not in (a, b)]
    draw(X[b], ACT, 7, 1)
    draw(X[a], GRN, 7, 1)
    for q, t, off in ((q0, 'start', (-40, 60)), (q1, 'goal', (40, 60))):
        p = P(A0.A.fk(q)[0])
        dot(c, p, 13, INK)
        tag(c, (p[0] + off[0], p[1] + off[1]), t, None, INK, 36, 'c')
    c.rrect(20, 18, 420, 122, 14, fill=WHITE, a=0.9)
    c.line([(40, 54), (100, 54)], GRN, 8)
    c.text(116, 65, f'fastest: {T_[a]:.1f} s'.replace('.0 ', '.0 '), 34, INK, True)
    c.line([(40, 104), (100, 104)], ACT, 8)
    c.text(116, 115, f'slowest: {T_[b]:.1f} s', 34, INK, True)
    wr(c, 'B2_part1_topic2_runs.jpg')
    R.r.close()

# FIGURE B2_part1_topic2_line.gif
#        B2, part 1, "Joint move or straight move?" | topic B2.2 Motion planning with MoveIt 2
#        only this one: python3 B2/B2_part1_figures_3d.py line
if do('line'):
    X = pickle.load(open(IM + 'line_or_joint.pkl', 'rb'))
    CH = N_['line_or_joint']['chart']
    PW, PH, N = 612, 470, 56
    sp = ursp(True)
    sp2 = floor(sp, 1.0)
    v = ([0.14, 0.0, 0.18], 2.35, 180, -52)
    R = look(sp, PW, PH, v)
    P = Cam(*v, 28, PW, PH)
    A = Arm(ursp(True), 0.18)
    t = np.linspace(0, X['T'], N)
    tt = np.linspace(0, X['T'], len(X['L']))
    F = {}
    for n in 'LP':
        Q = np.array([[np.interp(x, tt, X[n][:, j]) for j in range(6)] for x in t])
        tr = [P(A.fk(q)[0]) for q in Q]
        im = []
        for q in Q:
            R.d.qpos[:6] = q
            im.append(over(R.frame(), PB))
        F[n] = (im, tr)
    fr = []
    for k in range(N):
        a = np.full((PH + 176, 1240, 3), 255, np.uint8)
        for j, (n, T1, key, col) in enumerate((('L', 'Straight move', 'line', ACT), ('P', 'Joint move', 'joint', GRN))):
            c = Cv(PW, PH + 176)
            c.rrect(1, 1, PW - 2, PH + 174, 18, fill=LT)
            pm = c.arr()
            pm[62 : 62 + PH] = F[n][0][k]
            c = from_arr(pm)
            c.text(22, 45, T1, 38, col, True)
            tr = [(p[0], p[1] + 62) for p in F[n][1]]
            c.line(tr, AMB, 4, 0.8, [3, 11])
            c.line(tr[: k + 1], AMB, 7) if k else None
            c.circ(*tr[k], 9, fill=AMB, stroke=INK, w=3)
            s = np.interp(t[k], CH['t'], CH[key])
            c.text(22, PH + 104, 'fastest joint now', 31, GRY)
            c.text(590, PH + 104, f'{s:.0f}°/s', 38, INK, True, 'r')
            c.rrect(22, PH + 124, 568, 30, 8, fill=(0.86, 0.89, 0.92))
            c.rrect(22, PH + 124, max(8, 568 * s / 180), 30, 4, fill=col)
            a[:, j * 628 : j * 628 + PW] = c.arr()
        fr.append(a)
    m_ = N // 2
    fr = [fr[m_]] * 8 + fr[m_:] + [fr[-1]] * 5 + fr[:m_]  # first frame: half way
    write_gif(fr, GIF + 'B2_part1_topic2_line.gif', 11, 144, hold_last=0, hold_first=0)
    R.r.close()

# FIGURE B2_part1_topic4_chain.jpg
#        B2, part 1, "A chain of three gives the block's place" | topic B2.4 Pick and place
#        only this one: python3 B2/B2_part1_figures_3d.py chain
if do('chain'):
    W, H = 1240, 860
    hand, cam, blk = (np.array(x) for x in N_['chain'])
    sp = ursp(True)
    w = sp.worldbody
    g(w, BX, [0.55, 0.42, 0.01], (0.28, -0.12, -0.011), FLOOR)
    b = w.add_body(name='blk', pos=(blk[0], blk[1], 0.0225), quat=quat(rz(0.3)))
    g(b, BX, [0.0225] * 3, (0, 0, 0), OC)
    k = w.add_body(name='cam', pos=tuple(cam + [0, 0, 0.012]))
    g(k, BX, [0.045, 0.014, 0.014], (0, 0, 0), DARK)
    [g(k, CY, [0.007, 0.004, 0], (x, 0, -0.016), SPX) for x in (-0.026, 0.0, 0.026) for SPX in ((0.55, 0.8, 0.95, 1),)]
    g(k, BX, [0.012, 0.03, 0.006], (0, 0.035, 0.01), DARK)
    v = ([0.24, -0.16, 0.20], 1.75, 52, -16)
    R = look(sp, W, H, v)
    P = Cam(*v, 28, W, H)
    A = Arm(ursp(True), 0.145)
    q = A.ik(np.radians([185, -95, 95, -90, -90, 5]), hand, DOWN)
    R.d.qpos[:6] = q
    c = from_arr(over(R.frame(), PB))
    O, Hh, Cc, Bk = P((0, 0, 0)), P(hand), P(cam), P(blk + [0, 0, 0.01])

    def arrow(a, b_, col):
        c.arrow(*a, *b_, WHITE, 15, 40)
        c.arrow(*a, *b_, col, 8, 30)

    c.line([O, Bk], AMB, 6, 1, [4, 14])
    arrow(O, Hh, SENSE)
    arrow(Hh, Cc, THINK)
    arrow(Cc, Bk, ACT)
    [dot(c, p, 12, INK) for p in (O, Hh, Cc, Bk)]
    mid = lambda a, b_, u=0.5: (a[0] + (b_[0] - a[0]) * u, a[1] + (b_[1] - a[1]) * u)
    print('O', O, 'H', Hh, 'C', Cc, 'B', Bk)
    for p, n, col in ((mid(O, Hh), 1, SENSE), (mid(Hh, Cc), 2, THINK), (mid(Cc, Bk), 3, ACT)):
        c.circ(*p, 25, fill=col, stroke=WHITE, w=4)
        c.text(p[0], p[1] + 12, str(n), 36, WHITE, True, 'c')
    tag(c, (O[0], O[1] + 62), 'base', None, INK, 36, 'c')
    pickle.dump((O, Hh, Cc, Bk), open('/tmp/robotics/B2/chain.pkl', 'wb'))
    s = 1 if Cc[0] > Hh[0] else -1
    tag(c, (Hh[0] - s * 40, Hh[1] + 44), 'hand', None, INK, 36, 'r' if s > 0 else 'l')
    tag(c, (Cc[0] + s * 60, Cc[1] - 20), 'camera', None, INK, 36, 'l' if s > 0 else 'r')
    tag(c, (Bk[0] + s * 50, Bk[1] + 34), 'block', None, INK, 36, 'l' if s > 0 else 'r')
    wr(c, 'B2_part1_topic4_chain.jpg')
    R.r.close()

# FIGURE B2_part1_topic6_teach.jpg
#        B2, part 1, "Teaching: tool, table, points" | topic B2.6 Industrial practice
#        only this one: python3 B2/B2_part1_figures_3d.py teach
if do('teach'):
    W, H = 1240, 860
    sp = ursp(True)
    w = sp.worldbody
    g(w, BX, [0.80, 0.62, 0.01], (0.30, 0.0, -0.13), (0.42, 0.48, 0.53, 1))
    g(w, CY, [0.09, 0.06, 0], (0, 0, -0.06), DARK)
    Rt = rz(-0.12)
    o = np.array([0.36, -0.36, 0.0])  # corner of the table
    bt = w.add_body(name='tab', pos=tuple(o), quat=quat(Rt))
    g(bt, BX, [0.17, 0.33, 0.012], (0.17, 0.33, -0.012), WOOD)
    axes(sp, bt, 0.16, 0.006, pos=(0, 0, 0.002))
    pt = lambda x, y, z: o + Rt @ np.array([x, y, z])
    PS = [pt(0.11, 0.13, 0.20), pt(0.11, 0.13, 0.03), pt(0.11, 0.50, 0.20)]
    b = w.add_body(name='blk', pos=tuple(pt(0.11, 0.13, 0.0225)), quat=quat(Rt))
    g(b, BX, [0.0225] * 3, (0, 0, 0), OC)
    b = w.add_body(name='bx', pos=tuple(pt(0.11, 0.50, 0.0)), quat=quat(Rt))
    for sx, sy, hx, hy in ((1, 0, 0.005, 0.07), (-1, 0, 0.005, 0.07), (0, 1, 0.08, 0.005), (0, -1, 0.08, 0.005)):
        g(b, BX, [hx, hy, 0.03], (sx * 0.08, sy * 0.07, 0.03), (0.62, 0.36, 0.17, 1))
    ta = w.add_body(name='tl', pos=tuple(PS[0]), quat=quat(DOWN))
    axes(sp, ta, 0.13, 0.005)
    v = ([0.34, -0.04, 0.17], 1.95, 40, -24)
    R = look(sp, W, H, v)
    P = Cam(*v, 28, W, H)
    A = Arm(ursp(True), 0.145)
    R.d.qpos[:6] = A.ik(np.radians([185, -95, 95, -90, -90, 5]), PS[0], DOWN)
    c = from_arr(over(R.frame(), PB))
    p = [P(x) for x in PS]
    c.line([p[0], p[1]], AMB, 6, 1, [4, 13])
    c.line([p[0], p[2]], AMB, 6, 1, [4, 13])
    for q_, n in zip(p[1:], ('P2', 'P3')):
        c.circ(*q_, 27, fill=AMB, stroke=INK, w=3)
        c.text(q_[0], q_[1] + 11, n, 31, INK, True, 'c')
    c.circ(p[0][0], p[0][1], 9, fill=INK)
    pc = P(o)
    print('points', p, 'table', pc)
    tag(c, (pc[0] - 10, pc[1] + 70), 'table frame', None, INK, 36, 'c')
    tag(c, (p[0][0] - 130, p[0][1] - 10), 'tool frame = P1', None, INK, 36, 'r')
    wr(c, 'B2_part1_topic6_teach.jpg')
    R.r.close()

# FIGURE B2_part1_G1_wrists.jpg
#        B2, part 1, B2.G1 "Do the last three axes meet?" (Go deeper)
#        only this one: python3 B2/B2_part1_figures_3d.py wrists
if do('wrists'):
    PW, H = 612, 640
    a = np.full((H, 1240, 3), 255, np.uint8)
    BL = [(0.043, 0.541, 0.561, 1), (0.894, 0.341, 0.18, 1), (0.357, 0.318, 0.722, 1)]

    def rod(par, p, d_, L, col, r=0.0045):
        d_ = np.array(d_, float) / np.linalg.norm(d_)
        x = np.cross([0, 1, 0], d_)
        x = x if np.linalg.norm(x) > 1e-3 else np.array([1.0, 0, 0])
        x /= np.linalg.norm(x)
        g(par, CY, [r, L, 0], tuple(p), col, quat(np.column_stack([x, np.cross(d_, x), d_])))

    # own arm with a spherical wrist
    sp = mujoco.MjSpec()
    floor(sp, 0.8)
    big(sp)
    e = [b for b in sp.bodies if b.name == 'a5'][0]
    c3 = [b for b in sp.bodies if b.name == 'a3'][0]
    rod(c3, (0.37, 0, 0.05), (1, 0, 0), 0.26, BL[0])
    rod(e, (0, 0, 0), (0, 1, 0), 0.24, BL[1])
    rod(e, (0, 0, 0), (1, 0, 0), 0.26, BL[2])
    v = ([0.46, 0, 0.62], 1.35, 128, -14)
    R = look(sp, PW, H - 100, v)
    P = Cam(*v, 28, PW, H - 100)
    setb(R, 'a1', R=rz(0))
    setb(R, 'a2', R=ry(0.25))
    setb(R, 'a3', R=ry(-0.30))
    setb(R, 'a5', R=ry(0.9))
    im1 = over(R.frame(), PB)
    J1 = P(R.d.body('a5').xpos)
    R.r.close()
    sp = ursp(False)
    floor(sp, 0.8)
    q = np.radians([180, -110, 100, -60, -60, 0])
    m_ = Arm(ursp(False))
    m_.fk(q)
    J2 = []
    for i, n in enumerate(('wrist_1', 'wrist_2', 'wrist_3')):
        x, ax = m_.d.joint(n + '_joint').xanchor.copy(), m_.d.joint(n + '_joint').xaxis.copy()
        rod(sp.worldbody, x, ax, 0.26, BL[i])
        J2.append(x)
    v = (list(np.mean(J2, axis=0)), 1.35, 60, -14)
    R = look(sp, PW, H - 100, v)
    R.d.qpos[:6] = q
    im2 = over(R.frame(), PB)
    R.r.close()
    for j, (im, t1, t2) in enumerate(((im1, 'Spherical wrist', 'the three axes meet in one point'), (im2, 'Wrist of the UR5e', 'no common point: axes are offset'))):
        c = Cv(PW, H)
        c.rrect(1, 1, PW - 2, H - 2, 18, fill=LT)
        pm = c.arr()
        pm[98 : H - 2] = im
        c = from_arr(pm)
        c.text(22, 42, t1, 35, INK, True)
        c.text(22, 82, t2, 31, GRY)
        if j == 0:
            c.circ(J1[0], J1[1] + 98, 24, stroke=INK, w=5)
        a[:, j * 628 : j * 628 + PW] = c.arr()
    cv2.imwrite(AS + 'B2_part1_G1_wrists.jpg', a[..., ::-1], [1, 93])

# FIGURE B2_part1_G4_touch.jpg
#        B2, part 1, B2.G4 "Finding the tool point by touching" (Go deeper)
#        only this one: python3 B2/B2_part1_figures_3d.py touch
if do('touch'):
    W, H = 1240, 560
    sp = mujoco.MjSpec()
    w = sp.worldbody
    g(w, BX, [0.75, 0.25, 0.008], (0, 0, -0.1), FLOOR)
    import scene3d

    cn = scene3d._cone()
    for n, L, r_ in (('spike', 0.09, 0.02), ('tipc', 0.05, 0.012)):
        sp.add_mesh(name=n, file=cn, scale=[r_, r_, L], inertia=mujoco.mjtMeshInertia.mjMESH_INERTIA_SHELL)
    DIR = [(0, 0), (28, 0), (28, 140), (28, 250)]
    for i, (ang, az_) in enumerate(DIR):
        x = -0.48 + 0.32 * i
        g(w, pos=(x, 0, -0.09 + 0.09 / 4), rgba=STEEL, meshname='spike')
        Rm = rz(math.radians(az_)) @ rx(math.radians(ang))
        b = w.add_body(pos=(x, 0, 0.0), quat=quat(Rm))
        s = g(b, pos=(0, 0, 0.05 * 0.75), rgba=OC, quat=quat(rx(pi)), meshname='tipc')
        g(b, CY, [0.014, 0.035, 0], (0, 0, 0.085), LGT)
        g(b, CY, [0.036, 0.014, 0], (0, 0, 0.134), DARK)
        g(b, CY, [0.030, 0.04, 0], (0, 0, 0.188), TC)
    v = ([0, 0, 0.055], 1.95, 90, -10)
    R = look(sp, W, H, v, 20)
    P = Cam(*v, 20, W, H)
    c = from_arr(over(R.frame(), PB))
    for i in range(4):
        p = P((-0.48 + 0.32 * i, 0, 0))
        tag(c, (p[0], H - 26), f'touch {4-i}' if P((1, 0, 0))[0] < W / 2 else f'touch {i+1}', None, INK, 34, 'c')
        c.circ(*p, 14, stroke=ACT, w=5)
    wr(c, 'B2_part1_G4_touch.jpg')
    R.r.close()
