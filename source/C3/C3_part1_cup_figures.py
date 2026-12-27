"""The cup on the table: from numbers to "there is a cup, 74 cm away". New figures of lecture C3, part 1 (topics C3.1, C3.6, C3.5).
python3 C3/C3_part1_cup_figures.py name ...   (numbers edge ray lens back search scene scale known edges poses net box waffle)
Every number that is drawn is computed here and written to C3_part1_cup_figures.json."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C3_part1_scene import *
import json

do = do_(sys.argv[1:])
JP = ROOT + '/C3/C3_part1_cup_figures.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}
YE = (0.75, 0.47, 0.05)  # dark yellow, readable on white
CX, CY_ = W0 / 2, H0 / 2
grey = lambda a: cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)


def save(n, c):
    a = c.arr() if hasattr(c, 'arr') else c
    cv2.imwrite(AS + n, a[..., ::-1], [1, 94] if n.endswith('jpg') else [])
    print(n, a.shape[1], 'x', a.shape[0])


def paste(c, im, x, y):
    a = c.arr()
    h, w = im.shape[:2]
    a[y : y + h, x : x + w] = im
    return from_arr(a)


def cup2(c, x, y, h, col, a=1, handle=True):
    """side view of a cup: x middle, y foot, h height in pixels"""
    w1, w2 = h * 0.33, h * 0.445
    if handle:
        c.circ(x + h * 0.52, y - h * 0.52, h * 0.24, stroke=col, w=max(3, h * 0.10), a=a)
    poly(c, [(x - w2, y - h), (x + w2, y - h), (x + w1, y), (x - w1, y)], col, a)


def camera(c, x, y, s=1, col=INK):
    c.rrect(x - 62 * s, y - 30 * s, 54 * s, 60 * s, 10 * s, fill=col)
    poly(c, [(x - 10 * s, y - 12 * s), (x + 12 * s, y - 24 * s), (x + 12 * s, y + 24 * s), (x - 10 * s, y + 12 * s)], col)


# FIGURE C3_part1_topic1_numbers.gif
#        C3, part 1: "A picture is a table of numbers" | Opening | book: topic1_numbers.png
#        only this one: python3 C3/C3_part1_cup_figures.py numbers
if do('numbers'):
    im = near_npz()['im']
    g8 = grey(im)
    S_ = (840, 630)
    big = cv2.resize(np.dstack([g8] * 3), None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)
    t0 = np.array([313.0, 98.0, 12.0, 9.0])  # x, y, w, h of the small window
    fr = []

    def frame(u):
        """u = 0: whole picture, 1: 12 x 9 pixels"""
        w = 640 * (12 / 640) ** u
        h = w * 0.75
        k = (640 - w) / (640 - 12)
        x, y = t0[0] * k, t0[1] * k
        c = Cv(1240, 660)
        M = np.float32([[S_[0] / w, 0, -x * S_[0] / w], [0, S_[1] / h, -y * S_[1] / h]])
        M4 = M.copy()
        if S_[0] / w > 6:
            v = cv2.warpAffine(np.dstack([g8] * 3), np.float32([[M[0, 0], 0, M[0, 2] + 0], [0, M[1, 1], M[1, 2]]]) @ np.float32([[1, 0, 0.5], [0, 1, 0.5], [0, 0, 1]]) - np.float32([[0, 0, 0.5], [0, 0, 0.5]]), S_, flags=cv2.INTER_NEAREST)
        else:
            M4[:, :2] /= 4
            v = cv2.warpAffine(big, M4, S_, flags=cv2.INTER_AREA)
        c = paste(c, v, 0, 15)
        s = S_[0] / w
        if s > 14:
            al = min(1, (s - 14) / 20)
            for i in range(int(x), int(x + w) + 2):
                X_ = (i - x) * s
                if 0 < X_ < S_[0]:
                    c.line([(X_, 15), (X_, 15 + S_[1])], GRY, 1.5, al)
            for j in range(int(y), int(y + h) + 2):
                Y_ = (j - y) * s
                if 0 < Y_ < S_[1]:
                    c.line([(0, 15 + Y_), (S_[0], 15 + Y_)], GRY, 1.5, al)
        if s > 50:
            al = min(1, (s - 50) / 15)
            for i in range(12):
                for j in range(9):
                    X_, Y_ = (t0[0] + i - x + 0.5) * s, (t0[1] + j - y + 0.5) * s
                    if 20 < X_ < S_[0] - 10 and 20 < Y_ < S_[1] - 10:
                        q = int(g8[int(t0[1]) + j, int(t0[0]) + i])
                        c.text(X_, 15 + Y_ + 11, str(q), 32, INK if q > 120 else WHITE, True, 'c', al)
        # right side: where we are
        c.text(870, 52, 'We look at', 32, GRY)
        c.text(870, 100, f'{w:.0f} × {h:.0f} pixels', 44, ACT, True)
        th = cv2.resize(im, (352, 264), interpolation=cv2.INTER_AREA)
        c = paste(c, th, 870, 140)
        k2 = 352 / 640
        c.rrect(870 + x * k2 - 3, 140 + y * k2 - 3, max(w * k2 + 6, 13), max(h * k2 + 6, 11), 2, stroke=ACT, lw=5)
        c.text(870, 455, 'One pixel, one number:', 32, INK, True)
        c.rrect(870, 480, 100, 56, 6, fill=(0, 0, 0))
        c.text(920, 520, '0', 34, WHITE, True, 'c')
        c.text(985, 520, 'black', 32, INK)
        c.rrect(870, 550, 100, 56, 6, fill=WHITE, stroke=GRY, lw=2)
        c.text(920, 590, '255', 34, INK, True, 'c')
        c.text(985, 590, 'white', 32, INK)
        return c.arr()

    e = lambda t: 0.5 - 0.5 * c_(pi * t)
    fr = [frame(1)] * 26 + [frame(1 - e(k / 26)) for k in range(1, 26)] + [frame(0)] * 14 + [frame(e(k / 44)) for k in range(1, 44)]
    J['numbers'] = dict(block=g8[98:107, 313:325].tolist())
    write_gif(fr, GIF + 'C3_part1_topic1_numbers.gif', 12, 128, dither='none')

# FIGURE C3_part1_topic1_edge.png
#        C3, part 1: "An edge is a jump in the numbers" | Opening | book: topic1_edge.png
# FIGURE C3_part1_topic1_rgb.png
#        C3, part 1: "Three tables make a colour picture" | Opening | book: topic1_rgb.png
#        only this one: python3 C3/C3_part1_cup_figures.py edge
# FIGURE C3_part1_topic1_all_edges.jpg
#        C3, part 1: only in the book | book: topic1_all_edges.jpg
#        only this one: python3 C3/C3_part1_cup_figures.py edge
# FIGURE C3_part1_topic1_cup.jpg
#        C3, part 1: only in the book | book: topic1_cup.jpg
#        only this one: python3 C3/C3_part1_cup_figures.py edge
if do('edge'):
    im = near_npz()['im']
    g8 = grey(im).astype(float)
    row = 130
    c = Cv(1240, 660)
    k = 1240 / 440
    x0 = 200  # columns 200 to 640
    cr = im[row - 38 : row + 46, x0:640]
    cr = cv2.resize(cr, (1240, int(cr.shape[0] * k)), interpolation=cv2.INTER_CUBIC)
    c = paste(c, cr, 0, 0)
    yl = 38 * k
    c.line([(0, yl), (1240, yl)], ACT, 5)
    c.rrect(12, 10, 232, 46, 8, fill=WHITE)
    c.text(24, 43, f'one row: row {row}', 29, ACT, True)
    Y0, Y1 = 610, 285
    Y_ = lambda v: Y0 - (Y0 - Y1) * v / 255
    [c.line([(70, Y_(v)), (1240, Y_(v))], LINE, 2) for v in (0, 100, 200)]
    [c.text(58, Y_(v) + 10, str(v), 28, GRY, al='r') for v in (0, 100, 200)]
    v = g8[row, x0:640]
    c.line([((i + 0.5) * k, Y_(q)) for i, q in enumerate(v) if (i + 0.5) * k > 74], INK, 5)
    dv = np.abs(np.diff(v))
    c.text(1236, 272, 'brightness along this row', 30, INK, True, 'r')
    names = []
    for i in np.where(dv > 25)[0]:
        if not names or i - names[-1] > 6:
            names.append(int(i))
    for i in names:
        X_ = (i + 1) * k
        c.line([(X_, 285), (X_, Y0)], ACT, 3, 0.8, [9, 9])
    for a, t in ((70, 'wall'), (156, 'cup'), (212, 'handle'), (272, 'plant'), (390, 'wall')):
        c.text(a * k, 650, t, 32, GRY, True, 'c')
    J['edge'] = dict(row=row, jumps=[(i + x0, float(dv[i])) for i in names], wall=float(np.median(v[60:110])), cup=float(np.median(v[125:190])), plant=float(np.median(v[250:290])))
    print(J['edge'])
    save('C3_part1_topic1_edge.png', c)
    # all jumps of the picture
    G_ = cv2.GaussianBlur(g8.astype(np.float32), (0, 0), 0.8)
    m = np.hypot(cv2.Sobel(G_, cv2.CV_32F, 1, 0), cv2.Sobel(G_, cv2.CV_32F, 0, 1))
    e = 255 - np.clip(m * 1.1, 0, 225)
    save('C3_part1_topic1_all_edges.jpg', cv2.resize(np.dstack([e] * 3).astype(np.uint8), (960, 720), interpolation=cv2.INTER_CUBIC))
    save('C3_part1_topic1_cup.jpg', cv2.resize(im, (960, 720), interpolation=cv2.INTER_CUBIC))
    # three tables: red, green, blue
    c = Cv(1240, 420)
    p = (350, 150)
    for i, (n, col) in enumerate((('red', RED), ('green', GREEN), ('blue', BLUE))):
        a = np.zeros((480, 640, 3), np.uint8)
        a[..., i] = im[..., i]
        c = paste(c, cv2.resize(a, (400, 300), interpolation=cv2.INTER_AREA), i * 420, 0)
        c.circ(i * 420 + p[0] * 0.625, p[1] * 0.625, 13, stroke=WHITE, w=5)
        c.text(i * 420 + 200, 345, n, 34, col, True, 'c')
        c.text(i * 420 + 200, 392, f'cup: {im[p[1], p[0], i]}', 34, INK, True, 'c')
    J['rgb'] = im[p[1], p[0]].tolist()
    print('rgb', J['rgb'])
    save('C3_part1_topic1_rgb.png', c)

# FIGURE C3_part1_topic1_ray.gif
#        C3, part 1: "A camera loses the distance" | C3.1 Camera model, stereo and depth | book: topic1_ray.png
#        only this one: python3 C3/C3_part1_cup_figures.py ray
if do('ray'):
    W, H = 1240, 600
    N = 96
    fr = []
    ox, oy = 110, 320
    f = lambda z: ox + z * 430  # metres -> px, heights are drawn twice larger
    a = 0.12 / 0.74 / 2 * 2.0
    for k in range(N):
        c = Cv(W, H, PBf)
        z = 1.48 - 0.74 * c_(2 * pi * k / N)
        hh = 12 * z / 0.74
        far = (W + 20 - ox) / 430
        for sg in (-1, 1):
            c.line([(ox, oy), (W + 20, oy + sg * a * 430 * far)], SENSE, 3, 0.8)
        poly(c, [(ox, oy), (W + 20, oy - a * 430 * far), (W + 20, oy + a * 430 * far)], SENSE, 0.10)
        for zz in (0.74, 1.48, 2.22):
            cup2(c, f(zz), oy + a * 430 * zz, 2 * a * 430 * zz, (0.80, 0.84, 0.87))
        cup2(c, f(z), oy + a * 430 * z, 2 * a * 430 * z, AMB)
        camera(c, ox, oy, 0.95)
        px = ox + 92
        c.line([(px, oy - 95), (px, oy + 95)], INK, 5)
        c.line([(px, oy - a * 92), (px, oy + a * 92)], ACT, 14)
        c.text(px, oy - 116, 'picture', 31, INK, al='c')
        c.text(px, oy + 134, 'always', 31, GRY, al='c')
        c.text(px, oy + 170, '90 pixels', 33, ACT, True, 'c')
        c.text(30, 50, 'Which cup is it?', 38, INK, True)
        c.text(W - 30, 50, f'{hh:.0f} cm high, {z:.2f} m away', 36, YE, True, 'r')
        [c.text(f(m), H - 18, f'{m:.2f} m', 30, GRY, al='c') for m in (0.74, 1.48, 2.22)]
        fr.append(c.arr())
    write_gif([fr[0]] * 14 + fr, GIF + 'C3_part1_topic1_ray.gif', 16, 96, dither='none')

# FIGURE C3_part1_topic1_lens.png
#        C3, part 1: "One number describes the lens" | C3.1 Camera model, stereo and depth | book: topic1_lens.png
#        only this one: python3 C3/C3_part1_cup_figures.py lens
if do('lens'):
    c = Cv(1240, 560, PBf)
    ox, oy, fx, X1 = 510, 290, 300, 920
    hh = 150
    r = (X1 - ox) / 0.74
    hp = hh * fx / (X1 - ox)
    cup2(c, X1, oy + hh, 2 * hh, AMB, handle=False)
    c.line([(ox - fx, oy - 170), (ox - fx, oy + 170)], INK, 6)
    for sg in (-1, 1):
        c.line([(X1, oy + sg * hh), (ox - fx, oy - sg * hp)], ACT, 4)
    c.line([(ox - fx - 1, oy - hp), (ox - fx - 1, oy + hp)], ACT, 16)
    c.line([(ox - fx, oy), (X1, oy)], GRY, 3, 1, [10, 10])
    c.circ(ox, oy, 13, fill=INK)
    c.text(ox, oy - 34, 'lens', 32, INK, True, 'c')
    c.text(ox - fx, oy - 196, 'chip of the camera', 32, INK, True, 'c')
    c.text(ox - fx - 24, oy + 11, '90 pixels', 36, ACT, True, 'r')
    c.arrow(X1 + 160, oy, X1 + 160, oy - hh, YE, 4, 16)
    c.arrow(X1 + 160, oy, X1 + 160, oy + hh, YE, 4, 16)
    c.text(X1 + 178, oy + 12, '0.12 m', 36, YE, True)
    y = oy + 215
    for a, b, t, col in ((ox - fx, ox, 'f = 554 pixels', THINK), (ox, X1, '0.74 m', SENSE)):
        c.arrow((a + b) / 2, y, a + 6, y, col, 4, 16)
        c.arrow((a + b) / 2, y, b - 6, y, col, 4, 16)
        c.text((a + b) / 2, y - 16, t, 36, col, True, 'c')
    save('C3_part1_topic1_lens.png', c)

# FIGURE C3_part1_topic1_back.jpg
#        C3, part 1: "If you know the distance, the way back is easy" | C3.1 Camera model, stereo and depth | book: topic1_back.jpg
#        only this one: python3 C3/C3_part1_cup_figures.py back
if do('back'):
    im = near_npz()['im']
    u, v, z = pix(MID)
    J['middle'] = dict(u=float(u), v=float(v), z=float(z), du=float(u - CX), dv=float(v - CY_))
    x0, y0, w, h = 160, 62, 380, 214
    W = 1240
    k = W / w
    cr = cv2.resize(im[y0 : y0 + h, x0 : x0 + w], (W, int(h * k)), interpolation=cv2.INTER_CUBIC)
    c = from_arr((cr * 0.82 + 40).clip(0, 255).astype(np.uint8))
    P = lambda a, b: ((a - x0) * k, (b - y0) * k)
    m, q = P(CX, CY_), P(u, v)
    c.line([P(x0, CY_), P(x0 + w, CY_)], INK, 3, 0.7, [12, 10])
    c.line([P(CX, y0), P(CX, y0 + h)], INK, 3, 0.7, [12, 10])
    c.arrow(*m, q[0], m[1], RED, 8, 26)
    c.arrow(q[0], m[1], *q, GREEN, 8, 26)
    c.circ(*m, 11, fill=INK)
    c.circ(*q, 15, fill=WHITE, stroke=INK, w=6)
    c.rrect(m[0] - 372, m[1] + 14, 352, 92, 8, fill=WHITE, a=0.9)
    c.text(m[0] - 32, m[1] + 48, 'middle of the picture', 32, INK, True, 'r')
    c.text(m[0] - 32, m[1] + 88, 'column 320, row 240', 32, INK, al='r')
    c.rrect(q[0] + 30, m[1] + 14, 250, 50, 8, fill=WHITE, a=0.9)
    c.text(q[0] + 40, m[1] + 50, f'{u-CX:.0f} pixels right', 34, RED, True)
    c.rrect(q[0] + 20, m[1] - 98, 240, 50, 8, fill=WHITE, a=0.9)
    c.text(q[0] + 30, m[1] - 62, f'{CY_-v:.0f} pixels up', 34, GREEN, True)
    c.rrect(q[0] - 470, q[1] - 62, 330, 92, 8, fill=WHITE, a=0.9)
    c.text(q[0] - 152, q[1] - 26, 'middle of the cup', 32, INK, True, 'r')
    c.text(q[0] - 152, q[1] + 14, f'column {u:.0f}, row {v:.0f}', 32, INK, al='r')
    print(J['middle'])
    save('C3_part1_topic1_back.jpg', c)

# FIGURE C3_part1_topic1_search.gif
#        C3, part 1: "Two cameras search along one line"; "One best place, or none" | C3.1 Camera model, stereo and depth | book: topic1_search.png
#        only this one: python3 C3/C3_part1_cup_figures.py search
if do('search'):
    Q = near_npz()
    r = np.random.default_rng(0)
    nz = lambda a: np.clip(a + r.normal(size=a.shape) * 2, 0, 255).astype(np.uint8)
    L, R_ = nz(Q['im']), nz(Q['right'])
    gl, gr = grey(L).astype(float), grey(R_).astype(float)
    w = 6
    pts = [('cup', (324, 150), ACT), ('wall', (180, 70), SENSE)]
    D_ = 130
    cost = {}
    for n, (u, v), _ in pts:
        a = gl[v - w : v + w + 1, u - w : u + w + 1]
        cost[n] = np.array([np.abs(a - gr[v - w : v + w + 1, u - d - w : u - d + w + 1]).mean() for d in range(D_ + 1)])
    J['search'] = {n: dict(pt=(u, v), best=int(cost[n].argmin()), min=float(cost[n].min()), max=float(cost[n].max()), true=float(F_ * 0.12 / Q['z'][v, u]), z=float(Q['z'][v, u])) for n, (u, v), _ in pts}
    J['search']['z_from_90'] = F_ * 0.12 / J['search']['cup']['best']
    print(J['search'])
    y0, h = 30, 250
    k = 610 / 640
    W, H = 1240, 700
    ph = int(h * k)
    fr = []
    X_ = lambda d: 90 + d / D_ * 1100
    Y_ = lambda q: 625 - q / 90 * 270

    def frame(n, d, done):
        c = Cv(W, H)
        c = paste(c, cv2.resize(L[y0 : y0 + h], (610, ph), interpolation=cv2.INTER_AREA), 0, 0)
        c = paste(c, cv2.resize(R_[y0 : y0 + h], (610, ph), interpolation=cv2.INTER_AREA), 630, 0)
        u, v = dict((a, b) for a, b, _ in pts)[n]
        col = dict((a, b) for a, _, b in pts)[n]
        yy = (v - y0) * k
        c.line([(0, yy), (610, yy)], col, 2.5, 0.8)
        c.line([(630, yy), (1240, yy)], col, 2.5, 0.8)
        s = 13
        c.rrect(u * k - s, yy - s, 2 * s, 2 * s, 2, stroke=col, lw=5)
        c.rrect(630 + (u - d) * k - s, yy - s, 2 * s, 2 * s, 2, stroke=col, lw=5)
        for x, t in ((8, 'left camera'), (638, 'right camera')):
            c.rrect(x, ph - 46, 190, 40, 6, fill=WHITE, a=0.92)
            c.text(x + 10, ph - 16, t, 30, INK, True)
        [c.line([(90, Y_(q)), (1190, Y_(q))], LINE, 2) for q in (0, 30, 60)]
        c.text(90, 290, 'How different are the two small windows?', 32, INK, True)
        for m in ('cup', 'wall'):
            cc = dict((a, b) for a, _, b in pts)[m]
            e = D_ if m in done else (d if m == n else -1)
            if e > 0:
                c.line([(X_(i), Y_(cost[m][i])) for i in range(int(e) + 1)], cc, 5)
        if n not in done or d < D_:
            c.circ(X_(d), Y_(cost[n][int(d)]), 10, fill=col)
        [c.text(X_(q), 662, str(q), 30, GRY, al='c') for q in (0, 30, 60, 90, 120)]
        c.text(1190, 694, 'shift that we try (pixels)', 30, GRY, al='r')
        if 'cup' in done:
            b = J['search']['cup']['best']
            c.circ(X_(b), Y_(cost['cup'][b]), 14, stroke=ACT, w=5)
            c.text(X_(b) + 24, Y_(cost['cup'][b]) - 92, f'cup: best at {b}', 34, ACT, True)
        if 'wall' in done or (n == 'wall' and d > 60):
            c.text(X_(4), Y_(6) - 8, 'white wall: no shift stands out', 34, SENSE, True)
        return c.arr()

    last = frame('cup', J['search']['cup']['best'], ('cup', 'wall'))
    fr = [last] * 26 + [frame('cup', d, ()) for d in range(0, D_ + 1, 3)] + [frame('cup', J['search']['cup']['best'], ('cup',))] * 14
    fr += [frame('wall', d, ('cup',)) for d in range(0, D_ + 1, 4)] + [frame('wall', D_, ('cup', 'wall'))] * 8
    write_gif(fr, GIF + 'C3_part1_topic1_search.gif', 13, 128, dither='none')

# FIGURE C3_part1_opening_scene.jpg
#        C3, part 1: "What the camera gives, what the robot needs" | Opening | book: opening_scene.jpg
#        only this one: python3 C3/C3_part1_cup_figures.py scene
if do('scene'):

    def ex(sp):
        b = sp.worldbody
        A = axes_cam()
        x, y, z = EYE - A[:, 2] * 0.03
        bx, by = x - 0.10, y - 0.01
        dk, tl, og = (0.16, 0.20, 0.25, 1), (0.05, 0.54, 0.56, 1), (0.89, 0.34, 0.18, 1)
        g(b, CY, [0.17, 0.05, 0], (bx, by, 0.09), dk)
        g(b, CY, [0.165, 0.022, 0], (bx, by, 0.163), tl)
        [g(b, CY, [0.05, 0.015, 0], (bx, by + sy * 0.165, 0.05), og, quat(rx(pi / 2))) for sy in (-1, 1)]
        g(b, CY, [0.017, (z - 0.12) / 2, 0], (bx, by, (z + 0.18) / 2 - 0.02), (0.62, 0.67, 0.72, 1))
        g(b, BX, [0.035, 0.045, 0.03], (bx + 0.02, by, z - 0.01), og, quat(ry(-PITCH)))
        g(b, BX, [0.045, 0.060, 0.030], (x - 0.03, y, z), dk, quat(ry(-PITCH)))
        g(b, CY, [0.022, 0.012, 0], (x + 0.018, y, z - 0.005), (0.25, 0.70, 0.75, 1), quat(ry(pi / 2 - PITCH)))

    W, H = 1240, 700
    q = R3(W, H, 25, 2, extra=ex)
    m = q.m
    for i in range(m.ngeom):  # take away the wall on our side
        p = m.geom_pos[i]
        if p[1] < -2.5 or p[0] < -1.0:
            m.geom_rgba[i][3] = 0
    q.look(np.array([0.10, -2.55, 1.95]), np.array([2.52, 0.60, 0.60]))
    im = q.rgb((236, 240, 243))
    c = from_arr(im)
    A = axes_cam()
    L_ = 0.80
    cs = [EYE + A[:, 2] * L_ + sx * A[:, 0] * (320 / F_ * L_) + sy * A[:, 1] * (240 / F_ * L_) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    o = q.P(EYE)
    Pt = [q.P(p) for p in cs]
    poly(c, [o, Pt[0], Pt[1]], ACT, 0.10)
    [c.line([o, p], ACT, 3.5, 0.9) for p in Pt]
    c.line(Pt + [Pt[0]], ACT, 3.5, 0.9)
    save('C3_part1_opening_scene.jpg', c)

# FIGURE C3_part1_topic1_scale.png
#        C3, part 1: "A network can guess the depth, but the scale is open"; "From relative depth to metres" | C3.1 Camera model, stereo and depth, Go deeper | book: topic1_scale.png
#        only this one: python3 C3/C3_part1_cup_figures.py scale
if do('scale'):
    c = Cv(1240, 600, PBf)
    ox, oy = 110, 250
    k_ = 1150 / 1.62
    f = lambda z: ox + z * k_
    # one camera, two rooms: everything is twice as large and twice as far
    a = 0.30
    for m, al in ((1, 1), (2, 1)):
        z = 0.55 * m
        h = 0.115 * m * k_
        top = oy + 0.06 * m * k_
        x = f(z)
        c.line([(x - 0.17 * m * k_, top + 6), (x + 0.17 * m * k_, top + 6)], (0.78, 0.47, 0.22), 9 * m)
        for sx in (-0.15, 0.15):
            c.line([(x + sx * m * k_, top + 8), (x + sx * m * k_, top + 0.14 * m * k_)], (0.78, 0.47, 0.22), 6 * m)
        cup2(c, x, top, h, AMB)
        c.text(x, 560, ('small table, near', 'table twice as large, twice as far')[m - 1], 32, INK, True, 'c')
    zz = 1.1 - 0.0445 * 2
    for y in (oy + 0.06 * 2 * k_, oy + (0.06 - 0.115) * 2 * k_):
        c.line([(ox, oy), (f(1.1 - (0.0445 * 2 * 1.15 if y < oy else 0.033 * 2 * 1.15)), y)], ACT, 3, 0.9, [12, 9])
    camera(c, ox, oy, 0.95)
    c.text(40, 60, 'Two rooms, the same picture', 38, INK, True)
    save('C3_part1_topic1_scale.png', c)

# FIGURE C3_part1_topic6_known.png
#        C3, part 1: "A known size is a ruler" | C3.6 Fiducial markers | book: topic6_known.png
M7 = None


def marker(px, i=7, white=0.25):
    AR = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
    m = np.full((int(px * (1 + 2 * white)),) * 2, 245, np.uint8)
    o = int(px * white)
    m[o : o + px, o : o + px] = cv2.resize(cv2.aruco.generateImageMarker(AR, i, 60, borderBits=1), (px, px), interpolation=cv2.INTER_NEAREST)
    return np.dstack([m] * 3)


if do('known'):
    c = Cv(1240, 560)
    k = 600 / 640
    for i, z in enumerate((1.0, 2.0)):
        px = F_ * 0.16 / z
        X0 = i * 640
        c.rrect(X0 + 1, 1, 598, 448, 6, fill=(0.90, 0.92, 0.93), stroke=GRY, lw=3)
        q = marker(int(round(px * k)))
        n = q.shape[0]
        c = paste(c, q, X0 + 300 - n // 2, 225 - n // 2)
        h = px * k / 2
        c.arrow(X0 + 300 - n / 2 - 22, 225, X0 + 300 - n / 2 - 22, 225 - h, ACT, 4, 14)
        c.arrow(X0 + 300 - n / 2 - 22, 225, X0 + 300 - n / 2 - 22, 225 + h, ACT, 4, 14)
        c.text(X0 + 300 - n / 2 - 40, 237, f'{px:.0f} pixels', 36, ACT, True, 'r')
        c.text(X0 + 300, 508, f'554 × 0.16 / {px:.0f} = {554*0.16/round(px):.2f} m', 38, INK, True, 'c')
    J['known'] = [F_ * 0.16 / z for z in (1, 2)]
    print(J['known'])
    save('C3_part1_topic6_known.png', c)

# FIGURE C3_part1_topic6_edges.png
#        C3, part 1: "The longer edge is nearer" | C3.6 Fiducial markers | book: topic6_edges.png
#        only this one: python3 C3/C3_part1_cup_figures.py edges
if do('edges'):
    F2, S_, z, a = 554.26, 0.16, 0.50, math.radians(30)
    c = Cv(1240, 600)
    panel(c, 0, 600, 600, 'Seen from above')
    panel(c, 620, 620, 600, 'In the picture')
    ox, oy = 300, 560
    P = [np.array([sg * S_ / 2 * c_(a), z + sg * S_ / 2 * s_(a)]) for sg in (-1, 1)]  # left edge is nearer
    T_ = lambda p: (ox + p[0] * 760, oy - 46 - p[1] * 760)
    for p, col in zip(P, (ACT, SENSE)):
        c.line([(ox, oy - 46), T_(p)], col, 3, 0.8, [10, 8])
    c.line([T_(P[0]), T_(P[1])], INK, 16)
    c.circ(*T_(P[0]), 15, fill=ACT)
    c.circ(*T_(P[1]), 15, fill=SENSE)
    d = [p[1] for p in P]
    c.text(T_(P[0])[0] - 26, T_(P[0])[1] + 8, f'{d[0]:.2f} m', 34, ACT, True, 'r')
    c.text(T_(P[1])[0] + 24, T_(P[1])[1] + 14, f'{d[1]:.2f} m', 34, SENSE, True)
    c.text(T_((0, 0.5))[0] - 20, T_((0, 0.53))[1] - 6, 'marker', 32, INK, True, 'c')
    c.c.save()
    c.c.translate(ox, oy - 40)
    c.c.rotate(-pi / 2)
    camera(c, 0, 0, 0.7)
    c.c.restore()
    e = [F2 * S_ / q for q in d]
    x = [F2 * p[0] / p[1] for p in P]
    s = 1.75
    cx, cy = 930, 330
    q = marker(600, white=0.0)
    H_ = cv2.getPerspectiveTransform(np.float32([[0, 0], [599, 0], [599, 599], [0, 599]]), np.float32([[cx + x[0] * s, cy - e[0] * s / 2], [cx + x[1] * s, cy - e[1] * s / 2], [cx + x[1] * s, cy + e[1] * s / 2], [cx + x[0] * s, cy + e[0] * s / 2]]))
    A_ = c.arr()
    w_ = cv2.warpPerspective(q, H_, (1240, 600), flags=cv2.INTER_AREA)
    m_ = cv2.warpPerspective(np.full((600, 600), 255, np.uint8), H_, (1240, 600)) > 128
    A_[m_] = w_[m_]
    c = from_arr(A_)
    for i, col, al, dx in ((0, ACT, 'r', -24), (1, SENSE, 'l', 24)):
        X_ = cx + x[i] * s
        c.line([(X_, cy - e[i] * s / 2), (X_, cy + e[i] * s / 2)], col, 10)
        c.text(X_ + dx, cy + 12, f'{e[i]:.0f}', 42, col, True, al)
    c.text(cx, 565, 'height of the edges in pixels', 30, GRY, al='c')
    J['edges'] = dict(near=d[0], far=d[1], left=e[0], right=e[1], width=(x[1] - x[0]), front=F2 * S_ / z, back_angle=math.degrees(math.asin((d[1] - d[0]) / S_)))
    print(J['edges'])
    save('C3_part1_topic6_edges.png', c)

# FIGURE C3_part1_topic6_poses.gif
#        C3, part 1: "Guess, compare, move" | C3.6 Fiducial markers | book: topic6_guess.png
#        only this one: python3 C3/C3_part1_cup_figures.py poses
if do('poses'):
    K = np.array([[F_, 0, CX], [0, F_, CY_], [0, 0, 1]])
    h = 0.08
    O = np.float64([[-h, h, 0], [h, h, 0], [h, -h, 0], [-h, -h, 0]])
    R_ = lambda yaw, pit: rx(math.radians(180 + pit)) @ ry(math.radians(yaw))
    true = (R_(35, 8), np.array([-0.035, 0.005, 0.60]))
    G0 = (R_(8, -14), np.array([0.075, -0.05, 0.95]))

    def pr(Rm, t):
        p = (K @ (Rm @ O.T + t[:, None])).T
        return p[:, :2] / p[:, 2:]

    ob = pr(*true)
    Rm, t = G0
    st = [(Rm, t)]
    for _ in range(9):  # Gauss-Newton with a step of 60 percent, so that one can follow it
        p = pr(Rm, t)
        r_ = (ob - p).ravel()
        Jm = np.zeros((8, 6))
        for j in range(6):
            d = np.zeros(6)
            d[j] = 1e-5
            Jm[:, j] = (pr(cv2.Rodrigues(d[:3])[0] @ Rm, t + d[3:]) - p).ravel() / 1e-5
        d = 0.6 * np.linalg.lstsq(Jm, r_, rcond=None)[0]
        Rm, t = cv2.Rodrigues(d[:3])[0] @ Rm, t + d[3:]
        st.append((Rm, t))
    err = [float(np.linalg.norm(ob - pr(*q), axis=1).mean()) for q in st]
    J['poses'] = dict(err=err, z=[float(q[1][2]) for q in st], true=float(true[1][2]))
    print([round(e, 2) for e in err], [round(q[1][2], 3) for q in st])
    s = 2.55
    X_ = lambda p: (400 + (p[0] - CX + 12) * s, 330 + (p[1] - CY_) * s)
    q7 = marker(600, white=0.0)

    def frame(i, sub=0.0):
        a, b = st[i], st[min(i + 1, len(st) - 1)]
        dR = cv2.Rodrigues(b[0] @ a[0].T)[0] * sub
        Rm, t = cv2.Rodrigues(dR)[0] @ a[0], a[1] + (b[1] - a[1]) * sub
        c = Cv(1240, 640)
        p = pr(Rm, t)
        A_ = c.arr()
        Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [599, 0], [599, 599], [0, 599]]), np.float32([X_(v) for v in ob]))
        w_ = cv2.warpPerspective(q7, Hm, (1240, 640), flags=cv2.INTER_AREA)
        m_ = cv2.warpPerspective(np.full((600, 600), 255, np.uint8), Hm, (1240, 640)) > 128
        A_[m_] = (w_[m_] * 0.45 + 140).astype(np.uint8)
        c = from_arr(A_)
        c.rrect(1, 1, 798, 638, 8, stroke=GRY, lw=3)
        [c.circ(*X_(v), 12, fill=ACT) for v in ob]
        c.line([X_(v) for v in p], SENSE, 6, close=True)
        [c.line([X_(v), X_(u)], INK, 3, 0.8, [7, 7]) for u, v in zip(ob, p)]
        [c.circ(*X_(v), 9, fill=WHITE, stroke=SENSE, w=5) for v in p]
        c.text(24, 50, 'corners in the picture', 34, ACT, True)
        c.text(24, 92, 'marker of our guess, projected', 34, SENSE, True)
        e = float(np.linalg.norm(ob - p, axis=1).mean())
        c.text(830, 50, 'guess', 32, GRY)
        c.text(1220, 56, f'number {i+1}', 40, INK, True, 'r')
        c.text(830, 116, 'distance of the guess', 32, GRY)
        c.text(1220, 166, f'{t[2]:.2f} m', 40, INK, True, 'r')
        c.text(830, 232, 'corners are off by', 32, GRY)
        c.text(1220, 282, f'{e:.1f} pixels', 40, ACT, True, 'r')
        Y_ = lambda v: 590 - v / err[0] * 250
        c.line([(850, 590), (1220, 590)], LINE, 3)
        for j in range(i + 1):
            x = 868 + j * 37
            c.line([(x, 590), (x, min(588, Y_(err[j])))], ACT, 18)
        return c.arr()

    n = len(st)
    fr = [frame(n - 1)] * 20 + [frame(0)] * 14
    for i in range(n - 1):
        e = lambda v: 0.5 - 0.5 * c_(pi * v)
        fr += [frame(i, e(v / 6)) for v in range(1, 6)] + [frame(i + 1)] * 5
    write_gif(fr, GIF + 'C3_part1_topic6_poses.gif', 13, 128, dither='none')

# FIGURE C3_part1_topic5_net.png
#        C3, part 1: "How a network turns numbers into names" | C3.5 Detection and segmentation on a robot | book: topic5_net.png
#        only this one: python3 C3/C3_part1_cup_figures.py net
if do('net'):
    import onnx, onnxruntime as ort

    im = near_npz()['im']
    f = ROOT + '/C3/net/yolox_s.onnx'
    m = onnx.load(f)
    names = [n.output[0] for n in m.graph.node if n.op_type in ('Conv', 'Mul', 'Relu', 'Sigmoid', 'LeakyRelu', 'HardSwish')]
    m2 = onnx.shape_inference.infer_shapes(m)
    sh = {v.name: [d.dim_value for d in v.type.tensor_type.shape.dim] for v in m2.graph.value_info}
    want = {}
    for n in m.graph.node:
        o = n.output[0]
        q = sh.get(o)
        if n.op_type == 'Mul' and q and len(q) == 4 and q[2] in (320, 80, 20):
            want.setdefault(q[2], o)  # first of this size
            if q[2] == 20:
                want[20] = want[20]
    print(want, {k: sh[v] for k, v in want.items()})
    for v in want.values():
        m.graph.output.append(onnx.helper.make_empty_tensor_value_info(v))
    se = ort.InferenceSession(m.SerializeToString(), providers=['CPUExecutionProvider'])
    S = 640
    x = np.full((S, S, 3), 114, np.uint8)
    x[:480] = im
    o = se.run(list(want.values()), {se.get_inputs()[0].name: x[..., ::-1].transpose(2, 0, 1)[None].astype(np.float32)})
    c = Cv(1240, 560)
    c = paste(c, cv2.resize(im, (300, 225), interpolation=cv2.INTER_AREA), 0, 110)
    J['net'] = {}
    for j, (k, a) in enumerate(sorted(zip(want, o), key=lambda t: -t[0])):
        a = a[0][:, : k * 480 // 640]
        q = a.std(axis=(1, 2)).argsort()[::-1][:9]  # nine maps with the largest differences
        T_ = 92
        X0 = 370 + j * 300
        for i, ch in enumerate(q[:6]):
            v = a[ch]
            v = (v - np.percentile(v, 2)) / (np.percentile(v, 98) - np.percentile(v, 2) + 1e-6)
            v = (255 * np.clip(v, 0, 1)).astype(np.uint8)
            t = cv2.applyColorMap(v, cv2.COLORMAP_VIRIDIS)[..., ::-1]
            c = paste(c, cv2.resize(t, (124, 93), interpolation=cv2.INTER_NEAREST), X0 + (i % 2) * 130, 60 + (i // 2) * 110)
        J['net'][str(k)] = [int(a.shape[0]), k]
        c.text(X0 + 127, 425, f'{a.shape[0]} maps', 34, THINK, True, 'c')
        c.text(X0 + 127, 465, f'{k} × {k*480//640} points each', 30, GRY, al='c')
        c.arrow(X0 - 52, 220, X0 - 12, 220, INK, 5, 18)
        c.text(X0 + 127, 36, ('first layers', 'in the middle', 'last layers')[j], 34, INK, True, 'c')
    c.text(150, 36, 'the picture', 34, INK, True, 'c')
    c.text(150, 425, '640 × 480 pixels', 30, GRY, al='c')
    c.text(810, 530, 'many points, simple patterns   →   few points, rich patterns', 34, INK, True, 'c')
    save('C3_part1_topic5_net.png', c)

# FIGURE C3_part1_topic5_cup_box.jpg
#        C3, part 1: "What a detector gives you"; "There is a cup, 74 cm away" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_cup_figures.py box
# FIGURE C3_part1_topic5_missed.jpg
#        C3, part 1: "Not found does not mean not there" | C3.5 Detection and segmentation on a robot | book: topic5_missed.jpg
#        only this one: python3 C3/C3_part1_cup_figures.py box
# FIGURE C3_part1_topic5_cup_depth.png
#        C3, part 1: "From a box to a place" | C3.5 Detection and segmentation on a robot | book: topic5_cup_depth.png
#        only this one: python3 C3/C3_part1_cup_figures.py box
if do('box'):
    from C3_part1_yolox_detector import *

    Q = near_npz()
    im = Q['im']
    D = Yolox('s')(im, 0.3)
    print(D)
    J['box'] = [(a, round(p, 3), [round(v) for v in b]) for a, p, b in D]
    n, p, b = D[0]
    k = 2
    big = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    c = from_arr(big)
    c.rrect(b[0] * k, b[1] * k, (b[2] - b[0]) * k, (b[3] - b[1]) * k, 4, stroke=ACT, lw=8)
    c.rrect(b[0] * k - 4, b[1] * k - 60, 230, 58, 6, fill=ACT)
    c.text(b[0] * k + 12, b[1] * k - 18, f'cup   {p*100:.0f}%', 42, WHITE, True)
    save('C3_part1_topic5_cup_box.jpg', c)
    # the same picture: what the detector reports (threshold 0.3) and what it does not report
    c = from_arr((big * 0.75 + 55).clip(0, 255).astype(np.uint8))
    for (n_, p_, b_), col in zip(D, (ACT, THINK)):
        b_ = [max(b_[0] * k, 6), b_[1] * k, min(b_[2] * k, 1274), min(b_[3] * k, 954)]
        c.rrect(b_[0], b_[1], b_[2] - b_[0], b_[3] - b_[1], 4, stroke=col, lw=8)
        t = f'{n_}   {p_*100:.0f}%'
        w_ = c.text(-999, -999, t, 42, WHITE, True)
        y_ = b_[1] - 58
        c.rrect(b_[0] - 4, y_, w_ + 30, 56, 6, fill=col)
        c.text(b_[0] + 12, y_ + 41, t, 42, WHITE, True)
    for x_, y_, w_, h_, t, tx in ((846, 226, 168, 372, 'plant?', 1030), (8, 852, 660, 104, 'chair?', 690), (306, 6, 512, 100, 'painting?', 836)):
        c.line([(x_, y_), (x_ + w_, y_), (x_ + w_, y_ + h_), (x_, y_ + h_), (x_, y_)], INK, 6, 1, [16, 14])
        w2 = c.text(-999, -999, t, 44, INK, True)
        c.rrect(tx - 10, y_ + h_ / 2 - 34, w2 + 20, 60, 6, fill=WHITE, a=0.85)
        c.text(tx, y_ + h_ / 2 + 12, t, 44, INK, True)
    save('C3_part1_topic5_missed.jpg', c)
    # how far is it: depth picture inside the box, with the noise and the resolution of a depth camera
    r = np.random.default_rng(3)
    z = Q['z'] + r.normal(size=Q['z'].shape) * 0.002 * Q['z'] ** 2
    x0, y0, x1, y1 = [int(round(v)) for v in b]
    zb, cb = z[y0:y1, x0:x1], Q['cup'][y0:y1, x0:x1]
    h, w = zb.shape
    mid = zb[h // 4 : h - h // 4, w // 4 : w - w // 4]
    J['cup_depth'] = dict(share=float(cb.mean()), mean=float(zb.mean()), median=float(np.median(zb)), middle=float(np.median(mid)), cup=float(np.median(zb[cb])), box=[x0, y0, x1, y1])
    cu, cv_ = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    zz = float(np.median(mid)) + 0.04  # from the front to the middle: the radius is 4.7 cm half way up, the median of the round front lies a little behind its nearest point
    J['cup_place'] = dict(u=cu, v=cv_, x=(cu - CX) * zz / F_, y=(cv_ - CY_) * zz / F_, z=zz, size=F_ * HC / (b[3] - b[1]), h=b[3] - b[1])
    print(J['cup_depth'], J['cup_place'])
    c = Cv(1240, 580)
    cr = cv2.resize(im[y0 - 22 : y1 + 22, x0 - 22 : x1 + 22], None, fx=3.4, fy=3.4, interpolation=cv2.INTER_CUBIC)
    c = paste(c, cr, 0, 20)
    c.rrect(22 * 3.4, 20 + 22 * 3.4, w * 3.4, h * 3.4, 4, stroke=ACT, lw=7)
    c.rrect(22 * 3.4 + w * 3.4 / 4, 20 + 22 * 3.4 + h * 3.4 / 4, w * 3.4 / 2, h * 3.4 / 2, 4, stroke=INK, lw=5)
    X0, X1, Y0 = 590, 1220, 470
    zl, zh = 0.6, 3.6
    hi = np.histogram(zb[cb], 60, (zl, zh))[0], np.histogram(zb[~cb], 60, (zl, zh))[0]
    mx = float((hi[0] + hi[1]).max())
    X_ = lambda v: X0 + (v - zl) / (zh - zl) * (X1 - X0)
    bw = (X1 - X0) / 60
    for i in range(60):
        y = Y0
        for q, col in zip(hi, (AMB, GRY)):
            hh = q[i] / mx * 380
            if hh > 0.5:
                c.rrect(X0 + i * bw + 1, y - hh, bw - 2, hh, 1, fill=col)
            y -= hh
    c.line([(X0, Y0), (X1, Y0)], INK, 3)
    [c.text(X_(v), Y0 + 40, f'{v} m', 32, GRY, al='c') for v in (1, 2, 3)]
    c.text(X0, 40, 'distances of all pixels in the box', 33, INK, True)
    c.text(X_(0.86), 190, 'cup', 36, YE, True)
    c.text(X_(1.36), 435, 'table', 32, GRY, True, 'c')
    c.text(X_(2.75), 300, 'plant and wall', 32, GRY, True, 'c')
    m_ = J['cup_depth']['mean']
    c.line([(X_(m_), Y0), (X_(m_), 245)], ACT, 5, 1, [12, 9])
    c.text(X_(m_) + 12, 250, f'average {m_:.2f} m', 34, ACT, True)
    c.text(X0, 560, f'middle of the box (black frame): {J["cup_depth"]["middle"]:.2f} m', 34, INK, True)
    save('C3_part1_topic5_cup_depth.png', c)

# FIGURE C3_part1_topic5_waffle.png
#        C3, part 1: "Found, missed, made up" | C3.5 Detection and segmentation on a robot | book: topic5_found.png
#        only this one: python3 C3/C3_part1_cup_figures.py waffle
if do('waffle'):
    c = Cv(1240, 410)
    n = 150
    tp, fp = json.load(open(ROOT + '/C3/C3_part1_object_detection.json'))['size']['s']['at']['0.3']  # the test: threshold 0.3, IoU from 0.5
    c.text(0, 40, '150 real objects in 40 pictures', 36, INK, True)
    for i in range(n):
        x, y = 22 + (i % 25) * 37, 84 + (i // 25) * 42
        if i < tp:
            c.circ(x, y, 14, fill=GRN)
        else:
            c.circ(x, y, 12.5, stroke=GRY, w=3)
    c.text(0, 385, f'{tp} found', 38, GRN, True)
    c.text(250, 385, f'{n-tp} missed', 38, GRY, True)
    c.text(980, 40, 'made up', 36, ACT, True)
    for i in range(fp):
        c.circ(1000 + i % 6 * 37, 84 + i // 6 * 42, 14, fill=ACT)
    c.text(980, 190, f'{fp} boxes', 38, ACT, True)
    save('C3_part1_topic5_waffle.png', c)

json.dump(J, open(JP, 'w'), indent=1, default=float)
