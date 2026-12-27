import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from E2_people_and_cart_3d import *

D = do_(sys.argv[1:])
DKF = np.array(DKB, np.uint8)


def light(sp, pos, dr, df, shadow=True, typ='dir'):
    l = sp.worldbody.add_light()
    l.pos = pos
    l.dir = dr
    l.diffuse = df
    l.type = mujoco.mjtLightType.mjLIGHT_DIRECTIONAL if typ == 'dir' else mujoco.mjtLightType.mjLIGHT_SPOT
    l.castshadow = shadow
    l.cutoff = 60
    l.exponent = 8
    l.attenuation = [1, 0, 0.0] if typ == 'dir' else [0.6, 0.0, 0.10]
    return l


# FIGURE E2_title_picture.jpg
#        E2, slide 1 "Who goes first?" | Title picture
if D('hero'):
    W, H = 2000, 1125
    sp = mujoco.MjSpec()
    g(sp.worldbody, BOX, [9, 3, 0.01], (6, 0, -0.011), (0.30, 0.26, 0.21, 1))
    shelf3(sp, -3, 13, 1.75, 1, 2.4, 3, 0.75)
    shelf3(sp, -3, 13, -1.75, -1, 2.4, 5, 0.75)
    g(sp.worldbody, BOX, [0.02, 2.2, 1.6], (13.2, 0, 1.5), (0.20, 0.24, 0.30, 1))
    cart3(sp, 'cart', (1.15, -0.62, 0), -0.30)
    person3(sp, 'p', (4.3, 0.30, 0), pi + 0.05, BC[1], ph=1.1, bag=BC[2])
    person3(sp, 'q', (8.6, -1.15, 0), -pi / 2, BC[4], hair=(0.1, 0.08, 0.08, 1), pose='read')
    for x in (1.2, 4.4, 8.4):
        light(sp, (x, 0, 3.4), (0, 0, -1), (0.75, 0.66, 0.52), True, 'spot')
    look, dist, az, el, fov = (3.6, 0.80, 0.62), 8.1, 16, -13, 30
    r = Robot(spec=sp, w=W, h=H, ss=1.5 if False else 2, amb=0.16, fovy=fov).view(look, dist, az, el)
    im = r.frame()
    save(im, '/tmp/robotics/E2/hero_raw.png')
    C_ = Cam(look, dist, az, el, fov, W, H)
    rgb = im[..., :3].astype(np.float32)
    a = im[..., 3:4] / 255.0
    rgb = rgb * a + np.array([20, 26, 34]) * (1 - a)
    # ground positions of all pixels -> egg shaped space in front of the person
    k = C_.k
    uu, vv = np.meshgrid((np.arange(W) - W / 2) / k, (H / 2 - np.arange(H)) / k)
    d = C_.f + uu[..., None] * C_.r + vv[..., None] * C_.u
    t = -C_.c[2] / np.minimum(d[..., 2], -1e-4)
    P = C_.c + d * t[..., None]
    r.r.enable_segmentation_rendering()
    r.r.update_scene(r.d, r.cam, r.opt)
    seg = r.r.render()[..., 0]
    r.r.disable_segmentation_rendering()
    floor = cv2.resize((seg == 0).astype(np.float32), (W, H), interpolation=cv2.INTER_AREA)
    dx = -(P[..., 0] - 4.3)
    dy = P[..., 1] - 0.30
    sx = np.where(dx > 0, 1.9, 0.55)
    q = (dx / sx) ** 2 + (dy / 0.62) ** 2
    m = np.clip(np.exp(-1.3 * q), 0, 1) * floor
    rgb = glow(rgb, m, ACT, 0.62)
    ring = np.exp(-(((np.sqrt(q) - 1) / 0.022) ** 2)) * floor
    rgb = glow(rgb, ring, (1, 0.72, 0.55), 0.9)
    path = lambda s: (1.45 + s, -0.62 - 0.40 * ease(s / 1.1) + 0.38 * ease((s - 3.6) / 2.2))
    pm = np.zeros((H, W), np.float32)
    for i in range(26):
        s = i * 0.24
        x, y = path(s)
        w = 0.055
        dd = np.maximum(np.abs(P[..., 0] - x) / 0.075, np.abs(P[..., 1] - y) / w)
        pm = np.maximum(pm, np.clip((1.15 - dd) / 0.3, 0, 1) * (1 - 0.018 * i))
    rgb = glow(rgb, pm * floor, SENSE, 0.95)
    gl = cv2.GaussianBlur(pm * floor, (0, 0), 16)
    rgb = rgb + gl[..., None] * np.array([30, 150, 155]) * 0.5
    u = np.linspace(0, 1, W)[None, :]
    v = np.linspace(0, 1, H)[:, None]
    dark = 0.10 + 0.90 * np.clip((u - 0.36) / 0.26, 0, 1) ** 1.2
    dark = dark * (1 - 0.35 * np.clip((v - 0.80) / 0.2, 0, 1) * np.clip((0.75 - u) / 0.3, 0, 1))
    rgb = rgb * dark[..., None] + np.array([20, 27, 36]) * (1 - dark[..., None])
    rgb = np.clip((rgb / 255) ** 0.94 * 255 * 1.06, 0, 255)
    cv2.imwrite(AS + 'E2_title_picture.jpg', rgb.astype(np.uint8)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 92])
    print('hero')


