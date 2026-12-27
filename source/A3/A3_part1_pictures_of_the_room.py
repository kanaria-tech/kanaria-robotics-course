import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from room import *

do = do_(sys.argv[1:])
import matplotlib
from matplotlib import colormaps

TUR = (colormaps['turbo'](np.linspace(0, 1, 256))[:, :3] * 255).astype(np.uint8)


def wr(n, a):
    cv2.imwrite(AS + n, a[..., ::-1], [1, 93] if n.endswith('jpg') else [])


eye = np.array([0, 0, 0.42])
tgt = np.array([1.0, 0.02, 0.42])
# ---- the same room through four sensors

# FIGURE A3_part1_slide18_topic2_s_cam.jpg
#        A3, part 1, "One room, four sensors, four different worlds" | topic A3.2 Sensing the world
# FIGURE A3_part1_slide18_topic2_s_depth.jpg
#        A3, part 1, "One room, four sensors, four different worlds" | topic A3.2 Sensing the world
# FIGURE A3_part1_slide18_topic2_s_lidar.png
#        A3, part 1, "One room, four sensors, four different worlds" | topic A3.2 Sensing the world
# FIGURE A3_part1_slide18_topic2_s_sonar.png
#        A3, part 1, "One room, four sensors, four different worlds" | topic A3.2 Sensing the world
#        only this one: python3 A3/A3_part1_pictures_of_the_room.py four
if do('four'):
    W, H = 960, 600
    R = Room(W, H, 50).look(eye, tgt)
    im = R.rgb()
    wr('A3_part1_slide18_topic2_s_cam.jpg', im)
    z = R.depth()
    r = np.random.default_rng(1)
    z = cv2.resize(z, (W, H), interpolation=cv2.INTER_NEAREST)
    # depth camera: near limit, 5 m limit, noise growing with the square, holes at edges (stereo shadow), glass ignored
    Rg = Room(W, H, 50, glass=False).look(eye, tgt)
    zg = cv2.resize(Rg.depth(), (W, H), interpolation=cv2.INTER_NEAREST)
    zn = zg * (1 + 0.006 * zg * cv2.GaussianBlur(r.normal(size=zg.shape), (0, 0), 2.2) * 4)
    f = H / 2 / math.tan(math.radians(25))
    sh = 50.0 * 0.001 * f / zg
    hole = np.zeros_like(zg, bool)
    for x in range(1, 40):
        jump = (np.roll(zg, -0, 1) - np.roll(zg, -x, 1) > 0.25) & (sh * 0 + x < (0.05 * f) * (1 / np.roll(zg, -x, 1) - 1 / zg))
        hole |= jump
    hole |= zg > 4.6
    hole |= zg < 0.28
    t = np.clip((zn - 0.4) / 4.4, 0, 1)
    dc = TUR[(255 - (t * 225 + 15)).astype(int)]
    dc[hole] = (25, 32, 40)
    wr('A3_part1_slide18_topic2_s_depth.jpg', dc)

    # lidar 2D, top view, plus sonar cone
    def top(n, draw):
        c = Cv(W, H, PBf)
        X = lambda p: (150 + p[0] * 150, 300 - p[1] * 150 * 0.76 * 1.32 / 1.0 * 0.76)
        S = 112
        X = lambda p: (150 + p[0] * S * 1.36, 300 - p[1] * S)
        X = lambda p: (170 + p[0] * 112, 300 - p[1] * 112)
        draw(c, X)
        wr(n, c.arr())

    m, d = R.m, R.d
    o = np.array([0, 0, 0.172])  # the laser plane of the TurtleBot3
    an = np.radians(np.arange(0, 360, 0.9))
    D, _ = rays(m, d, o, [(c_(a), s_(a), 0) for a in an])
    D2 = D + r.normal(size=len(D)) * 0.012

    def dl(c, X):
        for a, q in zip(an, D2):
            if q == q:
                c.line([X((0, 0)), X((q * c_(a), q * s_(a)))], SENSE, 1, 0.13)
        for a, q in zip(an, D2):
            if q == q:
                c.circ(*X((q * c_(a), q * s_(a))), 4, fill=ACT)
        c.bot(*X((0, 0)), 0, 22)

    top('A3_part1_slide18_topic2_s_lidar.png', dl)
    av = np.radians(np.linspace(-13, 13, 40))
    # the nearest thing above the floor: a smooth floor throws the sound forwards, away from the sensor
    q, who = 99.0, ''
    for e in np.radians(np.linspace(-13, 13, 27)):
        dv = [(c_(a) * c_(e), s_(a) * c_(e), s_(e)) for a in av]
        D3, G3 = rays(m, d, o, dv, skip_glass=False)
        for a, v, gi in zip(av, D3, G3):
            if v == v and o[2] + v * s_(e) > 0.03 and v < q:
                q, who = v, (m.body(m.geom_bodyid[gi]).name, gi, np.degrees(a).round(1), np.degrees(e).round(1), round(o[2] + v * s_(e), 2))
    print('sonar reads', q, 'body, geom, angle, elevation, height:', who)

    def ds(c, X):
        p = [X((0, 0))] + [X((q * c_(a), q * s_(a))) for a in av]
        poly(c, p, THINK, 0.22)
        c.line(p[1:], THINK, 9)
        c.bot(*X((0, 0)), 0, 22)
        c.text(X((q, 0))[0] + 30, X((0, 0))[1] + 16, f'{q:.2f} m', 50, THINK, True)

    top('A3_part1_slide18_topic2_s_sonar.png', ds)
