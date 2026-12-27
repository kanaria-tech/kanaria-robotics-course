import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from C2_part2_synthetic_images import *
from scipy.linalg import solve_continuous_are

do = do_(sys.argv[1:])
DKF = tuple(v / 255 for v in DKB)


def boxof(s, name='cup'):
    R = s.R
    r = R.r
    r.enable_segmentation_rendering()
    r.update_scene(s.d, R.cam, R.opt)
    sg = r.render()[..., 0].copy()
    r.disable_segmentation_rendering()
    ys, xs = np.where(sg == s.gid(name))
    return (xs.min() / s.ss, ys.min() / s.ss, xs.max() / s.ss, ys.max() / s.ss) if len(xs) else None, sg


def rounded(im, r=26, bg=DKB):
    h, w = im.shape[:2]
    m = np.zeros((h, w), np.uint8)
    cv2.rectangle(m, (r, 0), (w - r, h), 255, -1)
    cv2.rectangle(m, (0, r), (w, h - r), 255, -1)
    [cv2.circle(m, q, r, 255, -1, cv2.LINE_AA) for q in ((r, r), (w - r - 1, r), (r, h - r - 1), (w - r - 1, h - r - 1))]
    a = m[..., None] / 255.0
    return (im * a + np.array(bg) * (1 - a)).astype(np.uint8)


# ---- opener 1: two poles, one controller

