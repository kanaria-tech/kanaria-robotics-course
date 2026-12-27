"""New pictures and animations of lecture E3 (December 2026): risk map, three questions, soft cover, three crossings, average,
timeline, everything of topic E3.5, and the pictures of the Go deeper part. One part only: .venv/bin/python E3/<this file> wire
Numbers: E3_numbers.py. Look: the other pictures of E3."""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
from E3_animations_stopping_and_testing import cart, pers

do = do_(sys.argv[1:] if __name__ == '__main__' else ['-'])
T_, O_, V_, Y_, GN, GR = (0.27, 0.78, 0.80), (0.96, 0.45, 0.28), (0.60, 0.55, 0.92), (0.95, 0.72, 0.25), (0.40, 0.76, 0.50), (0.55, 0.63, 0.70)
DAMB = (0.60, 0.40, 0.05)  # amber for text on a light ground
save = lambda c, n: (cv2.imwrite(AS + n, c.arr()[..., ::-1]), print(n, c.w, c.h))


def lines(c, x, y, L, size, col=INK, bold=False, al='l', step=None):
    for i, q in enumerate(L):
        c.text(x, y + i * (step or size * 1.18), q, size, col, bold, al)


def cross(c, x, y, r=16, col=ACT, w=7):
    c.line([(x - r, y - r), (x + r, y + r)], col, w)
    c.line([(x + r, y - r), (x - r, y + r)], col, w)


def tick(c, x, y, r=16, col=GRN, w=7):
    c.line([(x - r, y), (x - r * 0.25, y + r * 0.75), (x + r, y - r * 0.8)], col, w)


# FIGURE E3_topic1_risk_map.gif : slide "Two questions: how bad, how likely?"
if do('riskmap'):
    W, H = 1240, 790
    X0, Y0, PW, PH = 90, 70, 1120, 630
    u, v = np.meshgrid(np.linspace(0, 1, PW), np.linspace(1, 0, PH))
    z = np.clip((u * 0.55 + v * 0.85 + u * v * 0.6) / 2.0, 0, 1)
    z = np.round(z * 7) / 7
    P = np.array([(222, 240, 228), (250, 240, 205), (250, 214, 160), (243, 160, 125)], float)
    bg = np.stack([np.interp(z, [0, 0.33, 0.66, 1], P[:, j]) for j in range(3)], -1).astype(np.uint8)
    f = lambda p: (X0 + p[0] * PW, Y0 + (1 - p[1]) * PH)
    PT = [  # name, before, after, measure, where the texts go
        ('Hot soup on a person', (0.66, 0.60), (0.30, 0.24), 'lid on, lukewarm', (-20, -34, 'c'), (0, 52, 'c')),
        ('The cart bumps an ankle', (0.86, 0.34), (0.64, 0.12), 'slower, stops for people', (-60, -34, 'c'), (0, 52, 'c')),
        ('It falls down the stairs', (0.42, 0.90), (0.07, 0.90), 'gate', (0, -34, 'c'), (16, 54, 'c')),
    ]
    fr = []
    NF = 84
    for k in range(NF):
        c = Cv(W, H)
        a = c.arr()
        a[Y0 : Y0 + PH, X0 : X0 + PW] = bg
        c = from_arr(a)
        c.arrow(X0, Y0 + PH, X0 + PW + 14, Y0 + PH, INK, 5, 22)
        c.arrow(X0, Y0 + PH, X0, Y0 - 34, INK, 5, 22)
        c.text(X0 + PW, Y0 + PH + 46, 'more likely', 34, INK, True, 'r')
        c.text(X0, Y0 + PH + 46, 'very rare', 34, GRY)
        c.text(X0 + 26, Y0 - 12, 'worse', 34, INK, True)
        c.text(X0 + PW - 20, Y0 + 46, 'large risk', 36, (0.70, 0.18, 0.08), True, 'r')
        c.text(X0 + 20, Y0 + PH - 24, 'small risk', 36, GRN, True)
        for i, (n, p, q, m, t1, t2) in enumerate(PT):
            s = ease((k - 10 - i * 20) / 16)
            A, B = f(p), f(q)
            x, y = A[0] + (B[0] - A[0]) * s, A[1] + (B[1] - A[1]) * s
            if s > 0.12:
                an = math.atan2(B[1] - A[1], B[0] - A[0])
                c.arrow(A[0] + 26 * c_(an), A[1] + 26 * s_(an), x - 26 * c_(an), y - 26 * s_(an), INK, 5, 20)
            c.circ(*A, 21, stroke=ACT, w=6, fill=WHITE)
            c.text(A[0] + t1[0], A[1] + t1[1], n, 35, INK, True, t1[2])
            if s > 0:
                c.circ(x, y, 21, fill=GRN if s == 1 else ACT, stroke=WHITE, w=4)
            if s == 1:
                c.text(B[0] + t2[0], B[1] + t2[1], m, 34, GRN, True, t2[2])
        fr.append(c.arr())
    write_gif(fr, GIF + 'E3_topic1_risk_map.gif', 12, 96, dither='none', hold_last=34)