def base_spec(floor=(0.70, 0.67, 0.61, 1), sx=2.2, sy=1.6):
    sp = mujoco.MjSpec()
    (g(sp.worldbody, BOX, [sx, sy, 0.02], (0, 0, -0.021), floor) if floor else None)
    return sp


# FIGURE E2_slide04_opening_day1.png
#        E2, slide 4 "One day of the library cart" | Opening
# FIGURE E2_slide04_opening_day2.png
#        E2, slide 4 "One day of the library cart" | Opening
# FIGURE E2_slide04_opening_day3.png
#        E2, slide 4 "One day of the library cart" | Opening
# FIGURE E2_slide04_opening_day4.png
#        E2, slide 4 "One day of the library cart" | Opening
# FIGURE E2_slide04_opening_day5.png
#        E2, slide 4 "One day of the library cart" | Opening ; E2, slide 39 "Three jobs near the body" | topic E2.5 Robots that touch us
# FIGURE E2_slide04_opening_day6.png
#        E2, slide 4 "One day of the library cart" | Opening
if D('day'):

    def shot(sp, fn, look=(0, 0, 0.72), dist=5.6, az=125, el=-20, fov=30, w=640, h=460):
        sp = sp.copy()
        light(sp, (2, -2, 5), (-0.45, 0.45, -1), (0.22, 0.22, 0.22))
        r = Robot(spec=sp, w=w, h=h, ss=2, amb=0.34, fovy=fov).view(look, dist, az, el)
        im = r.frame()
        save(im, AS + full_name('e2_' + fn + '.png'))
        return im

    sp = base_spec()
    shelf3(sp, -2, 2, 1.25, 1, 1.72, 3)
    cart3(sp, 'c', (-0.95, -0.35, 0), 0.0)
    person3(sp, 'p', (0.95, 0.2, 0), pi, BC[1], ph=1.1, bag=BC[2])
    a = shot(sp, 'day1', az=115)
    sp = base_spec()
    cart3(sp, 'c', (-1.3, -0.1, 0), 0.0)
    r = np.random.default_rng(2)
    for i, (x, y, t) in enumerate(((0.1, 0.75, pi), (0.65, -0.45, 0), (1.35, 0.45, pi), (-0.35, -0.95, 0.1), (1.5, -1.05, pi), (-0.75, 1.05, 0))):
        person3(
            sp,
            f'p{i}',
            (x, y, 0),
            t,
            [BC[1], BC[4], BC[3], BC[7], (0.20, 0.45, 0.75, 1), BC[0]][i],
            hair=[(0.2, 0.13, 0.09, 1), (0.1, 0.08, 0.08, 1), (0.45, 0.28, 0.14, 1)][i % 3],
            ph=1.0 + i,
            bag=BC[5] if i % 2 else None,
        )
    shot(sp, 'day2', az=118, el=-28, dist=6.9)
    sp = base_spec()
    shelf3(sp, -2, 2, 1.25, 1, 1.72, 4)
    cart3(sp, 'c', (-1.05, -0.25, 0), 0.25)
    person3(sp, 'p', (0.55, -0.15, 0), pi / 2 + 0.25, BC[7], hair=(0.1, 0.08, 0.08, 1), pose='point')
    shot(sp, 'day3', az=112)
    sp = base_spec()
    cart3(sp, 'c', (-1.15, 0.55, 0), 0.0)
    g(sp.worldbody, BOX, [0.05, 0.45, 1.05], (-0.15, 1.1, 1.05), (0.62, 0.67, 0.72, 1))
    g(sp.worldbody, BOX, [0.05, 0.45, 1.05], (-0.15, -0.35 + 0.0, 1.05), (0.62, 0.67, 0.72, 1)) if False else None
    g(sp.worldbody, BOX, [0.05, 0.55, 0.03], (-0.35, 0.55, 0.03), BC[2])
    g(sp.worldbody, BOX, [0.45, 0.30, 0.02], (1.25, -0.55, 0.74), WD4)
    [g(sp.worldbody, BOX, [0.02, 0.02, 0.36], (1.25 + u, -0.55 + v, 0.36), D4) for u in (0.4, -0.4) for v in (0.25, -0.25)]
    g(sp.worldbody, BOX, [0.012, 0.21, 0.14], (1.08, -0.55, 0.93), D4, quat(ry(-0.2)))
    g(sp.worldbody, BOX, [0.010, 0.19, 0.12], (1.093, -0.55, 0.93), (0.55, 0.80, 0.95, 1), quat(ry(-0.2)))
    person3(sp, 'p', (1.95, -0.55, 0), pi, BC[4], pose='sit')
    g(sp.worldbody, BOX, [0.20, 0.20, 0.03], (1.98, -0.55, 0.44), (0.55, 0.62, 0.68, 1))
    [g(sp.worldbody, BOX, [0.018, 0.018, 0.21], (1.98 + u, -0.55 + v, 0.21), D4) for u in (0.17, -0.17) for v in (0.17, -0.17)]
    shot(sp, 'day4', look=(0.35, 0, 0.62), az=118, el=-20)
    sp = base_spec()
    person3(sp, 'p', (0.75, 0, 0), pi, (0.20, 0.45, 0.75, 1), hair=(0.55, 0.55, 0.57, 1), pose='sit', bag='reach')
    for sd in (1, -1):
        g(sp.worldbody, CYL, [0.30, 0.018, 0], (0.80, 0.29 * sd, 0.30), (0.13, 0.19, 0.24, 1), (0.7071, 0.7071, 0, 0))
        g(sp.worldbody, CYL, [0.26, 0.020, 0], (0.80, 0.29 * sd, 0.30), (0.75, 0.78, 0.82, 1), (0.7071, 0.7071, 0, 0))
        g(sp.worldbody, CYL, [0.07, 0.02, 0], (0.32, 0.22 * sd, 0.07), (0.13, 0.19, 0.24, 1), (0.7071, 0.7071, 0, 0))
    g(sp.worldbody, BOX, [0.22, 0.24, 0.03], (0.78, 0, 0.43), (0.55, 0.62, 0.68, 1))
    g(sp.worldbody, BOX, [0.03, 0.24, 0.27], (1.0, 0, 0.72), (0.55, 0.62, 0.68, 1))
    cart3(sp, 'c', (-0.95, 0.05, 0), 0.0)
    W_ = sp.worldbody
    limb(W_, (-0.95, 0.05, 0.95), (-0.85, 0.05, 1.32), 0.045, (0.75, 0.78, 0.82, 1))
    limb(W_, (-0.85, 0.05, 1.32), (-0.28, 0.05, 1.12), 0.040, (0.75, 0.78, 0.82, 1))
    g(W_, SPH, [0.06, 0, 0], (-0.85, 0.05, 1.32), BC[2])
    g(W_, SPH, [0.055, 0, 0], (-0.28, 0.05, 1.12), BC[2])
    [limb(W_, (-0.28, 0.05 + q, 1.12), (-0.12, 0.05 + q, 1.08), 0.014, D4) for q in (0.05, -0.05)]
    g(W_, BOX, [0.11, 0.022, 0.15], (-0.03, 0.05, 1.07), BC[0])
    g(W_, BOX, [0.10, 0.024, 0.138], (-0.022, 0.05, 1.07), (0.97, 0.96, 0.92, 1))
    shot(sp, 'day5', look=(0, 0, 0.70), az=60, el=-16, dist=5.0)
    sp = base_spec()
    cart3(sp, 'c', (-1.15, 0.35, 0), -0.3)
    person3(sp, 'p', (0.75, 0.35, 0), pi - 0.1, BC[1], pose='talk', bag=BC[2])
    person3(sp, 'q', (0.15, -0.75, 0), pi / 2 - 0.5, (0.93, 0.94, 0.95, 1), hair=(0.45, 0.28, 0.14, 1), pose='write')
    shot(sp, 'day6', az=120)
    ims = [cv2.imread(AS + full_name(f'e2_day{i}.png'), -1) for i in range(1, 7)]
    o = [(over(i[..., [2, 1, 0, 3]], (241, 244, 246)))[..., ::-1] for i in ims]
    cv2.imwrite('/tmp/robotics/E2/day.jpg', np.vstack([np.hstack(o[:3]), np.hstack(o[3:])]))


