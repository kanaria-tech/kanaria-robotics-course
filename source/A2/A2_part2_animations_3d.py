import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from scene3d import *

_a = sys.argv
sys.argv = ['x', '-']
from A2_part1_animations_3d import urspec, table, UR
from A2_part1_title_picture_and_opener_animations import ik, hand, DOWN, trim, urmovie, dk
import A2_part2_simulations as S

sys.argv = _a
which = sys.argv[1:]
do = lambda n: not which or n in which
OFF = [3.761, 8.058, 2.846, 1.37, 1.3, 0.365]

# FIGURE A2_part2_slide05_topic4_g_out.png
#        A2, part 2, slide 7 "The same arm needs 0, 25 or 54 Nm to stand still" | topic A2.4 Dynamics, the intuition
# FIGURE A2_part2_slide05_topic4_g_work.png
#        A2, part 2, slide 7 "The same arm needs 0, 25 or 54 Nm to stand still" | topic A2.4 Dynamics, the intuition
# FIGURE A2_part2_slide05_topic4_g_up.png
#        A2, part 2, slide 7 "The same arm needs 0, 25 or 54 Nm to stand still" | topic A2.4 Dynamics, the intuition
#        only this one: python3 A2/A2_part2_animations_3d.py grav
if do('grav'):
    m = mujoco.MjModel.from_xml_path(UR)
    d = mujoco.MjData(m)
    ids = [m.body(n).id for n in ('shoulder_link', 'upper_arm_link', 'forearm_link', 'wrist_1_link', 'wrist_2_link', 'wrist_3_link')]
    print('model masses', m.body_mass[ids].round(3), 'official', OFF)
    P = {'out': [180, 0, 0, -90, -90, 0], 'work': [180, -75, 90, -105, -90, 0], 'up': [180, -90, 0, -90, -90, 0]}
    sid = 0
    Jp = np.zeros((3, m.nv))
    for k, q in P.items():
        d.qpos[:] = np.radians(q)
        d.qvel[:] = 0
        mujoco.mj_forward(m, d)
        b = d.qfrc_bias.copy()
        mujoco.mj_jacSite(m, d, Jp, None, sid)
        ld = -Jp.T @ np.array([0, 0, -5 * 9.81])
        x = d.site_xpos[sid]
        print(k, 'arm only', b[:3].round(1), 'with 5 kg', (b + ld)[:3].round(1), 'hand', x.round(2), 'total mass', m.body_mass[ids].sum().round(2))
        sp = urspec()
        r = Robot(spec=sp, w=900, h=800, ss=2, fovy=28, amb=0.5)
        r.d.qpos[:6] = np.radians(q)
        r.view([0.35, 0.05, 0.42], 2.9, 105, -8)
        save(trim(r.frame()), AS + full_name(f'a2_g_{k}.png'))
        r.r.close()