# FIGURE C2_part2_topic3_opener.gif
#        C2, part 2, "Why does it work here and not there?" | topic C2.3 | both poles are calculated with MuJoCo
#        only this one: python3 C2/C2_part2_title_picture_and_animations_3d.py s1
if do('s1'):
    sp = mujoco.MjSpec()
    sp.option.timestep = 0.002
    w = sp.worldbody
    cols = ((0.05, 0.62, 0.64, 1), (0.95, 0.45, 0.22, 1))
    for k, (z, L) in enumerate(((0.95, 0.30), (0.0, 0.30))):
        g(w, CY, [0.012, 1.05, 0], (0, 0, z), (0.55, 0.62, 0.68, 1), quat(ry(pi / 2)))
        [g(w, BX, [0.02, 0.05, 0.05], (sx * 1.05, 0, z), (0.35, 0.42, 0.48, 1)) for sx in (-1, 1)]
        c = w.add_body(name=f'c{k}', pos=(0, 0, z))
        j = c.add_joint()
        j.name = f's{k}'
        j.type = mujoco.mjtJoint.mjJNT_SLIDE
        j.axis = [1, 0, 0]
        j.damping = [0.1, 0, 0]
        x = g(c, BX, [0.11, 0.07, 0.05], (0, 0, 0), cols[k])
        x.mass = 1.0
        x.contype = x.conaffinity = 0
        p = c.add_body(name=f'p{k}', pos=(0, -0.085, 0.0))
        j = p.add_joint()
        j.name = f'h{k}'
        j.type = mujoco.mjtJoint.mjJNT_HINGE
        j.axis = [0, 1, 0]
        j.damping = [0.002, 0, 0]
        x = g(p, CY, [0.016, L, 0], (0, 0, L), (0.95, 0.70, 0.28, 1))
        x.mass = 0.25
        x.contype = x.conaffinity = 0
        x = g(p, SP, [0.04, 0, 0], (0, 0, 2 * L), (0.95, 0.70, 0.28, 1))
        x.mass = 0.12
        x.contype = x.conaffinity = 0
    R = Robot(spec=sp, w=760, h=760, ss=2, fovy=30, amb=0.55)
    m, d = R.m, R.d
    R.view([0, 0, 0.72], 3.95, 90, -8)
    DL = float(__import__('os').environ.get('DL', '.09'))

    # linear model by finite differences, LQR
    def lin():
        A = np.zeros((4, 4))
        B = np.zeros((4, 1))
        f0 = np.zeros(4)

        def acc(q, v, u):
            d.qpos[:] = 0
            d.qvel[:] = 0
            d.qpos[:2] = q
            d.qvel[:2] = v
            d.qfrc_applied[:] = 0
            d.qfrc_applied[0] = u
            mujoco.mj_forward(m, d)
            return d.qacc[:2].copy()

        e = 1e-4
        A[:2, 2:] = np.eye(2)
        for i in range(2):
            q = np.zeros(2)
            q[i] = e
            A[2:, i] = (acc(q, [0, 0], 0) - acc(-q, [0, 0], 0)) / (2 * e)
            A[2:, 2 + i] = (acc([0, 0], q, 0) - acc([0, 0], -q, 0)) / (2 * e)
        B[2:, 0] = (acc([0, 0], [0, 0], e) - acc([0, 0], [0, 0], -e)) / (2 * e)
        return A, B

    A, B = lin()
    Q = np.diag([120, 20, 6, 2.0])
    K = (B.T @ solve_continuous_are(A, B, Q, np.array([[0.12]])))[0] / 0.12
    print('K', K.round(1))
    d.qpos[:] = 0
    d.qvel[:] = 0
    late = [0.0] * int(DL / 0.002)
    fr = []
    out = None
    N = 150
    act = 1.0
    for f in range(-N, N):
        if f == 0:
            d.qpos[2:4] = d.qpos[:2]
            d.qvel[2:4] = d.qvel[:2]
            late = [-0.0] * len(late)
        ref = 0.5 * s_(2 * pi * f / 150)
        for _ in range(10):
            u = [max(-40, min(40, -K @ np.array([d.qpos[2 * k] - ref, d.qpos[2 * k + 1], d.qvel[2 * k], d.qvel[2 * k + 1]]))) for k in (0, 1)]
            late.append(u[1] * 0.80)
            ub = late.pop(0)
            if f >= 0 and abs(d.qpos[3]) > 1.0:
                act = 0.0
                out = out or f
            d.qfrc_applied[0] = u[0]
            d.qfrc_applied[2] = ub * act - (0 if act else 6 * d.qvel[2])
            d.qfrc_applied[3] = 0 if act else -0.10 * d.qvel[3]
            if abs(d.qpos[2]) > 0.92:
                d.qvel[2] = 0
                d.qpos[2] = np.sign(d.qpos[2]) * 0.92
            if abs(d.qpos[3]) > pi - 1.0 and False:
                pass
            if f < 0:
                d.qpos[2:4] = 0
                d.qvel[2:4] = 0
                d.qfrc_applied[2:] = 0
            mujoco.mj_step(m, d)
        if f < 0:
            continue
        a = over(R.frame(False), DKB)
        c = from_arr(a)
        c.text(24, 46, 'As in the practice', 34, (0.45, 0.85, 0.86), True)
        c.text(24, 440, 'Two small differences', 34, (0.98, 0.62, 0.42), True)
        c.text(738, 738, f'{DL*1000:.0f} ms later, 20% weaker', 34, (0.98, 0.62, 0.42), True, 'r')
        fr.append(c.arr())
    print('falls at frame', out, 'final', d.qpos)
    write_gif(fr, GIF + 'C2_part2_topic3_opener.gif', 20, 96, hold_last=10)
# ---- hardware in the loop: a real flight computer (drawn), a calculated drone

