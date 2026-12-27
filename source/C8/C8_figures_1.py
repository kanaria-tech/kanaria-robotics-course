"""C8: pictures of the opening and of the topics C8.1 to C8.3.
    .venv/bin/python C8/C8_figures_1.py [name ...]        without names: all"""
import os
import sys

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from C8_draw import *  # noqa: E402,F403

todo = sys.argv[1:]
do = lambda n: not todo or n in todo
M = NUM['museum']

if do('opening_job'):
    c = card(1240, 690)
    v = Plan(c, 34, 26, 63.5)
    for y, d in ((7.55, -90), (2.25, 90)):
        X, Y = v((8, y))
        c.arrow(X - 40, Y, *v((3.6, y)), GRN, 5, 18)
        c.arrow(X + 40, Y, *v((12.2, y)), REDA, 5, 18)
        v.bot(8, y, d)
        c.text(X + 34, Y - 26, '?', 44, THINK, True)
    x = 1068
    c.text(x, 80, 'From the', 30, INK)
    c.text(x, 114, 'north hall:', 30, INK, True)
    c.text(x, 150, 'west is on', 30, INK)
    c.text(x, 184, 'the right', 30, INK, True)
    c.text(x, 500, 'From the', 30, INK)
    c.text(x, 534, 'south hall:', 30, INK, True)
    c.text(x, 570, 'west is on', 30, INK)
    c.text(x, 604, 'the left', 30, INK, True)
    save(c, 'opening_job')

if do('opening_loop'):
    c = card(1240, 520)
    for x, w, t, u, col in ((40, 330, 'Answer', '“statue”', SENSE), (455, 330, 'Belief', 'north 80%', THINK), (870, 330, 'Action', 'look? go? ask?', ACT)):
        c.rrect(x, 80, w, 180, 20, fill=col)
        c.text(x + w / 2, 156, t, 46, WHITE, True, al='c')
        c.text(x + w / 2, 214, u, 36, WHITE, al='c')
    c.arrow(376, 170, 449, 170, INK, 7, 26)
    c.arrow(791, 170, 864, 170, INK, 7, 26)
    c.text(412, 56, 'lecture C3', 34, THINK, True, al='c')
    c.text(828, 56, 'today', 38, ACT, True, al='c')
    k = [(1035, 268), (1035, 350), (205, 350)]
    c.line(k, GRY, 6)
    c.arrow(205, 350, 205, 268, GRY, 6, 24)
    c.text(620, 336, 'look once more', 34, INK, al='c')
    c.text(1035, 440, 'needs prices:', 34, INK, True, al='c')
    c.text(1035, 484, 'a look, a mistake, a question', 32, INK, al='c')
    c.arrow(1120, 405, 1120, 270, ACT, 6, 22)
    c.text(205, 440, 'sensor and noise', 34, INK, True, al='c')
    c.text(205, 484, 'right in 80 of 100 looks', 32, INK, al='c')
    c.text(620, 440, 'rule of Bayes', 34, INK, True, al='c')
    c.text(620, 484, 'how sure am I?', 32, INK, al='c')
    save(c, 'opening_loop')

# ------------------------------------------------------------------------------------------------ C8.1
if do('topic1_opener'):
    c = night()
    v = Plan(c, 40, 160, 66, dark=True, names=False, wings=False)
    for y, d in ((7.5, -90), (2.35, 90)):
        X, Y = v((8, y))
        c.circ(X, Y, 62, fill=mix(THINK, WHITE, 0.25), a=0.55)
        v.bot(8, y, d, 30, body=WHITE)
        c.text(X + 82, Y + 24, '50%', 62, WHITE, True)
    save(c, 'topic1_opener')

