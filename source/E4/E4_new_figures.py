"""New pictures of the rework of deck and chapter E4 (December 2026).

    DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib .venv/bin/python E4/E4_new_figures.py            all
    ... E4/E4_new_figures.py stop usb                                                            only these

All numbers in the pictures are calculated in E4/E4_numbers.py. The other pictures: E4_animations_2d_and_recording.py,
E4_title_picture_and_opener_animations.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *

do = do_(sys.argv[1:])
PLT = (0.86, 0.89, 0.91)
MID = (0.62, 0.68, 0.72)
PALE_A = (0.99, 0.90, 0.86)
PALE_T = (0.91, 0.90, 0.97)
PALE_G = (0.88, 0.95, 0.90)
PALE_S = (0.87, 0.95, 0.95)


def save(c, name):
    cv2.imwrite(AS + name, c.arr()[..., ::-1])


def courier(c, x, y, s=1.0, col=SENSE, roll=0.0, a=1):
    """side view, x = front of the robot, y = floor"""
    L, h = 200 * s, 74 * s
    c.rrect(x - L, y - h - 24 * s, L, 26 * s, 6 * s, fill=INK, a=a)
    c.rrect(x - L + 14 * s, y - h - 56 * s, 62 * s, 34 * s, 5 * s, fill=AMB, a=a)
    c.rrect(x - 74 * s, y - h - 50 * s, 44 * s, 28 * s, 5 * s, fill=THINK, a=a)
    c.rrect(x - L, y - h - 80 * s, L, 14 * s, 4 * s, fill=col, a=a)
    [c.line([(x - L + d, y - h - 24 * s), (x - L + d, y - h - 70 * s)], MID, 6 * s, a) for d in (6 * s, L - 6 * s)]
    c.rrect(x - L + 40 * s, y - h - 150 * s, 112 * s, 70 * s, 6 * s, fill=WHITE, stroke=INK, lw=3, a=a)
    c.rrect(x - L + 40 * s, y - h - 150 * s, 112 * s, 14 * s, 4 * s, fill=col, a=a)
    for d in (38 * s, L - 38 * s):
        X, Y, r = x - L + d, y - 32 * s, 32 * s
        c.circ(X, Y, r, fill=INK, a=a)
        c.circ(X, Y, r * 0.42, fill=ACT, a=a)
        c.line([(X, Y), (X + r * 0.85 * c_(roll), Y + r * 0.85 * s_(roll))], WHITE, 4 * s, a)


def nurse(c, x, y, s=1.0, col=GRN):
    c.circ(x, y - 232 * s, 26 * s, fill=(0.93, 0.76, 0.64))
    c.rrect(x - 34 * s, y - 200 * s, 68 * s, 118 * s, 18 * s, fill=col)
    c.rrect(x - 26 * s, y - 90 * s, 22 * s, 90 * s, 8 * s, fill=INK)
    c.rrect(x + 4 * s, y - 90 * s, 22 * s, 90 * s, 8 * s, fill=INK)


def wire(c, pts, col, w=8, a=1):
    c.line(pts, col, w, a)


# FIGURE E4_topic1_stop.gif
#        deck E4, "From the picture to the brake: the time budget" | topic E4.1, chapter E4 of the book
if do('stop'):
    W, H = 1240, 700
    V, TR, ACC = 1.2, 0.263, 1.0
    TB = V / ACC
    S = 500  # pixels per metre
    X0, FL = 230, 372
    parts = [('new picture', 0.033, SENSE), ('old picture', 0.080, MID), ('this picture', 0.080, THINK), ('brakes', 0.070, ACT)]

    def frame(t):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, 470, 18, fill=LT)
        c.rrect(1, 486, W - 2, H - 488, 18, fill=LT)
        x = V * min(t, TR) + (max(0, min(t, TR + TB) - TR) * V - ACC * max(0, min(t, TR + TB) - TR) ** 2 / 2)
        c.line([(20, FL), (W - 20, FL)], GRY, 4)
        nurse(c, X0 + 1.7 * S, FL, 0.98)
        c.line([(X0 + 1.4 * S, 96), (X0 + 1.4 * S, FL + 62)], INK, 4, dash=[14, 10])
        c.text(X0 + 1.4 * S - 12, 118, 'allowed: 1.40 m', 32, INK, True, 'r')
        courier(c, X0 + x * S, FL, 0.95, roll=x / 0.1)
        xr = min(x, V * TR)
        c.rrect(X0, FL + 18, max(2, xr * S), 30, 4, fill=THINK)
        if x > V * TR:
            c.rrect(X0 + V * TR * S, FL + 18, (x - V * TR) * S, 30, 4, fill=ACT)
        if t >= TR:
            c.text(X0 + 0.158 * S, FL + 82, '0.32 m', 34, THINK, True, 'c')
        if t >= TR + TB:
            c.text(X0 + 0.68 * S, FL + 82, '0.72 m', 34, ACT, True, 'c')
            c.text(X0 + 1.06 * S, FL + 82, '= 1.04 m', 34, INK, True)
        c.text(26, 50, 'A person steps out. How far does the courier still roll?', 38, INK, True)
        # time line of the reaction
        c.text(26, 534, 'Reaction: 263 milliseconds', 34, INK, True)
        k = 1188 / TR
        x1 = 26
        a = 0.0
        for n, d, cl in parts:
            p = max(0, min(1, (t - a) / d))
            c.rrect(x1 + 2, 556, d * k - 4, 74, 8, fill=PLT)
            if p > 0:
                c.rrect(x1 + 2, 556, max(16, (d * k - 4) * p), 74, 8, fill=cl)
            c.text(x1 + d * k / 2, 604, f'{1000*d:.0f}', 38, WHITE if p > 0.6 else GRY, True, 'c')
            c.text(x1 + d * k / 2, 666, n, 31, INK, al='c')
            x1 += d * k
            a += d
        return c.arr()

    # the reaction is short: show it in three times as many pictures
    a = [frame(TR * (k + 1) / 30) for k in range(30)]
    b = [frame(TR + TB * (k + 1) / 44) for k in range(44)]
    write_gif([frame(9)] * 10 + a + b, GIF + 'E4_topic1_stop.gif', 10, 64, dither='none', hold_last=14)

# FIGURE E4_topic2_ariane.png
#        deck E4, "A silent assumption: Ariane 5, 1996" | topic E4.2. Only the idea: the curves are not flight data
if do('ariane'):
    W, H = 1240, 700
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    X = lambda t: 110 + t * 24
    Y = lambda v: 590 - v * 290
    c.text(26, 50, 'A number that grows with the sideways speed', 38, INK, True)
    c.rrect(110, Y(1), 1090, 590 - Y(1), 4, fill=PALE_G)
    c.line([(110, Y(1)), (1200, Y(1))], INK, 5, dash=[16, 11])
    c.text(122, Y(1) - 16, 'largest number for 16 bits with a sign: 32,767', 32, INK, True)
    c.line([(110, 590), (1200, 590)], INK, 4)
    c.line([(110, 110), (110, 590)], INK, 4)
    a4 = [(X(t), Y(0.55 * (t / 40) ** 1.7)) for t in np.linspace(0, 44, 60)]
    a5 = [(X(t), Y((t / 36.7) ** 1.9)) for t in np.linspace(0, 36.7, 60)]
    c.line(a4, SENSE, 9)
    c.line(a5, ACT, 9)
    c.text(X(44) - 4, Y(0.38), 'Ariane 4', 36, SENSE, True, 'r')
    c.text(X(28.5), Y(0.72), 'Ariane 5', 36, ACT, True, 'r')
    x, y = a5[-1]
    [c.line([(x - 22, y - 22 * d), (x + 22, y + 22 * d)], ACT, 10) for d in (1, -1)]
    c.text(1200, 150, 'about 37 s: overflow,', 34, ACT, True, 'r')
    c.text(1200, 190, 'both navigation units stop', 34, ACT, True, 'r')
    c.text(110, 636, 'start', 32, GRY)
    c.text(1200, 636, 'time', 32, GRY, al='r')
    c.text(26, 682, 'Drawing of the idea. The curves are not flight data.', 30, GRY)
    save(c, 'E4_topic2_ariane.png')

# FIGURE E4_topic2_circuit.png
#        deck E4, "At the start, a motor takes the most current" | topic E4.2, chapter E4 of the book
if do('circuit'):
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    top, bot = 190, 500
    wire(c, [(150, top), (930, top)], ACT, 12)
    wire(c, [(150, bot), (1110, bot)], INK, 12)
    wire(c, [(930, top), (1110, top)], ACT, 6)
    c.rrect(60, 250, 180, 200, 16, fill=AMB)
    wire(c, [(150, 250), (150, top)], ACT, 12)
    wire(c, [(150, 450), (150, bot)], INK, 12)
    c.text(150, 338, 'battery', 36, INK, True, 'c')
    c.text(150, 384, '25 V', 40, INK, True, 'c')
    # resistance
    c.rrect(330, top - 46, 270, 92, 12, fill=WHITE, stroke=ACT, lw=6)
    c.text(465, top + 14, '0.25 ohm', 40, ACT, True, 'c')
    c.text(465, top + 86, 'battery, cable, plugs', 32, GRY, al='c')
    c.arrow(660, top - 48, 780, top - 48, ACT, 7, 26)
    c.text(716, top - 70, '30.5 A', 40, ACT, True, 'c')
    # motors
    wire(c, [(790, top), (790, 270)], ACT, 12)
    wire(c, [(790, 420), (790, bot)], INK, 12)
    c.circ(790, 345, 82, fill=ACT)
    c.text(790, 336, 'motors', 34, WHITE, True, 'c')
    c.text(790, 374, 'at rest', 30, WHITE, False, 'c')
    # computer
    wire(c, [(1110, top), (1110, 270)], ACT, 6)
    wire(c, [(1110, 420), (1110, bot)], INK, 6)
    c.rrect(1000, 268, 216, 154, 14, fill=THINK)
    c.text(1108, 336, 'computer', 36, WHITE, True, 'c')
    c.text(1108, 382, 'needs 19 V', 32, WHITE, False, 'c')
    c.circ(930, top, 13, fill=INK)
    c.circ(930, bot, 13, fill=INK)
    c.arrow(930, 298, 930, top + 24, INK, 4, 20)
    c.arrow(930, 396, 930, bot - 24, INK, 4, 20)
    c.rrect(882, 300, 98, 90, 8, fill=LT)
    c.text(932, 340, '17.4', 40, ACT, True, 'c')
    c.text(932, 380, 'V', 38, ACT, True, 'c')
    c.text(26, 50, 'The moment of the start', 38, INK, True)
    c.text(26, 596, 'Motors and computer hang on the same plug, so both get what is left.', 34, INK)
    save(c, 'E4_topic2_circuit.png')

# FIGURE E4_topic2_usb.png
#        deck E4, "Radio is disturbed too: distance helps" | topic E4.2. Drawn after the text and table 4-1 of Intel (2012), own drawing
if do('usb'):
    W, H = 1240, 720
    c = Cv(W, H)
    for j, (t, sub, ok) in enumerate((('Receiver close to USB 3', 'plugged in right above it', 0), ('Receiver moved away', 'extension cable, other side', 1))):
        x = j * 625
        c.rrect(x + 1, 1, 614, H - 2, 18, fill=LT)
        c.text(x + 26, 50, t, 38, (ACT, GRN)[j], True)
        c.text(x + 26, 92, sub, 32, GRY)
        # laptop seen from above
        c.rrect(x + 205, 150, 210, 150, 12, fill=(0.75, 0.80, 0.83), stroke=INK, lw=4)
        for r in range(4):
            c.rrect(x + 222, 170 + r * 24, 176, 16, 3, fill=WHITE)
        c.rrect(x + 275, 270, 70, 22, 4, fill=WHITE)
        c.text(x + 310, 336, 'laptop', 32, INK, al='c')
        # USB 3 stick on the right, with noise
        for r in (46, 72, 98):
            c.c.new_sub_path()
            c.c.arc(x + 462, 235, r, -0.62, 0.62)
            c.col(ACT, 0.65)
            c.c.set_line_width(6)
            c.c.stroke()
        c.rrect(x + 415, 214, 72, 42, 5, fill=ACT)
        c.text(x + 598, 338, 'USB 3 stick', 32, ACT, True, 'r')
        if j == 0:
            c.rrect(x + 415, 166, 46, 34, 5, fill=SENSE)
            c.text(x + 415, 150, 'receiver', 32, SENSE, True)
        else:
            c.line([(x + 205, 230), (x + 150, 230), (x + 130, 200), (x + 100, 200)], INK, 7)
            c.rrect(x + 56, 183, 46, 34, 5, fill=SENSE)
            c.text(x + 26, 270, 'receiver', 32, SENSE, True)
        c.text(x + 26, 412, 'Does the wireless mouse answer?', 34, INK, True)
        for i, d in enumerate(('0.6 m', '0.9 m', '1.5 m')):
            X = x + 26 + i * 192
            c.rrect(X, 436, 180, 250, 14, fill=(PALE_A, PALE_G)[j])
            c.text(X + 90, 486, d, 36, INK, True, 'c')
            # mouse
            c.rrect(X + 58, 512, 64, 92, 30, fill=INK)
            c.line([(X + 90, 516), (X + 90, 548)], WHITE, 5)
            c.text(X + 90, 660, ('no', 'yes')[j], 46, (ACT, GRN)[j], True, 'c')
    save(c, 'E4_topic2_usb.png')

# FIGURE E4_topic4_disks.gif
#        deck E4, "77 years between failures, and no disk is that old" | topic E4.4, chapter E4 of the book
if do('disks'):
    W, H = 1240, 700
    nx, ny = 50, 20
    rng = np.random.default_rng(9)
    bad = rng.choice(nx * ny, 13, replace=False)
    when = np.sort(rng.uniform(0.4, 11.8, 13))
    MN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']

    def frame(t):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        c.text(26, 52, '1,000 running hard disks', 40, INK, True)
        n = int((when <= t).sum())
        c.text(1214, 52, MN[min(11, int(t))] if t < 12 else 'after one year', 36, GRY, al='r')
        dead = {int(b): float(w) for b, w in zip(bad, when) if w <= t}
        for i in range(nx * ny):
            x, y = 38 + (i % nx) * 23.8, 92 + (i // nx) * 25
            if i in dead:
                continue
            c.rrect(x, y, 18, 19, 4, fill=SENSE, a=0.55)
        for i in dead:
            x, y = 38 + (i % nx) * 23.8, 92 + (i // nx) * 25
            c.rrect(x - 6, y - 6, 30, 31, 6, fill=ACT, stroke=WHITE, lw=3)
        c.text(26, 668, f'{n} failed', 46, ACT, True)
        c.text(1214, 668, '1.30 of 100 disks in one year', 36, INK, True, 'r')
        return c.arr()

    write_gif([frame(12.5)] * 8 + [frame(k / 6) for k in range(75)], GIF + 'E4_topic4_disks.gif', 10, 64, dither='none', hold_last=16)

# FIGURE E4_topic4_chain.png
#        deck E4, "A robot is a chain of parts" | topic E4.4, chapter E4 of the book
if do('chain'):
    W, H = 1240, 700
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(26, 50, 'Every part works in 99 of 100 weeks', 38, INK, True)
    rng = np.random.default_rng(4)
    for j, (n, v) in enumerate(((1, 99.0), (10, 90.4), (50, 60.501))):
        y = 92 + j * 200
        c.rrect(20, y, W - 40, 184, 14, fill=WHITE)
        c.text(44, y + 52, f'{n} part{"s" if n > 1 else ""}', 36, INK, True)
        per = 25
        s = 30 if n > 10 else 46
        for i in range(n):
            X, Y = 220 + (i % per) * (s + 9), y + (28 if n > per else 22) + (i // per) * (s + 6)
            c.rrect(X, Y, s, s - 8, 9, fill=None, stroke=SENSE, lw=6)
            if i % per < per - 1 and i < n - 1:
                c.line([(X + s - 4, Y + (s - 8) / 2), (X + s + 13, Y + (s - 8) / 2)], INK, 5)
        c.rrect(44, y + 112, 880, 52, 6, fill=PLT)
        c.rrect(44, y + 112, 880 * v / 100, 52, 6, fill=GRN if v > 95 else (AMB if v > 80 else ACT))
        c.text(944, y + 152, f'{v:.0f} of 100 weeks', 38, INK, True)
    save(c, 'E4_topic4_chain.png')

# FIGURE E4_topic5_common.png
#        deck E4, "AND protects only if the causes are independent" | topic E4.5, chapter E4 of the book
if do('common'):
    W, H = 1240, 760
    c = Cv(W, H)
    for j, (t, sub) in enumerate((('Two separate causes', 'both on the same trip: rare'), ('One power cut', 'causes both at once'))):
        x = j * 625
        c.rrect(x + 1, 1, 614, H - 2, 18, fill=LT)
        c.text(x + 26, 50, t, 38, INK, True)
        c.text(x + 26, 92, sub, 32, GRY)
        a, b, g = (x + 165, 420), (x + 455, 420), (x + 310, 250)
        on = j == 1
        cl = ACT if on else MID
        for p in (a, b):
            c.line([(p[0], p[1]), (p[0], 330), (g[0] + (-50 if p is a else 50), 330), (g[0] + (-50 if p is a else 50), g[1] + 40)], cl, 9 if on else 5)
        c.line([(g[0], g[1] - 40), (g[0], 160)], cl, 9 if on else 5)
        c.rrect(g[0] - 180, 112, 360, 62, 12, fill=ACT if on else INK)
        c.text(g[0], 154, 'the samples get warm', 34, WHITE, True, 'c')
        c.rrect(g[0] - 88, g[1] - 40, 176, 80, 16, fill=ACT if on else THINK)
        c.text(g[0], g[1] + 14, 'AND', 40, WHITE, True, 'c')
        for p, l1, l2 in ((a, 'stands for more', 'than one hour'), (b, 'the ice pack', 'is too warm')):
            c.rrect(p[0] - 135, 420, 270, 108, 12, fill=ACT if on else WHITE, stroke=LINE, lw=2)
            c.text(p[0], 466, l1, 32, WHITE if on else INK, al='c')
            c.text(p[0], 506, l2, 32, WHITE if on else INK, al='c')
        if on:
            c.rrect(g[0] - 150, 590, 300, 66, 14, fill=AMB)
            c.text(g[0], 634, 'power cut', 38, INK, True, 'c')
            c.arrow(g[0] - 90, 588, a[0], 536, INK, 7, 26)
            c.arrow(g[0] + 90, 588, b[0], 536, INK, 7, 26)
        else:
            c.text(a[0], 570, '5 of 100', 34, INK, True, 'c')
            c.text(b[0], 570, '10 of 100', 34, INK, True, 'c')
        c.text(g[0], 724, ('5 of 1,000 trips', '15 of 1,000 trips')[j], 42, (GRN, ACT)[j], True, 'c')
    save(c, 'E4_topic5_common.png')

# FIGURE E4_topic6_ab.png
#        deck E4, "Every update needs a way back" | topic E4.6, chapter E4 of the book
if do('ab'):
    W, H = 1240, 700
    c = Cv(W, H)
    P = [
        ('1  Copy', 'A drives, the new version is copied to B', ('A', '2.3', 'runs', GRN), ('B', '2.4', 'new', THINK), None),
        ('2  Try', 'the robot starts from B', ('A', '2.3', 'waits', MID), ('B', '2.4', 'starts', ACT), None),
        ('3  Go back', 'B fails three times, so A runs again', ('A', '2.3', 'runs', GRN), ('B', '2.4', 'off', MID), 'back'),
    ]
    for j, (t, sub, a, b, k) in enumerate(P):
        y = j * 236
        c.rrect(1, y + 1, W - 2, 222, 18, fill=LT)
        c.text(26, y + 54, t, 40, INK, True)
        words, ln, yy = sub.split(), '', y + 100
        for w in words + ['']:
            if len(ln + w) > 24 or not w:
                c.text(26, yy, ln, 33, GRY)
                yy, ln = yy + 40, ''
            ln += w + ' '
        for i, (n, v, st, cl) in enumerate((a, b)):
            x = 450 + i * 400
            c.rrect(x, y + 30, 340, 162, 14, fill=WHITE, stroke=cl, lw=7)
            c.rrect(x + 20, y + 52, 84, 118, 10, fill=cl)
            c.text(x + 62, y + 130, n, 60, WHITE, True, 'c')
            c.text(x + 124, y + 98, f'version {v}', 36, INK, True)
            c.text(x + 124, y + 150, st, 36, cl if cl != MID else GRY, True)
        if j == 0:
            c.arrow(792, y + 111, 844, y + 111, INK, 7, 26)
        if k:
            c.arrow(848, y + 111, 796, y + 111, ACT, 8, 28)
    save(c, 'E4_topic6_ab.png')

# FIGURE E4_G2_drawing.png
#        deck E4, "The electrical drawing of the courier" | E4.G2, chapter E4 of the book
if do('drawing'):
    W, H = 2140, 860
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    TY = [150, 400, 650]

    def bx(x, y, w, h, t, sub, fill, tc=WHITE, sz=34):
        c.rrect(x, y, w, h, 12, fill=fill, stroke=INK if fill == WHITE else None, lw=4)
        if sub:
            c.text(x + w / 2, y + h / 2 - 6, t, sz, tc, True, 'c')
            c.text(x + w / 2, y + h / 2 + 30, sub, 30, tc, False, 'c')
        else:
            c.text(x + w / 2, y + h / 2 + 12, t, sz, tc, True, 'c')

    def fuse(x, y, n):
        c.rrect(x - 44, y - 25, 88, 50, 6, fill=WHITE, stroke=ACT, lw=5)
        c.line([(x - 30, y), (x - 12, y - 12), (x + 12, y + 12), (x + 30, y)], ACT, 5)
        c.text(x, y - 40, n, 32, INK, True, 'c')

    # plus side
    yb = TY[1]
    wire(c, [(250, yb), (740, yb)], ACT, 14)
    wire(c, [(740, TY[0]), (740, TY[2])], ACT, 14)
    bx(40, yb - 95, 230, 190, 'battery 24 V', 'protection board', AMB, INK)
    fuse(326, yb, 'F0')  # as close to the battery as possible
    # main switch
    c.circ(500, yb, 11, fill=INK)
    c.circ(600, yb, 11, fill=INK)
    c.line([(505, yb - 4), (592, yb - 46)], INK, 9)
    c.rrect(512, yb - 9, 78, 18, 1, fill=LT)
    c.text(550, yb + 56, 'main switch', 32, INK, True, 'c')
    # branches
    for y, w in zip(TY, (12, 7, 7)):
        wire(c, [(740, y), (1090, y)], ACT, w)
        c.circ(740, y, 11, fill=INK)
    fuse(850, TY[0], 'F1')
    fuse(850, TY[1], 'F2')
    fuse(850, TY[2], 'F3')
    # stop contact in the motor branch
    c.rrect(950, TY[0] - 50, 170, 100, 12, fill=WHITE, stroke=ACT, lw=5)
    c.line([(966, TY[0]), (1000, TY[0]), (1062, TY[0] - 32)], INK, 8)
    c.line([(1068, TY[0]), (1106, TY[0])], INK, 8)
    c.text(1035, TY[0] + 88, 'stop contact', 32, ACT, True, 'c')
    wire(c, [(1120, TY[0]), (1240, TY[0])], ACT, 12)
    bx(1226, TY[0] - 65, 258, 130, 'motor board', 'drives the motors', ACT)
    wire(c, [(1484, TY[0]), (1620, TY[0])], ACT, 10)
    bx(1620, TY[0] - 65, 210, 130, '4 motors', 'with encoders', (0.45, 0.52, 0.57))
    # computer branch
    bx(1000, TY[1] - 55, 190, 110, 'converter', '24 V to 19 V', INK)
    wire(c, [(1190, TY[1]), (1330, TY[1])], ACT, 7)
    bx(1330, TY[1] - 65, 260, 130, 'computer', 'network, planning', THINK)
    # sensors
    bx(1000, TY[2] - 55, 190, 110, 'converter', '24 V to 12 V', INK)
    wire(c, [(1190, TY[2]), (1330, TY[2])], ACT, 7)
    bx(1330, TY[2] - 65, 280, 130, 'laser scanner,', 'router', SENSE)
    # the camera hangs on the computer: one USB cable for 5 V and for the pictures
    c.line([(1590, 438), (1650, 438)], SENSE, 7)
    bx(1650, 396, 200, 84, 'camera', 'USB: 5 V, data', SENSE, sz=32)
    # signals
    c.line([(1445, TY[1] - 65), (1445, TY[0] + 65)], THINK, 6, dash=[16, 10])
    c.text(1462, 288, 'data: twisted pair', 32, THINK, True)
    c.line([(1725, TY[0] + 65), (1725, TY[1] - 20), (1590, TY[1] - 20)], SENSE, 6, dash=[16, 10])
    c.text(1744, 330, 'encoder cable,', 32, SENSE, True)
    c.text(1744, 368, 'away from the motor cable', 32, SENSE, True)
    c.line([(1470, TY[2] - 65), (1470, TY[1] + 65)], SENSE, 6, dash=[16, 10])
    c.rrect(1654, 500, 462, 326, 14, fill=WHITE)
    for i, (d, cl, t) in enumerate(((None, ACT, 'plus'), (None, INK, 'minus, one for each branch'), ([16, 10], SENSE, 'signals'))):
        yy = 536 + i * 42
        c.line([(1678, yy), (1742, yy)], cl, 9 if d is None else 6, dash=d)
        c.text(1758, yy + 11, t, 30, INK)
    for i, t in enumerate(('F0 to F3: fuses. F0 as close', 'to the battery as possible.', 'Stop contact: opened by the', 'emergency stop, see E3')):
        c.text(1678, 690 + i * 38, t, 30, INK)
    # return wires to the star point
    sy = 810
    c.circ(155, sy, 17, fill=INK)
    wire(c, [(155, yb + 95), (155, sy)], INK, 14)
    c.text(182, 780, 'star point', 32, INK, True)
    wire(c, [(155, sy), (1360, sy), (1360, TY[2] + 65)], INK, 6)
    wire(c, [(155, sy), (190, sy - 18), (1240, sy - 18), (1240, TY[1] + 20), (1330, TY[1] + 20)], INK, 6)
    wire(c, [(155, sy), (190, sy + 18), (1220, sy + 18), (1220, 250), (1270, 250), (1270, TY[0] + 65)], INK, 11)
    # the converters use the return wire of their branch
    wire(c, [(1190, TY[1] + 38), (1240, TY[1] + 38)], INK, 6)
    c.circ(1240, TY[1] + 38, 9, fill=INK)
    wire(c, [(1095, TY[2] + 55), (1095, sy)], INK, 6)
    c.circ(1095, sy, 9, fill=INK)
    save(c, 'E4_G2_drawing.png')

# FIGURE E4_G3_ground.png
#        deck E4, "The return wire is not zero volts" | E4.G3, chapter E4 of the book
if do('ground'):
    W, H = 1240, 760
    c = Cv(W, H)
    for j, t in enumerate(('One shared return wire', 'Each its own return wire')):
        x = j * 625
        c.rrect(x + 1, 1, 614, H - 2, 18, fill=LT)
        c.text(x + 26, 50, t, 38, (ACT, GRN)[j], True)
        c.rrect(x + 30, 200, 130, 230, 12, fill=AMB)
        c.text(x + 95, 326, 'battery', 32, INK, True, 'c')
        c.rrect(x + 400, 130, 180, 100, 12, fill=ACT)
        c.text(x + 490, 192, 'motors', 34, WHITE, True, 'c')
        c.rrect(x + 400, 330, 180, 110, 12, fill=SENSE)
        c.text(x + 490, 376, 'distance', 32, WHITE, True, 'c')
        c.text(x + 490, 412, 'sensor', 32, WHITE, True, 'c')
        if j == 0:
            c.line([(x + 95, 430), (x + 95, 510), (x + 370, 510)], INK, 11)
            c.line([(x + 370, 510), (x + 370, 205), (x + 400, 205)], INK, 11)
            c.line([(x + 370, 510), (x + 490, 510), (x + 490, 440)], INK, 6)
            c.arrow(x + 330, 552, x + 150, 552, ACT, 7, 26)
            c.text(x + 240, 596, '10 A', 38, ACT, True, 'c')
            c.circ(x + 370, 510, 12, fill=INK)
            c.text(x + 392, 556, '+0.12 V', 38, ACT, True)
        else:
            c.line([(x + 112, 430), (x + 112, 484), (x + 370, 484), (x + 370, 205), (x + 400, 205)], INK, 11)
            c.line([(x + 78, 430), (x + 78, 530), (x + 490, 530), (x + 490, 440)], INK, 6)
            c.arrow(x + 330, 570, x + 150, 570, ACT, 7, 26)
            c.text(x + 240, 614, '10 A', 38, ACT, True, 'c')
            c.text(x + 432, 580, '0.00 V', 38, GRN, True)
        c.rrect(x + 26, 648, 562, 84, 12, fill=(PALE_A, PALE_G)[j])
        c.text(x + 307, 703, ('it reads 12 cm wrong', 'no error from the motors')[j], 38, (ACT, GRN)[j], True, 'c')
    save(c, 'E4_G3_ground.png')

# FIGURE E4_G3_loop.png
#        deck E4, "The area between two wires catches noise" | E4.G3, chapter E4 of the book
if do('loop'):
    W, H = 1240, 760
    c = Cv(W, H)
    rowsL = [('Two wires side by side, 2 cm beside the motor cable', 2.0, '2.0 V', ACT), ('The same, 10 cm away', 0.48, '0.5 V', AMB), ('Twisted, 2 cm beside the motor cable', 0.04, 'about 0.04 V', GRN)]
    for j, (t, v, l, cl) in enumerate(rowsL):
        y = j * 254
        c.rrect(1, y + 1, W - 2, 242, 18, fill=LT)
        c.text(26, y + 46, t, 36, INK, True)
        c.line([(40, y + 90), (820, y + 90)], ACT, 15)
        yy = y + (128 if j != 1 else 180)
        if j < 2:
            c.rrect(60, yy, 740, 34, 1, fill=ACT, a=0.28)
            c.line([(40, yy), (820, yy)], SENSE, 7)
            c.line([(40, yy + 34), (820, yy + 34)], THINK, 7)
        else:
            n = 14
            for i in range(n):
                x0, x1 = 40 + 780 * i / n, 40 + 780 * (i + 1) / n
                q = [(x0 + (x1 - x0) * u, 17 * s_(pi * u)) for u in np.linspace(0, 1, 14)]
                poly(c, [(a, yy + 17 - b) for a, b in q] + [(a, yy + 17 + b) for a, b in q[::-1]], ACT if i % 2 else THINK, 0.28)
                s = 1 if i % 2 else -1
                c.line([(a, yy + 17 - s * b) for a, b in q], SENSE, 7)
                c.line([(a, yy + 17 + s * b) for a, b in q], THINK, 7)
        c.text(1214, y + 128, l, 44, cl if cl != AMB else (0.54, 0.35, 0), True, 'r')
        c.text(1214, y + 170, 'false voltage', 32, GRY, al='r')
    save(c, 'E4_G3_loop.png')

# FIGURE E4_G5_blocks.png
#        deck E4, "A second part helps only against separate causes" | E4.G5, chapter E4 of the book
if do('blocks'):
    W, H = 1240, 700
    c = Cv(W, H)

    def blk(x, y, w, t, fill, tc=WHITE, h=84):
        c.rrect(x, y - h / 2, w, h, 12, fill=fill)
        c.text(x + w / 2, y + 12, t, 34, tc, True, 'c')

    c.rrect(1, 1, W - 2, 212, 18, fill=LT)
    c.text(26, 46, 'Chain: all parts must work', 36, INK, True)
    c.line([(30, 136), (1210, 136)], INK, 6)
    for i, t in enumerate(('battery', 'board', 'motors', 'computer', 'laser')):
        blk(70 + i * 228, 136, 188, t, SENSE)
    c.rrect(1, 230, W - 2, 226, 18, fill=LT)
    c.text(26, 276, 'Pair: one of two is enough', 36, INK, True)
    c.line([(420, 350), (560, 350)], INK, 6)
    c.line([(560, 300), (560, 402)], INK, 6)
    c.line([(960, 300), (960, 402)], INK, 6)
    c.line([(560, 300), (960, 300)], INK, 6)
    c.line([(560, 402), (960, 402)], INK, 6)
    c.line([(960, 350), (1100, 350)], INK, 6)
    blk(660, 300, 200, 'laser 1', SENSE, h=74)
    blk(660, 402, 200, 'laser 2', SENSE, h=74)
    c.rrect(1, 474, W - 2, 224, 18, fill=LT)
    c.text(26, 520, 'Pair with a common cause', 36, INK, True)
    c.line([(420, 594), (560, 594)], INK, 6)
    c.line([(560, 544), (560, 646)], INK, 6)
    c.line([(820, 544), (820, 646)], INK, 6)
    c.line([(560, 544), (820, 544)], INK, 6)
    c.line([(560, 646), (820, 646)], INK, 6)
    c.line([(820, 594), (1190, 594)], INK, 6)
    blk(590, 544, 200, 'laser 1', SENSE, h=74)
    blk(590, 646, 200, 'laser 2', SENSE, h=74)
    blk(880, 594, 260, 'same cable', ACT)
    save(c, 'E4_G5_blocks.png')