# ---- same picture size: small and near, large and far

# FIGURE A3_part1_slide20_topic2_cups_cam.jpg
#        A3, part 1, "Which cup is bigger?" | topic A3.2 Sensing the world
# FIGURE A3_part1_slide20_topic2_cups_side.jpg
#        A3, part 1, "Which cup is bigger?" | topic A3.2 Sensing the world
#        only this one: python3 A3/A3_part1_pictures_of_the_room.py cups
if do('cups'):
    sp = mujoco.MjSpec()
    mesh(sp, 'cup', cup_mesh())
    mesh(sp, 'cup3', cup_mesh().apply_scale(3.0))
    b = sp.worldbody
    g(b, BX, [2.2, 1.2, 0.02], (1.9, 0, -0.02), WOOD)
    g(b, BX, [0.05, 3, 2], (5.2, 0, 1.9), WL)
    g(b, meshname='cup', pos=(0.50, 0.075, 0), rgba=(0.95, 0.66, 0.23, 1), quat=quat(rz(-1.2)))
    g(b, meshname='cup3', pos=(1.5, -0.225, 0), rgba=(0.05, 0.54, 0.56, 1), quat=quat(rz(-1.8)))
    R = Robot(spec=sp, w=900, h=900, ss=2, fovy=37, amb=0.5)
    R.view([1, -0.012, 0.0035], 1.0, 0, 0)
    wr('A3_part1_slide20_topic2_cups_cam.jpg', over(R.frame(), (215, 222, 226))[60:560])
    R.r.close()
    R = Robot(spec=sp, w=900, h=500, ss=2, fovy=30, amb=0.05)
    R.view([1.0, -0.07, 0.10], 1.55, 66, -15)
    wr('A3_part1_slide20_topic2_cups_side.jpg', over(R.frame(), (215, 222, 226)))
    R.r.close()
# ---- what ruins a picture