def dark_gif(fr, n, fps=15, hold=8, col=160):
    write_gif(fr, GIF + full_name('e2_' + n + '.gif'), fps, col, 'none', hold_last=hold)


# FIGURE E2_slide05_topic1_opener.gif
#        E2, slide 5 "Will it stop in time?" | topic E2.1 Distance, readable motion, trust
if D('op1'):
    W = 800
    n = 66
    sp = base_spec(None)
    person3(sp, 'p', (0, 0, 0), 0.0, BC[1], pose='stand')
    cart3(sp, 'c', (2, 0, 0), pi)
    r = Robot(spec=sp, w=W, h=W, ss=2, amb=0.40, fovy=30)
    v_ = ((0.75, 0, 0.55), 6.6, 150, -30)
    r.view(*v_)
    C_ = Cam(*v_, 30, W, W)
    fr = []
    ci = mujoco.mj_name2id(r.m, mujoco.mjtObj.mjOBJ_BODY, 'c')
    for f in range(n):
        u = f / n
        d = 2.75 - 1.75 * (0.5 - 0.5 * math.cos(2 * pi * u))
        r.m.body_pos[ci] = [d, 0, 0]
        im = r.frame()
        c = Cv(W, W, DK)
        a = np.linspace(0, 2 * pi, 100)
        for R_, col in ((1.45, SENSE), (0.75, ACT)):
            on = d - 0.25 < R_
            pts = [C_((R_ * c_(t), R_ * s_(t), 0)) for t in a]
            poly(c, pts, col, 0.10 if not on else 0.24)
            c.line(pts, col, 6 if on else 3, 1 if on else 0.5, None, True)
        img(c, im, 0, 0)
        fr.append(c.arr())
    k = n // 2
    fr = fr[k + 1 :] + fr[: k + 1]
    dark_gif(fr, 'op1', 14, 8)