# FIGURE A2_part2_slide12_topic4_comp.gif
#        A2, part 2, slide 18 "Gravity compensation: an arm that seems to weigh nothing" | topic A2.4 Dynamics, the intuition
#        only this one: python3 A2/A2_part2_animations_3d.py comp
if do('comp'):
    W, H = 1240, 640
    T = 6.0
    fr = []
    q0 = np.radians([180, -75, 90, -105, -90, 0])
    sims = []
    for comp in (0, 1):
        sp = urspec()
        for a in list(sp.actuators):
            sp.delete(a)
        tb = sp.worldbody.add_geom(type=GT.mjGEOM_BOX, size=[0.52, 0.42, 0.012], pos=(0.28, 0.05, -0.012), rgba=(0.36, 0.42, 0.47, 1))
        tb.group = 0
        tb.contype = 1
        tb.conaffinity = 1
        tb.friction = [0.6, 0.005, 0.0001]
        r = Robot(spec=sp, w=610, h=500, ss=2, fovy=28, amb=0.48)
        r.view([0.26, 0.05, 0.34], 2.6, 120, -13)
        r.m.dof_damping[:] = [13.0, 13.0, 11.0, 3, 3, 3]  # the same friction in both arms
        r.m.dof_frictionloss[:] = 0
        r.m.opt.timestep = 0.002
        r.d.qpos[:6] = q0
        mujoco.mj_forward(r.m, r.d)
        sims.append((r, Cam([0.26, 0.05, 0.34], 2.6, 120, -13, 28, 610, 500)))

    def push(t):
        return (
            np.array([0, 0, 6.5])
            if 0.7 < t < 1.7
            else np.array([-7.0, 0, -8.0]) if 2.6 < t < 3.7 else np.array([7.5, 0, -6.0]) if 4.4 < t < 5.3 else np.zeros(3)
        )

    way = []  # the hand at the end of the first push and half a second later
    for f in range(int(T * 20)):
        t = f / 20
        im = np.full((H, W, 3), 255, np.uint8)
        c = from_arr(im)
        for i in (0, 1):
            c.rrect(i * 630 + 1, 1, 608, H - 2, 18, fill=LT)
        im = c.arr()
        an = []
        for i, (r, P) in enumerate(sims):
            g_ = r.frame()
            sub = im[100:600, i * 630 : i * 630 + 610]
            mk = g_[..., 3] > 0
            sub[mk] = over(g_, PB)[mk]
            h = r.d.site_xpos[0].copy()
            F = push(t) if i else np.zeros(3)
            an.append((P(h), P(h + F * 0.04), np.abs(F).sum() > 0))
            for _ in range(25):
                r.d.qfrc_applied[:] = 0
                F = push(r.d.time) if i else np.zeros(3)
                if i:
                    if abs(r.d.time - 1.7) < 0.001 or abs(r.d.time - 2.2) < 0.001:
                        way.append(r.d.site_xpos[0].copy())
                    dv = r.d.qvel.copy()
                    mujoco.mj_forward(r.m, r.d)
                    r.d.qvel[:] = 0
                    mujoco.mj_forward(r.m, r.d)
                    g0 = r.d.qfrc_bias.copy()
                    r.d.qvel[:] = dv
                    r.d.qfrc_applied[:] = g0
                    mujoco.mj_applyFT(r.m, r.d, F, np.zeros(3), r.d.site_xpos[0], r.m.site_bodyid[0], r.d.qfrc_applied)  # the finger pushes at the hand, where the arrow is
                mujoco.mj_step(r.m, r.d)
        c = from_arr(im)
        for i, (t1, t2, col) in enumerate(
            (('All torques zero', 'the arm falls', ACT), ('Gravity compensated', 'a push moves it, friction stops it', SENSE))
        ):
            c.text(i * 630 + 24, 46, t1, 35, col, True)
            c.text(i * 630 + 24, 84, t2, 29, GRY)
        a, b, on = an[1]
        if on:
            d_ = np.array(a) - b
            n = np.hypot(*d_)
            u = d_ / n
            s_ = np.array(a) + u * 95
            c.arrow(630 + s_[0], 100 + s_[1], 630 + a[0] + u[0] * 8, 100 + a[1] + u[1] * 8, ACT, 11, 34)
            c.text(630 + 300, 618, 'push', 36, ACT, True, 'c')
        fr.append(c.arr())
    print('after the first push the hand goes on by', round(100 * float(np.linalg.norm(way[1] - way[0])), 1), 'cm in half a second')
    write_gif(fr, GIF + 'A2_part2_slide12_topic4_comp.gif', 20, 144, hold_first=8)

# FIGURE A2_part2_slide37_topic6_drone.png
#        A2, part 2, slide 54 "A drone must tilt before it can move sideways" | topic A2.6 Feedforward and cascades
#        only this one: python3 A2/A2_part2_animations_3d.py drone
if do('drone'):
    r = Robot('skydio_x2/x2.xml', 900, 700, 2, key=0, fovy=28)
    r.d.qpos[3:7] = quat(rx(0.28))
    r.view(r.d.qpos[:3], 1.5, 140, -22)
    save(trim(r.frame()), AS + 'A2_part2_slide37_topic6_drone.png')
    r.r.close()