# FIGURE E3_topic1_three_questions.png : slide "Three questions tell how strong the protection must be"
if do('questions'):
    W, H = 1240, 850
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 20, fill=LT)
    Q = [
        ('How bad could the injury be?', 'a bruise', 'a life changed for ever', 0.22, 0.90),
        ('How often is a person there?', 'once a month', 'all day', 0.90, 0.10),
        ('Can the person get out of the way?', 'easily', 'hardly', 0.20, 0.88),
    ]
    X0, X1 = 70, 1170
    grad = lambda t: tuple(np.array((0.99, 0.88, 0.66)) * (1 - t) + np.array((0.86, 0.30, 0.16)) * t)

    def bar(y, h, g=grad):
        for i in range(200):
            c.rrect(X0 + i * (X1 - X0) / 200, y, (X1 - X0) / 200 + 1.5, h, 0.1, fill=g(i / 199))

    def mark(x, y, sq, col):
        (c.rrect(x - 21, y - 21, 42, 42, 6, fill=col, stroke=WHITE, lw=5) if sq else c.circ(x, y, 23, fill=col, stroke=WHITE, w=5))

    for i, (q, a, b, p1, p2) in enumerate(Q):
        y = 60 + i * 178
        c.text(X0, y, q, 40, INK, True)
        bar(y + 34, 34)
        c.text(X0, y + 108, a, 34, GRY)
        c.text(X1, y + 108, b, 34, GRY, al='r')
        mark(X0 + p1 * (X1 - X0), y + 51, False, SENSE)
        mark(X0 + p2 * (X1 - X0), y + 51, True, THINK)
    y = 606
    c.line([(X0, y - 30), (X1, y - 30)], LINE, 3)
    c.text(X0, y + 26, 'How strong must the protection be?', 40, INK, True)
    for i in range(5):
        c.rrect(X0 + i * 222, y + 52, 212, 52, 8, fill=grad(i / 4))
    c.text(X0, y + 146, 'a little', 34, GRY)
    c.text(X1, y + 146, 'very strong', 34, GRY, al='r')
    mark(X0 + 1.5 * 222 - 5, y + 78, False, SENSE)
    mark(X0 + 3.5 * 222 - 5, y + 78, True, THINK)
    mark(X0 + 290, y + 206, False, SENSE)
    c.text(X0 + 326, y + 218, 'slow tea cart', 35, SENSE, True)
    mark(X0 + 620, y + 206, True, THINK)
    c.text(X0 + 656, y + 218, 'fast factory arm, repair', 35, THINK, True)
    save(c, 'E3_topic1_three_questions.png')

