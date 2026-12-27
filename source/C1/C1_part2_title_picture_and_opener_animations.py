import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path.insert(0, (ROOT + '/A1'))
from C1_shared_drawing_helpers import *

do = do_(sys.argv[1:])
sm = lambda u: clamp(u) ** 2 * (3 - 2 * clamp(u))
S = 900
BOX = (0.19, 0.26, 0.32)


def lab(c, x, y, w, h, t, col, lw=5, sz=34):
    c.rrect(x - w / 2, y - h / 2, w, h, 16, fill=BOX, stroke=col, lw=lw)
    c.text(x, y + sz * 0.33, t, sz, WHITE, True, 'c')


# FIGURE C1_part2_slide04_topic4_opener.gif
#        C1, part 2, slide 4 "One plug for every motor" | topic C1.4 ros2_control
#        only this one: python3 C1/C1_part2_title_picture_and_opener_animations.py p4
if do('p4'):
    fr = []
    N = 108
    o = (450, 450)
    for k in range(N):
        u = k / N
        c = Cv(S, S, DK)
        ph = (u * 3) % 1
        a = 2 * pi * u * 2 / 5 * 2
        c.circ(*o, 190, fill=(0.09, 0.13, 0.17))
        c.circ(*o, 150, fill=(0.30, 0.38, 0.45))
        [c.line([o, (o[0] + 140 * c_(a + q * 2 * pi / 5), o[1] + 140 * s_(a + q * 2 * pi / 5))], DK, 16) for q in range(5)]
        c.circ(*o, 44, fill=Y_)
        c.circ(*o, 16, fill=DK)
        for q in range(36):
            b = a + q * 2 * pi / 36 * 1
            c.line([(o[0] + 180 * c_(b), o[1] + 180 * s_(b)), (o[0] + 194 * c_(b), o[1] + 194 * s_(b))], (0.36, 0.44, 0.50), 9)
        for i, (t, col) in enumerate((('read', T_), ('update', V_), ('write', O_))):
            a0 = -pi / 2 - pi / 3 + i * 2 * pi / 3 + 0.07
            a1 = a0 + 2 * pi / 3 - 0.14
            on = i / 3 <= ph < (i + 1) / 3
            q = clamp((ph - i / 3) * 3) if on else (1 if ph >= (i + 1) / 3 else 0)
            P = [(o[0] + 300 * c_(z), o[1] + 300 * s_(z)) for z in np.linspace(a0, a1, 40)]
            c.line(P, col, 20, 0.25)
            if q > 0:
                m = max(2, int(40 * q))
                c.line(P[:m], col, 20, 1 if on else 0.75)
            if on:
                glow(c, P[min(39, int(40 * q))], 20, col)
            am = (a0 + a1) / 2
            lab(c, o[0] + 390 * c_(am) * (0.93 if i else 1), o[1] + 390 * s_(am) * (0.98 if i else 1), 180, 78, t, col, 8 if on else 4)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part2_slide04_topic4_opener.gif', 18, 96, dither='none')

# FIGURE C1_part2_slide12_topic5_opener.gif
#        C1, part 2, slide 12 "Hello, who is there?" | topic C1.5 DDS, Zenoh, several machines
#        only this one: python3 C1/C1_part2_title_picture_and_opener_animations.py p5
if do('p5'):
    fr = []
    N = 54  # one period; the pattern repeats after it
    M = [('robot', 210, 640, O_), ('laptop', 690, 640, T_), ('robot 2', 450, 200, V_)]
    for k in range(N):
        u = k / N
        c = Cv(S, S, DK)
        for i, (t, x, y, col) in enumerate(M):
            for j in range(3):
                z = (u + i / 3 + j / 3) % 1
                c.circ(x, y, 70 + 330 * z, stroke=col, w=5, a=0.55 * (1 - z) ** 1.5)
        for a, b in ((0, 1), (1, 2), (2, 0), (1, 0), (2, 1), (0, 2)):
            p, q = M[a], M[b]
            d = np.array([q[1] - p[1], q[2] - p[2]], float)
            n = np.array([-d[1], d[0]]) / np.hypot(*d) * 13
            c.line([(p[1] + n[0], p[2] + n[1]), (q[1] + n[0], q[2] + n[1])], GR, 3, 0.3)
            for j in range(3):
                z = (u + j / 3 + a * 0.13) % 1
                g = lerp((p[1] + n[0], p[2] + n[1]), (q[1] + n[0], q[2] + n[1]), z)
                glow(c, g, 8, p[3])
        for t, x, y, col in M:
            lab(c, x, y, 190, 100, t, col, 6, 36)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part2_slide12_topic5_opener.gif', 18, 110, dither='none')