# FIGURE C2_part2_topic6_hil.gif
#        C2, part 2, "A real flight computer, a calculated drone" | topic C2.6 | drone: Skydio X2 from MuJoCo Menagerie
#        only this one: python3 C2/C2_part2_title_picture_and_animations_3d.py hil
if do('hil'):
    R = Robot('skydio_x2/x2.xml', 560, 470, 2, fovy=30, amb=0.55)
    m, d = R.m, R.d
    R.view([0, 0, 1.0], 1.75, 120, -18)
    hover = m.body_subtreemass[0] * 9.81 / 4
    d.qpos[:3] = [0, 0, 1.0]
    d.qpos[3:7] = [1, 0, 0, 0]
    mujoco.mj_forward(m, d)
    sx = np.array([d.site_xpos[m.actuator_trnid[i, 0]][:2] for i in range(4)])
    SP_ = m.opt.timestep
    fr = []
    N = 100
    per = int(round(0.05 / SP_))
    far_ = 0
    print('mass', m.body_subtreemass[0], 'hover', hover, 'step', SP_)
    frames = []
    for f in range(-40, N):
        for k in range(per):
            t = f * 0.05 + k * SP_
            q, v = d.qpos, d.qvel
            R_ = Rot.from_quat([q[4], q[5], q[6], q[3]])
            e = R_.as_euler('xyz')
            pit = np.clip(-0.35 * q[0] - 0.30 * v[0], -0.4, 0.4)
            rol = np.clip(0.35 * q[1] + 0.30 * v[1], -0.4, 0.4)
            T_ = hover * (1 + 1.6 * (1.0 - q[2]) - 0.9 * v[2])
            tx = 2.2 * (rol - e[0]) - 0.45 * v[3]
            ty = 2.2 * (pit - e[1]) - 0.45 * v[4]
            d.ctrl[:4] = np.clip([T_ + tx * np.sign(p[1]) - ty * np.sign(p[0]) for p in sx], 0, 13)
            d.xfrc_applied[1, :3] = [0, 0, 0]
            if 0.6 < t < 1.0:
                d.xfrc_applied[1, 0] = 3.0
            if 2.6 < t < 3.0:
                d.xfrc_applied[1, 1] = -3.0
            mujoco.mj_step(m, d)
        far_ = max(far_, np.hypot(d.qpos[0], d.qpos[1]))
        if f >= 0:
            frames.append((R.frame(), f * 0.05, d.ctrl[:4].copy()))
    print('largest distance from the place', far_)

    def picture(f):
        im, t, u = frames[f]
        c = Cv(1240, 640)
        panel(c, 0, 500, 640, 'Real: the flight computer', 'motors not connected', ACT)
        panel(c, 640, 600, 640, 'Calculated: the drone', '', SENSE)
        # the computer: our own drawing of a small box with lights and four empty sockets
        c.rrect(90, 190, 320, 300, 26, fill=(0.13, 0.19, 0.24))
        c.rrect(120, 220, 260, 150, 14, fill=(0.20, 0.28, 0.34))
        c.text(250, 288, 'your real', 32, WHITE, True, 'c')
        c.text(250, 330, 'program', 32, WHITE, True, 'c')
        for i in range(4):
            c.rrect(128 + 64 * i, 420, 46, 40, 6, fill=(0.05, 0.08, 0.10), stroke=(0.5, 0.58, 0.64), lw=3)
            h = 22 * (u[i] / 13)
            c.rrect(140 + 64 * i, 400 - 22 * 0, 22, 8, 3, fill=GRN if (f + i) % 4 < 2 else (0.10, 0.30, 0.20))
        c.text(250, 536, 'four empty sockets', 29, GRY, False, 'c')
        c.text(250, 572, 'for the motors', 29, GRY, False, 'c')
        for y, col, left, l1 in ((250, SENSE, True, 'sensor values'), (430, ACT, False, 'motor commands')):
            c.line([(430, y), (620, y)], col, 4, 0.4)
            for k in range(4):
                z = (f / 25 + k / 4) % 1
                c.circ(620 - 190 * z if left else 430 + 190 * z, y, 9, fill=col)
        c.text(570, 212, 'sensor values', 23, SENSE, True, 'c')
        c.text(570, 482, 'commands', 23, ACT, True, 'c')
        c.text(1216, 46, f'{t:.1f} s', 35, INK, True, 'r')
        if 0.6 < t < 1.05 or 2.6 < t < 3.05:
            c.text(664, 610, 'calculated wind', 32, THINK, True)
        a = c.arr()
        a[100:570, 660:1220] = over(im, PB)
        return a

    fr = [picture(f) for f in range(N)]
    write_gif(fr, GIF + 'C2_part2_topic6_hil.gif', 20, 128)
# ---- one message, two robots