# FIGURE E3_topic1_soft_cover.gif : slide "Contact: light, slow and soft"
if do('cover'):
    mu, v0 = 1 / (1 / 5 + 1 / 0.6), 0.5
    R = []
    for k in (75e3, 1 / (1 / 75e3 + 1 / 10e3)):
        w = math.sqrt(k / mu)
        R.append((v0 * math.sqrt(k * mu), w))
    print('peaks', [round(r[0]) for r in R], 'contact ms', [round(1000 * pi / r[1], 1) for r in R])
    W, H = 1240, 760
    fr = []
    NF = 80
    tm = np.linspace(-9, 31, NF)  # ms
    for t in tm:
        c = Cv(W, H)
        for i, ((F, w), n, col) in enumerate(zip(R, ('Hard metal', 'With a soft cover'), (ACT, SENSE))):
            y0 = i * 385
            c.rrect(1, y0 + 1, W - 2, 372, 18, fill=LT)
            c.text(28, y0 + 52, n, 38, col, True)
            tc = 1000 * pi / w
            on = 0 < t < tc
            x_ = v0 * t if t < 0 else (F / (w * w * mu) * 1000 * s_(w * t / 1000) if on else -v0 * (t - tc))  # mm, + into the hand
            if t < 0:
                x_ = v0 * t  # m/s * ms = mm
            q = 9.0  # px per mm
            hx, hy = 395, y0 + 205
            # two free masses and a spring: after the contact the hand is faster (0.89 m/s) than the robot (0.39 m/s)
            mr, mh = 5.0, 0.6
            vm = v0 * mr / (mr + mh)  # speed of the common centre
            s_t = min(max(t, 0), tc)
            comp = F / (w * w * mu) * 1000 * s_(w * s_t / 1000)  # how much the spring is pressed together (mm)
            hand = vm * s_t - mr / (mr + mh) * comp if t > 0 else 0  # way of the hand (mm)
            after = max(0, t - tc)
            hand += v0 * 2 * mr / (mr + mh) * after
            z = 3.0  # px per mm for the way of both; the pressing together is drawn three times larger
            hx += hand * z
            squeeze = max(0, x_) * (1 if i else 1)
            c.rrect(hx, hy - 78, 110, 156, 40, fill=(0.86, 0.66, 0.50))
            for j in range(4):
                c.rrect(hx + 60, hy - 74 + j * 38, 92, 32, 15, fill=(0.86, 0.66, 0.50))
            cov = 44 if i else 0
            edge = hx + (min(0, x_) * q * 3 if t < 0 else 0) + (0 if i else squeeze * q) - v0 * after * z
            cw = max(12, cov - squeeze * q) if i else 0
            xr = edge - cw
            c.rrect(xr - 210, hy - 46, 210, 92, 12, fill=(0.36, 0.42, 0.47))
            c.rrect(xr - 150, hy - 24, 70, 48, 8, fill=(0.55, 0.62, 0.68))
            if i:
                c.rrect(edge - cw, hy - 52, cw, 104, 8, fill=T_)
            c.text(150, y0 + 330, 'robot, 5 kg, 0.5 m/s', 32, GRY, al='l')
            c.text(hx + 105, y0 + 110, 'hand', 32, GRY, al='c')
            # force
            X = lambda q_: 720 + q_ / 30 * 470
            Y = lambda f_: y0 + 315 - f_ / 120 * 245
            c.line([(X(0), Y(0)), (X(30), Y(0))], GRY, 3)
            for f_ in (0, 50, 100):
                c.text(X(0) - 14, Y(f_) + 11, f'{f_} N', 31, GRY, al='r')
                c.line([(X(0), Y(f_)), (X(30), Y(f_))], LINE, 2) if f_ else 0
            for q_ in (0, 10, 20, 30):
                c.text(X(q_), Y(0) + 40, f'{q_} ms' if q_ in (0, 30) else str(q_), 30, GRY, al='c')
            s = np.linspace(0, max(0.001, min(t, tc)), 40)
            if t > 0:
                c.line([(X(a), Y(F * s_(w * a / 1000))) for a in s], col, 7)
            if t > tc / 2:
                c.text(X(tc / 2) + (18 if not i else 0), Y(F) + (4 if not i else -18), f'{F:.0f} N', 42, col, True, 'l' if not i else 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E3_topic1_soft_cover.gif', 14, 64, dither='none', hold_last=26)

# FIGURE E3_topic2_three_crossings.gif : slide "A scenario is a situation with knobs"
if do('crossings'):
    from E3_scenario_test import sim

    S = [(4.2, 0.6), (2.3, 1.4), (1.0, 2.4)]
    R = [sim(d, w, 1, rec=True) for d, w in S]
    print('contact speeds', [float(r[0]) for r in R])
    W, H = 1240, 780
    M, X0 = 128, 470
    fr = []
    for k in range(0, 190, 2):
        c = Cv(W, H)
        for i, ((d, w), (hit, _, L)) in enumerate(zip(S, R)):
            y0 = i * 262
            c.rrect(1, y0 + 1, W - 2, 252, 18, fill=LT)
            for j, (n, val, lo, hi, un) in enumerate((('door ahead', d, 0.4, 5, 'm'), ('walks with', w, 0.3, 2.8, 'm/s'))):
                y = y0 + 48 + j * 92
                c.text(24, y, f'{n}: {val} {un}', 34, INK, True)
                c.line([(28, y + 32), (300, y + 32)], LINE, 9)
                c.circ(28 + (val - lo) / (hi - lo) * 272, y + 32, 15, fill=THINK)
            ya = y0 + 176  # middle of the lane
            wall = ya - 70
            c.rrect(350, wall - 10, 878, 10, 2, fill=INK)
            c.rrect(350, ya + 62, 878, 8, 2, fill=INK)
            xd = X0 + d * M
            c.rrect(xd - 6, wall - 12, 74, 14, 2, fill=LT)
            x, y, v = L[min(k, len(L) - 1)]
            px, py = xd + 31, ya - y * 84
            done = float(hit) > 0 and v == 0 and k > 10 and y < 0.45
            cart(c, X0 + x * M, ya + 4, 1.05)
            pers(c, px, max(py, y0 + 36), 21)
            if py > y0 + 40 and y > 0.02:
                c.arrow(px, py + 28, px, py + 54, AMB, 6, 18)
            if done:
                c.text(1212, y0 + 48, f'contact with {float(hit):.1f} m/s', 36, ACT, True, 'r')
            elif y <= 0.02 and (v < 0.05 or k > 150):
                c.text(1212, y0 + 48, 'no contact', 36, GRN, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E3_topic2_three_crossings.gif', 16, 64, dither='none', hold_last=30)

# FIGURE E3_topic3_average.png : slide "Good on average can be bad for a few"
if do('average'):
    W, H = 1240, 760
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 20, fill=LT)
    rng = np.random.default_rng(4)
    miss1 = {(9, 5), (27, 16)}
    miss2 = set(rng.choice(50, 10, replace=False).tolist())
    s = 23.2
    c.text(34, 58, '950 people walk', 40, SENSE, True)
    c.text(1212, 58, '50 use a wheelchair', 36, THINK, True, 'r')
    n = 0
    for i in range(38):
        for j in range(25):
            m = (i, j) in miss1
            x, y = 46 + i * s, 100 + j * s * 0.98
            c.circ(x, y, 9.5 if m else 7.5, fill=ACT if m else SENSE, a=1 if m else 0.55)
            n += 1
    assert n == 950
    for q in range(50):
        i, j = q % 5, q // 5
        m = q in miss2
        x, y = 985 + i * 47, 110 + j * 56
        c.rrect(x - 13, y - 13, 26, 26, 5, fill=ACT if m else THINK, a=1 if m else 0.65)
    c.text(34, 726, '2 not seen: 99.8% seen', 38, INK, True)
    c.text(1212, 726, '10 not seen: 80% seen', 38, ACT, True, 'r')
    save(c, 'E3_topic3_average.png')

# FIGURE E3_topic4_timeline.png : slide "What applies when?"
if do('timeline'):
    W, H = 1840, 760
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 20, fill=LT)
    X = lambda y, m, d=1: 390 + ((y - 2025) * 12 + (m - 1) + (d - 1) / 30.5) / 44 * 1410
    now = X(2026, 12, 27)
    c.rrect(382, 66, now - 382, 640, 6, fill=(0.88, 0.93, 0.92))
    c.text(now - 130, 46, 'applies already', 32, SENSE, True, 'r')
    c.text(now + 130, 46, 'still to come', 32, ACT, True, 'l')
    for y in range(2025, 2029):
        x = X(y, 1)
        c.line([(x, 70), (x, 706)], LINE, 3)
        c.text(x + 10, 742, str(y), 32, GRY, True)
    ROWS = [
        ('AI Act', '(EU) 2024/1689', THINK, [((2025, 2, 2), 'first', 'prohibitions', '2 Feb 2025', 'u'), ((2026, 8, 2), 'tell people:', 'this is an AI', '2 Aug 2026', 'u'),
                    ((2026, 12, 2), '2 more prohibitions', '', '2 Dec 2026', 'd'), ((2027, 12, 2), 'high-risk uses', '', '2 Dec 2027', 'u'), ((2028, 8, 2), 'AI in machines', '', '2 Aug 2028', 'd')]),
        ('Cyber Resilience Act', '(EU) 2024/2847', SENSE, [((2026, 6, 11), 'rules for test bodies, 11 Jun 2026', '', '', 'd'), ((2026, 9, 11), 'report attacks, incidents', '', '11 Sep 2026', 'u'), ((2027, 12, 11), 'all rules', '', '11 Dec 2027', 'u')]),
        ('Product liability', '(EU) 2024/2853', AMB, [((2026, 12, 9), 'software counts as a product', '', '9 Dec 2026', 'u')]),
        ('Machinery Regulation', 'EU and Türkiye', ACT, [((2027, 1, 20), 'new rules for new machines', '', '20 Jan 2027', 'u')]),
    ]
    ys = [200, 372, 522, 650]
    for y, (n, sub, col, E) in zip(ys, ROWS):
        tc = DAMB if col is AMB else col
        c.text(28, y - 4, n, 34, tc, True)
        c.text(28, y + 32, sub, 29, GRY)
        c.line([(382, y), (1810, y)], LINE, 5)
        c.line([(X(*E[0][0]), y), (1810, y)], col, 9)
        for d, a, b, t, up in E:
            x = X(*d)
            c.circ(x, y, 14, fill=col, stroke=WHITE, w=4)
            right = x > 1500
            al, xx = ('r', x + 14) if right else ('l', x - 10)
            if d in ((2026, 6, 11), (2026, 8, 2), (2026, 9, 11), (2026, 12, 2), (2026, 12, 9)):
                al, xx = 'r', x + 14
            L = [q for q in (a, b, t) if q]
            for j, q in enumerate(L):
                yy = y - 26 - (len(L) - 1 - j) * 33 if up == 'u' else y + 46 + j * 33
                c.text(xx, yy, q, 30, INK if q != t else GRY, q != t, al)
    c.line([(now, 66), (now, 706)], INK, 5, dash=[14, 11])
    c.rrect(now - 98, 10, 196, 50, 10, fill=INK)
    c.text(now, 46, 'Dec 2026', 32, WHITE, True, 'c')
    save(c, 'E3_topic4_timeline.png')