# FIGURE E2_slide38_topic5_opener.gif
#        E2, slide 38 "Very close, on purpose" | topic E2.5 Robots that touch us
if D('op5'):
    W = 800
    n = 44
    fr = []
    v_ = ((0, 0, 0.90), 5.0, 100, -8)
    C_ = Cam(*v_, 30, W, W)
    for f in range(n):
        ph = 2 * pi * f / n
        sp = base_spec(None)
        person3(sp, 'p', (0, 0, 0), 0.0, BC[0], ph=ph, braces=True)
        r = Robot(spec=sp, w=W, h=W, ss=2, amb=0.42, fovy=30).view(*v_)
        im = r.frame()
        r.r.close()
        c = Cv(W, W, DK)
        sh = (f / n) * 1.36
        for i in range(-4, 5):
            x = i * 0.68 - sh % 0.68
            p = [C_((x + q, y, 0)) for q, y in ((0, -0.5), (0.34, -0.5), (0.34, 0.5), (0, 0.5))]
            poly(c, p, (0.20, 0.28, 0.35)) if i % 2 == 0 or True else None
        img(c, im, 0, 0)
        fr.append(c.arr())
    dark_gif(fr, 'op5', 16, 0)
# ---------- 2D dark openers

# FIGURE E2_slide13_topic2_opener.gif
#        E2, slide 13 "Ten to eleven, the lectures are over" | topic E2.2 Moving and working among people
if D('op2'):
    W = 800
    s = 100
    r = np.random.default_rng(12)
    n = 9
    P = np.stack([r.uniform(0.6, 7.4, n), r.uniform(0.8, 7.2, n)], 1)
    goal = np.array([(8 - p[0], 8 - p[1]) for p in P])
    start = P.copy()
    V = np.zeros((n, 2))
    T_ = 9.0
    dt = 0.03
    R0 = np.array([0.5, 0.7])
    RG = np.array([7.4, 7.3])
    rb = R0.copy()
    vr = np.zeros(2)
    L = []
    back = False
    for k in range(int(T_ / dt)):
        for i in range(n):
            tg = goal[i] - P[i]
            f = (1.05 * tg / max(np.linalg.norm(tg), 0.5) - V[i]) / 0.4
            for j in range(n):
                if i != j:
                    d = P[i] - P[j]
                    q = np.linalg.norm(d)
                    f += 2.4 * math.exp((0.55 - q) / 0.30) * d / q
            d = P[i] - rb
            q = np.linalg.norm(d)
            f += 2.6 * math.exp((0.60 - q) / 0.32) * d / q
            V[i] += f * dt
            sp_ = np.linalg.norm(V[i])
            V[i] *= min(1, 1.35 / max(sp_, 1e-6))
        P = P + V * dt
        tg = RG - rb
        f = (1.1 * tg / max(np.linalg.norm(tg), 0.6) - vr) / 0.45
        for j in range(n):
            d = rb - (P[j] + V[j] * 0.6)
            q = np.linalg.norm(d)
            f += 3.0 * math.exp((0.80 - q) / 0.36) * d / q
        vr = vr + f * dt
        vr *= min(1, 1.2 / max(np.linalg.norm(vr), 1e-6))
        rb = rb + vr * dt
        L.append((P.copy(), V.copy(), rb.copy(), vr.copy()))
    cols = [THINK, GRN, AMB, PINK, (0.20, 0.45, 0.75), SENSE]
    X = lambda p: (p[0] * s, W - p[1] * s)
    fr = []
    print('min gap', min(np.linalg.norm(l[0] - l[2], axis=1).min() for l in L))
    for i in range(0, len(L), 4):
        c = Cv(W, W, DK)
        Pn, Vn, q, w = L[i]
        for j in range(n):
            pts = [X(l[0][j]) for l in L[max(0, i - 60) : i + 1 : 3]]
            (c.line(pts, cols[j % 6], 5, 0.35) if len(pts) > 1 else None)
        pts = [X(l[2]) for l in L[: i + 1 : 3]] + [X(q)]
        c.line(pts, (1, 0.55, 0.38), 7, 0.9)
        for j in range(n):
            v = Vn[j]
            person(
                c,
                *X(Pn[j]),
                math.atan2(v[1], v[0]) if np.linalg.norm(v) > 0.15 else -pi / 2,
                s * 1.1,
                cols[j % 6],
                [HAIR, (0.1, 0.08, 0.08), (0.45, 0.28, 0.14)][j % 3],
                step=i * 0.10 + j if np.linalg.norm(v) > 0.15 else 0,
            )
        cart(c, *X(q), math.atan2(w[1], w[0]), s * 1.1)
        fr.append(c.arr())
    k = int(len(fr) * 0.84)
    fr = fr[k + 1 :] + fr[: k + 1]
    dark_gif(fr, 'op2', 13, 8, 128)

