import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C1', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path.insert(0, (ROOT + '/A1'))
from C1_shared_drawing_helpers import *

do = do_(sys.argv[1:])

# FIGURE C1_part1_slide06_topic1_opener.gif
#        C1, part 1, slide 6 "Many programs, one robot" | topic C1.1 Nodes, topics, services, actions
#        only this one: python3 C1/C1_part1_title_picture_and_opener_animations.py o1
if do('o1'):
    S = 900
    N = 120
    fr = []
    ns = {
        'laser': (150, 220, T_),
        'camera': (150, 640, T_),
        'map': (450, 130, V_),
        'plan': (470, 430, V_),
        'safety': (430, 730, V_),
        'wheels': (750, 560, O_),
        'screen': (750, 220, Y_),
    }
    E_ = [
        ('laser', 'map', 3, 8),
        ('laser', 'safety', 3, 8),
        ('camera', 'plan', 1, 17),
        ('map', 'plan', 1, 13),
        ('plan', 'wheels', 3, 8),
        ('safety', 'wheels', 4, 7),
        ('map', 'screen', 1, 12),
        ('camera', 'safety', 1, 15),
    ]
    for k in range(N):
        c = Cv(S, S, DK)
        u = k / N
        act = {}
        for a, b, n, r in E_:
            c.line([ns[a][:2], ns[b][:2]], GR, 4, 0.35)
        for a, b, n, r in E_:
            for j in range(n):
                z = (u * 2 + j / n + (hash(a + b) % 7) / 7 if 0 else u * 2 + j / n + len(a + b) * 0.137) % 1
                glow(c, lerp(ns[a][:2], ns[b][:2], z), r, ns[a][2])
                if z > 0.86 or z < 0.05:
                    act[b if z > 0.5 else a] = 1
        for nm, (x, y, col) in ns.items():
            c.rrect(x - 82, y - 42, 164, 84, 18, fill=(0.19, 0.26, 0.32), stroke=col, lw=7 if nm in act else 4)
            c.text(x, y + 11, nm, 34, WHITE, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part1_slide06_topic1_opener.gif', 18, 96, dither='none')

# FIGURE C1_part1_slide22_topic2_opener.gif
#        C1, part 1, slide 22 "Where is what?" | topic C1.2 Frames, robot description, RViz
#        only this one: python3 C1/C1_part1_title_picture_and_opener_animations.py o2
if do('o2'):
    import A1_turtlebot_model as tb3

    sp = tb3.spec()
    root = sp.worldbody
    S = 900
    axes(sp, root, 0.16, r=0.0045, pos=(-0.33, -0.26, 0))
    r = Robot(spec=sp, w=S, h=S, ss=2, fovy=28, amb=0.6)
    v = ([0.0, 0.0, 0.07], 1.75, 140, -26)
    r.view(*v)
    P = Cam(*v, 28, S, S)
    print([mujoco.mj_id2name(r.m, mujoco.mjtObj.mjOBJ_BODY, i) for i in range(r.m.nbody)])
    b0 = r.m.body_pos.copy()
    q0 = r.m.body_quat.copy()
    fr = []
    N = 96
    top = [i for i in range(1, r.m.nbody) if r.m.body_parentid[i] == 0]
    for k in range(N):
        u = 2 * pi * k / N
        p = np.array([0.17 * c_(u), 0.17 * s_(u), 0])
        th = u + pi / 2
        Rm = rz(th)
        for i in top:
            r.m.body_pos[i] = p + Rm @ b0[i]
            r.m.body_quat[i] = quat(Rm)
        c = from_arr(over(r.frame(), DKB))

        def fr3(o, R_, L, lab, col):
            O = P(o)
            for j, cc in enumerate(((0.93, 0.32, 0.25), (0.35, 0.80, 0.45), (0.35, 0.60, 1.0))):
                e = P(np.array(o) + R_[:, j] * L)
                c.arrow(*O, *e, cc, 7, 18)
            if lab:
                c.text(O[0] + 16, O[1] + 34, lab, 31, col, True)
            return O

        A = P((-0.33, -0.26, 0))
        B = p
        L = p + Rm @ np.array([-0.03, 0, 0.19])
        c.line([A, P(B)], (0.85, 0.88, 0.92), 4, 0.7, [5, 12])
        c.line([P(B), P(L)], (0.85, 0.88, 0.92), 4, 0.7, [5, 12])
        fr3(B, Rm, 0.13, 'base_link', WHITE)
        fr3(L, Rm, 0.10, 'laser_link', WHITE)
        c.text(A[0] - 30, A[1] + 46, 'map', 34, WHITE, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part1_slide22_topic2_opener.gif', 16, 128)
    r.r.close()

# FIGURE C1_part1_slide31_topic3_opener.gif
#        C1, part 1, slide 31 "Record, replay, repair" | topic C1.3 Recording, quality of service, debugging
#        only this one: python3 C1/C1_part1_title_picture_and_opener_animations.py o3
if do('o3'):
    S = 900
    N = 120
    fr = []
    rr = np.random.default_rng(2)
    tr = [(T_, 60), (O_, 24), (V_, 90), (Y_, 9)]
    ev = [sorted(rr.uniform(0, 1, n)) for _, n in tr]
    for k in range(N):
        u = k / N
        c = Cv(S, S, DK)
        for i, x in enumerate((270, 630)):
            R = [95 + 80 * u, 175 - 80 * u][1 - i]
            c.circ(x, 250, 190, fill=(0.19, 0.26, 0.32), stroke=GR, w=6)
            c.circ(x, 250, R, fill=(0.36, 0.42, 0.48))
            a = -2 * pi * 2 * u * (1)
            [c.circ(x + 52 * c_(a + q * 2 * pi / 3), 250 + 52 * s_(a + q * 2 * pi / 3), 19, fill=DK) for q in range(3)]
            c.circ(x, 250, 16, fill=WHITE)
        c.line([(120, 470), (780, 470)], (0.36, 0.42, 0.48), 14)
        c.rrect(410, 440, 80, 60, 10, fill=(0.94, 0.96, 0.97))
        for i, (col, n) in enumerate(tr):
            y = 570 + i * 72
            c.line([(100, y), (800, y)], GR, 3, 0.4)
            for t in ev[i]:
                x = 100 + 700 * ((t - u) % 1)
                h = 16 if abs(x - 450) > 12 else 30
                c.line([(x, y - h), (x, y + h)], col, 5 if n < 50 else 4, 0.95 if x < 450 else 0.45)
        c.line([(450, 510), (450, 820)], WHITE, 5)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C1_part1_slide31_topic3_opener.gif', 18, 64, dither='none')

# FIGURE C1_part1_title_picture.jpg
#        C1, part 1, slide 1 "How do robot programs talk?" | Title picture
#        only this one: python3 C1/C1_part1_title_picture_and_opener_animations.py hero
if do('hero'):
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([15, 23, 31.0])
    c1 = np.array([38, 54, 67.0])
    dd = np.clip(1 - np.hypot((xx - 1450) / 1100, (yy - 560) / 720), 0, 1)[..., None]
    bg = np.clip(c0 + (c1 - c0) * dd, 0, 255).astype(np.uint8)
    r = Robot('hello_robot_stretch_3/stretch.xml', 900, 1050, 2, fovy=26, amb=0.6)
    r.view([0.0, -0.18, 0.68], 3.55, 30, -8)
    f = r.frame()
    ys, xs = np.where(f[..., 3] > 4)
    f = f[ys.min() : ys.max(), xs.min() : xs.max()]
    print(f.shape)
    r.r.close()
    h_, w_ = f.shape[:2]
    X0, Y0 = 1480 - w_ // 2, H // 2 - h_ // 2
    c = from_arr(bg)
    ns = [
        ('camera', 1115, 250, T_),
        ('laser', 1060, 820, T_),
        ('map', 1330, 110, V_),
        ('plan', 1800, 170, V_),
        ('arm', 1880, 430, O_),
        ('gripper', 1870, 680, O_),
        ('wheels', 1790, 930, O_),
        ('speech', 1080, 540, Y_),
    ]
    hub = (1480, 560)
    for i, (n, x, y, col) in enumerate(ns):
        c.line([(x, y), hub], GR, 4, 0.30)
        [glow(c, lerp((x, y), hub, z), r_, col) for z, r_ in ((0.28, 9), (0.48, 7), (0.66, 6))]
    for a, b in ((0, 2), (2, 3), (3, 4), (4, 5), (1, 6), (7, 3)):
        p, q = ns[a], ns[b]
        c.line([p[1:3], q[1:3]], GR, 3, 0.16)
    im = c.arr().astype(np.float32)
    a = f[..., 3:] / 255.0
    y0 = max(0, Y0)
    im[y0 : y0 + h_, X0 : X0 + w_] = im[y0 : y0 + h_, X0 : X0 + w_] * (1 - a) + f[..., :3] * a
    c = from_arr(im.astype(np.uint8))
    for n, x, y, col in ns:
        c.rrect(x - 88, y - 36, 176, 72, 16, fill=(0.13, 0.18, 0.23), stroke=col, lw=5)
        c.text(x, y + 11, n, 34, WHITE, True, 'c')
    a = c.arr()
    cv2.imwrite(AS + 'C1_part1_title_picture.jpg', a[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/C1/h1.jpg', cv2.resize(a[..., ::-1], (1000, 562)))