# FIGURE E3_topic5_opener.gif : opener of E3.5
if do('o5'):
    S = 760
    NF = 84
    fr = []
    ang = 0.0
    for k in range(NF):
        u = k / NF
        c = Cv(S, S, DK)
        wx, wy, R = 560, 380, 130
        broken = 0.12 < u < 0.92
        stopv = ease((u - 0.44) / 0.12) if u < 0.8 else 1 - ease((u - 0.86) / 0.12)
        ang += 0.17 * (1 - stopv)
        # wheel
        c.circ(wx, wy, R, fill=(0.16, 0.23, 0.29), stroke=GR, w=14)
        for j in range(6):
            a = ang + j * pi / 3
            c.line([(wx + 26 * c_(a), wy + 26 * s_(a)), (wx + (R - 14) * c_(a), wy + (R - 14) * s_(a))], GR, 9)
        c.circ(wx, wy, 26, fill=GR)
        for sgn in (-1, 1):
            gl = stopv if sgn > 0 else 0
            col = O_ if gl > 0.5 else GR
            dy = 6 * (1 - gl)
            c.rrect(wx - 62, wy + sgn * (R + 26 + dy) - 20, 124, 40, 10, fill=col)
        for sgn in (-1, 1):
            y = wy + sgn * 200
            ye = wy + sgn * (R + 26)
            dead = sgn < 0 and broken
            col = GR if dead else T_
            pts = [(150, y), (wx, y), (wx, ye + sgn * 26)]
            if dead:
                c.line([(150, y), (300, y)], T_, 8)
                c.line([(372, y), (wx, y), (wx, ye + sgn * 26)], (0.32, 0.40, 0.46), 8)
                c.line([(300, y), (322, y - 20)], T_, 8)
                c.line([(372, y), (350, y + 20)], (0.32, 0.40, 0.46), 8)
            else:
                c.line(pts, T_, 8)
            # eye
            c.circ(108, y, 54, fill=(0.94, 0.96, 0.97))
            c.circ(108 + 10, y, 25, fill=SENSE)
            c.circ(108 + 14, y, 11, fill=INK)
            z = (u - 0.24) / 0.20
            if 0 < z < 1:
                Lg = 0.36 if dead else 1
                q = min(z, Lg)
                L1, L2 = wx - 160, abs(y - ye) - 26
                s = q * (L1 + L2)
                p = (160 + s, y) if s < L1 else (wx, y - sgn * (s - L1))
                if not dead or z < 0.36:
                    c.circ(*p, 19, fill=O_)
            if dead and 0.31 < u < 0.86:
                cross(c, 336, y, 24, O_, 9)
        fr.append(c.arr())
    j = int(0.62 * NF)
    write_gif(fr[j:] + fr[:j], GIF + 'E3_topic5_opener.gif', 14, 64, dither='none')