# FIGURE E2_slide24_topic3_opener.gif
#        E2, slide 24 "Which one?" | topic E2.3 Speech, gestures, language
if D('op3'):
    W = 800
    n = 60
    fr = []
    for f in range(n):
        u = f / n
        c = Cv(W, W, DK)
        c.c.set_line_cap(C.LINE_CAP_BUTT)
        for i in range(6):
            q = (u * 2 + i / 6) % 1
            r = 70 + q * 430
            arc(c, (170, 400), r, -0.55, 0.55, SENSE, 10 * (1 - q) + 2, (1 - q) * 0.95)
        person(c, 170, 400, 0, 430, THINK)
        cart(c, 640, 400, pi, 430)
        w = ['“the', 'red', 'one”']
        m = int(u * 2 * 3) % 3
        c.rrect(250, 90, 300, 96, 20, fill=WHITE if u < 2 else WHITE)
        c.text(400, 155, '“the red one”', 44, INK, True, 'c')
        for i in range(3):
            y = 640
            x = 250 + i * 110
            on = (u * 3) % 1.0 * 3 > i
            c.rrect(x, y, 86, 100, 8, fill=[(0.20, 0.45, 0.75), (0.85, 0.23, 0.17), GRN][i], a=1 if i == 1 else 0.35)
        z = 0.5 + 0.5 * math.sin(2 * pi * u * 2)
        c.rrect(360 - 12 - 4 * z, 640 - 12 - 4 * z, 86 + 24 + 8 * z, 100 + 24 + 8 * z, 14, stroke=(1, 0.75, 0.35), lw=6)
        fr.append(c.arr())
    dark_gif(fr, 'op3', 15, 0, 128)