# FIGURE C2_part2_topic6_two_robots.gif
#        C2, part 2, "One message can reach two robots" | topic C2.6 | robots: Universal Robots UR5e from MuJoCo Menagerie
#        only this one: python3 C2/C2_part2_title_picture_and_animations_3d.py robots
if do('robots'):
    P0 = np.array([-1.57, -1.35, 1.75, -1.95, -1.57, 0])
    P1 = P0 + np.array([0.75, 0.35, -0.45, 0.2, 0, 0])
    N = 70
    go = [ease((f - 18) / 26) for f in range(N)]
    im = {}
    for tw in (0, 1):
        R = Robot('universal_robots_ur5e/ur5e.xml', 400, 470, 2, fovy=30, amb=0.75 if tw else 0.55)
        R.view([0.0, 0.14, 0.40], 1.85, 150, -12)
        if tw:
            for i in range(R.m.ngeom):
                R.m.geom_matid[i] = -1
                R.m.geom_rgba[i] = (0.05, 0.62, 0.64, 0.55)
        im[tw] = []
        for f in range(N):
            R.d.qpos[:6] = P0 + (P1 - P0) * go[f]
            im[tw].append(R.frame())

    def picture(f):
        c = Cv(1240, 640)
        c.rrect(1, 1, 378, 638, 18, fill=LT)
        c.text(24, 46, 'Your program', 35, INK, True)
        c.rrect(34, 230, 300, 150, 16, fill=THINK)
        c.text(184, 292, 'arm:', 34, WHITE, True, 'c')
        c.text(184, 336, 'go to the shelf', 34, WHITE, True, 'c')
        panel(c, 400, 410, 640, 'Simulated robot', 'meant for this one', SENSE)
        panel(c, 830, 410, 640, 'Real robot', 'it hears the message, too', ACT)
        a = c.arr()
        a[110:580, 405:805] = over(im[1][f], PB)
        a[110:580, 835:1235] = over(im[0][f], PB)
        c = from_arr(a)
        z = min(1, max(0, f / 16))
        c.line([(334, 305), (425, 305)], THINK, 5, 0.6)
        c.line([(184, 380), (184, 600), (1035, 600), (1035, 566)], THINK, 5, 0.6)
        if f <= 17:
            c.circ(334 + 91 * z, 305, 12, fill=THINK)
            L = [(184, 380), (184, 600), (1035, 600), (1035, 566)]
            q = z * (220 + 851 + 34)
            p = (184, 380 + q) if q < 220 else (184 + q - 220, 600) if q < 1071 else (1035, 600 - (q - 1071))
            c.circ(*p, 12, fill=THINK)
        return c.arr()

    fr = [picture(N - 1)] * 10 + [picture(f) for f in range(N)]
    write_gif(fr, GIF + 'C2_part2_topic6_two_robots.gif', 14, 128, hold_last=16)
# ---- opener 2: one cup, many worlds

# FIGURE C2_part2_slide17_topic5_opener.gif
#        C2, part 2, slide 17 "Can a camera learn from invented pictures?" | topic C2.5 Synthetic data
#        only this one: python3 C2/C2_part2_title_picture_and_animations_3d.py s2
if do('s2'):
    s = Scene(620, 620, 2)
    r = np.random.default_rng(12)
    fr = []
    for k in range(16):
        im, p = s.sample(r, 'random', post=False, pos=(0.02, -0.04))
        (x0, y0, x1, y1), _ = boxof(s)
        q = np.full((680, 680, 3), DKB, np.uint8)
        q[30:650, 30:650] = rounded(im)
        x0, y0, x1, y1 = (z + 30 for z in (x0, y0, x1, y1))
        c = from_arr(q)
        if k == 0:
            print((x0, y0, x1, y1))
        c.rrect(x0 - 9, y0 - 9, x1 - x0 + 18, y1 - y0 + 18, 8, stroke=(1, 1, 1), lw=6)
        c.rrect(x0 - 12, y0 - 53, 86, 40, 8, fill=(1, 1, 1))
        c.text(x0 + 31, y0 - 24, 'cup', 32, INK, True, 'c')
        fr += [c.arr()] * 7
    write_gif(fr, GIF + 'C2_part2_slide17_topic5_opener.gif', 10, 200, dither='bayer:bayer_scale=4')