# FIGURE E3_topic5_broken_wire.gif : slide "A broken wire: silent, or loud?"
if do('wire'):
    W, H = 1240, 780
    NF = 120
    fr = []
    ang = [0.0, 0.0]
    for k in range(NF):
        c = Cv(W, H)
        cut = k >= 34
        press = 74 <= k < 104
        for i in (0, 1):
            y0 = i * 395
            c.rrect(1, y0 + 1, W - 2, 382, 18, fill=LT)
            c.text(28, y0 + 52, ('Pressing the button sends a signal: "stop"', 'Pressing the button cuts the current: no current, no driving')[i], 38, (ACT, SENSE)[i], True)
            y = y0 + 160
            flow = (press and not cut) if i == 0 else (not press and not cut)
            drives = (not (press and not cut)) if i == 0 else flow
            # circuit
            wc = AMB if flow else (0.62, 0.68, 0.73)
            c.rrect(50, y - 42, 96, 84, 8, fill=INK)
            c.text(98, y + 14, '+  −', 42, WHITE, True, 'c')
            c.line([(146, y), (330, y)], AMB if (flow or i == 1 and not press or i == 1) else (0.62, 0.68, 0.73), 8)
            closed = press if i == 0 else not press
            c.line([(470, y), (590, y)], AMB if i == 1 and not press else wc, 8)
            c.line([(660, y), (790, y)], wc, 8)
            if cut:
                c.line([(590, y), (612, y - 24)], AMB if i == 1 and not press else wc, 8)
                c.line([(660, y), (638, y + 24)], wc, 8)
                c.text(625, y - 48, 'broken', 34, ACT, True, 'c')
            else:
                c.line([(590, y), (660, y)], wc, 8)
            # button
            c.rrect(330, y - 8, 140, 58, 8, fill=AMB)
            down = 14 if press else 0
            c.rrect(352, y - 58 + down, 96, 46, 18, fill=(0.82, 0.18, 0.12))
            c.text(400, y + 88, 'pressed' if press else 'stop button', 32, ACT if press else GRY, press, 'c')
            # receiver
            c.rrect(790, y - 46, 170, 92, 10, fill=THINK)
            c.text(875, y + 12, 'drive', 36, WHITE, True, 'c')
            if flow:
                for q in range(7):
                    x = 150 + ((q * 72 + k * 13) % 640)
                    if not (330 < x < 470):
                        c.circ(x, y, 7, fill=WHITE, stroke=DAMB, w=3)
            # cart on a road
            ang[i] += 16 if drives else 0
            cart(c, 1160, y, 1.35)
            for q in range(4):
                xx = 1010 + ((q * 70 - ang[i]) % 230)
                c.line([(xx, y + 62), (xx + 34, y + 62)], GRY, 6)
            c.text(1110, y + 104, 'drives' if drives else 'stands', 34, INK if drives else GRN, True, 'c')
            if not cut:
                t = 'Everything works.'
                col = GRY
            elif i == 0:
                t, col = ('The wire is broken. The cart drives on, and there is no sign of the fault.', INK) if not press else ('The button is pressed. The cart drives on.', ACT)
                if k >= 104:
                    t, col = 'The fault was silent. It appears when the button is needed.', ACT
            else:
                t, col = 'The wire is broken. The cart stops. The fault is loud.', GRN
            c.text(28, y0 + 340, t, 37, col, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E3_topic5_broken_wire.gif', 14, 64, dither='none', hold_last=30)

# FIGURE E3_topic5_hidden_fault.gif : slide "How long does a silent fault wait?"
if do('hidden'):
    W, H = 1240, 700
    NF = 96
    X = lambda d: 60 + d / 730 * 1120
    ROW = [('Tested once a year', 140, 365, '225 days without protection'), ('Tested every morning', 140, 141, 'less than 1 day'), ('The fault stops the robot by itself', 140, 140, '0 days')]
    fr = []
    for k in range(NF):
        t = min(730, k / (NF - 12) * 730)
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        for i, (n, f0, f1, r) in enumerate(ROW):
            y = 60 + i * 200
            c.text(60, y, n, 38, INK, True)
            c.rrect(X(0), y + 26, X(730) - X(0), 48, 4, fill=(0.88, 0.91, 0.93))
            c.rrect(X(0), y + 26, max(1, X(min(t, f0)) - X(0)), 48, 4, fill=GRN, a=0.75)
            if t > f0:
                c.rrect(X(f0), y + 26, max(6, X(min(t, f1)) - X(f0)), 48, 1, fill=ACT)
            if t > f1:
                c.rrect(X(f1) + (6 if f1 - f0 < 5 else 0), y + 26, X(t) - X(f1) - (6 if f1 - f0 < 5 else 0), 48, 1, fill=GRN, a=0.75)
                c.text(X(f1) + 22 if i == 0 else X(f0) + 22, y + 122, r, 38, ACT if i == 0 else GRN, True, 'r' if 0 else 'l')
            if i == 0:
                for d in (0, 365, 730):
                    if t >= d:
                        c.line([(X(d), y + 16), (X(d), y + 84)], INK, 7)
                c.text(X(0), y + 122, 'test', 32, GRY)
                if t >= 365:
                    c.text(X(365) - 8, y + 122, 'test', 32, GRY, al='r')
            if i == 1:
                for d in range(0, int(t) + 1, 15):
                    c.line([(X(d), y + 66), (X(d), y + 82)], INK, 2)
            if t >= f0 and i == 0:
                c.arrow(X(f0), y - 4 if 0 else y + 108, X(f0), y + 78, ACT, 5, 18)
                c.text(X(f0) + 14, y + 122, 'breaks', 34, ACT, True)
        c.line([(X(t), 40), (X(t), 640)], INK, 3, dash=[10, 8]) if t < 730 else 0
        c.text(X(0), 676, 'day 0', 32, GRY)
        c.text(X(365), 676, 'after 1 year', 32, GRY, al='c')
        c.text(X(730), 676, 'after 2 years', 32, GRY, al='r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E3_topic5_hidden_fault.gif', 14, 64, dither='none', hold_last=30)

# FIGURE E3_topic5_common_cause.gif : slide "One cause can blind both"
if do('common'):
    W, H = 1240, 780
    NF = 90
    fr = []
    ROW = [
        ('Dirt on scanner A', 'B still sees the person', True),
        ('Steam in the corridor', 'A and B are blind for the same reason', False),
        ('Laser and touch strip', 'steam blinds the laser, the strip still feels', True),
    ]
    XP = 900
    for k in range(NF):
        c = Cv(W, H)
        for i, (n, sub, ok) in enumerate(ROW):
            y0 = i * 262
            c.rrect(1, y0 + 1, W - 2, 252, 18, fill=LT)
            c.text(26, y0 + 48, n, 38, INK, True)
            y = y0 + 158
            c.line([(26, y + 62), (W - 26, y + 62)], LINE, 4)
            t = k / 70
            x = 150 + 760 * min(t, 1)
            end = {0: 700, 1: XP - 24, 2: XP - 24}[i]
            xs = min(x, end)
            still = x >= end
            steam = i > 0
            if steam:
                for col, rr in (((.62, .69, .75), 45), ((.84, .88, .91), 41)):  # a grey edge, so that the steam can be seen on white paper too
                    for q in range(9):
                        c.circ(420 + q * 60 + 8 * s_(k * 0.2 + q), y + 6 + 11 * s_(q * 1.7 + k * 0.1), rr, fill=col)
                c.text(300, y - 6, 'steam', 32, GRY, al='c')
            # sight
            for j, dy in enumerate((-16, 16)):
                seen = (i == 0 and j == 1) or (i == 2 and j == 1 and False)
                if i == 2 and j == 1:
                    continue
                L = 240 if seen else 60
                poly(c, [(xs, y + dy), (xs + L, y + dy - L * 0.16), (xs + L, y + dy + L * 0.16)], SENSE if seen else GRY, 0.28 if seen else 0.18)
            cart(c, xs, y, 1.2)
            if i == 2:
                c.rrect(xs - 2, y - 27, 9, 54, 3, fill=AMB)
            for j, dy in enumerate((-16, 16)):
                if i == 2 and j == 1:
                    continue
                c.circ(xs - 6, y + dy, 9, fill=SENSE if i == 0 and j == 1 else (0.45, 0.45, 0.45), stroke=WHITE, w=2)
            if i == 0:
                c.circ(xs - 4, y - 16, 13, fill=(0.42, 0.30, 0.18), a=0.9)
            pers(c, XP, y, 24)
            if still:
                tx = {0: 'stands before the person', 1: 'contact', 2: 'soft touch, then it stands'}[i]
                c.text(1214, y0 + 48, tx, 38, {0: GRN, 1: ACT, 2: DAMB}[i], True, 'r')
            c.text(26, y0 + 88, sub, 33, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E3_topic5_common_cause.gif', 14, 64, dither='none', hold_last=26)


def node(c, x, y, w, h, L, col, kind='goal', size=33, head=None, tcol=None):
    """box of a safety case: goal = rectangle, way = slanted box, proof = round box, note = open box"""
    if kind == 'way':
        poly(c, [(x + 24, y), (x + w, y), (x + w - 24, y + h), (x, y + h)], col, 0.16)
        c.line([(x + 24, y), (x + w, y), (x + w - 24, y + h), (x, y + h)], col, 4, close=True)
    else:
        r = {'goal': 8, 'proof': h / 2 - 1, 'note': 26}[kind]
        c.rrect(x, y, w, h, r, fill=WHITE)
        c.rrect(x, y, w, h, r, fill=col, a=0.14, stroke=None)
        c.rrect(x, y, w, h, r, stroke=col, lw=4)
    n = len(L) + (1 if head else 0)
    st = size * 1.16
    yy = y + h / 2 - (n - 1) * st / 2 + size * 0.34
    if head:
        c.text(x + w / 2, yy, head, size, tcol or col, True, 'c')
        yy += st
    for q in L:
        c.text(x + w / 2, yy, q, size, INK, False, 'c')
        yy += st


# FIGURE E3_topic5_claim.png : slide "Claim, reasons, evidence"
if do('claim'):
    W, H = 1240, 800
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 20, fill=LT)
    node(c, 200, 24, 840, 142, ['In the corridor the cart stands before it reaches', 'a person who is already there.'], THINK, head='Claim', size=36)
    K = [
        ('It sees the person', ['30 trials: standing,', 'sitting, wheelchair,', 'dark clothes']),
        ('It stops early enough', ['30 brakings: empty', 'and full, dry and', 'wet floor']),
        ('It stops if a part fails', ['12 faults made', 'on purpose,', 'one after the other']),
    ]
    for i, (a, b) in enumerate(K):
        x = 34 + i * 398
        c.line([(620, 166), (620, 190), (x + 188, 190), (x + 188, 220)], GRY, 4)
        node(c, x, 220, 376, 120, [a], SENSE, head='Reason', size=36)
        c.line([(x + 188, 340), (x + 188, 392)], GRY, 4)
        node(c, x, 392, 376, 206, b, GRN, 'proof' if 0 else 'note', head='Evidence', size=34)
    node(c, 34, 636, 1172, 128, ['people who step out of a door in front of it; stairs; a person lying on the floor'], ACT, 'note', head='Not covered by this evidence', size=33)
    save(c, 'E3_topic5_claim.png')

# FIGURE E3_G4_levels.png : required and achieved level on one scale
if do('levels'):
    W, H = 1240, 620
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 20, fill=LT)
    X = lambda p: 70 + (-4 - math.log10(p)) / 4 * 1100
    B = [('a', 1e-4, 1e-5), ('b', 1e-5, 3e-6), ('c', 3e-6, 1e-6), ('d', 1e-6, 1e-7), ('e', 1e-7, 1e-8)]
    for i, (n, p, q) in enumerate(B):
        g = i / 4
        c.rrect(X(p) + 2, 250, X(q) - X(p) - 4, 92, 6, fill=tuple(np.array((0.99, 0.88, 0.66)) * (1 - g) + np.array((0.86, 0.30, 0.16)) * g))
        c.text((X(p) + X(q)) / 2, 312, n, 50, WHITE if i > 2 else INK, True, 'c')
    for e in range(4, 9):
        x = X(10.0**-e)
        c.line([(x, 342), (x, 356)], GRY, 4)
        c.text(x, 394, '10', 34, GRY, al='c')
        c.text(x + 18, 376, f'−{e}', 24, GRY)
    c.text(620, 440, 'dangerous failures of the whole safety function per hour', 34, GRY, al='c')
    c.text(620, 480, '(further right: rarer)', 32, GRY, al='c')
    c.line([(X(1e-6), 236), (X(1e-6), 212), (X(1e-7), 212), (X(1e-7), 236)], THINK, 6)
    c.text(X(1e-7) + 8, 196, 'required: d', 38, THINK, True, 'r')
    for p, t, col, dx in ((4.05e-6, 'design 1: band b, not enough', ACT, -170), (5.5e-7, 'design 2: band d', GRN, 80)):
        x = X(p)
        c.arrow(x, 96, x, 246, col, 6, 22) if p > 1e-6 else c.arrow(x, 130, x, 246, col, 6, 22)
        c.text(x + dx, 78 if p > 1e-6 else 112, t, 38, col, True, 'c') if p > 1e-6 else c.text(x + 60, 60, t, 38, col, True, 'c')
        if p < 1e-6:
            c.line([(x, 76), (x, 130)], col, 6)
    c.text(620, 560, 'Design 1: one brake. Design 2: two brakes that are tested.', 36, INK, True, 'c')
    save(c, 'E3_G4_levels.png')