if do('topic1_scan'):
    from C4_shared_slam_2d import EXH, STUBS, WALLS, cast, pts, rbox
    # both exhibits stand on the same kind of base here (in C4 the bases have different shapes); the laser sees only the base
    SEG = WALLS + STUBS + sum((v for k, v in EXH.items() if k not in ('statue', 'vase')), []) + rbox(8.0, 9.4, 0.7, 0.7, 0) + rbox(8.0, 0.6, 0.7, 0.7, 0)
    c = card(1240, 560)
    ang = np.radians(np.arange(-135, 135.1, 270 / 89))
    r = np.random.default_rng(4)
    clean = [cast(p, ang, SEG, 3.5) for p in ((8.0, 7.9, math.pi / 2), (8.0, 2.1, -math.pi / 2))]
    print('largest difference of the two scans without noise (m):', float(np.nanmax(abs(clean[0] - clean[1]))))
    for i, (x, y, th, t) in enumerate(((8.0, 7.9, math.pi / 2, 'north hall'), (8.0, 2.1, -math.pi / 2, 'south hall'))):
        z = cast((x, y, th), ang, SEG, 3.5) + r.normal(size=90) * 0.05
        ox, oy, m = 320 + 600 * i, 350, 80
        c.rrect(ox - 290, 74, 580, 460, 14, fill=WHITE)
        c.text(ox, 52, 'scan in the ' + t, 34, INK, True, al='c')
        P = pts(z, ang)
        for a, b in P:
            if math.hypot(a, b) < 3.45:
                X, Y = ox - b * m, oy - a * m
                c.line([(ox, oy), (X, Y)], SENSE, 1, 0.25)
                c.circ(X, Y, 5, fill=SENSE)
        c.bot(ox, oy, -math.pi / 2, 24)
    save(c, 'topic1_scan')

if do('topic1_start'):
    c = card(1240, 600)
    beliefs(c, 60, 420, 520, 330, 0.5, 34)
    c.text(660, 120, 'One hall is true.', 38, INK, True)
    c.text(660, 172, 'The robot does not know which.', 36, INK)
    c.text(660, 262, 'So it writes down both,', 36, THINK, True)
    c.text(660, 310, 'each with a number.', 36, THINK, True)
    c.text(660, 400, 'Together they are always 100%.', 36, INK)
    c.text(660, 452, 'These numbers are its belief.', 36, INK)
    save(c, 'topic1_start')