# FIGURE A2_part2_slide26_topic5_vocab.png
#        A2, part 2, slide 42 "Four words to judge a controller" | topic A2.5 Feedback and PID
#        only this one: python3 A2/A2_part2_animations_3d.py vocab
if do('vocab'):
    t, q, u = S.lift(kd=1.0, T=3.0)
    W, H = 1240, 700
    c = from_arr(np.full((H, W, 3), 255, np.uint8))
    X = lambda a: 110 + a * 365
    Y = lambda v: 60 + (25 - v) * 4.75
    fin = q[-1]
    c.line([X(0), Y(25)] and [(X(0), Y(25)), (X(0), Y(-92)), (X(3), Y(-92))], GRY, 3)
    c.rrect(X(0), Y(fin + 2.5), X(3) - X(0), Y(fin - 2.5) - Y(fin + 2.5), 2, fill=SENSE, a=0.16)
    c.line([(X(0), Y(0)), (X(3), Y(0))], GRN, 5, 1, [6, 11])
    c.line([(X(0), Y(fin)), (X(3), Y(fin))], SENSE, 3, 1, [4, 9])
    c.line([(X(a), Y(b)) for a, b in zip(t[::4], q[::4])], ACT, 8)
    k90 = np.argmax(q > -90 + 0.9 * (fin + 90))
    k10 = np.argmax(q > -90 + 0.1 * (fin + 90))
    top = q.max()
    kt = q.argmax()
    out = np.where(abs(q - fin) > 2.5)[0][-1]
    print('vocab rise', t[k90] - t[k10], 'overshoot', top - fin, 'settle', t[out], 'sse', -fin)

    def dim(x1, y1, x2, y2, col):
        c.line([(x1, y1), (x2, y2)], col, 4)
        [c.circ(x, y, 7, fill=col) for x, y in ((x1, y1), (x2, y2))]

    dim(X(t[k10]), Y(-84), X(t[k90]), Y(-84), THINK)
    c.line([(X(t[k10]), Y(-84)), (X(t[k10]), Y(q[k10]))], THINK, 2, 1, [3, 7])
    c.line([(X(t[k90]), Y(-84)), (X(t[k90]), Y(q[k90]))], THINK, 2, 1, [3, 7])
    c.text(X(t[k90]) + 18, Y(-84) + 10, f'rise time {t[k90]-t[k10]:.2f} s', 34, THINK, True)
    dim(X(t[kt]) + 0, Y(fin), X(t[kt]), Y(top), INK)
    c.text(X(t[kt]) + 30, Y(top) + 4, f'overshoot {top-fin:.0f}°', 34, INK, True)
    dim(X(0), Y(-58), X(t[out]), Y(-58), SENSE)
    c.line([(X(t[out]), Y(-58)), (X(t[out]), Y(fin))], SENSE, 2, 1, [3, 7])
    c.text(X(t[out]) + 20, Y(-58) + 10, f'settling time {t[out]:.2f} s', 34, SENSE, True)
    dim(X(2.55), Y(0), X(2.55), Y(fin), ACT)
    c.text(X(2.55), Y(fin) + 58, f'final error {-fin:.0f}°', 34, ACT, True, 'c')
    c.text(X(3), Y(0) - 16, 'target', 32, GRN, True, 'r')
    for v in (0, -45, -90):
        c.text(X(0) - 14, Y(v) + 10, f'{v}°'.replace('-', '−'), 30, GRY, False, 'r')
    for a in (1, 2, 3):
        c.text(X(a), Y(-92) + 38, f'{a} s', 30, GRY, False, 'c')
    cv2.imwrite(AS + 'A2_part2_slide26_topic5_vocab.png', c.arr()[..., ::-1])

# FIGURE A2_part2_slide13_topic10_opener.gif
#        A2, part 2, slide 19 "How do we get there without spilling?" | topic A2.10 Trajectories
#        only this one: python3 A2/A2_part2_animations_3d.py d2
if do('d2'):  # points at equal times along a smooth motion
    N = 100
    f = S.mj(1.0, 1.0)
    q = np.radians([195, -85, 100, -105, -90, 0])
    A, B = np.array([0.52, -0.30, 0.25]), np.array([0.52, 0.42, 0.25])
    pos = lambda s: A + (B - A) * s + np.array([0, 0, 0.32 * 4 * s * (1 - s)])
    qs = []
    pts = []
    for k in range(N):
        u = k / N * 2
        s = f(u)[0] if u <= 1 else 1 - f(u - 1)[0]
        q = ik(q, pos(s), DOWN)
        qs.append(q)
    dots = [pos(f(u)[0]) for u in np.linspace(0, 1, 15)]
    v = ([0.22, 0.05, 0.40], 2.35, 125, -10)
    sp = urspec()
    for p in dots:
        g(sp.worldbody, GT.mjGEOM_SPHERE, [0.012, 0, 0], tuple(p - [0, 0, 0.02]), (0.95, 0.66, 0.23, 1))
    r = Robot(spec=sp, w=900, h=900, ss=2, fovy=28, amb=0.5)
    r.view(*v)
    fr = []
    for q in qs[25:] + qs[:25]:
        r.d.qpos[:6] = q
        fr.append(dk(r))
    write_gif(fr, GIF + 'A2_part2_slide13_topic10_opener.gif', 20, 128)