# FIGURE E2_slide31_topic4_opener.gif
#        E2, slide 31 "Two hands on one wheel" | topic E2.4 Steering together
if D('op4'):
    W = 800
    n = 70
    fr = []
    F = lambda t: (400 + 250 * math.sin(t), 400 - 190 * math.sin(2 * t) * 0.95)
    r = np.random.default_rng(3)
    a_ = r.uniform(0, 6, 6)
    for f in range(n):
        t = 2 * pi * f / n
        c = Cv(W, W, DK)
        tt = np.linspace(0, 2 * pi, 160)
        c.line([F(q) for q in tt], (0.25, 0.34, 0.42), 92, 1, None, True)
        c.line([F(q) for q in tt], (0.45, 0.54, 0.62), 3, 0.8, [16, 16], True)
        p = np.array(F(t))
        d = np.array(F(t + 0.02)) - p
        th = math.atan2(-d[1], d[0])
        e = 0.75 * math.sin(3 * t + a_[0]) + 0.35 * math.sin(7 * t + a_[1])
        al = 0.65
        tr = [np.array(F(q)) + 0 for q in np.linspace(t - 1.1, t, 30)]
        c.line([tuple(q) for q in tr], ACT, 9, 0.55)
        for ang, col, L_, w in ((th + e, SENSE, 185, 11), (th, THINK, 185, 11), (th + (1 - al) * e, (1, 0.45, 0.28), 150, 16)):
            c.arrow(p[0], p[1], p[0] + L_ * c_(ang), p[1] - L_ * s_(ang), col if col != THINK else (0.62, 0.57, 0.95), w, 34)
        cart(c, *p, th, 170)
        jx, jy = 130, 690
        c.rrect(jx - 90, jy - 26, 180, 86, 18, fill=(0.36, 0.45, 0.53))
        c.line([(jx, jy), (jx + 70 * math.sin(-e), jy - 120 * math.cos(e))], SENSE, 18)
        c.circ(jx + 70 * math.sin(-e), jy - 120 * math.cos(e), 30, fill=SENSE)
        fr.append(c.arr())
    dark_gif(fr, 'op4', 15, 0, 128)

# FIGURE E2_slide47_topic6_opener.gif
#        E2, slide 47 "Did they like it?" | topic E2.6 Your own small user study
if D('op6'):
    W = 800
    n = 72
    fr = []
    r = np.random.default_rng(5)
    A = np.clip(np.round(r.normal(5.4, 1.0, 12)), 1, 7).astype(int)
    B = np.clip(np.round(r.normal(3.7, 1.1, 12)), 1, 7).astype(int)
    hA = {}
    hB = {}
    pa = []
    pb = []
    for v in A:
        pa.append((v, hA.get(v, 0)))
        hA[v] = hA.get(v, 0) + 1
    for v in B:
        pb.append((v, hB.get(v, 0)))
        hB[v] = hB.get(v, 0) + 1
    print('op6', A.mean(), B.mean())
    for f in range(n):
        c = Cv(W, W, DK)
        X = lambda v: 100 + (v - 1) * 100
        u = f / n
        for i in range(12):
            x = 90 + (i % 12) * 56
            c.circ(x, 86, 17, fill=[SENSE, (1, 0.45, 0.28)][i % 2])
            c.rrect(x - 21, 106, 42, 36, 12, fill=[SENSE, (1, 0.45, 0.28)][i % 2])
        for pp, col, y0 in ((pa, SENSE, 430), (pb, (1, 0.45, 0.28), 720)):
            c.line([(60, y0 + 22), (740, y0 + 22)], (0.45, 0.54, 0.62), 3)
            for i, (v, h) in enumerate(pp):
                t0 = 0.05 + i * 0.045 + (0 if y0 < 500 else 0.02)
                q = ease((u - t0) / 0.16) if u < 0.86 else 1 - ease((u - 0.88) / 0.10) * (1 if u > 0.88 else 0)
                x0 = 90 + i * 56
                x, y = X(v), y0 - h * 42
                if u > t0 and q > 0:
                    c.circ(x0 + (x - x0) * q, 150 + (y - 150) * q**1.4, 18, fill=col, a=1 if q > 0.05 else q * 20)
            if u > 0.72 and u < 0.9:
                m = np.mean([v for v, _ in pp])
                c.line([(X(m), y0 + 22), (X(m), y0 - 150)], WHITE, 5, 1, [12, 10])
        for v in range(1, 8):
            c.text(X(v), 770, str(v), 30, (0.70, 0.77, 0.83), True, 'c')
        fr.append(c.arr())
    k = int(n * 0.80)
    fr = fr[k + 1 :] + fr[: k + 1]
    dark_gif(fr, 'op6', 14, 8, 96)