def hundred(c, x, y, s, n_statue, n_vase, icon, title):
    """50 evenings in one hall as a field of 10 x 5 squares; first those with the answer statue"""
    c.text(x, y - 22, title, 34, INK, True)
    for i in range(50):
        X, Y = x + (i % 10) * s, y + (i // 10) * s
        st = i < n_statue
        c.rrect(X, Y, s - 6, s - 6, 5, fill=SENSE if st else mix(SENSE, WHITE, 0.72))
        if not st:
            c.line([(X + 10, Y + s - 16), (X + s - 16, Y + 10)], WHITE, 4)


if do('topic1_count'):
    c = card(1240, 690)
    hundred(c, 60, 100, 50, 40, 10, statue, '50 evenings in the north')
    hundred(c, 660, 100, 50, 10, 40, vase, '50 evenings in the south')
    c.text(60, 398, '40 times “statue”, 10 times “vase”', 34, INK)
    c.text(660, 398, '10 times “statue”, 40 times “vase”', 34, INK)
    c.line([(60, 440), (1180, 440)], LINE, 3)
    c.text(60, 500, '“statue” was heard on 40 + 10 = 50 evenings.', 36, SENSE, True)
    c.text(60, 556, 'On 40 of these 50 it stood in the north:', 36, INK)
    c.text(60, 630, '40 of 50 = 80%', 58, THINK, True)
    c.rrect(760, 520, 38, 38, 5, fill=SENSE)
    c.text(815, 550, 'answer “statue”', 32, INK)
    c.rrect(760, 580, 38, 38, 5, fill=mix(SENSE, WHITE, 0.72))
    c.line([(770, 608), (788, 590)], WHITE, 4)
    c.text(815, 610, 'answer “vase”', 32, INK)
    save(c, 'topic1_count')

if do('topic1_second'):
    c = card(1240, 690)
    rows = [('no look', 50, 50, '50%'), ('“statue”', 40, 10, '80%'), ('“statue” again', 32, 2, '94%')]
    c.text(300, 62, 'evenings left: north', 32, INK, True)
    c.text(1130, 62, 'belief: north', 32, THINK, True, al='c')
    c.text(690, 62, 'south', 32, INK, True)
    for i, (t, a, b, p) in enumerate(rows):
        y = 100 + i * 192
        c.text(40, y + 80, t, 36, SENSE if i else INK, True)
        for n, x in ((a, 300), (b, 690)):
            for j in range(n):
                X, Y = x + (j % 10) * 34, y + (j // 10) * 30
                c.rrect(X, Y, 29, 25, 4, fill=THINK if x == 300 else mix(THINK, WHITE, 0.45))
            c.text(x + 170 if n > 10 else x + 34 * n + 16, y + (30 * math.ceil(n / 10) + 30 if n > 10 else 23), str(n), 32, INK, True, al='c' if n > 10 else 'l')
        c.text(1138, y + 92, p, 62, THINK, True, al='c')
    save(c, 'topic1_second')

if do('topic1_lead'):
    c = card(1240, 620)
    ax = Axes(c, 130, 90, 1060, 400, -4.5, 4.5, 0, 100, 32)
    ax.frame(range(-4, 5), (0, 20, 50, 80, 100), 'lead: number of “statue” minus number of “vase”', 'belief: north', xf=lambda v: f'{v:+d}'.replace('-', '−') if v else '0', yf=lambda v: f'{v}%')
    ks = list(range(-4, 5))
    ax.bars(ks, [100 * belief(k) for k in ks], 74, THINK)
    for k in ks:
        p = 100 * belief(k)
        X, Y = ax(k, p)
        c.text(X, Y - 14, f'{p:.0f}%' if 2 < p < 98 else f'{p:.1f}%', 32, INK, True, al='c')
    save(c, 'topic1_lead')

if do('topic1_same_answer'):
    c = card(1240, 640)
    for i, p in enumerate((52, 98)):
        x = 60 + i * 600
        c.rrect(x, 30, 540, 580, 14, fill=WHITE)
        c.text(x + 270, 84, f'belief: north {p}%', 38, THINK, True, al='c')
        c.text(x + 270, 134, 'answer: “probably north”', 34, INK, al='c')
        for j in range(100):
            X, Y = x + 75 + (j % 10) * 40, 164 + (j // 10) * 36
            good = j < p
            c.rrect(X, Y, 33, 29, 4, fill=mix(GRN, WHITE, 0.45) if good else REDA)
            if not good:
                c.line([(X + 9, Y + 7), (X + 24, Y + 22)], WHITE, 3.5)
                c.line([(X + 24, Y + 7), (X + 9, Y + 22)], WHITE, 3.5)
        c.text(x + 270, 580, f'{100 - p} of 100 evenings end in the alarm', 32, REDA, True, al='c')
    save(c, 'topic1_same_answer')

# ------------------------------------------------------------------------------------------------ C8.2
if do('topic2_opener'):
    c = night()
    for i, (v, t, col) in enumerate(((10, 'look', SENSE), (90, 'ask', AMB), (240, 'give up', GRY), (600, 'wrong side', REDA))):
        X, h = 170 + i * 265, 780 * v / 600
        col = mix(col, WHITE, 0.15)
        c.rrect(X - 85, 960 - h, 170, h, min(12, h / 2), fill=col)
        c.text(X, 930 - h, f'{v} s', 54, WHITE, True, al='c')
        c.text(X, 1030, t, 46, WHITE, al='c')
    save(c, 'topic2_opener')

if do('topic2_expected'):
    c = card(1240, 640)
    c.text(50, 66, '100 evenings, belief 80%, it goes at once', 38, INK, True)
    for j in range(100):
        X, Y = 50 + (j % 20) * 34, 100 + (j // 20) * 42
        good = j < 80
        c.rrect(X, Y, 28, 34, 4, fill=mix(GRN, WHITE, 0.45) if good else REDA)
        if not good:
            c.line([(X + 8, Y + 10), (X + 21, Y + 24)], WHITE, 3.5)
            c.line([(X + 21, Y + 10), (X + 8, Y + 24)], WHITE, 3.5)
    tick(c, 790, 150, 22)
    c.text(830, 162, '80 times: workshop, 0 s', 34, INK)
    tick(c, 790, 262, 22, False)
    c.text(830, 274, '20 times: alarm, 600 s', 34, INK)
    c.line([(50, 345), (1190, 345)], LINE, 3)
    c.text(50, 412, 'All together', 34, INK)
    c.text(330, 412, '20 × 600 s = 12,000 s', 40, REDA, True)
    c.text(50, 480, 'For one evening', 34, INK)
    c.text(330, 480, '12,000 s / 100 = 120 s', 40, REDA, True)
    c.text(50, 566, 'Shorter:', 34, INK)
    c.text(330, 570, '0.20 × 600 s = 120 s', 48, INK, True)
    save(c, 'topic2_expected')

if do('topic2_ask'):
    c = card(1240, 690)
    ax = Axes(c, 130, 80, 1060, 470, 50, 100, 0, 310, 32)
    ax.frame((50, 60, 70, 80, 85, 90, 100), (0, 90, 240, 300), 'belief in the more likely hall', 'price on average', xf=lambda v: f'{v}%', yf=lambda v: f'{v} s')
    b = np.linspace(50, 100, 60)
    ax.line(b, (100 - b) * 6, ACT, 7)
    ax.line((50, 100), (90, 90), AMB, 7)
    ax.line((50, 100), (240, 240), GRY, 5, dash=[12, 12])
    lo = np.minimum((100 - b) * 6, 90)
    X, Y = ax(85, 90)
    c.line([(X, Y), (X, ax(85, 0)[1])], INK, 3, dash=[4, 9])
    c.circ(X, Y, 13, fill=INK)
    c.text(*ax(69.5, 200), 'go now', 38, ACT, True)
    c.text(*ax(51, 98), 'ask the guard', 38, (0.72, 0.46, 0.05), True)
    c.text(*ax(79, 248), 'give up', 34, GRY, True)
    c.text(X - 20, Y + 90, 'ask', 36, (0.72, 0.46, 0.05), True, al='r')
    c.text(X + 20, Y + 90, 'go', 36, ACT, True)
    save(c, 'topic2_ask')

if do('topic2_unlikely'):
    c = card(1240, 640)
    # a hall from above: perhaps a glass case in the straight way
    c.rrect(40, 40, 1160, 330, 8, fill=WHITE, stroke=INK, lw=4)
    c.bot(110, 205, 0, 30)
    c.arrow(160, 205, 1110, 205, ACT, 6, 24)
    c.line([(150, 185), (420, 100), (760, 100), (1080, 180)], GRN, 6, dash=[14, 12])
    c.rrect(530, 150, 130, 110, 6, fill=SENSE, a=0.22, stroke=SENSE, lw=4)
    c.text(595, 220, '?', 60, SENSE, True, al='c')
    c.text(595, 300, 'a glass case? belief 5%', 32, SENSE, True, al='c')
    c.text(420, 86, 'around it: 20 s more', 32, GRN, True)
    c.text(890, 250, 'straight on', 32, ACT, True)
    c.text(40, 440, 'Straight on:', 36, INK, True)
    c.text(300, 440, '5% × 2,000 s = 100 s', 40, ACT, True)
    c.text(720, 440, 'a broken case costs 2,000 s', 32, GRY)
    c.text(40, 506, 'Around it:', 36, INK, True)
    c.text(300, 506, '20 s, always', 40, GRN, True)
    c.text(40, 588, 'The border lies at 20 / 2,000 = 1%. Above 1% it drives around.', 36, INK, True)
    save(c, 'topic2_unlikely')

if do('topic2_who'):
    c = card(1240, 560)
    ax = Axes(c, 400, 60, 760, 330, 50, 100, 0, 3, 32)
    for i, (m, b) in enumerate(((300, 70.0), (600, 85.0), (1200, 92.5))):
        y = 60 + i * 120
        c.text(60, y + 52, f'mistake {m:,} s', 36, INK, i == 1)
        X0, Xb, X1 = ax(50, 0)[0], ax(b, 0)[0], ax(100, 0)[0]
        c.rrect(X0, y, Xb - X0 - 3, 78, 10, fill=AMB)
        c.rrect(Xb + 3, y, X1 - Xb - 3, 78, 10, fill=ACT)
        c.text((X0 + Xb) / 2, y + 52, 'ask', 36, INK, True, al='c')
        c.text((Xb + X1) / 2, y + 52, 'go', 36, WHITE, True, al='c')
        c.text(Xb, y + 108, f'{b:g}%', 32, INK, True, al='c')
    for p in (50, 60, 70, 80, 90, 100):
        X = ax(p, 0)[0]
        c.line([(X, 432), (X, 442)], GRY, 2)
        c.text(X, 474, f'{p}%', 32, GRY, al='c')
    c.text(780, 520, 'belief in the more likely hall', 34, INK, al='c')
    save(c, 'topic2_who')

# ------------------------------------------------------------------------------------------------ C8.3
if do('topic3_opener'):
    c = night()
    k = belief
    ax = Axes(c, 110, 200, 960, 760, 0, 5, 0, 100, 40)
    for p, t in ((98.46, 'go right'), (1.54, 'go left')):
        Y = ax(0, p)[1]
        c.line([(110, Y), (1070, Y)], mix(ACT, WHITE, 0.2), 6, dash=[16, 14])
        c.text(1070, Y - 22 if p > 50 else Y + 58, t, 52, mix(ACT, WHITE, 0.2), True, al='r')
    S = [0, -1, 0, 1, 2, 3]
    ax.line(range(6), [100 * k(s) for s in S], mix(THINK, WHITE, 0.35), 9)
    ax.dots(range(6), [100 * k(s) for s in S], 20, mix(THINK, WHITE, 0.35), WHITE)
    for i, s in enumerate(S):
        X, Y = ax(i, 100 * k(s))
        c.text(X + (6 if i < 5 else -20), Y + (72 if i != 1 else -34), f'{100 * k(s):.0f}%', 50, WHITE, True, al='c')
    c.text(590, 1090, '10 s for each look', 54, WHITE, al='c')
    save(c, 'topic3_opener')


def node(c, x, y, w, h, t, u, col, size=34, fg=WHITE):
    c.rrect(x, y, w, h, 16, fill=col)
    c.text(x + w / 2, y + (h * 0.44 if u else h / 2 + size * .33), t, size, fg, True, al='c')
    if u:
        c.text(x + w / 2, y + h * 0.44 + size * 1.05, u, size - 4, fg, al='c')


if do('topic3_once'):
    c = card(1240, 640)
    node(c, 30, 250, 220, 120, 'north 50%', 'no idea', THINK)
    c.arrow(252, 290, 398, 120, INK, 5, 20)
    c.arrow(252, 330, 398, 440, INK, 5, 20)
    node(c, 404, 50, 210, 110, 'go now', None, ACT)
    node(c, 404, 400, 210, 110, 'look once', '10 s', SENSE)
    c.arrow(620, 105, 838, 105, INK, 5, 20)
    c.text(850, 94, 'wrong on 50 of 100', 34, INK)
    c.text(850, 146, '300 s', 52, REDA, True)
    c.arrow(618, 435, 700, 370, INK, 5, 20)
    c.arrow(618, 475, 700, 540, INK, 5, 20)
    node(c, 706, 316, 200, 96, '“statue”', 'north 80%', THINK, 32)
    node(c, 706, 494, 200, 96, '“vase”', 'south 80%', THINK, 32)
    c.text(930, 350, 'go right', 34, ACT, True)
    c.text(930, 392, 'wrong on 20 of 100', 32, INK)
    c.text(930, 528, 'go left', 34, ACT, True)
    c.text(930, 570, 'wrong on 20 of 100', 32, INK)
    c.text(950, 470, '10 s + 120 s = 130 s', 34, REDA, True)
    c.line([(400, 250), (1200, 250)], LINE, 3)
    save(c, 'topic3_once')

if do('topic3_nothing'):
    c = card(1240, 600)
    node(c, 30, 230, 240, 120, 'north 98%', 'after a good hint', THINK, 34)
    c.arrow(274, 290, 352, 290, INK, 5, 20)
    node(c, 358, 235, 170, 110, 'look', '10 s', SENSE)
    c.arrow(532, 260, 640, 140, INK, 5, 20)
    c.arrow(532, 320, 640, 440, INK, 5, 20)
    b1, b2 = bayes(.98, True), bayes(.98, False)
    node(c, 646, 80, 260, 116, '“statue”', f'north {100 * b1:.1f}%', THINK)
    node(c, 646, 384, 260, 116, '“vase”', f'north {100 * b2:.1f}%', THINK)
    for y in (138, 442):
        c.arrow(910, y, 984, y, INK, 5, 20)
        node(c, 990, y - 52, 210, 104, 'go right', None, ACT)
    c.text(1095, 300, 'the same!', 40, ACT, True, al='c')
    save(c, 'topic3_nothing')

if do('topic3_three'):
    c = card(1240, 560)
    ax = Axes(c, 520, 30, 560, 470, 0, 130, 0, 3, 32)
    rows = [('go now', 0, 120.0, '120 s'), ('one more look, then go', 10, 120.0, '130 s'), ('look until the lead is three', 47.69 - 9.23, 9.23, '47.7 s')]
    for i, (t, a, b, u) in enumerate(rows):
        y = 60 + i * 142
        c.text(500, y + 58, t, 36, INK, i == 2, al='r')
        x0 = ax(0, 0)[0]
        xa, xb = ax(a, 0)[0], ax(a + b, 0)[0]
        if a:
            c.rrect(x0, y, xa - x0, 92, 5, fill=SENSE)
        c.rrect(xa + (3 if a else 0), y, xb - xa - 3, 92, 5, fill=REDA)
        c.text(xb + 16, y + 60, u, 42, INK, True)
    c.rrect(520, 480, 34, 34, 4, fill=SENSE)
    c.text(566, 508, 'looks', 32, INK)
    c.rrect(700, 480, 34, 34, 4, fill=REDA)
    c.text(746, 508, 'mistakes, on average', 32, INK)
    save(c, 'topic3_three')

if do('topic3_lead'):
    c = card(1240, 660)
    ax = Axes(c, 110, 80, 1100, 450, 0.4, 6.6, 0, 155, 32)
    S = M['stop_at_lead']
    ax.frame((1, 2, 3, 4, 5, 6), (0, 50, 100), 'it stops when one side leads by', 'average price of an evening (s)')
    for k in range(1, 7):
        q = S[str(k)]
        look, err = 10 * q['looks'], q['price'] - 10 * q['looks']
        ax.bars([k], [look], 104, SENSE)
        (X, Y), (_, Z) = ax(k, look + err), ax(k, look)
        if Z - Y > 1:
            c.rrect(X - 52, Y, 104, Z - Y, min(5, (Z - Y) / 2), fill=REDA)
        c.text(X, Y - 16, f"{q['price']:.1f} s" if k < 6 else f"{q['price']:.0f} s", 36, INK, k == 3, al='c')
    X, Y = ax(3, 57.7)
    c.rrect(X - 66, Y - 62, 132, ax(3, 0)[1] - Y + 74, 10, stroke=INK, lw=4)
    c.rrect(880, 60, 34, 34, 4, fill=REDA)
    c.text(926, 88, 'mistakes', 32, INK)
    c.rrect(880, 106, 34, 34, 4, fill=SENSE)
    c.text(926, 134, 'looks', 32, INK)
    save(c, 'topic3_lead')

if do('topic3_fixed'):
    c = card(1240, 640)
    ax = Axes(c, 110, 80, 1100, 440, 0, 12, 0, 160, 32)
    F = M['fixed_number']
    ax.frame((1, 3, 5, 7, 9, 11), (0, 50, 100), 'number of looks, decided before', 'average price of an evening (s)')
    ks = (1, 3, 5, 7, 9, 11)
    ax.bars(ks, [F[str(k)]['price'] for k in ks], 90, mix(GRY, WHITE, 0.35))
    for k in ks:
        X, Y = ax(k, F[str(k)]['price'])
        c.text(X, Y - 14, f"{F[str(k)]['price']:.0f} s" if k != 5 else '84.8 s', 34, INK, k == 5, al='c')
    ax.line((0, 12), (57.69, 57.69), THINK, 7)
    X, Y = ax(8.05, 57.69)
    c.rrect(300, 90, 690, 56, 10, fill=THINK)
    c.text(645, 130, 'line: stop at a lead of three, 57.7 s', 36, WHITE, True, al='c')
    save(c, 'topic3_fixed')

if do('topic3_dear'):
    c = card(1240, 640)
    P = M['price_of_a_mistake']
    ks = [60, 600, 6000, 60000]
    for i, m in enumerate(ks):
        y = 90 + i * 128
        q = P[str(m)]
        c.text(300, y + 58, f'{m:,} s', 40, REDA, True, al='r')
        w = 70 * q['looks']
        n = q['looks']
        c.rrect(340, y + 6, w, 80, 8, fill=SENSE)
        for j in range(1, int(n) + 1):
            c.line([(340 + 70 * j, y + 6), (340 + 70 * j, y + 86)], LT, 5)
        c.text(340 + w + 20, y + 58, f'{n:g} look{"s" if n != 1 else ""}' if n in (1, 10) else f'{n:.1f} looks', 40, INK, True)
    c.text(300, 60, 'price of a mistake', 34, INK, al='r')
    c.text(340, 60, 'looks on average, best rule without the guard', 34, INK)
    save(c, 'topic3_dear')

if do('topic3_camera'):
    c = card(1240, 640)
    ax = Axes(c, 120, 80, 1060, 440, 50, 100, 0, 310, 32)
    ax.frame((50, 60, 70, 80, 90, 100), (0, 90, 240, 300), 'share of the looks in which the camera is right', 'price of an evening', xf=lambda v: f'{v}%', yf=lambda v: f'{v} s')
    e = np.arange(0.505, 0.996, 0.005)
    y = [Best(eye=float(q), N=70).V[0] for q in e]
    ax.line(100 * e, y, SENSE, 7)
    ax.line((50, 100), (90, 90), AMB, 7)
    ax.line((50, 100), (240, 240), GRY, 5, dash=[14, 11])          # Best() without exits: the robot must choose a side in the end
    X, Y = ax(72.7, 90)
    c.circ(X, Y, 13, fill=INK)
    c.text(*ax(68, 150), 'look, then choose a side', 38, SENSE, True)
    c.text(*ax(88, 249), 'give up at once', 34, GRY, True)
    c.text(*ax(88, 98), 'ask at once', 36, (0.72, 0.46, 0.05), True)
    c.text(X - 14, Y + 46, '73%', 36, INK, True, al='r')
    save(c, 'topic3_camera')

if do('topic3_hidden'):
    c = card(1240, 690)
    for i, k in enumerate((3, 5)):
        D = {int(a): p for a, p in M['risk'][str(k)]['dist'].items()}
        y0 = 40 + i * 330
        ax = Axes(c, 100, y0 + 44, 1090, 190, 0, 720, 0, 60, 30)
        ax.frame((0, 100, 200, 300, 400, 500, 600, 700), (0, 50), '', '', yf=lambda v: f'{v}%', xf=lambda v: f'{v} s')
        c.text(120, y0 + 14, f'stop at a lead of {("three", "five")[i]}: {M["stop_at_lead"][str(k)]["price"]:.1f} s on average', 34, INK, True)
        for a, p in D.items():
            X, Y = ax(a, p)
            c.rrect(X - 12, Y, 24, max(2.5, ax(a, 0)[1] - Y), 1.2, fill=THINK if a < 500 else REDA)
        X, _ = ax(650, 0)
        s = 1.54 if k == 3 else 0.10
        c.text(X, y0 + 130, f'{s:.1f}% of the evenings', 32, REDA, True, al='c')
        c.arrow(X, y0 + 146, X, y0 + 206, REDA, 4, 16)
    save(c, 'topic3_hidden')
