"""New drawings and animations of D3, part 1 (December 2026). The older ones are in D3_part1_animations_2d.py and
D3_part1_title_picture_and_animations_3d.py.

    .venv/bin/python D3/D3_part1_figures_2d.py              all
    .venv/bin/python D3/D3_part1_figures_2d.py loop rates   only these

tokens point loop drift ruler arrow six hand opener4 rates zero frames field symmetry"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start
from canvas2d import *

do = do_(sys.argv[1:])
KITCHEN = AS + 'D3_part1_slide09_topic1_kitchen.png'
P1 = 'D3_part1_'


def card(W, H):
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    return c


def save(c, name):
    a = c.arr() if hasattr(c, 'arr') else c
    cv2.imwrite(AS + P1 + name + '.png', a[..., ::-1])
    print(name, a.shape)


def gif(fr, name, fps, colours=64, **k):
    f = GIF + P1 + name + '.gif'
    write_gif(fr, f, fps, colours, dither='none', **k)
    print(name, len(fr), 'pictures', f'{(len(fr) + k.get("hold_last", 0)) / fps:.1f} s', f'{os.path.getsize(f) / 1e6:.2f} MB')


def chip(c, x, y, t, col, sz=38, h=62, w=None):
    w = w or c.text(0, -99, t, sz, INK, True) + 30
    c.rrect(x, y, w, h, 12, fill=col)
    c.text(x + w / 2, y + h / 2 + sz * 0.32, t, sz, WHITE, True, 'c')
    return w


# FIGURE D3_part1_topic1_tokens.png
if do('tokens'):
    W, H = 1240, 700
    c = card(W, H)
    c.text(28, 48, 'The sentence, cut into tokens', 34, INK, True)
    L = [('put', 12), ('the', 1), ('lemon', 417), ('into', 58), ('the', 1), ('blue', 203), ('bowl', 388)]
    x = 28
    for w, n in L:
        d = max(chip(c, x, 74, w, THINK, w=max(120, c.text(0, -99, w, 38, INK, True) + 34)), 0)
        c.text(x + d / 2, 180, str(n), 38, INK, True, 'c')
        x += d + 26
    c.text(28, 262, 'The list of all tokens', 34, INK, True)
    rows = [
        [('1', 'the'), ('12', 'put'), ('58', 'into'), ('203', 'blue'), ('388', 'bowl'), ('417', 'lemon')],
        [('1,000', 'move 0'), ('1,118', 'move 118'), ('1,128', 'move 128'), ('1,178', 'move 178'), ('1,255', 'move 255')],
    ]
    for j, (r, col, lab) in enumerate(zip(rows, (THINK, ACT), ('entries 0 to 999: pieces of words', 'entries 1,000 to 1,255: movements'))):
        y = 296 + j * 200
        c.text(28, y + 34, lab, 31, col, True)
        w = (1184 - (len(r) - 1) * 12) / len(r)
        for i, (n, t) in enumerate(r):
            x = 28 + i * (w + 12)
            c.rrect(x, y + 52, w, 104, 10, fill=WHITE, stroke=col, lw=3)
            c.text(x + w / 2, y + 92, n, 31, GRY, False, 'c')
            c.text(x + w / 2, y + 136, t, 36, col, True, 'c')
    save(c, 'topic1_tokens')

# FIGURE D3_part1_topic1_point.png
if do('point'):
    K = cv2.imread(KITCHEN)[..., ::-1]
    assert K.shape[0] == 896
    W, H = 1240, 700
    a = card(W, H).arr()
    s = 660 / 896
    a[20:680, 20:680] = cv2.resize(K, (660, 660), interpolation=cv2.INTER_AREA)
    Q = [('lemon', (516, 466), (516, 467), '1 pixel', 40), ('bowl', (162, 470), (169, 482), '14 pixels', 40)]
    for j, (n, g, t, d, r) in enumerate(Q):
        z = cv2.resize(K[t[1] - r : t[1] + r, t[0] - r : t[0] + r], (260, 260), interpolation=cv2.INTER_NEAREST)
        y = 40 + j * 330
        a[y : y + 260, 720:980] = z
    c = from_arr(a)
    for j, (n, g, t, d, r) in enumerate(Q):
        y = 40 + j * 330
        c.rrect(720, y, 260, 260, 4, stroke=INK, lw=4)
        c.rrect(20 + (t[0] - r) * s, 20 + (t[1] - r) * s, 2 * r * s, 2 * r * s, 4, stroke=INK, lw=4)
        f = lambda p: (720 + (p[0] - t[0] + r + 0.5) * 260 / (2 * r), y + (p[1] - t[1] + r + 0.5) * 260 / (2 * r))
        c.circ(*f(t), 16, stroke=SENSE, w=7)
        x0, y0 = f(g)
        for q in ((-1, -1), (-1, 1)):
            c.line([(x0 - 15 * q[0], y0 - 15 * q[1]), (x0 + 15 * q[0], y0 + 15 * q[1])], ACT, 7)
        c.text(1000, y + 44, n, 38, INK, True)
        c.text(1000, y + 100, d, 46, ACT, True)
        c.text(1000, y + 138, 'beside the', 30, GRY)
        c.text(1000, y + 172, 'true centre', 30, GRY)
        c.text(1000, y + 220, '× answer', 30, ACT, True)
        c.text(1000, y + 256, 'o truth', 30, SENSE, True)
    save(c, 'topic1_point')

# FIGURE D3_part1_topic1_loop.gif
if do('loop'):
    W, H = 1240, 700
    K = cv2.resize(cv2.imread(KITCHEN)[..., ::-1], (150, 150), interpolation=cv2.INTER_AREA)
    A_ = cv2.imread(AS + 'D3_part1_slide28_topic3_rb_so.png', cv2.IMREAD_UNCHANGED)
    B = [  # title, two lines, colour, x, y
        ('Camera picture', 'and the sentence', '', SENSE, 20, 70),
        ('Network', 'four answers', 'per second', THINK, 440, 70),
        ('Seven numbers', '118 178 124 128', '131 139 198', THINK, 860, 70),
        ('New place for the hand', 'old place and 20 mm', 'to the left', ACT, 860, 420),
        ('Joint angles', 'five of them, from', 'inverse kinematics', ACT, 440, 420),
        ('Motors', 'a controller for', 'each joint', ACT, 20, 420),
    ]
    bw, bh = 360, 230
    ctr = [(b[4] + bw / 2, b[5] + bh / 2) for b in B]
    links = [((380, 185), (440, 185)), ((800, 185), (860, 185)), ((1040, 300), (1040, 420)), ((860, 535), (800, 535)), ((440, 535), (380, 535)), ((200, 420), (200, 300))]
    fr = []
    N = 12
    for i in range(6):
        for k in range(N):
            c = card(W, H)
            c.text(24, 46, 'From a picture to a movement, and round again', 34, INK, True)
            for j, (p, q) in enumerate(links):
                c.arrow(*p, *q, INK if j == i and k >= N - 4 else GRY, 7 if j == i and k >= N - 4 else 4, 22)
            for j, (t, l1, l2, col, x, y) in enumerate(B):
                on = j == i
                c.rrect(x, y, bw, bh, 16, fill=col if on else WHITE, stroke=col, lw=4)
                fg = WHITE if on else INK
                c.text(x + 20, y + 44, t, 33, WHITE if on else col, True)
                tx = x + (190 if j == 0 else 20)
                if j == 0:
                    c.text(tx, y + 100, 'and the', 30, fg)
                    c.text(tx, y + 136, 'sentence', 30, fg)
                else:
                    c.text(tx, y + 100, l1, 31, fg, j == 2)
                    c.text(tx, y + 138, l2, 31, fg, j == 2)
                c.text(x + bw - 20, y + bh - 16, str(j + 1), 40, WHITE if on else GRY, True, 'r')
            a = c.arr()
            a[128:278, 40:190] = K
            fr.append(a)
    gif(fr, 'topic1_loop', 8, 128)

# FIGURE D3_part1_topic2_ruler.png
if do('ruler'):
    W, H = 1240, 470
    c = card(W, H)
    c.text(28, 48, 'Allowed: −8 to +8 mm per movement, cut into 16 bins', 34, INK, True)
    X = lambda v: 620 + v * 72
    for k in range(16):
        on = k == 10
        c.rrect(X(-8 + k) + 2, 200, 68, 84, 6, fill=ACT if on else WHITE, stroke=ACT if on else LINE, lw=3)
        c.text(X(-7.5 + k), 254, str(k), 34, WHITE if on else GRY, True, 'c')
    for v in (-8, -4, 0, 4, 8):
        c.line([(X(v), 296), (X(v), 312)], INK, 3)
        c.text(X(v), 346, mi(v) + (' mm' if v == 8 else ''), 31, INK, False, 'c' if v < 8 else 'r')
    x = X(2.3)
    c.arrow(x, 120, x, 194, SENSE, 7, 24)
    c.text(x - 16, 126, 'the movement: 2.3 mm', 34, SENSE, True, 'r')
    c.arrow(X(2.5), 372, X(2.5), 292, ACT, 7, 24)
    c.text(X(2.5), 412, 'written: 10', 34, ACT, True, 'c')
    c.text(X(2.5), 450, 'read back: 2.5 mm, the middle of the bin', 31, INK, False, 'c')
    save(c, 'topic2_ruler')

# FIGURE D3_part1_topic2_drift.png
if do('drift'):
    W, H = 1240, 640
    c = Cv(W, H)
    r = np.random.default_rng(3)
    e = r.normal(size=(20, 100))
    for x0, t, sub, y, col in ((0, 'Written as changes', 'the errors add up', np.cumsum(e, 1), ACT), (630, 'Written as places', 'the errors stay small', e, SENSE)):
        panel(c, x0, 610, H, t, sub)
        X = lambda i: x0 + 90 + i * 4.8
        Y = lambda v: 355 - v * 8.2
        for v in (-20, 0, 20):
            c.line([(X(0), Y(v)), (X(100), Y(v))], LINE if v else GRY, 3)
            c.text(X(0) - 12, Y(v) + 10, mi(v), 30, GRY, False, 'r')
        for q in y:
            c.line([(X(0), Y(0))] + [(X(i + 1), Y(v)) for i, v in enumerate(q)], col, 3, 0.65)
        c.text(X(0), 572, '0', 30, GRY, False, 'c')
        c.text(X(100), 572, '100 movements', 30, GRY, False, 'r')
        c.text(X(0) + 6, 124, 'error in mm', 30, GRY)
        c.text(X(0), 618, 'every line: one try, each number wrong by about 1 mm', 26, GRY) if 0 else None
    save(c, 'topic2_drift')

# FIGURE D3_part1_topic2_arrow.gif
if do('arrow'):
    W, H = 1240, 640
    M = 24
    r = np.random.default_rng(11)
    t = np.linspace(0, 1, M)
    y1 = 0.72 * np.sin(pi * t)
    y0 = np.clip(r.normal(size=M) * 0.62, -1.1, 1.1)
    f = lambda i, y: (120 + i * 43.5, 372 - y * 185)
    fr = []
    N = 44
    for k in range(N):
        u = 0.5 - 0.5 * math.cos(2 * pi * k / N + 1.1)
        x = u * y1 + (1 - u) * y0
        c = card(W, H)
        c.text(28, 48, 'How one training example is made', 34, INK, True)
        c.line([f(i, v) for i, v in enumerate(y0)], GRY, 4, 0.8)
        c.line([f(i, v) for i, v in enumerate(y1)], SENSE, 7)
        for i in range(0, M, 1):
            a, b = f(i, x[i]), f(i, x[i] + 0.4 * (y1[i] - y0[i]))
            if abs(a[1] - b[1]) > 26:
                c.arrow(*a, *b, ACT, 4, 16)
        c.line([f(i, v) for i, v in enumerate(x)], THINK, 6)
        [c.circ(*f(i, v), 7, fill=THINK) for i, v in enumerate(x)]
        c.text(28, 100, 'noise', 32, GRY, True)
        c.text(150, 100, 'demonstration', 32, SENSE, True)
        c.text(395, 100, f'mixture: {round(100 * u):d}% demonstration', 32, THINK, True)
        c.text(1212, 100, 'the right answer: arrows', 32, ACT, True, 'r')
        c.text(28, 616, 'The network sees the violet line. It has to guess the arrows from noise to demonstration.', 32, INK, True)
        fr.append(c.arr())
    gif(fr, 'topic2_arrow', 11, 64)

# FIGURE D3_part1_topic3_six.png
if do('six'):
    from D3_shared_toy_vla import Body, scene, COL

    names = ['red', 'blue', 'green', 'yellow', 'violet', 'white']
    W, H = 1240, 832
    c = card(W, H)
    pics = []
    say = ('red', 'blue', 'yellow', 'green', 'white', 'violet')
    for i in range(6):
        r = np.random.default_rng(40 + i)
        while True:
            X, w, Y, P = scene(r, 1, Body(i), nobj=(4, 5))
            if names[w[0]] == say[i] and abs(P[0][1]) < 0.36:
                pics.append((X[0], names[w[0]], Y[0], P[0]))
                break
    a = c.arr()
    for i, (x, w, y, p) in enumerate(pics):
        px, py = 20 + (i % 3) * 407, 52 + (i // 3) * 400
        a[py : py + 288, px : px + 384] = cv2.resize(x, (384, 288), interpolation=cv2.INTER_NEAREST)
    c = from_arr(a)
    for i, (x, w, y, p) in enumerate(pics):
        px, py = 20 + (i % 3) * 407, 52 + (i // 3) * 400
        c.text(px, py - 14, f'robot {i + 1}' if i < 5 else 'robot 6: the new one', 32, INK if i < 5 else ACT, True)
        b = Body(i)
        q = b.Rc @ (p + b.shift)  # table -> picture, the inverse of the line in scene()
        u, v = (q[0] * 16 + 15.5 + 0.5) * 12, (q[1] * 16 + 11.5 + 0.5) * 12
        c.circ(px + u, py + v, 34, stroke=INK, w=6)
        c.text(px, py + 322, f'“{w}”', 32, THINK, True)
        c.text(px + 384, py + 322, f'hand to {mi(round(y[0] * 30))}, {mi(round(y[1] * 30))} cm', 30, ACT, True, 'r')
    save(c, 'topic3_six')


# FIGURE D3_part1_topic3_hand.gif
if do('hand'):
    W, H = 1240, 740
    SK = (0.87, 0.68, 0.55)
    LEM = (0.98, 0.80, 0.12)
    BOWL = (0.13, 0.40, 0.80)
    fr = []
    way = lambda u: (210 + 800 * u, -112 * math.sin(pi * u) - 88 * u)

    def bowl(c, x, y):
        k = c.c
        k.new_sub_path()
        k.arc(x, y - 72, 78, 0.12, pi - 0.12)
        k.close_path()
        c.col(BOWL)
        k.fill()
        c.rrect(x - 30, y - 6, 60, 8, 3, fill=BOWL)

    def hand(c, grip):
        """a hand from the side, fingers down; grip 0 open .. 1 closed around the thing. The thing is at (0, 0)"""
        c.rrect(-52, -200, 104, 92, 34, fill=SK)
        c.rrect(-30, -262, 60, 100, 20, fill=SK)
        for o in (-36, -13, 11, 34):
            s = 1 - 0.42 * grip
            c.line([(o, -118), (o * 1.25 * s + 12, -60), (o * s * 0.9 + 6 * grip, -14)], SK, 21)
            c.line([(o + 11, -114), (o * 1.25 * s + 23, -62)], (0.74, 0.54, 0.42), 2, 0.7)
        c.line([(-50, -150), (-84 + 26 * grip, -82), (-62 + 30 * grip, -24)], SK, 24)

    def gripper(c, grip):
        c.rrect(-26, -262, 52, 100, 8, fill=GRY)
        c.rrect(-66, -170, 132, 46, 10, fill=INK)
        d = 60 - 18 * grip
        for sgn in (-1, 1):
            c.rrect(sgn * d - 9, -126, 18, 134, 5, fill=ACT)

    N = 72
    for k in range(N):
        t = k / N
        g = max(0, min(1, ease((t - 0.08) / 0.10) - ease((t - 0.68) / 0.07)))
        u = ease((t - 0.20) / 0.42)
        drop = ease((t - 0.68) / 0.07)
        back = ease((t - 0.80) / 0.18)
        c = card(W, H)
        for lane, (name, col, fn) in enumerate((('A film of a person', THINK, hand), ('The robot', ACT, gripper))):
            y0 = 345 + lane * 360
            c.line([(120, y0 + 2), (1160, y0 + 2)], GRY, 5)
            c.text(28, y0 - 292, name, 34, INK, True)
            c.line([(way(q)[0], y0 - 30 + way(q)[1]) for q in np.linspace(0, 1, 40)], col, 5, 0.9, dash=[4, 16])
            x, y = way(u) if back <= 0 else way(1 - back)
            lx, ly = way(u)
            c.c.save()
            c.c.rectangle(0, y0 - 335 if lane else 0, W, H)  # the second arm must not cover the first table
            c.c.clip()
            c.c.translate(x, y0 - 30 + y - (60 * math.sin(pi * back) if back > 0 else 0))
            c.c.scale(0.8, 0.8)
            fn(c, g)
            c.c.restore()
            c.circ(lx, y0 - 30 + ly + 58 * drop, 27, fill=LEM)
            bowl(c, 1010, y0)
        fr.append(c.arr())
    j = 30
    gif(fr[j:] + fr[:j], 'topic3_hand', 10, 64)

# FIGURE D3_part1_topic4_opener.gif
if do('opener4'):
    S = 800
    T_, O_, V_, A_, G_, GR = (0.27, 0.78, 0.80), (0.96, 0.45, 0.28), (0.66, 0.61, 0.96), (0.95, 0.66, 0.23), (0.40, 0.76, 0.50), (0.55, 0.63, 0.70)
    Q = [('Does it fit?', T_), ('My body?', V_), ('Fast enough?', O_), ('Am I allowed?', A_), ('What was tested?', G_), ('Who helps?', T_)]
    fr = []
    n = 9
    for i in range(6):
        for k in range(n):
            c = Cv(S, S, DK)
            for j, (t, col) in enumerate(Q):
                an = -pi / 2 + j * pi / 3
                x, y = 400 + 250 * math.cos(an), 400 + 285 * math.sin(an)
                on = j == i
                c.line([(400, 400), (x, y)], col, 7 if on else 3, 1 if on else 0.35)
                if on:
                    u = (k + 1) / n
                    c.circ(400 + (x - 400) * u, 400 + (y - 400) * u, 13, fill=WHITE)
                w = c.text(0, -99, t, 40, INK, True) + 40
                xx = min(max(x - w / 2, 14), S - 14 - w)
                c.rrect(xx, y - 38, w, 76, 16, fill=col if on else DK, stroke=col, lw=4)
                c.text(xx + w / 2, y + 13, t, 40, DK if on else col, True, 'c')
            c.rrect(290, 320, 220, 160, 28, fill=(0.94, 0.96, 0.97))
            c.text(400, 392, 'any', 46, INK, True, 'c')
            c.text(400, 442, 'model', 46, INK, True, 'c')
            fr.append(c.arr())
    gif(fr, 'topic4_opener', 6, 48)

# FIGURE D3_part1_topic4_rates.png
if do('rates'):
    W, H = 1240, 640
    c = card(W, H)
    c.text(28, 50, 'One second of work', 34, INK, True)
    c.text(400, 50, 'looks', 32, SENSE, True)
    c.text(520, 50, 'movements', 32, ACT, True)
    X = lambda t: 400 + t * 800
    for i, (n, sub, looks, moves) in enumerate((('6 looks', '6 movements', 6, 6), ('2 looks', '50 movements', 2, 50), ('10 looks', '120 movements', 10, 120))):
        y = 160 + i * 160
        c.text(28, y, n, 40, SENSE, True)
        c.text(28, y + 46, sub, 36, ACT, True)
        c.line([(X(0), y + 14), (X(1), y + 14)], LINE, 4)
        for k in range(looks):
            c.circ(X(k / looks) + 10, y - 22, 14, fill=SENSE)
        for k in range(moves):
            x = X(k / moves)
            w = max(3, min(800 / moves - 3, 14))
            c.rrect(x + 2, y + 24, w, 44, min(3, w / 2 - 0.1), fill=ACT)
    c.text(X(0), 616, '0 s', 30, GRY)
    c.text(X(1), 616, '1 s', 30, GRY, False, 'r')
    save(c, 'topic4_rates')

# FIGURE D3_part1_end_zero.png
if do('zero'):
    W, H = 1240, 640
    c = card(W, H)
    c.text(28, 50, 'The arm wants to stand still. Which bin can it write?', 34, INK, True)
    X = lambda v: 620 + v * 172
    for j, (n, col) in enumerate(((15, SENSE), (16, ACT))):
        y = 100 + j * 270
        w = 12 / n
        c.text(28, y + 40, f'{n} bins', 38, col, True)
        for k in range(n):
            a, b = -6 + k * w, -6 + (k + 1) * w
            if a < -3.4 or b > 3.4:
                continue
            m = (a + b) / 2
            hit = (n == 15 and abs(m) < 1e-9) or (n == 16 and abs(m - 0.375) < 1e-9)
            x0, x1 = max(X(a), 40), min(X(b), 1200)
            c.rrect(x0 + 3, y + 60, x1 - x0 - 6, 74, 6, fill=col if hit else WHITE, stroke=col if hit else LINE, lw=3)
            if 60 < X(m) < 1180:
                c.text(X(m), y + 107, (mi(round(m, 1 if n == 15 else 3)) if abs(m) > 1e-9 else '0').replace('-', '−'), 31, WHITE if hit else GRY, True, 'c')
        c.line([(X(0), y + 26), (X(0), y + 56)], INK, 6)
        if n == 15:
            c.text(28, y + 190, 'The middle bin says 0. The arm stands still.', 33, INK, True)
        else:
            c.text(28, y + 190, 'No bin says 0. The smallest value is 0.375 mm, 50 times per second:', 33, INK, True)
            c.text(28, y + 234, 'the arm creeps 19 mm on this axis in one second.', 33, ACT, True)
    c.text(X(0) + 14, 146, 'zero', 30, INK, True)
    c.text(X(0) + 14, 416, 'zero', 30, INK, True)
    save(c, 'end_zero')

# FIGURE D3_part1_G2_frames.png
if do('frames'):
    W, H = 1240, 640
    c = Cv(W, H)
    lab = (('frame of the robot', 'forward is away from the base', 0.0), ('frame of the hand', 'forward is where the fingers point', math.radians(50)), ('frame of the camera', 'forward is up in the picture', math.radians(-44)))
    for i, (t, sub, an) in enumerate(lab):
        x0 = i * 416
        c.rrect(x0 + 1, 1, 406, H - 2, 18, fill=LT)
        c.text(x0 + 20, 48, t, 34, INK, True)
        c.text(x0 + 20, 88, sub, 27, GRY)
        bx, by = x0 + 204, 560
        c.rrect(bx - 50, by - 24, 100, 60, 12, fill=INK)
        c.circ(bx, by, 16, fill=GRY)
        hx, hy = x0 + 204, 350
        c.line([(bx, by), (bx + 74, 460), (hx, hy)], GRY, 18, 0.7)
        d = (math.sin(math.radians(50)), -math.cos(math.radians(50)))
        p = (d[1], -d[0])
        for sg in (-1, 1):
            a = (hx + sg * p[0] * 26, hy + sg * p[1] * 26)
            c.line([a, (a[0] + d[0] * 46, a[1] + d[1] * 46)], ACT, 13)
        c.line([(hx - p[0] * 32, hy - p[1] * 32), (hx + p[0] * 32, hy + p[1] * 32)], INK, 16)
        cx, cy = x0 + 344, 494
        if i == 2:
            c.rrect(cx - 26, cy - 20, 52, 40, 8, fill=SENSE)
            c.circ(cx - 26, cy - 20, 13, fill=SENSE)
        v = (math.sin(an), -math.cos(an))
        c.arrow(hx, hy, hx + v[0] * 150, hy + v[1] * 150, (SENSE, ACT, THINK)[i], 11, 34)
    save(c, 'G2_frames')

# FIGURE D3_part1_G4_field.png
if do('field'):
    W, H = 1240, 680
    c = card(W, H)
    Y1 = np.array([0.62, -0.62])

    def vel(x, t):
        s2 = (1 - t) ** 2
        w = np.exp(-((x - t * Y1) ** 2) / (2 * s2) + ((x - t * Y1) ** 2).min() / (2 * s2))
        w /= w.sum()
        return ((w * Y1).sum() - x) / (1 - t)

    X = lambda t: 110 + t * 1010
    Z = lambda v: 360 - v * 118
    for t in np.linspace(0.02, 0.92, 15):
        for x in np.linspace(-1.9, 1.9, 13):
            v = vel(x, t)
            dx, dy = 1010 * 0.045, -v * 118 * 0.045
            n = math.hypot(dx, dy)
            k = 34 / n
            c.arrow(X(t), Z(x), X(t) + dx * k, Z(x) + dy * k, GRY, 2.5, 9)
    for x0 in np.linspace(-1.8, 1.8, 14):
        x = x0
        P = [(X(0), Z(x))]
        for k in range(200):
            x = x + vel(x, k / 200) / 200
            P.append((X((k + 1) / 200), Z(x)))
        c.line(P, SENSE if x > 0 else ACT, 5)
    c.text(28, 48, 'Exact arrows for one number with two good answers, +0.62 and −0.62', 33, INK, True)
    c.text(X(0), 622, 't = 0: noise', 31, INK, True, 'c')
    c.text(X(1), 622, 't = 1: answers', 31, INK, True, 'c')
    c.text(X(0.5), 658, 'close to the middle the way is decided late', 30, GRY, False, 'c')
    save(c, 'G4_field')

# FIGURE D3_part1_G8_symmetry.png
if do('symmetry'):
    W, H = 1240, 560
    c = Cv(W, H)
    for i, (t, an) in enumerate((('One scene', 0), ('The table turned by 90°', pi / 2))):
        x0 = i * 625
        c.rrect(x0 + 1, 1, 613, H - 2, 18, fill=LT)
        c.text(x0 + 24, 48, t, 34, INK, True)
        cx, cy = x0 + 307, 310
        R = lambda p: (cx + p[0] * math.cos(an) - p[1] * math.sin(an), cy + p[0] * math.sin(an) + p[1] * math.cos(an))
        o, g = np.array((-30, 40.0)), np.array((140, -110.0))
        d = (g - o) / np.linalg.norm(g - o)
        h = o - d * 90
        q = np.array((-d[1], d[0]))
        c.line([R(o + 36 * (s1 * d + s2 * q)) for s1, s2 in ((1, 1), (1, -1), (-1, -1), (-1, 1))], INK, 3, close=True, fill=AMB)
        c.circ(*R(g), 40, stroke=SENSE, w=8)
        c.circ(*R(h), 20, fill=ACT)
        a, b = R(o + d * 50), R(g - d * 48)
        c.arrow(*a, *b, GRY, 4, 18)
        gx = R(g)
        c.text(gx[0], gx[1] - 54 if i == 0 else gx[1] + 80, 'goal', 32, SENSE, True, 'c')
        hx = R(h)
        c.text(hx[0], hx[1] + 56 if i == 0 else hx[1] - 34, 'hand goes here', 32, ACT, True, 'c')
        ox = R(o)
    save(c, 'G8_symmetry')