# FIGURE C1_part2_slide21_topic6_opener.gif
#        C1, part 2, slide 21 "The small brain" | topic C1.6 micro-ROS on microcontrollers
#        only this one: python3 C1/C1_part2_title_picture_and_opener_animations.py p6
if do('p6'):
    fr = []
    N = 90
    tr = []
    r0 = np.random.default_rng(5)
    for s in range(4):
        for i in range(6):
            q = -125 + i * 50
            L = [(q, -190), (q, -250)]
            e = q * 1.9
            L += [(e, -250 - abs(e - q) * 0.8), (e, -440)]
            ang = s * pi / 2
            P = [(450 + x * c_(ang) - y * s_(ang), 450 + x * s_(ang) + y * c_(ang)) for x, y in L]
            tr.append((P, (T_, O_, V_, Y_)[(i + s) % 4], r0.uniform(), 1 if (i + s) % 2 else -1))

    def along(P, z):
        d = [math.dist(a, b) for a, b in zip(P, P[1:])]
        z *= sum(d)
        for a, b, l in zip(P, P[1:], d):
            if z <= l:
                return lerp(a, b, z / max(l, 1e-6))
            z -= l
        return P[-1]

    for k in range(N):
        u = k / N
        c = Cv(S, S, DK)
        for P, col, ph, dr in tr:
            c.line(P, (0.33, 0.42, 0.49), 7)
            for j in range(2):
                z = (u + ph + j / 2) % 1
                glow(c, along(P, z if dr > 0 else 1 - z), 8, col)
        for s in range(4):
            for i in range(6):
                q = -125 + i * 50
                a = s * pi / 2
                x, y = q, -178
                c.circ(450 + x * c_(a) - y * s_(a), 450 + x * s_(a) + y * c_(a), 15, fill=(0.75, 0.80, 0.84))
        c.rrect(270, 270, 360, 360, 22, fill=(0.08, 0.11, 0.15), stroke=(0.45, 0.53, 0.60), lw=5)
        c.circ(305, 305, 12, fill=(0.45, 0.53, 0.60))
        c.text(450, 425, '520 kB', 84, WHITE, True, 'c')
        c.text(450, 480, 'of memory for everything', 31, T_, True, 'c')
        q = 0.5 + 0.5 * c_(2 * pi * u * 2)
        c.circ(450, 555, 18, fill=O_, a=0.35 + 0.65 * q)
        c.text(450, 600, '', 28)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part2_slide21_topic6_opener.gif', 16, 96, dither='none')

# FIGURE C1_part2_slide28_topic7_opener.gif
#        C1, part 2, slide 28 "Test before it drives" | topic C1.7 Containers, tests, integration
#        only this one: python3 C1/C1_part2_title_picture_and_opener_animations.py p7
if do('p7'):
    fr = []
    N = 144
    n = 5
    sp = 230
    good = [1, 1, 0, 1, 1]
    for k in range(N):
        u = k / N
        c = Cv(S, S, DK)
        y = 640
        c.rrect(-40, y, 980, 46, 20, fill=(0.30, 0.38, 0.45))
        [c.circ(-20 + i * 76.67 + (1150 * u) % 76.67, y + 23, 15, fill=DK) for i in range(14)]
        c.rrect(410, 210, 80, 90, 12, fill=(0.30, 0.38, 0.45))
        c.rrect(330, 290, 240, 60, 14, fill=(0.36, 0.45, 0.52))
        for i in range(n):
            x = -110 + ((i + u * n) % n) * sp
            j = i % n
            ok = good[j]
            past = x > 450
            dx = x - 450
            Y = y - 150
            fall = 0
            if past and not ok and dx > 150:
                fall = (dx - 150) / 170
                Y += 0
            col = BOX if not past else (G_ if ok else O_)
            yy = Y - 0 + (fall**2 * 420 if fall else 0)
            rotq = fall * 0.8
            c.c.save()
            c.c.translate(x, yy + 75)
            c.c.rotate(rotq)
            c.rrect(-75, -75, 150, 150, 14, fill=(0.24, 0.33, 0.41), stroke=col if past else GR, lw=8)
            if past:
                if ok:
                    c.line([(-32, 4), (-8, 30), (36, -28)], G_, 15)
                else:
                    c.line([(-28, -28), (28, 28)], O_, 15)
                    c.line([(28, -28), (-28, 28)], O_, 15)
            else:
                c.text(0, 14, 'code', 40, WHITE, True, 'c')
            c.c.restore()
        c.c.move_to(345, 350)
        c.c.line_to(555, 350)
        c.c.line_to(600, 640)
        c.c.line_to(300, 640)
        c.c.close_path()
        c.col(T_, 0.16 + 0.08 * s_(2 * pi * u * 4))
        c.c.fill()
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part2_slide28_topic7_opener.gif', 16, 96, dither='none')