# FIGURE E3_G5_architectures.png : three structures
if do('archi'):
    W, H = 1240, 800
    c = Cv(W, H)
    R = [
        ('One channel', ['One fault can switch', 'the protection off.'], 1),
        ('One channel and a tester', ['The fault is found', 'at the next test.'], 2),
        ('Two channels that compare', ['After one fault the', 'other channel still stops,', 'and the difference', 'shows the fault.'], 3),
    ]

    def bx(x, y, t, col, w=170, h=62):
        c.rrect(x, y - h / 2, w, h, 9, fill=col)
        c.text(x + w / 2, y + 11, t, 33, WHITE, True, 'c')

    for (n, t, m), y0, h in zip(R, (0, 216, 456), (206, 230, 343)):
        c.rrect(1, y0 + 1, W - 2, h, 18, fill=LT)
        c.text(28, y0 + 50, n, 38, INK, True)
        lines(c, 28, y0 + 96, t, 34, GRY)
        ys = [y0 + 100] if m == 1 else [y0 + 88] if m == 2 else [y0 + 100, y0 + 250]
        for y in ys:
            xb = 520
            bx(xb, y, 'sensor', SENSE)
            c.arrow(xb + 170, y, xb + 246, y, INK, 5, 18)
            bx(xb + 246, y, 'logic', THINK)
            c.arrow(xb + 416, y, xb + 492, y, INK, 5, 18)
            bx(xb + 492, y, 'brake', ACT)
        if m == 2:
            c.rrect(520, y0 + 154, 662, 54, 9, stroke=AMB, lw=5, fill=WHITE)
            c.text(851, y0 + 192, 'tester: does each part still answer?', 33, DAMB, True, 'c')
            for x in (605, 851, 1097):
                c.arrow(x, y0 + 154, x, y0 + 122, AMB, 6, 18)
        if m == 3:
            c.arrow(851, y0 + 176, 851, y0 + 134, AMB, 7, 20)
            c.arrow(851, y0 + 176, 851, y0 + 216, AMB, 7, 20)
            c.text(880, y0 + 188, 'compare', 34, DAMB, True)
    save(c, 'E3_G5_architectures.png')