# FIGURE A3_part1_slide21_topic2_r_ok.jpg
#        A3, part 1, "Three ways to ruin a picture" | topic A3.2 Sensing the world
# FIGURE A3_part1_slide21_topic2_r_dark.jpg
#        A3, part 1, "Three ways to ruin a picture" | topic A3.2 Sensing the world
# FIGURE A3_part1_slide21_topic2_r_blur.jpg
#        A3, part 1, "Three ways to ruin a picture" | topic A3.2 Sensing the world
# FIGURE A3_part1_slide21_topic2_r_glare.jpg
#        A3, part 1, "Three ways to ruin a picture" | topic A3.2 Sensing the world
#        only this one: python3 A3/A3_part1_pictures_of_the_room.py ruin
if do('ruin'):
    W, H = 640, 420
    R = Room(W, H, 46).look(np.array([0.6, -0.2, 0.62]), np.array([2.4, 0.45, 0.60]))
    im = R.rgb().astype(np.float32)
    r = np.random.default_rng(0)
    wr('A3_part1_slide21_topic2_r_ok.jpg', im.astype(np.uint8))
    dk = im / 255 * 0.055
    dk = r.poisson(dk * 220) / 220 + r.normal(size=im.shape) * 0.012
    wr('A3_part1_slide21_topic2_r_dark.jpg', np.clip(dk * 255 * 7.5, 0, 255).astype(np.uint8))
    k = np.zeros((61, 61), np.float32)
    cv2.line(k, (2, 24), (58, 36), 1, 1)
    k /= k.sum()
    wr('A3_part1_slide21_topic2_r_blur.jpg', cv2.filter2D(im, -1, k).astype(np.uint8))
    yy, xx = np.mgrid[0:H, 0:W]
    gl = np.exp(-(((xx - 455) / 150.0) ** 2 + ((yy - 95) / 110.0) ** 2))
    gg = im * 0.42 + cv2.GaussianBlur((im > 200).astype(np.float32) * 0, (0, 0), 5) + gl[..., None] * 420 + 45 * gl.mean()
    wr('A3_part1_slide21_topic2_r_glare.jpg', np.clip(gg, 0, 255).astype(np.uint8))
# ---- 2D laser passes under the table

# FIGURE A3_part1_slide26_topic2_slice.jpg
#        A3, part 1, "A flat laser sees a flat world" | topic A3.2 Sensing the world
#        only this one: python3 A3/A3_part1_pictures_of_the_room.py slice
if do('slice'):
    sys.path.insert(0, (ROOT + '/A1'))
    import A1_turtlebot_model as tb3

    W, H = 1240, 760
    sp = tb3.spec()
    R = Room(W, H, 30, spec=sp, glass=False, front=False).look(np.array([-0.9, -3.3, 1.75]), np.array([1.72, 0.55, 0.32]))
    im = R.rgb((255, 255, 255))
    c = from_arr(im)
    o = np.array([-0.03, 0, 0.172])
    hid = []
    an = np.radians(np.arange(-20, 52, 0.9))
    D, gi = rays(R.m, R.d, o + 0 * np.array([0.0, 0, 0]), [(c_(a), s_(a), 0) for a in an])
    zb = cv2.resize(R.depth(), (W, H), interpolation=cv2.INTER_NEAREST)

    def vis(p):
        x, y = R.P(p)
        x, y = int(round(x)), int(round(y))
        if not (0 <= x < W and 0 <= y < H):
            return False
        return (np.asarray(p) - R.P.c) @ R.P.f < zb[y, x] + 0.03

    for a, q in zip(an, D):
        st = np.arange(0.12, q, 0.03)
        v = np.array([c_(a), s_(a), 0])
        seg = []
        for t in st:
            p = o + v * t
            if vis(p):
                seg.append(R.P(p))
            else:
                if len(seg) > 1:
                    c.line(seg, ACT, 2.0, 0.55)
                seg = []
        if len(seg) > 1:
            c.line(seg, ACT, 2.0, 0.55)
    for a, q in zip(an, D):
        p = o + np.array([c_(a), s_(a), 0]) * q
        if vis(p - 0.02 * np.array([c_(a), s_(a), 0])):
            c.circ(*R.P(p), 6.5, fill=ACT)
    wr('A3_part1_slide26_topic2_slice.jpg', c.arr())