# FIGURE C1_part2_slide36_topic8_opener.gif
#        C1, part 2, slide 36 "When ROS does not fit" | topic C1.8 When not to use ROS
#        only this one: python3 C1/C1_part2_title_picture_and_opener_animations.py p8
if do('p8'):
    s = mujoco.MjSpec.from_file((ROOT + '/models/mujoco_menagerie/skydio_x2/x2.xml'))
    W = 760
    r = Robot(spec=s, w=W, h=W, ss=2, fovy=30, amb=0.55)
    print(
        [mujoco.mj_id2name(r.m, mujoco.mjtObj.mjOBJ_BODY, i) for i in range(r.m.nbody)],
        r.m.nq,
        [(mujoco.mj_id2name(r.m, mujoco.mjtObj.mjOBJ_SITE, i), r.m.site_pos[i].round(3).tolist()) for i in range(r.m.nsite)],
    )
    N = 64
    fr = []
    bg = np.zeros((W, W, 3), np.uint8)
    bg[:] = np.array(DKB)[:3] if not isinstance(DKB, int) else 34
    v = ([0, 0, -0.13], 2.05, 135, -20)
    r.view(*v)
    P = Cam(*v, 30, W, W)
    for k in range(N):
        u = 2 * pi * k / N
        roll, pitch = 0.10 * s_(u), 0.10 * c_(u)
        R_ = rx(roll) @ ry(pitch)
        r.d.qpos[:3] = (0.05 * s_(u), 0.05 * c_(u), 0.12 + 0.035 * s_(2 * u))
        r.d.qpos[3:7] = quat(R_)
        f = r.frame()
        c = from_arr(over(f, DKB))
        for x, y in ((-0.14, -0.18), (-0.14, 0.18), (0.14, 0.18), (0.14, -0.18)):
            pass
        q = np.array([0, 0, -0.52])
        g = P(q)
        c.rrect(g[0] - 105, g[1] - 36, 210, 72, 14, fill=BOX, stroke=T_, lw=5)
        c.text(g[0], g[1] + 11, 'remote control', 28, WHITE, True, 'c')
        d = P(r.d.qpos[:3] + np.array([0, 0, -0.08]))
        for j in range(4):
            z = (k / N * 2 + j / 4) % 1
            glow(c, lerp((g[0] - 24, g[1] - 40), (d[0] - 24, d[1] + 20), z), 7, T_)
            glow(c, lerp((d[0] + 24, d[1] + 20), (g[0] + 24, g[1] - 40), z), 7, O_)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part2_slide36_topic8_opener.gif', 16, 128)
    r.r.close()

# FIGURE C1_part2_title_picture.jpg
#        C1, part 2, slide 1 "Why does it fail in the building?" | Title picture
#        only this one: python3 C1/C1_part2_title_picture_and_opener_animations.py hero
if do('hero'):
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([15, 23, 31.0])
    c1 = np.array([38, 54, 67.0])
    dd = np.clip(1 - np.hypot((xx - 1360) / 1100, (yy - 600) / 760), 0, 1)[..., None]
    c = from_arr(np.clip(c0 + (c1 - c0) * dd, 0, 255).astype(np.uint8))
    L = [('your program', T_), ('ROS 2 library', V_), ('middleware', Y_), ('network', G_), ('motor', O_)]
    cx = 1330
    hw, hd = 410, 150
    r0 = np.random.default_rng(3)
    y = lambda i: 215 + i * 178
    pts = [(r0.uniform(-0.8, 0.8), r0.uniform(-0.75, 0.75)) for _ in range(11)]
    to = lambda i, a, b: (cx + (a - b) * hw * 0.5 * 1.0 + 0, y(i) + (a + b) * hd * 0.5)
    for i in range(4, -1, -1):
        P = [to(i, -1, -1), to(i, 1, -1), to(i, 1, 1), to(i, -1, 1)]
        Q = [(a, b + 16) for a, b in P]
        poly(c, Q, (0.05, 0.08, 0.11), 0.8)
        poly(c, P, tuple(v * 0.42 + 0.06 for v in L[i][1]), 0.82)
        c.line(P, L[i][1], 4, 0.95, close=True)
        for g in np.linspace(-0.8, 0.8, 5):
            c.line([to(i, g, -1), to(i, g, 1)], L[i][1], 1.5, 0.28)
            c.line([to(i, -1, g), to(i, 1, g)], L[i][1], 1.5, 0.28)
        if i > 0:
            for j, (a, b) in enumerate(pts):
                p = to(i - 1, a, b)
                q = to(i, a, b)
                c.line([(p[0], p[1] + 8), q], WHITE, 2, 0.22)
                z = (j * 0.37 + i * 0.23) % 1
                glow(c, (q[0], p[1] + (q[1] - p[1]) * z), 7, L[i - 1][1])
    for i, (t, col) in enumerate(L):
        e = to(i, 1, -1)
        c.text(e[0] + 14, e[1] + 12, t, 36, col, True)
    a = c.arr()
    cv2.imwrite(AS + 'C1_part2_title_picture.jpg', a[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/C1/h2.jpg', cv2.resize(a[..., ::-1], (1000, 562)))