# FIGURE E3_G6_safety_case.png
if do('case'):
    W, H = 1840, 1010
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 20, fill=LT)
    L4 = lambda pts: c.line(pts, GRY, 4)
    node(c, 560, 26, 720, 112, ['The remaining risk of contact in corridor K1 is acceptable'], THINK, head='G1  Claim', size=30)
    node(c, 30, 26, 440, 112, ['corridor K1, 1.0 m/s, 20 kg,', 'floor dry or wet'], GRY, 'note', head='Valid for', size=28, tcol=INK)
    node(c, 1370, 26, 440, 112, ['walkers up to 1.6 m/s;', 'nobody lies on the floor'], GRY, 'note', head='Assumed', size=28, tcol=INK)
    c.line([(470, 82), (560, 82)], GRY, 4, dash=[10, 9])
    c.line([(1280, 82), (1370, 82)], GRY, 4, dash=[10, 9])
    L4([(920, 138), (920, 176)])
    node(c, 580, 176, 680, 76, ['one reason for each hazard, and one for faults'], AMB, 'way', size=28)
    G = [
        ('G2', ['A person in the corridor', 'is seen in time'], [('E1', ['240 trials, 8 groups: all', 'seen from 5.0 m or more'])], None),
        ('G3', ['The cart stands within', 'the planned way and time'], [('E2', ['60 brakings, at most:', '1.18 m (limit 1.25 m)', 'and 2.1 s (limit 2.25 s)'])], None),
        ('G4', ['The stop function works', 'when a part fails'], [('E3', ['achieved level reaches', 'the required level']), ('E4', ['12 faults on purpose:', '12 stops, no new start'])], None),
        ('G5', ['The first three stay true', 'after repairs and updates'], [('E5', ['daily test, list of', 'changes, new tests'])], None),
    ]
    xs = [30, 480, 930, 1380]
    c.line([(920, 252), (920, 288)], GRY, 4)
    c.line([(xs[0] + 215, 288), (xs[3] + 215, 288)], GRY, 4)
    for x, (n, t, E, _) in zip(xs, G):
        L4([(x + 215, 288), (x + 215, 318)])
        node(c, x, 318, 430, 128, t, SENSE, head=n, size=31)
        for j, (e, q) in enumerate(E):
            y = 494 + j * 174
            L4([(x + 215, 446 if j == 0 else y - 34), (x + 215, y)])
            node(c, x, y, 430, 140 if len(q) < 3 else 176, q, GRN, 'note', head=e, size=31)
    node(c, 30, 850, 1780, 132, ['a child on the floor; a wheelchair from the side; two people at once; the scanner after one winter; what happens if the daily test is skipped'], ACT, 'note', head='Doubts: what would show that G1 is wrong?', size=31)
    c.text(40, 740, 'All numbers in this example are invented.', 32, GRY)
    save(c, 'E3_G6_safety_case.png')

