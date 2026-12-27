"""Pictures of the topics B3.3 and B3.4.   .venv/bin/python B3/B3_figures_slip_and_jam.py name ...      without a name: all of them
turning edge signs alarms | drawer_question drawer_answer contacts jam_wedge soft_point play"""
from B3_draw import *


def moment(c, x, y, r, a0, a1, col, w=9):
    """a round arrow, from angle a0 to a1 (mathematics, counter-clockwise positive)"""
    n = 30
    q = [(x + r * c_(a0 + (a1 - a0) * i / n), y - r * s_(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
    c.line(q[:-3], col, w)
    c.arrow(*q[-6], *q[-1], col, w, 3.2 * w)


# FIGURE B3_topic3_turning_force.png
if do('turning'):
    W, H = 1240, 660
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k = 5.8
    tip = (430, 590)
    poly(c, [(24, 590), (870, 590), (870, H - 24), (24, H - 24)], BLOCK)
    c.line([(24, 590), (870, 590)], INK, 3)
    P = pin(c, tip, 0, k, long=88)
    # the finger pad, seen from its flat side
    m = P(0, 65)
    c.rrect(m[0] - 6 * k, m[1] - 15 * k, 12 * k, 30 * k, 8, fill=SENSE, a=0.9)
    c.circ(*m, 8, fill=WHITE)
    c.arrow(tip[0] + 210, tip[1] - 16, tip[0] + 66, tip[1] - 16, GRY, 13, 38)
    c.text(tip[0] + 224, tip[1] - 34, 'the block pushes', 36, INK)
    c.text(tip[0] + 224, tip[1] + 0, '', 36, INK)
    x = tip[0] - 150
    c.arrow(x, m[1], x, tip[1] - 4, INK, 4, 20)
    c.arrow(x, tip[1] - 4, x, m[1], INK, 4, 20)
    c.line([(x - 18, m[1]), (m[0] - 6 * k - 8, m[1])], INK, 2.5, dash=[8, 8])
    c.text(x - 18, (m[1] + tip[1]) / 2 + 8, '50 mm', 38, INK, True, 'r')
    moment(c, *m, 150, 0.9, -0.7, ACT)
    X = 800
    c.text(X, 80, '15 N × 0.05 m', 40, INK, True)
    c.text(X, 132, '= 0.75 Nm turn the pin', 40, ACT, True)
    c.text(X, 226, 'Two pads, 15 N of grip:', 36, INK)
    c.text(X, 272, 'they hold 0.13 Nm', 40, SENSE, True)
    c.text(X, 366, 'So the pin turns', 40, INK, True)
    c.text(X, 412, 'between the fingers.', 40, INK, True)
    save('B3_topic3_turning_force.png', c)

# FIGURE B3_topic3_edge_first.gif: where a round pad slips (theory of Cattaneo and Mindlin, B3.G9)
if do('edge'):
    W, H = 1240, 620
    fr = []
    n = 56
    R0 = 200
    for i in range(n):
        q = min(1.0, i / 44)
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        x, y = 300, 330
        shift = 0 if q < 1 else (i - 44) * 7
        ri = R0 * (1 - min(q, 1)) ** (1 / 3)
        c.circ(x + shift, y, R0, fill=CONE)
        if ri > 2:
            c.circ(x + shift, y, ri, fill=SENSE)
        c.circ(x + shift, y, R0, stroke=INK, w=4)
        area = round(100 * (ri / R0) ** 2)
        c.text(30, 54, 'The pad, seen through glass', 38, INK, True)
        X = 640
        c.text(X, 130, 'Side force', 37, INK, True)
        c.rrect(X, 152, 540, 42, 8, fill=WHITE, stroke=GRY, lw=2)
        c.rrect(X, 152, max(16, 540 * q), 42, 8, fill=ACT)
        c.text(X, 236, f'{round(100 * q)}% of what friction can hold', 36, INK)
        c.circ(X + 16, 324, 16, fill=SENSE)
        c.text(X + 48, 336, f'still sticks: {area}% of the area', 37, SENSE, True)
        c.circ(X + 16, 388, 16, fill=CONE)
        c.text(X + 48, 400, f'slips already: {100 - area}%', 37, AMB2, True)
        c.text(X, 500, 'Now the whole pad slides.' if q >= 1 else 'The thing has not moved yet.', 40, ACT if q >= 1 else INK, True)
        if q > 0.02:
            c.arrow(x + shift - 60 - 0 * q, y, x + shift - 60 + 60 + 110 * q, y, ACT, 12, 36)
        fr.append(c.arr())
    # the first picture (also used in print): 75%
    j = 33
    film('B3_topic3_edge_first.gif', [fr[j]] * 8 + fr, 12, 96)

# FIGURE B3_topic3_three_signs.png
if do('signs'):
    W, H = 1240, 560
    c = Cv(W, H)
    rng = np.random.default_rng(4)
    for j, (t, a, b) in enumerate((('It trembles', 'small fast shaking', 'in the finger'), ('The pattern moves', 'the middle follows,', 'the edge stays behind'), ('The side force is high', 'close to what', 'friction can hold'))):
        X = j * 416
        c.rrect(X + 1, 1, 406, H - 2, 18, fill=LT)
        c.text(X + 22, 52, t, 38, SENSE, True)
        c.text(X + 22, H - 66, a, 35, INK)
        c.text(X + 22, H - 26, b, 35, INK)
        if j == 0:
            x = np.linspace(0, 1, 240)
            y = 5 * rng.normal(size=240) + 70 * np.exp(-((x - 0.66) / 0.09) ** 2) * np.sin(x * 330)
            c.line([(X + 24 + 360 * u, 260 - v) for u, v in zip(x, y)], INK, 3)
            c.arrow(X + 262, 400, X + 262, 350, ACT, 7, 24)
            c.text(X + 262, 436, 'slip', 35, ACT, True, 'c')
        if j == 1:
            cx, cy, r = X + 204, 268, 158
            c.circ(cx, cy, r, fill=WHITE, stroke=INK, w=3)
            for u in np.arange(-4, 5):
                for v in np.arange(-4, 5):
                    x, y = u * 33, v * 33
                    d = math.hypot(x, y) / r
                    if d < 0.92:
                        m = 26 * min(1, max(0, (0.95 - d) / 0.45))         # way of the dot, seen by the camera in the finger
                        c.circ(cx + x, cy + y, 6, fill=ACT if m < 14 else INK)
                        if m > 4:
                            c.arrow(cx + x, cy + y, cx + x + m + 4, cy + y, ACT if m < 14 else INK, 3.5, 11)
        if j == 2:
            x0, y0, L = X + 90, 400, 280
            al = math.atan(0.5)
            poly(c, [(x0 + 110, y0), (x0 + 110 - L * math.tan(al), y0 - L), (x0 + 110 + L * math.tan(al), y0 - L)], CONE, 0.55)
            c.line([(X + 24, y0), (X + 384, y0)], INK, 4)
            for a_, col, w in ((6, GRY, 7), (15, GRY, 7), (24.5, ACT, 12)):
                q = math.radians(a_)
                c.arrow(x0 + 110, y0, x0 + 110 + 262 * s_(q), y0 - 262 * c_(q), col, w, 3 * w)
    save('B3_topic3_three_signs.png', c)

# FIGURE B3_topic3_alarms.png: the same noisy signal with two rules
if do('alarms'):
    W, H = 1240, 620
    c = Cv(W, H)
    rng = np.random.default_rng(11)
    t = np.arange(0, 20, 0.01)
    y = rng.normal(size=t.size)
    y[t >= 17] += 5                                       # the slip: 5 times the usual noise
    first = np.flatnonzero((y > 3) & (t < 17))
    three = np.flatnonzero((y[2:] > 3) & (y[1:-1] > 3) & (y[:-2] > 3)) + 2
    print('false alarms', t[first], 'three in a row at', t[three[0]])
    a = Chart(c, 90, 90, 1110, 400, 0, 20, -4, 10, 'time in seconds (100 values each second)', 'signal of the finger, in units of its usual noise', (0, 5, 10, 15, 20), (0, 3, 6, 9), 33)
    a.line(t, y, SENSE, 2)
    c.line([a.f(0, 3), a.f(20, 3)], ACT, 4, dash=[14, 9])
    for i in first:
        p = a.f(t[i], y[i])
        c.circ(*p, 12, stroke=ACT, w=5)
        c.text(p[0], p[1] - 24, 'false alarm', 33, ACT, True, 'c')
    p = a.f(17, 9.4)
    c.line([a.f(17, -4), p], INK, 4)
    c.text(p[0] - 14, p[1] + 14, 'real slip', 36, INK, True, 'r')
    save('B3_topic3_alarms.png', c)


# ------------------------------------------------------------------ B3.4
def drawer(c, x, y0, k, inside, lever=200, turn=0.0, forces=False):
    """a drawer from above. inside: how much is still in the guide (mm); y0: front of the cupboard; the drawer comes down out of it"""
    B, L = 500, 420
    for s in (-1, 1):
        a, b = sorted((x + s * (B / 2 + 4) * k, x + s * (B / 2 + 34) * k))
        poly(c, [(a, y0 - 440 * k), (b, y0 - 440 * k), (b, y0), (a, y0)], BLOCK2)
    poly(c, [(x - (B / 2 + 34) * k, y0 - 440 * k), (x + (B / 2 + 34) * k, y0 - 440 * k), (x + (B / 2 + 34) * k, y0 - 410 * k), (x - (B / 2 + 34) * k, y0 - 410 * k)], BLOCK2)
    m = np.array([x, y0 - inside * k / 2])
    P = lambda u, v: tuple(m + k * np.array(rot((u, v), turn)))
    top, bot = -inside / 2, L - inside / 2
    q = [P(-B / 2, top), P(B / 2, top), P(B / 2, bot), P(-B / 2, bot)]
    c.line(q, INK, 3, close=True, fill=WOOD)
    q = [P(-B / 2 + 24, top + 24), P(B / 2 - 24, top + 24), P(B / 2 - 24, bot - 34), P(-B / 2 + 24, bot - 34)]
    c.line(q, WOOD2, 2, close=True, fill=(0.95, 0.90, 0.83))
    h = P(lever, bot)
    c.circ(h[0], h[1] + 9, 13, fill=BRASS, stroke=INK, w=2)
    c.arrow(h[0], h[1] + 24, h[0], h[1] + 120, ACT, 11, 32)
    return P, m


# FIGURE B3_topic4_drawer_question.png
if do('drawer_question'):
    W, H = 1240, 600
    c = Cv(W, H)
    k = 0.52
    for j, inside in enumerate((300, 100)):
        X = j * 626
        c.rrect(X + 1, 1, 612, H - 2, 18, fill=LT)
        c.text(X + 24, 50, 'AB'[j], 44, INK, True)
        drawer(c, X + 330, 270, k, inside)
        c.text(X + 24, H - 24, f'{inside} mm still inside', 36, INK, True)
    save('B3_topic4_drawer_question.png', c)

# FIGURE B3_topic4_drawer_forces.png
if do('drawer_answer'):
    W, H = 1240, 680
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k = 0.92
    inside, turn, Y = 100, 0.035, 245                     # drawer B of the question: 100 mm inside, less than 120 mm
    P, m = drawer(c, 400, Y, k, inside, turn=turn)
    # contact: the right side presses at the back, the left side at the front end of the guide
    B = 250
    for s, yy in ((-1, Y - 5), (1, Y - inside * k + 5)):
        q = (400 + s * (B + 2) * k, yy)
        c.circ(*q, 14, fill=ACT)
        c.arrow(q[0] + s * 118, q[1], q[0] + s * 14, q[1], GRY, 11, 32)
        c.arrow(q[0] + s * 20, q[1] - 14, q[0] + s * 20, q[1] - 90, WHITE, 7, 24)
    c.line([(400, 60), (400, H - 40)], GRY, 2.5, dash=[9, 9])
    h = P(200, 420 - inside / 2)
    c.arrow(400, h[1] + 60, h[0] - 14, h[1] + 60, INK, 4, 18)
    c.text(392, h[1] + 72, 'a = 200 mm', 34, INK, True, 'r')
    X = 800
    c.text(X, 90, 'The drawer turns a little', 38, INK, True)
    c.text(X, 136, 'and touches at two places.', 38, INK, True)
    c.text(X, 220, 'Both push against its sides,', 36, INK)
    c.text(X, 264, 'and friction holds it there.', 36, INK)
    c.text(X, 350, 'It sticks if the part', 36, INK)
    c.text(X, 394, 'inside is shorter than', 36, INK)
    c.text(X, 446, '2 × friction × a', 42, ACT, True)
    c.text(X, 522, '2 × 0.3 × 200 mm', 38, INK)
    c.text(X, 570, '= 120 mm', 42, INK, True)
    c.text(X, 636, 'Here: 100 mm inside', 36, INK)
    save('B3_topic4_drawer_forces.png', c)

# FIGURE B3_topic4_two_contacts.png: a crooked pin on its way into the hole (tilt drawn as it is: 4 degrees)
if do('contacts'):
    W, H = 1240, 640
    c = Cv(W, H)
    k = 8.4
    a = math.radians(4)
    # deep: how deep the lower edge of the tip is; the pin leans to the right, its upper part touches the right rim, its tip the left wall
    for j, (t, col) in enumerate((('One contact', SENSE), ('Two contacts', ACT))):
        X = j * 626
        c.rrect(X + 1, 1, 612, H - 2, 18, fill=LT)
        x0, y0 = X + 306, 400
        block_cut(c, x0, y0, k, half=33, depth=20, bottom=5)
        deep = 4.5 if j == 0 else 9.6
        # the tip touches the left wall: its left corner lies at x = -10.3
        r, e = 10.0, 1.0
        # centre of the tip so that the left corner is at the wall
        tx = -10.3 + r * c_(a) + 0.02
        ty = deep - r * s_(a)
        tip = (x0 + tx * k, y0 + ty * k)
        P = pin(c, tip, a, k, long=36, lines=True)
        left = (x0 - 10.3 * k, y0 + (deep - 1) * k)
        c.circ(*left, 13, fill=ACT)
        c.arrow(left[0] - 100, left[1], left[0] - 10, left[1], GRY, 10, 30)
        if j:
            right = (x0 + 10.3 * k, y0 + 2)
            c.circ(*right, 13, fill=ACT)
            c.arrow(right[0] + 100, right[1] + 14, right[0] + 12, right[1] + 4, GRY, 10, 30)
        c.text(X + 24, 52, t, 40, col, True)
        c.text(X + 588, 52, ('slides on', '10 mm deep: stuck')[j], 36, INK, False, 'r')
    save('B3_topic4_two_contacts.png', c)

# FIGURE B3_topic4_jammed_or_wedged.png
if do('jam_wedge'):
    W, H = 1240, 680
    c = Cv(W, H)
    k = 8.2
    for j, (t, sub, a, deep, mu) in enumerate((('Jammed', 'pushed in the wrong direction', 3.2, 14.5, 0.31), ('Wedged', 'the walls squeeze the pin', 7.5, 5.2, 0.75))):
        X = j * 626
        a = math.radians(a)
        c.rrect(X + 1, 1, 612, H - 2, 18, fill=LT)
        x0, y0 = X + 306, 440
        block_cut(c, x0, y0, k, half=33, depth=20, bottom=5)
        r = 10.0
        tip = (x0 + (-10.3 + r * c_(a) + 0.02) * k, y0 + (deep - r * s_(a)) * k)
        pin(c, tip, a, k, long=32)
        L_ = np.array([x0 - 10.3 * k, y0 + (deep - 1) * k])
        R_ = np.array([x0 + 10.3 * k, y0 + 2.0])
        al = math.atan(mu)
        for p, s in ((L_, 1), (R_, -1)):
            d = 168
            poly(c, [tuple(p), (p[0] + s * d, p[1] - d * math.tan(al)), (p[0] + s * d, p[1] + d * math.tan(al))], CONE, 0.55)
            c.circ(*p, 13, fill=ACT)
        if j:
            c.line([tuple(L_), tuple(R_)], ACT, 8)
        top = P = local(tip, a, k)(0, 32)
        if j == 0:
            c.arrow(top[0] - 200, top[1] + 10, top[0] - 92, top[1] + 44, ACT, 12, 34)
            c.text(top[0] - 206, top[1] - 14, 'jams it', 36, ACT, True, 'c')
            c.arrow(top[0] + 206, top[1] + 0, top[0] + 98, top[1] + 44, GRN, 12, 34)
            c.text(top[0] + 200, top[1] - 24, 'helps', 36, GRN, True, 'c')
        else:
            c.arrow(top[0] + 4, top[1] - 6, top[0] + 16, top[1] - 84, GRN, 12, 34)
            c.text(top[0] + 44, top[1] - 40, 'pull back', 36, GRN, True)
        c.text(X + 24, 50, t, 42, (AMB2, ACT)[j], True)
        c.text(X + 24, 92, sub, 34, INK)
    save('B3_topic4_jammed_or_wedged.png', c)

# FIGURE B3_topic4_soft_point.gif: to stand up straight, a pin in the hole has to turn about its tip
if do('soft_point'):
    W, H = 1240, 700
    k = 4.3
    fr = []
    n = 46
    a0 = math.radians(8)                                   # drawn twice as crooked as in the exercise, so that one can see it
    hd = 82                                                # height of the hand above the tip
    for i in range(n):
        u = ease((i - 6) / 16)
        v = ease((i - 22) / 12)
        c = Cv(W, H)
        for j, t in enumerate(('Turns at the hand', 'Turns at the tip')):
            X = j * 626
            c.rrect(X + 1, 1, 612, H - 2, 18, fill=LT)
            x0, y0 = X + (222 if j == 0 else 270), 520
            block_cut(c, x0, y0, k, half=44, depth=30, bottom=6, hole=11.6)
            c.text(X + 24, 52, t, 40, (ACT, GRN)[j], True)
            if j == 0:
                a, deep = a0, 9.5
            else:
                a, deep = a0 * (1 - u), 9.5 + 20.3 * v
            r = 10.0
            tx = max(-11.6 + r * c_(a), -11.6 + r) * (1 - v)
            tip = np.array([x0 + tx * k, y0 + deep * k])
            P = pin(c, tuple(tip), a, k, long=hd - 6)
            fingers(c, tuple(tip), a, k, z=hd - 26, h=22)
            if j == 0:
                h = np.array(P(0, hd))
                c.circ(*h, 15, fill=THINK)
                up = np.array([tip[0], h[1]])
                c.line([(up[0], up[1] - 40), (up[0], tip[1] - 30)], GRN, 4, dash=[12, 9])
                w = 1 if (i // 6) % 2 else 0.35
                c.arrow(h[0] - 0, h[1] - 44, up[0], h[1] - 44, GRN, 7, 24)
                c.text(X + 600, h[1] + 110, 'the hand would', 32, INK, False, 'r')
                c.text(X + 600, h[1] + 148, 'have to move,', 32, INK, False, 'r')
                c.text(X + 600, h[1] + 186, 'but it holds', 32, INK, False, 'r')
                c.text(X + 600, h[1] + 224, 'its place', 32, INK, False, 'r')
            else:
                c.circ(*tip, 15, fill=THINK)
                c.text(X + 588, 200, 'the pin turns' if v < 0.05 else 'and it slides in', 34, INK, False, 'r')
        fr.append(c.arr())
    film('B3_topic4_soft_point.gif', fr, 12, 64, hold=8)