# ---- opener 3: an arm and its twin

# FIGURE C2_part2_slide25_topic6_opener.gif
#        C2, part 2, slide 25 "What if the simulation runs next to the real robot?" | topic C2.6 Digital twins and hardware in the loop
#        only this one: python3 C2/C2_part2_title_picture_and_animations_3d.py s3
if do('s3'):
    fr = []
    w, h = 470, 600
    T_ = 100
    P0 = np.array([-1.57, -1.35, 1.75, -1.95, -1.57, 0])
    im = {}
    for tw in (0, 1):
        R = Robot('universal_robots_ur5e/ur5e.xml', w, h, 2, fovy=30, amb=0.55 if not tw else 0.75)
        R.view([-0.02, 0.12, 0.42], 2.35, 150, -12)
        m, d = R.m, R.d
        if tw:
            for i in range(m.ngeom):
                m.geom_matid[i] = -1
                m.geom_rgba[i] = (0.10, 0.78, 0.80, 0.42)
        im[tw] = []
        for f in range(T_):
            t = 2 * pi * f / T_
            d.qpos[:6] = P0 + np.array([0.55 * s_(t), 0.22 * s_(t + 0.6), 0.30 * s_(2 * t), 0.25 * s_(t + 2), 0.3 * c_(t), 0])
            im[tw].append(R.frame())
    for f in range(T_):
        a = np.full((760, 900, 3), DKB, np.uint8)
        a[70 : 70 + h, 0:w] = over(im[0][f], DKB)
        lag = im[1][(f - 2) % T_]
        a[70 : 70 + h, 430 : 430 + w] = np.where((lag[..., 3:] > 0), over(lag, DKB), a[70 : 70 + h, 430 : 430 + w])
        c = from_arr(a)

        def cur(u, up):
            x = 190 + u * 510
            return x, (66 - 44 * s_(pi * u) if up else 690 + 40 * s_(pi * u))

        for up, col in ((True, (0.45, 0.85, 0.86)), (False, (0.98, 0.62, 0.42))):
            c.line([cur(u, up) for u in np.linspace(0, 1, 40)], col, 3, 0.35)
            for k in range(6):
                u = (f / T_ * 2 + k / 6) % 1
                u = u if up else 1 - u
                c.circ(*cur(u, up), 8, fill=col)
        c.text(445, 86, 'measurements', 30, (0.45, 0.85, 0.86), True, 'c')
        c.text(445, 700, 'advice, new settings', 30, (0.98, 0.62, 0.42), True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'C2_part2_slide25_topic6_opener.gif', 16, 128)
# ---- the labels that come for free