# FIGURE E2_slide39_topic5_job2.png
#        E2, slide 39 "Three jobs near the body" | topic E2.5 Robots that touch us
# FIGURE E2_slide39_topic5_job3.png
#        E2, slide 39 "Three jobs near the body" | topic E2.5 Robots that touch us
if D('jobs'):

    def shot(sp, fn, look, dist, az, el, w=900, h=760):
        light(sp, (2, -2, 5), (-0.45, 0.45, -1), (0.22, 0.22, 0.22))
        r = Robot(spec=sp, w=w, h=h, ss=2, amb=0.36, fovy=30).view(look, dist, az, el)
        im = r.frame()
        save(im, AS + full_name('e2_' + fn + '.png'))
        r.r.close()

    sp = base_spec()
    person3(sp, 'p', (0, 0, 0), 0.0, BC[0], ph=0.95, braces=True)
    shot(sp, 'job2', (0, 0, 0.86), 4.6, 112, -12)
    import shutil

    sp = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda.xml')
    W_ = sp.worldbody
    g(W_, BOX, [1.6, 1.3, 0.02], (0.4, 0, -0.021), (0.70, 0.67, 0.61, 1))
    g(W_, BOX, [0.45, 0.62, 0.05], (0.72, 0, 0.33), (0.55, 0.70, 0.72, 1))
    g(W_, ELL, [0.40, 0.56, 0.13], (0.72, 0, 0.38), (0.30, 0.55, 0.60, 1))
    g(W_, CYL, [0.07, 0.004, 0], (0.62, 0, 0.505), (0.95, 0.78, 0.68, 1))
    g(W_, BOX, [0.10, 0.10, 0.15], (0.72, 0, 0.15), (0.62, 0.67, 0.72, 1))
    g(W_, SPH, [0.012, 0, 0], (0.62, 0, 0.51), BC[2])
    r = Robot(spec=sp, w=900, h=760, ss=2, amb=0.36, fovy=30)
    r.d.qpos[:9] = [0, -0.10, 0, -2.15, 0, 2.05, 0.785, 0.0, 0.0]
    mujoco.mj_forward(r.m, r.d)
    hb = mujoco.mj_name2id(r.m, mujoco.mjtObj.mjOBJ_BODY, 'hand')
    hp = r.d.xpos[hb].copy()
    hz = r.d.xmat[hb].reshape(3, 3)[:, 2]
    print(hp, hz)
    r.r.close()
    sp = sp if False else mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda.xml')
    W_ = sp.worldbody
    hx, hy, hh = hp
    tz = hp + hz * 0.11
    g(W_, BOX, [1.6, 1.3, 0.02], (0.4, 0, -0.021), (0.70, 0.67, 0.61, 1))
    g(W_, BOX, [0.45, 0.62, 0.05], (hx + 0.05, 0, 0.16), (0.55, 0.70, 0.72, 1))
    g(W_, ELL, [0.40, 0.56, 0.12], (hx + 0.05, 0, 0.20), (0.30, 0.55, 0.60, 1))
    g(W_, BOX, [0.10, 0.10, 0.06], (hx + 0.05, 0, 0.05), (0.62, 0.67, 0.72, 1))
    g(W_, CYL, [0.085, 0.004, 0], (tz[0], 0, 0.318), (0.95, 0.78, 0.68, 1))
    limb(W_, tuple(tz - hz * 0.03), (tz[0], 0, 0.31), 0.009, (0.80, 0.83, 0.86, 1))
    g(W_, SPH, [0.018, 0, 0], (tz[0], 0, 0.322), BC[2])
    r = Robot(spec=sp, w=900, h=760, ss=2, amb=0.36, fovy=30).view((0.32, 0, 0.42), 3.0, 128, -14)
    r.d.qpos[:9] = [0, -0.10, 0, -2.15, 0, 2.05, 0.785, 0.0, 0.0]
    save(r.frame(), AS + 'E2_slide39_topic5_job3.png')

# FIGURE E2_slide06_topic1_hall.png
#        E2, slide 6 "How close is too close?" | topic E2.1 Distance, readable motion, trust | book: Figure 36.1 (page 546)
if D('hall'):
    W, H = 1240, 640
    s = 1240 / 9.2
    c = Cv(W, H, LT)
    o = (150, H / 2 + 20)
    for R_, col, a in ((7.6, GRY, 0.10), (3.66, THINK, 0.12), (1.22, SENSE, 0.22), (0.46, ACT, 0.40)):
        k = c.c
        k.save()
        k.rectangle(0, 0, W, H)
        k.clip()
        c.circ(*o, R_ * s, fill=col, a=a)
        c.circ(*o, R_ * s, stroke=col, w=4, a=0.9)
        k.restore()
    person(c, *o, 0, s * 1.0, THINK)
    for R_, t, col in ((0.46, '0.46 m', ACT), (1.22, '1.2 m', SENSE), (3.66, '3.7 m', THINK)):
        x = o[0] + R_ * s if R_ > 1 else o[0] - 58
        c.rrect(x - 58, H - 66, 116, 46, 10, fill=WHITE)
        c.text(x, H - 32, t, 31, col, True, 'c')
    c.text(o[0], o[1] - 76, 'intimate', 30, ACT, True, 'c')
    c.text(o[0], o[1] + 122, 'personal', 31, SENSE, True, 'c')
    c.text(o[0] + 2.0 * s, 130, 'social', 33, THINK, True, 'c')
    c.text(o[0] + 5.4 * s, 130, 'public', 33, GRY, True, 'c')
    cart(c, o[0] + 1.95 * s, o[1], pi, s)
    c.arrow(o[0] + 1.55 * s, o[1], o[0] + 1.30 * s, o[1], ACT, 6, 18)
    png(c, 'hall')