# FIGURE A2_part2_slide19_topic5_opener.gif
#        A2, part 2, slide 28 "How does the arm correct its mistakes?" | topic A2.5 Feedback and PID
#        only this one: python3 A2/A2_part2_animations_3d.py d3
if do('d3'):
    sp = mujoco.MjSpec()
    w = sp.worldbody
    D = (0.80, 0.85, 0.89, 1)
    O = (0.894, 0.341, 0.18, 1)
    g(w, GT.mjGEOM_BOX, [0.045, 0.025, 0.30], (-0.02, 0.075, -0.2), D)
    g(w, GT.mjGEOM_CYLINDER, [0.05, 0.028, 0], (0, 0.035, 0), (0.5, 0.56, 0.6, 1), (0.7071, 0.7071, 0, 0))
    g(w, GT.mjGEOM_BOX, [0.30, 0.0015, 0.005], (0.27, 0.05, 0), (0.18, 0.72, 0.40, 1))
    b = w.add_body(name='l')
    g(b, GT.mjGEOM_BOX, [0.2, 0.013, 0.018], (0.2, 0, 0), O)
    g(b, GT.mjGEOM_CYLINDER, [0.034, 0.015, 0], (0, 0, 0), O, (0.7071, 0.7071, 0, 0))
    g(b, GT.mjGEOM_BOX, [0.045, 0.035, 0.045], (0.42, 0, 0), (0.95, 0.66, 0.23, 1))
    r = Robot(spec=sp, w=900, h=900, ss=2, fovy=28, amb=0.5)
    r.view([0.14, 0, -0.05], 2.0, 62, -12)
    t, q, u = S.lift(kd=1.0, ki=30.0, T=3.5)
    t2, q2, u2 = S.lift(kp=0, kd=0.35, T=2.0, q0=0.0)
    seq = [0] * 30 + list(q2[::25]) + list(q[::25])
    fr = []
    for a in seq:
        setb(r, 'l', (0, 0, 0), ry(-math.radians(a)))
        fr.append(dk(r))
    write_gif(fr, GIF + 'A2_part2_slide19_topic5_opener.gif', 20, 128)

# FIGURE A2_part2_slide32_topic6_opener.gif
#        A2, part 2, slide 47 "Why wait for the error?" | topic A2.6 Feedforward and cascades
#        only this one: python3 A2/A2_part2_animations_3d.py d4
if do('d4'):
    r = Robot('skydio_x2/x2.xml', 900, 900, 2, key=0, fovy=28)
    r.view([0, 0, 0.35], 2.3, 140, -18)
    fr = []
    N = 100
    qa = r.d.qpos.copy()
    for k in range(N):
        u = 2 * math.pi * k / N
        r.d.qpos[:] = qa
        r.d.qpos[:3] = [0.0, 0.34 * math.sin(u), 0.35 + 0.10 * math.sin(2 * u)]
        R = rx(0.42 * math.sin(u))
        r.d.qpos[3:7] = quat(R)
        fr.append(dk(r))
    write_gif(fr, GIF + 'A2_part2_slide32_topic6_opener.gif', 20, 128)

