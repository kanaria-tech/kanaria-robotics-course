import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *

do = do_(sys.argv[1:])
DW = (0.80, 0.86, 0.90)
MUT = (0.36, 0.45, 0.53)
S = 760
TL = (0.25, 0.78, 0.78)


def mix(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


def glow(c, x, y, r, col, k=3, a=0.13):
    [c.circ(x, y, r * (1 + 0.55 * i), fill=col, a=a) for i in range(k, 0, -1)]
    c.circ(x, y, r, fill=col)


def sprite(col, w=360, h=520, az=150, el=-16):
    """own small robot: round base, column, head with two eyes"""
    sp = mujoco.MjSpec()
    b = sp.worldbody.add_body()
    b.name = 'r'
    K = (0.16, 0.21, 0.26, 1)
    W = (0.86, 0.89, 0.92, 1)
    g(b, GT.mjGEOM_CYLINDER, [0.20, 0.06, 0], (0, 0, 0.085), K)
    g(b, GT.mjGEOM_CYLINDER, [0.185, 0.045, 0], (0, 0, 0.18), W)
    g(b, GT.mjGEOM_CYLINDER, [0.188, 0.010, 0], (0, 0, 0.145), col + (1,))
    g(b, GT.mjGEOM_ELLIPSOID, [0.185, 0.185, 0.05], (0, 0, 0.225), W)
    g(b, GT.mjGEOM_CYLINDER, [0.035, 0.20, 0], (0, 0, 0.45), K)
    g(b, GT.mjGEOM_ELLIPSOID, [0.12, 0.15, 0.085], (0, 0, 0.72), W)
    g(b, GT.mjGEOM_ELLIPSOID, [0.05, 0.115, 0.052], (0.082, 0, 0.725), K)
    for y in (-0.05, 0.05):
        g(b, GT.mjGEOM_ELLIPSOID, [0.014, 0.022, 0.026], (0.126, y, 0.728), col + (1,))
    for y in (-0.17, 0.17):
        g(b, GT.mjGEOM_CYLINDER, [0.06, 0.02, 0], (0, y, 0.06), (0.08, 0.10, 0.12, 1), (0.7071, 0.7071, 0, 0))
    R = Robot(spec=sp, w=w, h=h, ss=2, fovy=20, amb=0.55)
    R.view([0, 0, 0.40], 2.75, az, el)
    f = R.frame()
    R.r.close()
    return f


if do('sprite'):
    for n, c_o in (('t', (0.10, 0.72, 0.72)), ('o', (0.95, 0.38, 0.18))):
        im = trim(sprite(c_o))
        save(im, f'{ROOT}/D4/intermediate/sp_{n}.png')
        print(im.shape)


def put(img, sp, x, y, h, dim=1.0, bg=None):
    """sprite with foot at x,y and height h; dim 0..1 mixes into the background"""
    k = h / sp.shape[0]
    s = cv2.resize(sp, (max(1, int(sp.shape[1] * k)), max(1, int(h))), interpolation=cv2.INTER_AREA).astype(np.float32)
    H_, W_ = s.shape[:2]
    x0, y0 = int(x - W_ / 2), int(y - H_)
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(img.shape[1], x0 + W_), min(img.shape[0], y0 + H_)
    if X1 <= X0 or Y1 <= Y0:
        return
    q = s[Y0 - y0 : Y1 - y0, X0 - x0 : X1 - x0]
    a = q[..., 3:] / 255
    r = img[Y0:Y1, X0:X1]
    r[:] = r * (1 - a) + (q[..., :3] * dim + bg * (1 - dim)) * a


# FIGURE D4_part2_title_picture.jpg
#        D4, part 2, slide 1 "From one model to a thousand robots" | Title picture
#        only this one: python3 D4/D4_part2_title_picture_and_opener_animations.py hero
if do('hero'):
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([15, 23, 31.0])
    c1 = np.array([36, 52, 66.0])
    hz = 250
    f = np.clip((yy - hz) / (H - hz), 0, 1)[..., None]
    img = (c0 + (c1 - c0) * np.where(yy[..., None] > hz, 0.35 + 0.65 * f, np.clip(1 - (hz - yy[..., None]) / 260, 0, 1) * 0.42)).astype(np.float32)
    T_ = cv2.cvtColor(cv2.imread((ROOT + '/D4/intermediate/sp_t.png'), -1), cv2.COLOR_BGRA2RGBA)
    O = cv2.cvtColor(cv2.imread((ROOT + '/D4/intermediate/sp_o.png'), -1), cv2.COLOR_BGRA2RGBA)
    n = 0
    P = []
    F = 1500
    hc = 1.75
    tilt = (H / 2 - hz) / F
    for i in range(34, -1, -1):
        z = 3.6 + i * 1.02
        for j in range(-34, 35):
            X = j * 1.02 + (i % 2) * 0.51 + 0.8
            u = W * 0.60 + F * X / z
            v = hz + F * hc / z
            hh = F * 0.83 / z
            if u < -60 or u > W + 60 or v - hh > H:
                continue
            dim = float(np.clip(1.25 - z / 34, 0.10, 1))
            left = float(np.clip((u - 820) / 330, 0.10, 1))
            orange = i == 2 and j == 0
            if orange:
                P.append((u, v, hh))
                continue
            put(img, T_, u, v, hh, dim * left, np.array([24, 35, 45.0]))
            n += 1
        if i == 2:
            u, v, hh = P[0]
            c = from_arr(np.clip(img, 0, 255).astype(np.uint8))
            [c.circ(u, v - hh * 0.45, hh * (0.75 - 0.09 * q), fill=ACT, a=0.045) for q in range(7)]
            img = c.arr().astype(np.float32)
            put(img, O, u, v, hh, 1.0, np.array([24, 35, 45.0]))
    print(n, 'robots')
    ramp = np.clip((xx - 780) / 330, 0, 1)[..., None]
    ramp = ramp * ramp * (3 - 2 * ramp)
    img = img * (0.16 + 0.84 * ramp) + c0 * (1 - (0.16 + 0.84 * ramp))
    out = np.clip(img, 0, 255).astype(np.uint8)
    cv2.imwrite(AS + 'D4_part2_title_picture.jpg', out[..., ::-1], [1, 92])
    cv2.imwrite('/tmp/robotics/D4/h2.jpg', cv2.resize(out[..., ::-1], (1200, 675)))

# FIGURE D4_part2_slide04_topic3_opener.gif
#        D4, part 2, slide 4 "Robot, edge or cloud?" | topic D4.3 Robot, edge or cloud
#        only this one: python3 D4/D4_part2_title_picture_and_opener_animations.py o4
if do('o4'):
    N = 96
    fr = []
    P = [(150, 560), (380, 330), (610, 120)]
    nm = ['robot', 'edge', 'cloud']
    T_ = cv2.cvtColor(cv2.imread((ROOT + '/D4/intermediate/sp_t.png'), -1), cv2.COLOR_BGRA2RGBA)
    for k in range(N):
        c = Cv(S, S, DK)
        t = k / N
        for a, b in ((0, 1), (1, 2)):
            c.line([P[a], P[b]], MUT, 4, 0.6, [2, 16])
        # a big round: robot-cloud (1 per loop), quick round: robot-edge (4 per loop), reflex on board (12 per loop)
        for path, rate, col in (([0, 1, 2], 1, THINK), ([0, 1], 4, AMB)):
            u = (t * rate) % 1
            v = 2 * u if u < 0.5 else 2 - 2 * u
            q = v * (len(path) - 1)
            i = min(int(q), len(path) - 2)
            w = q - i
            a, b = P[path[i]], P[path[i + 1]]
            glow(c, a[0] + (b[0] - a[0]) * w + (9 if rate == 1 else -9), a[1] + (b[1] - a[1]) * w + (9 if rate == 1 else -9), 12, mix(col, (1, 1, 1), 0.3))
        r = (t * 12) % 1
        c.circ(150, 600, 70 + 36 * r, stroke=ACT, w=6, a=1 - r)
        x, y = P[2]
        [c.circ(x + dx, y + dy, R_, fill=mix(THINK, (1, 1, 1), 0.35)) for dx, dy, R_ in ((-52, 14, 38), (0, -14, 54), (54, 12, 40), (0, 24, 40))]
        x, y = P[1]
        c.rrect(x - 48, y - 66, 96, 132, 10, fill=DW)
        [c.rrect(x - 36, y - 52 + i * 36, 72, 24, 5, fill=INK) for i in range(3)]
        [c.circ(x + 24, y - 40 + i * 36, 5, fill=AMB if (k // 4 + i) % 3 else TL) for i in range(3)]
        im = c.arr().astype(np.float32)
        put(im, T_, 150, 725, 270, 1.0, np.array(DKB, np.float32))
        fr.append(im.astype(np.uint8))
    write_gif(fr, GIF + 'D4_part2_slide04_topic3_opener.gif', 16, 96, dither='none')

# FIGURE D4_part2_slide12_topic5_opener.gif
#        D4, part 2, slide 12 "Find the slow part" | topic D4.5 Deploy and profile a detector
#        only this one: python3 D4/D4_part2_title_picture_and_opener_animations.py o5
if do('o5'):
    N = 90
    fr = []
    w = [0.6, 0.35, 2.9, 1.2, 0.5]
    col = [SENSE, (0.42, 0.72, 0.80), ACT, THINK, AMB]
    tot = sum(w)
    X = np.r_[0, np.cumsum(w)] / tot
    for k in range(N):
        c = Cv(S, S, DK)
        y = 330
        x0, x1 = 60, 700
        for i in range(5):
            a, b = x0 + (x1 - x0) * X[i], x0 + (x1 - x0) * X[i + 1]
            c.rrect(a + 3, y - 70, b - a - 6, 140, 12, fill=mix(DK, col[i], 0.35))
        # packets: stage is busy as long as its width; the wide one collects a queue
        u = k / N
        for j in range(5):
            p = (u + j / 5) % 1
            x = x0 + (x1 - x0) * p
            i = int(np.searchsorted(X, p, side='right') - 1)
            i = min(max(i, 0), 4)
            a, b = x0 + (x1 - x0) * X[i], x0 + (x1 - x0) * X[i + 1]
            c.rrect(a + 3, y - 70, b - a - 6, 140, 12, fill=col[i], a=0.55)
            glow(c, x, y, 17, (1, 0.96, 0.85), 2)
        # magnifying glass over the widest part
        gx = x0 + (x1 - x0) * (X[2] + X[3]) / 2 + 34 * s_(2 * pi * u)
        gy = y + 18 * c_(2 * pi * u)
        c.circ(gx, gy, 120, stroke=DW, w=16)
        c.line([(gx + 88, gy + 88), (gx + 190, gy + 190)], DW, 26)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part2_slide12_topic5_opener.gif', 16, 96, dither='none')

# FIGURE D4_part2_slide22_topic6_opener.gif
#        D4, part 2, slide 22 "A thousand robots" | topic D4.6 Running a fleet
#        only this one: python3 D4/D4_part2_title_picture_and_opener_animations.py o6
if do('o6'):
    N = 100
    fr = []
    n = 15
    r = np.random.default_rng(5)
    o = (4, 9)
    bad = (6, 8)
    for k in range(N):
        c = Cv(S, S, DK)
        R_ = k / N * 1.35 * 22
        for i in range(n):
            for j in range(n):
                x, y = 66 + j * 45, 66 + i * 45
                d = math.hypot(j - o[1], i - o[0])
                a = np.clip((R_ - d) / 1.2, 0, 1) * (1 - ease((k - 86) / 14))
                col = mix(MUT, TL, a)
                s = 13 + 5 * max(0, 1 - abs(R_ - d - 0.4))
                if (i, j) == bad and a > 0.2:
                    glow(c, x, y, 17, ACT, 3)
                else:
                    c.circ(x, y, s, fill=col)
        fr.append(c.arr())
    fr = fr[45:] + fr[:45]
    write_gif(fr, GIF + 'D4_part2_slide22_topic6_opener.gif', 16, 80, dither='none')

# FIGURE D4_part2_slide30_topic7_opener.gif
#        D4, part 2, slide 30 "Single bits and spikes" | topic D4.7 Binary networks and neuromorphic hardware
#        only this one: python3 D4/D4_part2_title_picture_and_opener_animations.py o7
if do('o7'):
    N = 96
    fr = []
    r = np.random.default_rng(2)
    B = r.integers(0, 2, (9, 32))
    rate = [3, 1, 5, 2, 4, 1, 3]
    sp = [sorted(r.choice(96, q * 4, replace=False)) for q in rate]
    for k in range(N):
        c = Cv(S, S, DK)
        for i in range(9):
            sh = k / 3 * (1 if i % 2 else -1)
            for j in range(-1, 17):
                q = (j + int(math.floor(sh))) % 32
                fx = sh - math.floor(sh)
                x = 30 + (j - fx) * 44
                y = 36 + i * 38
                if -20 < x < 740:
                    c.rrect(x, y, 34, 28, 6, fill=mix(DK, THINK if B[i][q] else (0.20, 0.27, 0.36), float(np.clip(min((x + 10) / 50, (745 - x) / 50), 0, 1))))
        for i, ts in enumerate(sp):
            y = 430 + i * 46
            c.line([(30, y), (730, y)], MUT, 3, 0.5)
            for t in ts:
                x = 30 + 700 * (((t - k) % 96) / 96)
                c.line([(x, y - 17), (x, y + 3)], mix(AMB, (1, 1, 1), 0.15), 6)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D4_part2_slide30_topic7_opener.gif', 16, 64, dither='none')
