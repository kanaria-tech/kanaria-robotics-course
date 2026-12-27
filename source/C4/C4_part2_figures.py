"""New pictures and animations of lecture C4, part 2 (December 2026). Numbers: C4_part2_measured.json, written by C4_part2_numbers.py

    python3 C4/C4_part2_figures.py            all of them
    python3 C4/C4_part2_figures.py push size  only these"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_shared_drawing_helpers import *
import cv2, json

do = do_(sys.argv[1:])
J = json.load(open('C4/C4_part2_measured.json'))


def save(name, c):
    a = c if isinstance(c, np.ndarray) else c.arr()
    cv2.imwrite(AS + name, a[..., ::-1])
    print(name, a.shape[1], 'x', a.shape[0])


def axis(c, x0, y0, w, h, xt=(), yt=(), size=27):
    """axes with numbers: xt, yt = lists of (place 0..1, text)"""
    c.line([(x0, y0 - h), (x0, y0), (x0 + w, y0)], GRY, 3)
    for u, t in xt:
        c.line([(x0 + u * w, y0), (x0 + u * w, y0 + 9)], GRY, 3)
        c.text(x0 + u * w, y0 + 38, t, size, GRY, False, 'c')
    for u, t in yt:
        c.line([(x0 - 9, y0 - u * h), (x0, y0 - u * h)], GRY, 3)
        c.text(x0 - 16, y0 - u * h + 9, t, size, GRY, False, 'r')


# FIGURE C4_part2_opening_flyer.jpg
#        Opening, "No wheels, no map" | a small flying robot in the museum at night
if do('flyer'):
    from C4_shared_museum_scene import Mus, mujoco, g, BX, CY, SP, EL, quat, rz, DARK

    sp = mujoco.MjSpec()
    b = sp.worldbody
    x, y, z, a0 = 3.0, 3.3, 1.55, 2.2
    g(b, EL, [0.13, 0.10, 0.045], (x, y, z), (0.94, 0.95, 0.96, 1), quat(rz(a0)))
    g(b, BX, [0.05, 0.06, 0.02], (x, y, z - 0.055), DARK, quat(rz(a0)))
    for k in range(4):
        a = a0 + pi / 4 + k * pi / 2
        u, v = x + 0.25 * c_(a), y + 0.25 * s_(a)
        g(b, BX, [0.13, 0.012, 0.009], ((x + u) / 2, (y + v) / 2, z + 0.01), (0.20, 0.24, 0.28, 1), quat(rz(a)))
        g(b, CY, [0.022, 0.028, 0], (u, v, z + 0.03), DARK)
        g(b, CY, [0.145, 0.004, 0], (u, v, z + 0.066), (0.89, 0.34, 0.18, 0.55))
    g(b, SP, [0.030, 0, 0], (x - 0.135 * c_(a0 + pi), y - 0.135 * s_(a0 + pi), z - 0.02), (0.05, 0.54, 0.56, 1))
    M = Mus(1240, 700, 42, 2, spec=sp)
    M.look(np.array([4.5, 1.55, 2.0]), np.array([2.1, 4.5, 1.25]))
    a = M.rgb().astype(np.float32)
    h, w = a.shape[:2]
    Y, X = np.mgrid[0:h, 0:w]
    q = 0.42 + 0.72 * np.exp(-(((X - w * 0.52) / (w * 0.42)) ** 2 + ((Y - h * 0.45) / (h * 0.55)) ** 2))
    a = np.clip(a * q[..., None] * np.array([0.90, 0.97, 1.06]), 0, 255).astype(np.uint8)
    cv2.imwrite(AS + 'C4_part2_opening_flyer.jpg', a[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 90])
    print('flyer', a.shape)


# FIGURE C4_part2_topic5_push.gif
#        C4.5, "The accelerometer needs a push that changes" | the same film in a museum and in a model 20 times smaller
if do('push'):
    W, H = 1240, 640
    N = 80
    t = np.arange(N) / N * 8.0
    v = np.interp(t, [0, 3, 4, 5, 6, 8], [0.5, 0.5, 0, 0, 0.5, 0.5])
    a = np.interp(t, [0, 2.95, 3.05, 3.95, 4.05, 4.95, 5.05, 5.95, 6.05, 8], [0, 0, -0.5, -0.5, 0, 0, 0.5, 0.5, 0, 0])
    x = np.cumsum(v) * 8 / N
    x = x / x[-1]
    fr = []

    def dino2(c, X, Y, s, col=GRN):
        c.circ(X, Y - 26 * s, 20 * s, fill=col)
        c.line([(X + 12 * s, Y - 36 * s), (X + 34 * s, Y - 72 * s), (X + 46 * s, Y - 72 * s)], col, 11 * s)
        c.line([(X - 14 * s, Y - 26 * s), (X - 44 * s, Y - 12 * s)], col, 8 * s)
        for q in (-9, 10):
            c.line([(X + q * s, Y - 14 * s), (X + q * s, Y)], col, 8 * s)

    for k in range(N):
        c = canvas(W, H, [(0, 560, 'The film of the camera is the same', ''), (576, 664, 'What the accelerometer says', '')])
        for i, (n, m, col) in enumerate((('museum', '3 m', ACT), ('model on a desk', '15 cm', THINK))):
            y0 = 300 + 268 * i
            c.rrect(22, y0 - 196, 516, 226, 12, fill=WHITE)
            c.text(40, y0 - 158, n, 32, col, True)
            c.line([(40, y0), (520, y0)], LINE, 4)
            dino2(c, 470, y0, 1.15)
            X = 70 + 250 * x[k]
            c.rrect(X - 26, y0 - 34, 52, 26, 8, fill=INK)
            [c.circ(X + q, y0 - 6, 8, fill=GRY) for q in (-14, 14)]
            c.circ(X + 24, y0 - 24, 6, fill=SENSE)
            c.line([(X + 28, y0 - 24), (440, y0 - 86)], SENSE, 2, 0.5, dash=[6, 8])
            c.line([(X + 28, y0 - 24), (440, y0 - 6)], SENSE, 2, 0.5, dash=[6, 8])
            c.line([(70, y0 - 62), (320, y0 - 62)], GRY, 3)
            [c.line([(q, y0 - 70), (q, y0 - 54)], GRY, 3) for q in (70, 320)]
            c.text(195, y0 - 74, m, 28, GRY, True, 'c')
        x0, y0, w, h = 640, 372, 560, 240
        c.line([(x0, y0 - h / 2 - 20), (x0, y0 + h / 2 + 20)], GRY, 3)
        c.line([(x0, y0), (x0 + w, y0)], GRY, 2)
        c.text(x0 + 10, y0 - h / 2 - 18, 'speeds up', 27, GRY)
        c.text(x0 + 10, y0 + h / 2 + 32, 'slows down', 27, GRY)
        c.text(x0 + w, y0 + h / 2 + 32, 'time', 27, GRY, False, 'r')
        f = lambda j, s: (x0 + w * j / N, y0 - h / 2 * a[j] / 0.5 * s)
        for s, col, wd in ((1.0, ACT, 6), (0.05, THINK, 6)):
            if k > 0:
                c.line([f(j, s) for j in range(k + 1)], col, wd)
            c.circ(*f(k, s), 10, fill=col)
        moving = abs(a[k]) > 0.05
        c.rrect(640, 92, 560, 70, 14, fill=(0.89, 0.96, 0.91) if moving else (0.98, 0.93, 0.90))
        c.text(920, 137, 'speed changes: two different values' if moving else 'same speed: both say zero', 32, GRN if moving else ACT, True, 'c')
        c.line([(650, 598), (700, 598)], ACT, 7)
        c.text(712, 608, 'museum', 29, ACT, True)
        c.line([(860, 598), (910, 598)], THINK, 7)
        c.text(922, 608, 'model', 29, THINK, True)
        fr.append(c.arr())
    k0 = 34  # first picture: while it brakes, the difference can be seen
    fr = fr[k0:] + fr[:k0]
    write_gif(fr, GIF + 'C4_part2_topic5_push.gif', 10, 96, dither='none')


# FIGURE C4_part2_topic5_size.png
#        C4.5, "Measured: 1,000 starts for each way of driving"
if do('size'):
    W, H = 1240, 600
    c = canvas(W, H, [(0, W, 'How large does the robot take the world to be?', '')])
    x0, w = 440, 680
    f = lambda v: x0 + w * (math.log10(v) + 1) / 2
    r = np.random.default_rng(0)
    c.rrect(f(0.9), 78, f(1.1) - f(0.9), 442, 4, fill=(0.80, 0.93, 0.84))
    for i, (k, n1, n2) in enumerate((('constant speed', 'Constant speed', '0.5 m/s'), ('constant push', 'Always the same push', 'faster and faster'), ('stop and go', 'Stop and go', 'the push changes often'))):
        y = 156 + 142 * i
        c.text(28, y - 12, n1, 34, INK, True)
        c.text(28, y + 24, n2, 28, GRY)
        c.text(28, y + 62, f"right within 10%: {J['scale'][k]['within10']:.0f}%", 29, GRN if i == 2 else ACT, True)
        c.line([(x0 - 20, y + 78), (x0 + w, y + 78)], LINE, 2) if i < 2 else None
        for v in J['scale'][k]['all']:
            yy = y + r.uniform(-44, 52)
            if v <= 0.1:
                c.circ(x0 - 10 + r.uniform(-6, 6), yy, 4.5, fill=ACT, a=0.4)
            elif v >= 10:
                c.circ(x0 + w + 6 + r.uniform(-6, 6), yy, 4.5, fill=ACT, a=0.4)
            else:
                c.circ(f(v), yy, 5, fill=GRN if abs(v - 1) < 0.1 else ACT, a=0.55)
    axis(c, x0, 526, w, 0, [(0, '10× too small'), (0.5, 'true size'), (1, '10× too large')])
    save('C4_part2_topic5_size.png', c)


# FIGURE C4_part2_topic5_words.png
#        C4.5, "A picture becomes a list of words" | real corner points and a real dictionary of 220 patterns, learned from the tour
if do('words'):
    Z = np.load('/tmp/robotics/C4/tour.npz')
    I = Z['I']
    orb = cv2.ORB_create(500)
    gy = [cv2.cvtColor(np.clip(a + np.random.default_rng(k).normal(size=a.shape) * 3, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY) for k, a in enumerate(I[::4])]
    KD = [orb.detectAndCompute(g_, None) for g_ in gy]
    X = np.vstack([np.unpackbits(d, axis=1) for _, d in KD]).astype(np.float32)
    cv2.setRNGSeed(1)
    _, _, C_ = cv2.kmeans(X[np.random.default_rng(0).permutation(len(X))[:6000]], 220, None, (3, 18, 0.1), 1, cv2.KMEANS_PP_CENTERS)
    n = 37
    im, (kp, d) = I[4 * n], KD[n]
    q = ((np.unpackbits(d, axis=1).astype(np.float32)[:, None] - C_[None]) ** 2).sum(-1).argmin(1)
    cnt = np.bincount(q, minlength=220)
    # five words that are frequent and lie far apart
    cols = [ACT, SENSE, THINK, AMB, GRN]
    pick = []
    for j in np.argsort(-cnt):
        P_ = np.array([kp[m].pt for m in np.where(q == j)[0]])
        if P_.std(0).max() < 90 and all(np.linalg.norm(P_.mean(0) - np.array([kp[m].pt for m in np.where(q == o)[0]]).mean(0)) > 40 for o in pick):
            pick.append(int(j))
        if len(pick) == 5:
            break
    W, H = 1240, 560
    c = canvas(W, H, [(0, 716, 'The corners of one picture', ''), (732, 508, 'The same picture in words', '')])
    a = c.arr()
    k = 684 / 640
    a[72 : 72 + int(400 * k), 16 : 16 + 684] = cv2.resize(im, (684, int(400 * k)), interpolation=cv2.INTER_CUBIC)
    c = from_arr(a)
    for m, p in enumerate(kp):
        if q[m] in pick:
            x, y = 16 + p.pt[0] * k, 72 + p.pt[1] * k
            c.rrect(x - 11, y - 11, 22, 22, 4, stroke=cols[pick.index(int(q[m]))], lw=4)
    c.text(24, 542, f'{len(kp)} corners, each gets the word that fits best', 29, GRY)
    top = max(cnt[pick])
    for i, j in enumerate(pick):
        y = 82 + 76 * i
        m = np.where(q == j)[0]
        m = m[np.argmax([kp[u].response for u in m])]
        x_, y_ = kp[m].pt
        s = 13
        p = cv2.getRectSubPix(im, (2 * s, 2 * s), (float(x_), float(y_)))
        a = c.arr()
        a[y : y + 58, 756 : 756 + 58] = cv2.resize(p, (58, 58), interpolation=cv2.INTER_NEAREST)
        c = from_arr(a)
        c.rrect(756, y, 58, 58, 4, stroke=cols[i], lw=5)
        c.text(832, y + 39, f'word {j}', 29, INK)
        c.rrect(962, y + 14, 200 * cnt[j] / top, 30, 6, fill=cols[i])
        c.text(962 + 200 * cnt[j] / top + 14, y + 39, f'{cnt[j]}×', 29, INK, True)
    c.text(756, 502, 'and so on for all 220 words', 29, GRY)
    print(pick, cnt[pick], len(kp))
    save('C4_part2_topic5_words.png', c)


# FIGURE C4_part2_topic6_blind.png
#        C4.6, "The laser can notice that it is blind" | which walls stop a slide along x, which along y
if do('blind'):
    import C4_part2_numbers as NU

    W, H = 1240, 560
    c = canvas(W, H, [(0, 612, 'In a hall', ''), (628, 612, 'In a smooth corridor', '')])
    r = np.random.default_rng(1)
    for i, name in enumerate(('hall', 'corridor')):
        seg, p = NU.PLACES[name]
        p = (p[0], p[1], 0)
        A = pts(cast(p, NU.A240, seg, 5.0) + r.normal(size=240) * 0.02, NU.A240)
        Nn = NU.normals(A)
        k = 56 if i == 0 else 57
        X0, Y0 = 628 * i + (92 + 3.5 * k if i == 0 else 306), 262
        f_ = lambda q: (X0 + q[0] * k, Y0 - q[1] * k)
        lo, hi = 628 * i + 14, 628 * i + 598
        for u, v in list(zip(A, Nn))[::3]:
            x, y = f_(u)
            if not lo < x < hi or not 74 < y < 440:
                continue
            v = v if v @ u < 0 else -v
            col = ACT if abs(v[0]) > 0.7 else SENSE
            c.line([(x, y), (x + v[0] * 30, y - v[1] * 30)], col, 4)
            c.circ(x, y, 5, fill=col)
        c.circ(*f_((0, 0)), 17, fill=INK)
        w, _ = NU.blindness(A)
        weak, strong = J['corridor'][name]['weak'][0], J['corridor'][name]['strong'][0]
        wx, wy = weak, strong
        y = 474
        c.text(628 * i + 30, y, 'stops a slide to the left or right:', 28, ACT, True)
        c.text(628 * i + 582, y, f'{wx:.0f} beams', 30, ACT, True, 'r')
        c.text(628 * i + 30, y + 46, 'stops a slide up or down:', 28, SENSE, True)
        c.text(628 * i + 582, y + 46, f'{wy:.0f} beams', 30, SENSE, True, 'r')
        print(name, NU.blindness(A)[0], (Nn**2).sum(0))
    save('C4_part2_topic6_blind.png', c)


# FIGURE C4_part2_topic6_together.png
#        C4.6, "Laser and inertial sensor together" | one turn of the laser (0.1 s) with the readings of the inertial sensor
if do('together'):
    W, H = 1240, 560
    c = canvas(W, H, [(0, W, 'One turn of the laser: 0.1 seconds', '')])
    x0, w = 250, 940
    c.text(24, 158, 'inertial', 30, THINK, True)
    c.text(24, 190, 'sensor', 30, THINK, True)
    for i in range(21):
        x = x0 + w * i / 20
        c.line([(x, 140), (x, 196)], THINK, 5)
    c.text(24, 288, 'laser points', 30, SENSE, True)
    r = np.random.default_rng(0)
    for i in range(330):
        c.circ(x0 + w * i / 329, 280 + r.uniform(-18, 18), 3.5, fill=SENSE)
    c.text(24, 406, 'place of', 30, INK, True)
    c.text(24, 438, 'the robot', 30, INK, True)
    P_ = [(x0 + w * u, 440 - 46 * math.sin(u * 2.6)) for u in np.linspace(0, 1, 40)]
    c.line(P_, INK, 6)
    for i in range(0, 21, 2):
        c.circ(*P_[min(39, int(i / 20 * 39))], 8, fill=INK)
    j = 13
    x = x0 + w * 0.5
    c.line([(x, 298), (x, 384)], ACT, 4)
    c.circ(x, 280, 12, stroke=ACT, w=5)
    c.text(x - 20, 350, 'each point: its own place of the robot', 31, ACT, True, 'r')
    c.arrow(x0 + w, 520, x0 + w, 462, ACT, 6, 20)
    c.text(x0 + w - 24, 526, 'end of the turn: the map corrects the place', 31, ACT, True, 'r')
    save('C4_part2_topic6_together.png', c)


# FIGURE C4_part2_topic7_ruler.png
#        C4.7, "One row of cubes, one wall" | cubes of 5 cm along one beam
if do('ruler'):
    W, H = 1240, 500
    c = canvas(W, H, [(0, W, 'One row of cubes of 5 cm, looked at from the left', '')])
    v = [20, 20, 17, 12, 7, 2, -3, -8, -13]
    s, x0, y0 = 104, 236, 190
    c.rrect(60, y0 + 18, 84, 62, 12, fill=INK)
    c.circ(144, y0 + 49, 15, fill=SENSE)
    xw = x0 + s * (5 + 0.5 + 2 / 5)
    for i, q in enumerate(v):
        u = max(-1, min(1, q / 20))
        col = tuple(1 - u * (1 - z) for z in (0.894, 0.341, 0.180)) if u > 0 else tuple(1 + u * (1 - z) for z in (0.357, 0.318, 0.722))
        c.rrect(x0 + s * i, y0, s - 6, s - 6, 8, fill=col, stroke=LINE, lw=2)
        c.text(x0 + s * i + s / 2 - 3, y0 + 62, mi(q) if q <= 0 else f'+{q}', 38, WHITE if abs(u) > 0.62 else INK, True, 'c')
    c.line([(160, y0 + 49), (x0 - 8, y0 + 49)], SENSE, 4)
    c.line([(xw, y0 - 44), (xw, y0 + s + 40)], INK, 9)
    c.text(xw, y0 - 58, 'wall', 32, INK, True, 'c')
    c.text(x0 + s * 1.5, y0 + s + 44, 'far in front: always +20', 29, GRY, False, 'c')
    c.text(x0 + s * 8, y0 + s + 44, 'behind the wall', 29, GRY, False, 'c')
    c.line([(x0 + s * 5 + 20, y0 + s + 66), (x0 + s * 5 + 20, y0 + s + 82), (x0 + s * 7 - 26, y0 + s + 82), (x0 + s * 7 - 26, y0 + s + 66)], ACT, 4)
    c.text(x0 + s * 6 - 3, y0 + s + 122, 'from +2 to −3: the wall is here', 32, ACT, True, 'c')
    c.text(x0 + s * 6 - 3, y0 + s + 160, '2 of 5 parts behind the middle of the cube with +2', 28, GRY, False, 'c')
    save('C4_part2_topic7_ruler.png', c)


# FIGURE C4_part2_topic8_arrows.png
#        C4.8, "Words and pictures as arrows" | drawn in two directions, a real network uses hundreds
if do('arrows'):
    from C4_shared_museum_scene import Mus

    M = Mus(300, 300, 34, 2)
    T = {}
    for n, eye, at in (('bench', (12.6, 6.6, 1.5), (14.9, 5.4, 0.35)), ('dinosaur', (5.3, 9.3, 2.0), (1.1, 6.7, 1.25)), ('rocket', (11.9, 6.9, 1.7), (14.6, 8.6, 1.15))):
        M.look(np.array(eye), np.array(at))
        T[n] = M.rgb()
    M.R.r.close()
    W, H = 1240, 640
    c = canvas(W, H, [(0, W, 'Near arrows mean: similar meaning', '')])
    o = (300, 590)
    R_ = 420
    k = c.c
    k.new_sub_path()
    k.arc(o[0], o[1], R_, -pi / 2 - 0.12, 0.02)
    c.col(LINE)
    k.set_line_width(3)
    k.stroke()
    # name, angle in degrees, colour, picture, text
    L = [
        ('dinosaur', 78, GRN, None),
        ('“the big green animal”', 70, GRN, 1),
        ('rocket', 47, THINK, None),
        ('“it can fly to the moon”', 40, THINK, 1),
        ('bench', 15, ACT, None),
        ('“something to sit on”', 7, ACT, 1),
    ]
    for n, d, col, t in L:
        a = math.radians(d)
        e = (o[0] + R_ * c_(a), o[1] - R_ * s_(a))
        c.arrow(*o, *e, col, 5 if t else 7, 22)
    a_ = c.arr()
    for n, X, Y in (('dinosaur', 420, 66), ('rocket', 690, 214), ('bench', 800, 420)):
        a_[Y : Y + 128, X : X + 128] = cv2.resize(T[n], (128, 128), interpolation=cv2.INTER_AREA)
    c = from_arr(a_)
    for X, Y, col in ((420, 66, GRN), (690, 214, THINK), (800, 420, ACT)):
        c.rrect(X, Y, 128, 128, 6, stroke=col, lw=5)
    c.text(566, 118, 'picture of the dinosaur', 28, GRN)
    c.text(566, 160, '“the big green animal”', 32, GRN, True)
    c.text(836, 268, 'picture of the rocket', 28, THINK)
    c.text(836, 310, '“it can fly to the moon”', 32, THINK, True)
    c.text(946, 474, 'picture of the bench', 28, ACT)
    c.text(946, 514, '“something to', 32, ACT, True)
    c.text(946, 550, 'sit on”', 32, ACT, True)
    save('C4_part2_topic8_arrows.png', c)


# FIGURE C4_part2_topic8_homes.png
#        C4.8, "One start proves nothing" | 400 random homes, the same start for both rules
if do('homes'):
    E = J['explore']['normal homes']
    A = np.array([[np.nan if v is None else v for v in q] for q in E['all']], float)
    W, H = 1240, 760
    c = canvas(W, H, [(0, W, f'Every point is one home: {int(np.isfinite(A).all(1).sum())} of the 400, those in which both found the fridge', '')])
    x0, y0, w, h = 150, 660, 640, 560
    m = 110
    f = lambda q: (x0 + w * min(q[0], m) / m, y0 - h * min(q[1], m) / m)
    poly2 = [(x0, y0), (x0 + w, y0), (x0 + w, y0 - h)]
    from C4_part1_pictures_map_types import fpoly

    fpoly(c, poly2, (0.86, 0.95, 0.89), 1)
    c.line([(x0, y0), (x0 + w, y0 - h)], GRY, 3, dash=[10, 10])
    for q in A:
        if np.isfinite(q).all():  # both robots found the fridge
            c.circ(*f(q), 6, fill=GRN if q[1] < q[0] - 0.5 else ACT if q[1] > q[0] + 0.5 else GRY, a=0.6)
    axis(c, x0, y0, w, h, [(v / m, f'{v}') for v in (0, 25, 50, 75, 100)], [(v / m, f'{v}') for v in (25, 50, 75, 100)])
    c.text(x0 + w / 2, y0 + 78, 'metres, always to the nearest unknown place', 30, INK, False, 'c')
    c.c.save()
    c.c.translate(50, y0 - h / 2)
    c.c.rotate(-pi / 2)
    c.text(0, 0, 'metres, with the hints', 30, INK, False, 'c')
    c.c.restore()
    for i, (n, t, col) in enumerate(((E['words_shorter'], 'homes: shorter with the hints', GRN), (E['words_longer'], 'homes: longer with the hints', ACT))):
        c.text(840, 190 + 130 * i, f'{n}', 64, col, True)
        c.text(840, 232 + 130 * i, t, 30, INK)
    c.text(840, 480, 'On average', 30, GRY)
    c.text(840, 530, f"without hints {E['mean_both'][0]:.0f} m", 38, INK, True)
    c.text(840, 580, f"with hints {E['mean_both'][1]:.0f} m", 38, INK, True)
    c.text(840, 650, 'Grey: the same, up to half a metre', 26, GRY)
    save('C4_part2_topic8_homes.png', c)


# FIGURE C4_part2_topic9_drives.png
#        C4.9, "One drive is not a result" | 200 drives with the same robot, only the noise is different
if do('drives'):
    D_ = J['drives']
    v = np.array(D_['all'])[:, 2] * 100
    W, H = 1240, 620
    c = canvas(W, H, [(0, W, '200 drives of the same robot through the same museum', '')])
    x0, y0, w, h = 110, 520, 1080, 380
    m = 44
    n, e = np.histogram(v, np.arange(0, m + 1, 2))
    top = 5 * math.ceil(max(n) / 5)
    for q, a in zip(n, e):
        c.rrect(x0 + w * a / m + 3, y0 - h * q / top, w * 2 / m - 6, h * q / top, 3, fill=SENSE) if q else None
    axis(c, x0, y0, w, h, [(u / m, f'{u} cm') for u in (0, 10, 20, 30, 40)], [(u / top, f'{u}') for u in range(0, top + 1, 10)])
    c.text(x0 + w / 2, y0 + 84, 'typical error of the whole path after the best fit', 30, INK, False, 'c')
    c.text(28, 104, 'drives', 28, GRY)
    med = np.median(v)
    X = x0 + w * med / m
    c.line([(X, y0), (X, y0 - h - 12)], INK, 4, dash=[8, 8])
    c.text(X + 14, y0 - h + 8, f'middle: {med:.0f} cm', 32, INK, True)
    X = x0 + w * D_['drive of part 1']['best_fit'] * 100 / m
    c.arrow(X, y0 - 190, X, y0 - 14, ACT, 7, 22)
    c.text(X, y0 - 240, 'our drive', 32, ACT, True, 'c')
    c.text(X, y0 - 206, f"{D_['drive of part 1']['best_fit']*100:.0f} cm", 32, ACT, True, 'c')
    print(med, (v < 36).mean(), max(v))
    save('C4_part2_topic9_drives.png', c)


# FIGURE C4_part2_exercise_run.gif
#        Exercise, "This week: the long corridor" | the recording C4_part2_slide49_simulation_ex2.gif, but it begins at the start of the drive.
#        So the result is not visible before the students have written down their guess
if do('run'):
    from PIL import Image

    im = Image.open(GIF + 'C4_part2_slide49_simulation_ex2.gif')
    fr = []
    for i in range(im.n_frames):
        im.seek(i)
        fr.append(np.array(im.convert('RGB')))
    k = next(i for i, f in enumerate(fr) if np.abs(f.astype(int) - fr[0]).mean() > 0.5)  # the frames before show the end
    write_gif(fr[k:] + fr[:k], GIF + 'C4_part2_exercise_run.gif', 9, 128, dither='none')
    print('begins with frame', k)