# FIGURE A2_part2_title_picture.jpg
#        A2, part 2, slide 1 "Making it move" | Title picture
#        only this one: python3 A2/A2_part2_animations_3d.py hero2
if do('hero2'):
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    bg = np.zeros((H, W, 3), np.float32)
    c0 = np.array([19, 29, 39.0])
    c1 = np.array([44, 60, 74.0])
    dd = np.clip(1 - np.hypot((xx - 1350) / 1150, (yy - 640) / 760), 0, 1)[..., None]
    bg[:] = c0 + (c1 - c0) * dd
    w, h = 1300, 1125
    ox = 700
    v = ([0.20, -0.04, 0.42], 2.75, 175, -12)
    P = Cam(*v, 28, w, h)
    r = Robot(spec=urspec(), w=w, h=h, ss=2, fovy=28, amb=0.5)
    r.view(*v)
    f = S.mj(1.0, 1.0)
    A, B = np.array([0.42, 0.58, 0.22]), np.array([0.42, -0.48, 0.22])
    pos = lambda s: A + (B - A) * s + np.array([0, 0, 0.40 * 4 * s * (1 - s)])
    q = ik(np.radians([230, -85, 100, -105, -90, 0]), A, DOWN)
    N = 240
    qs = []
    for k in range(N + 1):
        q = ik(q, pos(f(k / N)[0]), DOWN)
        qs.append(q)
    print('hero end', hand(qs[-1])[0], B)
    sel = [0, 66, 90, 110, 132, 160, 240]
    for j, i in enumerate(sel):
        r.d.qpos[:6] = qs[i]
        f_ = r.frame().astype(np.float32)
        al = f_[..., 3:] / 255 * (1 if i == 240 else 0.12 + 0.035 * j)
        sub = bg[:, ox : ox + w]
        sub[:] = sub * (1 - al) + f_[..., :3] * al
    c = from_arr(np.clip(bg, 0, 255).astype(np.uint8))
    tp = lambda u: (P(pos(f(u)[0]))[0] + ox, P(pos(f(u)[0]))[1])
    c.line([tp(u) for u in np.linspace(0, 1, 120)], AMB, 4, 0.45)
    [c.circ(*tp(u), 12, fill=AMB) for u in np.linspace(0, 1, 25)]
    a = c.arr()
    cv2.imwrite(AS + 'A2_part2_title_picture.jpg', a[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/A2/h2.jpg', cv2.resize(a[..., ::-1], (1000, 562)))

# FIGURE A2_part2_slide42_topic9_region.png
#        not used in A2 any more, handed over to A6 (work/handover_A6.md)
#        only this one: python3 A2/A2_part2_animations_3d.py region
if do('region'):
    K = S.lqr((100, 10, 1, 1), 0.1)
    n = 241
    th = np.radians(np.linspace(-70, 70, n))
    om = np.linspace(-6, 6, n)
    Th, Om = np.meshgrid(th, om)
    X = np.stack([0 * Th, Th, 0 * Th, Om], -1).reshape(-1, 4)
    ok = np.ones(len(X), bool)
    um = 20.0
    for k in range(2500):
        u = np.clip(-(X @ K), -um, um)
        X = S.rk(lambda y: S.cp(y, u), X, 0.002)
        ok &= (np.abs(X[:, 1]) < math.radians(88)) & (np.abs(X[:, 0]) < 1.2)
        X[~ok] = 0
    ok &= np.abs(X[:, 1]) < 0.05
    M = ok.reshape(n, n)
    print('share caught', M.mean().round(3), 'at rest up to', np.degrees(th[M[n // 2]]).max())
    W, H = 1100, 760
    c = from_arr(np.full((H, W, 3), 255, np.uint8))
    im = c.arr()
    reg = cv2.resize(M[::-1].astype(np.uint8) * 255, (900, 600), interpolation=cv2.INTER_CUBIC)
    a = (reg / 255.0)[..., None]
    im[30:630, 150:1050] = (np.array([0x2E, 0x9E, 0x5B]) * 0.75 * a + np.array([255, 255, 255]) * 0.25 * a + np.array([246, 214, 203]) * (1 - a)).astype(
        np.uint8
    )
    c = from_arr(im)
    X_ = lambda d: 150 + 900 * (d + 70) / 140
    Y = lambda w_: 330 - w_ * 50
    for d in (-60, -30, 0, 30, 60):
        c.line([(X_(d), 30), (X_(d), 630)], WHITE, 2, 0.8)
        c.text(X_(d), 672, f'{d}°'.replace('-', '−'), 36, GRY, False, 'c')
    for w_ in (-4, -2, 0, 2, 4):
        c.line([(150, Y(w_)), (1050, Y(w_))], WHITE, 2, 0.8)
        c.text(134, Y(w_) + 12, f'{w_}'.replace('-', '−'), 36, GRY, False, 'r')
    c.text(600, 738, 'tilt of the pole at the start', 40, INK, True, 'c')
    c.c.save()
    c.c.translate(52, 330)
    c.c.rotate(-math.pi / 2)
    c.text(0, 0, 'speed of the tilt (rad/s)', 40, INK, True, 'c')
    c.c.restore()
    c.text(600, 345, 'caught', 54, WHITE, True, 'c')
    c.text(880, 130, 'falls', 54, ACT, True, 'c')
    c.text(320, 560, 'falls', 54, ACT, True, 'c')
    cv2.imwrite(AS + 'A2_part2_slide42_topic9_region.png', c.arr()[..., ::-1])