# FIGURE C2_part2_slide19_topic5_lab1.jpg
#        C2, part 2, slide 19 "One scene, every answer for free" | topic C2.5 Synthetic data
# FIGURE C2_part2_slide19_topic5_lab3.jpg
#        C2, part 2, slide 19 "One scene, every answer for free" | topic C2.5 Synthetic data
# FIGURE C2_part2_slide19_topic5_lab2.jpg
#        C2, part 2, slide 19 "One scene, every answer for free" | topic C2.5 Synthetic data
# FIGURE C2_part2_slide19_topic5_lab4.jpg
#        C2, part 2, slide 19 "One scene, every answer for free" | topic C2.5 Synthetic data
#        only this one: python3 C2/C2_part2_title_picture_and_animations_3d.py lab
if do('lab'):
    s = Scene(800, 600, 2)
    r = np.random.default_rng(21)
    im, p = s.sample(r, 'real', post=False, pos=(-0.10, -0.08))
    s.m.vis.headlight.ambient[:] = 0.34
    s.R.r.update_scene(s.d, s.R.cam, s.R.opt)
    im = cv2.resize(s.R.r.render(), (800, 600), interpolation=cv2.INTER_AREA)
    cv2.imwrite(AS + 'C2_part2_slide19_topic5_lab1.jpg', im[..., ::-1], [1, 92])
    b, sg = boxof(s)
    col = {s.gid('cup'): (228, 87, 46), s.gid('table'): (225, 229, 232), s.gid('wall'): (247, 249, 250), s.gid('floor'): (200, 206, 212)}
    pal = [(11, 138, 143), (91, 81, 184), (242, 169, 59), (46, 158, 91), (46, 112, 219), (120, 90, 60)]
    for i in range(6):
        col[s.gid(f'd{i}')] = pal[i]
    o = np.full(sg.shape + (3,), 255, np.uint8)
    [o.__setitem__(sg == k, v) for k, v in col.items()]
    cv2.imwrite(AS + 'C2_part2_slide19_topic5_lab3.jpg', cv2.resize(o, (800, 600), interpolation=cv2.INTER_AREA)[..., ::-1], [1, 92])
    R = s.R
    R.r.enable_depth_rendering()
    R.r.update_scene(s.d, R.cam, R.opt)
    z = R.r.render().copy()
    R.r.disable_depth_rendering()
    z = cv2.resize(z, (800, 600))
    q = np.clip((z - 0.9) / (2.0 - 0.9), 0, 1)
    cv2.imwrite(AS + 'C2_part2_slide19_topic5_lab2.jpg', cv2.applyColorMap((255 * (1 - q)).astype(np.uint8), cv2.COLORMAP_TURBO), [1, 92])
    print('depth', z.min(), np.percentile(z, 90))
    c = from_arr(im)
    for n, l, cc in (
        ('cup', 'cup', ACT),
        ('d0', 'box', SENSE),
        ('d1', 'bottle', THINK),
        ('d2', 'ball', INK),
        ('d3', 'book', (0.7, 0.45, 0.05)),
        ('d4', 'bowl', (0.18, 0.44, 0.86)),
        ('d5', 'pack', GRN),
    ):
        b, _ = boxof(s, n)
        if b:
            x0, y0, x1, y1 = b
            c.rrect(x0 - 4, y0 - 4, x1 - x0 + 8, y1 - y0 + 8, 4, stroke=cc, lw=5)
            wd = c.text(-900, 0, l, 28)
            c.rrect(x0 - 6, y0 - 38, wd + 18, 32, 4, fill=cc)
            c.text(x0 + 3, y0 - 13, l, 28, (1, 1, 1), True)
    cv2.imwrite(AS + 'C2_part2_slide19_topic5_lab4.jpg', c.arr()[..., ::-1], [1, 92])
    print('cup at', p)
# ---- grid and hero