# FIGURE E3_G8_no_solution.png
if do('nosol'):
    W, H = 1240, 800
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, 214, 18, fill=LT)
    c.rrect(40, 40, 26, 140, 2, fill=INK)
    c.text(84, 66, 'wall', 32, GRY)
    cart(c, 250, 126, 1.5)
    pers(c, 560, 126, 26)
    c.arrow(520, 126, 440, 126, AMB, 7, 22)
    c.text(620, 80, 'The person comes with 1.6 m/s, gap 1 m.', 33, INK, True)
    c.text(620, 124, 'The rule asks for −0.9 m/s: backwards.', 33, ACT, True)
    c.text(620, 168, 'Behind the cart is a wall.', 33, INK, True)
    c.rrect(1, 230, W - 2, 568, 18, fill=LT)
    X = lambda g_: 130 + g_ / 4 * 1070
    Y = lambda v: 515 - v / 1.6 * 225
    c.rrect(X(0), Y(0), X(1.9) - X(0), Y(-1.5) - Y(0), 1, fill=ACT, a=0.14)
    for v in (-1, 0, 1):
        c.line([(X(0), Y(v)), (X(4), Y(v))], INK if v == 0 else LINE, 4 if v == 0 else 2)
        c.text(X(0) - 14, Y(v) + 12, str(v).replace('-', '−'), 32, GRY, al='r')
    c.text(30, 276, 'fastest allowed speed (m/s)', 32, GRY)
    for w, col, n in ((0, SENSE, 'person stands'), (1.6, ACT, 'person comes')):
        P = [(X(g_), Y(min(1.5, g_ - 0.3 - w))) for g_ in np.linspace(max(0, 0.3 + w - 1.45), 4, 80)]
        c.line(P, col, 8)
    c.text(X(1.35), Y(1.25), 'person stands', 34, SENSE, True, 'r')
    c.text(X(2.8), Y(0.5), 'person comes', 34, ACT, True, 'l')
    c.text(X(1.98), Y(-0.28), 'person closer than 1.9 m:', 34, ACT, True)
    c.text(X(1.98), Y(-0.55), 'even standing still breaks the rule', 34, ACT, True)
    c.circ(X(1), Y(-0.9), 15, fill=INK)
    c.text(X(1) + 28, Y(-0.9) + 10, '1 m, −0.9 m/s', 34, INK, True)
    for g_ in range(5):
        c.text(X(g_), 784, f'{g_} m', 32, GRY, al='c')
    c.text(X(2.5), 784, 'gap', 32, GRY, al='c')
    save(c, 'E3_G8_no_solution.png')