# FIGURE E2_slide54_simulation_sim.gif
#        E2, slide 54 "This week in simulation: after you" | This week and wrap-up | book: Figure 36.13 (page 559)
if D('sim'):
    fr = []
    W = 1240
    w = 612
    h = 372
    A = [cv2.imread(f'{ROOT}/E2/rec0/{i:03d}.jpg')[..., ::-1] for i in range(78)]
    B = [cv2.imread(f'{ROOT}/E2/rec1/{i:03d}.jpg')[..., ::-1] for i in range(78)]
    for i in range(78):
        c = Cv(W, h + 56, WHITE)
        a = c.arr()
        for j, im in enumerate((A[i], B[i])):
            q = im[100:781, 120:1240]
            a[56 : 56 + h, j * (W - w) : j * (W - w) + w] = cv2.resize(q, (w, h), interpolation=cv2.INTER_AREA)
        c = from_arr(a)
        c.text(4, 40, 'POLITE = 0', 34, ACT, True)
        c.text(W - w + 4, 40, 'POLITE = 10, EXCUSE_ME = True', 34, SENSE, True)
        fr.append(c.arr())
    k = 50
    fr = fr[k + 1 :] + fr[: k + 1]
    write_gif(fr, GIF + 'E2_slide54_simulation_sim.gif', 9, 160, 'none', hold_last=8)

# FIGURE E2_slide40_topic5_arm.png
#        E2, slide 40 "Seven motions, one small stick" | topic E2.5 Robots that touch us
if D('arm'):
    sp = base_spec()
    person3(sp, 'p', (0, 0, 0), 0.0, (0.20, 0.45, 0.75, 1), hair=(0.55, 0.55, 0.57, 1), pose='sit')
    W_ = sp.worldbody
    for sd in (1, -1):
        g(W_, CYL, [0.30, 0.018, 0], (-0.05, 0.29 * sd, 0.30), (0.13, 0.19, 0.24, 1), (0.7071, 0.7071, 0, 0))
        g(W_, CYL, [0.26, 0.020, 0], (-0.05, 0.29 * sd, 0.30), (0.75, 0.78, 0.82, 1), (0.7071, 0.7071, 0, 0))
        g(W_, CYL, [0.07, 0.02, 0], (0.43, 0.22 * sd, 0.07), (0.13, 0.19, 0.24, 1), (0.7071, 0.7071, 0, 0))
        g(W_, BOX, [0.17, 0.03, 0.015], (0.12, 0.27 * sd, 0.70), (0.13, 0.19, 0.24, 1))
    g(W_, BOX, [0.22, 0.24, 0.03], (-0.03, 0, 0.43), (0.55, 0.62, 0.68, 1))
    g(W_, BOX, [0.03, 0.24, 0.27], (-0.25, 0, 0.72), (0.55, 0.62, 0.68, 1))
    al = (0.75, 0.78, 0.82, 1)
    P = [(0.30, -0.34, 0.62), (0.36, -0.36, 0.88), (0.72, -0.30, 1.20), (0.66, -0.06, 1.10), (0.52, 0.0, 1.12)]
    g(W_, CYL, [0.055, 0.06, 0], P[0], D4)
    [limb(W_, P[i], P[i + 1], 0.040 - 0.004 * i, al) for i in range(4)]
    [g(W_, SPH, [0.055 - 0.005 * i, 0, 0], P[i + 1], BC[2]) for i in range(3)]
    [limb(W_, (P[4][0], P[4][1] + q, P[4][2]), (P[4][0] - 0.10, P[4][1] + q, P[4][2]), 0.012, D4) for q in (0.045, -0.045)]
    g(W_, CYL, [0.036, 0.055, 0], (0.42, 0, 1.12), (0.55, 0.80, 0.95, 1))
    g(W_, CYL, [0.037, 0.004, 0], (0.42, 0, 1.175), (1, 1, 1, 1))
    g(W_, CYL, [0.016, 0.03, 0], (0.24, -0.27, 0.74), D4)
    g(W_, SPH, [0.025, 0, 0], (0.24, -0.27, 0.79), BC[0])
    light(sp, (2, -2, 5), (-0.45, 0.45, -1), (0.22, 0.22, 0.22))
    r = Robot(spec=sp, w=1300, h=800, ss=2, amb=0.34, fovy=30).view((0.18, 0, 0.72), 3.7, 72, -12)
    save(r.frame(), AS + 'E2_slide40_topic5_arm.png')