# FIGURE C2_part2_slide20_topic5_grid.jpg
#        C2, part 2, slide 20 "Dice decide how the world looks" | topic C2.5 Synthetic data | book: Figure 17.7 (page 260)
# FIGURE C2_part2_slide21_topic5_k1.jpg
#        C2, part 2, slide 21 "We tried it: where is the cup?" | topic C2.5 Synthetic data | book: Figure 17.8 (page 260)
# FIGURE C2_part2_slide21_topic5_k2.jpg
#        C2, part 2, slide 21 "We tried it: where is the cup?" | topic C2.5 Synthetic data | book: Figure 17.8 (page 260)
# FIGURE C2_part2_slide21_topic5_k3.jpg
#        C2, part 2, slide 21 "We tried it: where is the cup?" | topic C2.5 Synthetic data | book: Figure 17.8 (page 260)
# FIGURE C2_part2_title_picture.jpg
#        C2, part 2, slide 1 "Can you trust a simulation?" | Title picture
#        only this one: python3 C2/C2_part2_title_picture_and_animations_3d.py grid
if do('grid'):
    s = Scene(300, 300, 2)
    r = np.random.default_rng(8)
    I = [s.sample(r, 'random')[0] for _ in range(64)]
    g_ = 8
    O = np.full((3 * 300 + 2 * g_, 8 * 300 + 7 * g_, 3), 255, np.uint8)
    for k in range(24):
        y, x = divmod(k, 8)
        O[y * (300 + g_) : y * (300 + g_) + 300, x * (300 + g_) : x * (300 + g_) + 300] = I[k]
    cv2.imwrite(AS + 'C2_part2_slide20_topic5_grid.jpg', O[..., ::-1], [1, 90])
    I2 = [s.sample(r, k)[0] for k in ('clean', 'clean', 'clean', 'random', 'random', 'random', 'real', 'real', 'real')]
    for i, k in enumerate(('clean', 'random', 'real')):
        cv2.imwrite(
            AS + full_name(f'c2_k{i+1}.jpg'),
            np.hstack([I2[3 * i], np.full((300, 8, 3), 255, np.uint8), I2[3 * i + 1], np.full((300, 8, 3), 255, np.uint8), I2[3 * i + 2]])[..., ::-1],
            [1, 91],
        )
    W, H = 2000, 1125
    T = 230
    gg = 14
    cw = 9 * (T + gg)
    ch = 7 * (T + gg)
    M = np.zeros((ch, cw, 3), np.float32)
    al = np.zeros((ch, cw, 1), np.float32)
    for k in range(63):
        y, x = divmod(k, 9)
        q = cv2.resize(I[k], (T, T), interpolation=cv2.INTER_AREA)
        M[y * (T + gg) : y * (T + gg) + T, x * (T + gg) : x * (T + gg) + T] = q
        al[y * (T + gg) : y * (T + gg) + T, x * (T + gg) : x * (T + gg) + T] = 1
    A_ = cv2.getPerspectiveTransform(np.float32([[0, 0], [cw, 0], [cw, ch], [0, ch]]), np.float32([[760, 190], [2250, -330], [2250, 1440], [640, 1010]]))
    mw = cv2.warpPerspective(M, A_, (W, H), flags=cv2.INTER_AREA)
    aw = cv2.warpPerspective(al, A_, (W, H))
    aw = aw[..., None] if aw.ndim == 2 else aw
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    fade = np.clip((xx - 820) / 650, 0, 1)[..., None] ** 1.1
    bg = (
        np.array([15, 23, 31.0])
        + (np.array([34, 48, 61.0]) - np.array([15, 23, 31.0])) * np.clip(1 - np.hypot((xx - 1450) / 1100, (yy - 560) / 800), 0, 1)[..., None]
    )
    o = bg * (1 - aw * fade) + mw * aw * fade * 0.96
    cv2.imwrite(AS + 'C2_part2_title_picture.jpg', np.clip(o, 0, 255).astype(np.uint8)[..., ::-1], [1, 92])

# FIGURE C2_part2_topic3_three_{dog,hand,drone}.jpg
#        C2, part 2, "Three real robots that crossed the gap" | topic C2.3
#        free models from the MuJoCo Menagerie (ANYmal C: BSD 3-Clause; Shadow Hand, Skydio X2: Apache 2.0), drawn by us;
#        similar to the robots of the papers, not the same ones
#        only this one: python3 C2/C2_part2_title_picture_and_animations_3d.py three
if do('three'):
    for name, file, key, at, dist, az, el in (
        ('dog', 'anybotics_anymal_c/anymal_c.xml', 0, [0, 0, 0.36], 2.35, 125, -12),
        ('hand', 'shadow_hand/right_hand.xml', None, [0.22, 0, 0.01], 0.80, 110, -40),
        ('drone', 'skydio_x2/x2.xml', None, [0, 0, 0.05], 1.15, 125, -24),
    ):
        R = Robot(file, 1000, 440, 2, fovy=30, amb=0.55)
        m, d = R.m, R.d
        if key is not None and m.nkey:
            mujoco.mj_resetDataKeyframe(m, d, key)
        if name == 'drone':
            d.qpos[:3] = 0
        if name == 'hand':
            for j in range(m.njnt):
                n = m.joint(j).name
                if n.endswith('J2') or n.endswith('J3') and 'TH' not in n:
                    d.qpos[m.jnt_qposadr[j]] = 0.55
        mujoco.mj_forward(m, d)
        R.view(at, dist, az, el)
        cv2.imwrite(ROOT + f'/pictures/C2_part2_topic3_three_{name}.jpg', cv2.cvtColor(over(R.frame(), PB), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])
