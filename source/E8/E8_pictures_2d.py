"""Charts and flat drawings of lecture E8.   .venv/bin/python E8/E8_pictures_2d.py [name ...]
The values come from E8_numbers.py (E8_chart_data.json), E8_webots_results.json and E8_webots_tracks.json."""

import math
import random
import sys

from E8_draw import *  # noqa: F403

todo = {}


def picture(f):
    todo[f.__name__] = f
    return f


# ───────────────────────────────────────────────────────────── topic 1
@picture
def guess():
    """E8_topic1_guess.png: Buehler, Griffin and Ross 1994, study 1."""
    c = Cv(1400, 720)
    rows = [('What they expected', 33.9, THINK), ('If everything goes as badly as it can', 48.6, GRY), ('What they really needed', 55.5, ACT)]
    for k, (t, v, col) in enumerate(rows):
        y = 40 + 225 * k
        c.text(20, y + 38, t, 44, INK, k != 1)
        w = 1120 * v / 60
        c.rrect(20, y + 62, w, 98, 12, fill=col)
        c.text(40 + w, y + 128, f'{v:.0f} days' if k else '34 days', 50, col, True)
    save(c, 'E8_topic1_guess.png')


@picture
def plan():
    """E8_topic1_plan.png: fourteen weeks, two lanes."""
    c = Cv(2400, 1010)
    x0, w = 560, 129
    X = lambda k: x0 + (k - 1) * w                                  # beginning of week k
    for k in range(1, 15):
        c.rrect(X(k) + 3, 10, w - 6, 62, 8, fill=PALE)
        c.text(X(k) + w / 2, 55, str(k), 40, INK, True, 'c')
        c.line([(X(k), 82), (X(k), 990)], LINE, 1.5)
    c.text(20, 55, 'Week', 40, INK, True)
    B = [
        ('The sentence and the test', 1, 2, THINK, ''), ('Order the parts, wait for them', 1, 4, AMB, 'the parts travel'), ('Program in the simulator', 2, 6, THINK, 'version 1, simulated'),
        ('Build, first start', 5, 7, ACT, ''), ('Version 1 on the real floor', 7, 9, SENSE, ''), ('Version 2: ramp and tape', 9, 12, SENSE, ''),
        ('Frozen: only tests', 12, 13, GRN, ''), ('Reserve', 13, 14, GRY, ''), ('Demonstration, write it down', 14, 15, INK, '')]
    for i, (t, a, b, col, say) in enumerate(B):
        y = 100 + 98 * i
        c.text(20, y + 52, t, 38, INK)
        c.rrect(X(a) + 4, y + 6, (b - a) * w - 8, 72, 12, fill=col)
        if say:
            c.text((X(a) + X(b)) / 2, y + 55, say, 38, INK if col == AMB else WHITE, True, 'c')
    save(c, 'E8_topic1_plan.png')


@picture
def order():
    """E8_topic1_order.png: share of simulated semesters in which the robot is ready."""
    c = Cv(1400, 800)
    a = Axes(c, 130, 90, 1220, 540, (4, 20), (0, 100), range(4, 21, 2), range(0, 101, 25), 'Weeks since the beginning', 'Ready (% of the semesters)', yf=lambda v: f'{v}')
    W = list(range(4, 21))
    c.line([(a.X(14), a.Y(0)), (a.X(14), a.Y(108))], INK, 3, dash=[14, 12])
    c.text(a.X(14) + 14, a.Y(2) - 8, 'week 14', 36, INK)
    for k, col in ((1, SENSE), (5, ACT)):
        a.plot(W, DATA['weeks'][f'version 1, ordered in week {k}'], col, 8)
        a.plot(W, DATA['weeks'][f'version 2, ordered in week {k}'], col, 6, dash=[4, 16])
    c.text(a.X(4.3), a.Y(88), 'Orders from week 1 on', 40, SENSE, True)
    c.text(a.X(4.3), a.Y(77), 'Orders from week 5 on', 40, ACT, True)
    c.text(a.X(4.3), a.Y(62), 'line: version 1', 36, GRY)
    c.text(a.X(4.3), a.Y(52), 'dots: version 2', 36, GRY)
    for k, v, col in ((1, 1, SENSE), (5, 1, ACT), (1, 2, SENSE), (5, 2, ACT)):
        q = DATA['weeks'][f'version {v}, ordered in week {k}'][10]
        c.circ(a.X(14), a.Y(q), 11, fill=col, stroke=WHITE, w=3)
    save(c, 'E8_topic1_order.png')


# ───────────────────────────────────────────────────────────── topic 2
@picture
def weight():
    """E8_topic2_weight.png: what the 2.07 kg are."""
    c = Cv(1400, 560)
    P = [('Two books', 1.0, INK), ('Plates, wheels, cables', 0.68, GRY), ('Motors', 0.2, ACT), ('Battery', 0.16, AMB), ('Computer, sensors', 0.03, SENSE)]
    x, k = 20, 1360 / 2.07
    for i, (t, m, col) in enumerate(P):
        c.rrect(x + 2, 40, max(8, m * k - 4), 150, 6, fill=col)
        if m > 0.1:
            c.text(x + m * k / 2, 130, f'{m:.2f}' if m < 1 else '1.00', 42, INK if col == AMB else WHITE, True, 'c')
        x += m * k
    for i, (t, m, col) in enumerate(P):
        X, Y = 20 + (i % 2) * 720, 290 + (i // 2) * 92
        c.rrect(X, Y - 36, 44, 44, 8, fill=col)
        c.text(X + 64, Y, t, 42, INK)
        c.text(X + 610, Y, f'{m:.2f} kg', 42, INK, True, 'r')
    c.text(740 + 64, 474, 'Together', 42, INK, True)
    c.text(740 + 610, 474, '2.07 kg', 42, INK, True, 'r')
    save(c, 'E8_topic2_weight.png')


@picture
def ramp():
    """E8_topic2_ramp.png: the force on the ramp (the ramp is drawn steeper than it is)."""
    import E8_bookworm_model as B
    c = Cv(1400, 760)
    c.rrect(0, 0, 1400, 760, 1, fill=(0.88, 0.92, 0.945))
    al = math.radians(12)
    x0, y0, L = 40, 640, 1310
    P = lambda s, h: (x0 + s * math.cos(al) - h * math.sin(al), y0 - s * math.sin(al) - h * math.cos(al))
    c.line([(x0, y0), P(L, 0), (P(L, 0)[0], y0)], GRY, 2, close=True, fill=(0.74, 0.79, 0.83))
    c.line([(10, y0), (1390, y0)], GRY, 4)
    r = B.build(1400, 900, fovy=5.6, ss=2)
    v = ([0.0, 0.0, 0.10], 3.6, 90, -1)
    r.view(*v)
    B.place(r, pitch=al)
    im = r.frame()
    cam = B.Cam(*v, 5.6, 1400, 900)
    axle = cam((0, 0, 0.04))
    k = math.hypot(cam((0.1, 0, 0.04))[0] - axle[0], cam((0.1, 0, 0.04))[1] - axle[1]) / 0.1
    s0 = 560
    q = P(s0, 0.04 * k)
    put(c, im, round(q[0] - axle[0]), round(q[1] - axle[1]))
    r.r.close()
    a, b = P(s0 + 40, 14), P(s0 + 420, 14)
    c.arrow(*a, *b, ACT, 13, 42)
    c.text(b[0] - 130, b[1] + 88, 'F = 1.085 N per wheel', 46, ACT, True)
    m = P(s0 + 0.012 * k, 0.095 * k)
    c.arrow(m[0], m[1], m[0], m[1] + 330, INK, 9, 34)
    c.text(m[0] + 34, m[1] + 330, 'weight 20.3 N', 46, INK, True)
    c.line([(960, 150), q], ACT, 4)
    c.circ(*q, 9, fill=ACT, stroke=WHITE, w=3)
    c.text(970, 140, 'wheel radius', 46, ACT, True)
    c.text(970, 196, 'r = 4 cm', 46, ACT, True)
    c.text(1380, 725, 'Drawn steeper than it is. Real: 10 cm on 1.15 m, 5°', 38, INK, False, 'r')
    save(c, 'E8_topic2_ramp.png')


@picture
def battery():
    """E8_topic2_battery.png: the voltage falls with the current."""
    c = Cv(1400, 800)
    a = Axes(c, 130, 90, 1220, 540, (0, 5), (0, 8), range(0, 6), range(0, 9, 2), 'Current (A)', 'Voltage (V)')
    c.rrect(a.x0, a.Y(4.5), a.w, a.Y(0) - a.Y(4.5), 1, fill=(0.98, 0.90, 0.88))
    c.line([(a.X(0), a.Y(4.5)), (a.X(5), a.Y(4.5))], ACT, 4, dash=[16, 12])
    c.text(a.X(4.95), a.Y(4.5) + 46, 'here the computer starts again', 38, ACT, False, 'r')
    x = [0, 5]
    a.plot(x, [7.4, 7.4 - 0.75], SENSE, 9)
    a.plot(x, [6.0, 0.5], DAMB, 9)
    c.text(a.X(4.95), a.Y(7.4) - 6, 'Pack 7.4 V, R = 0.15 Ω', 42, SENSE, True, 'r')
    c.text(a.X(0.12), a.Y(1.2), '4 small cells, R = 1.10 Ω', 42, DAMB, True)
    i = (6 - 4.5) / 1.1
    c.circ(a.X(i), a.Y(4.5), 15, fill=DAMB, stroke=WHITE, w=4)
    c.text(a.X(i) + 18, a.Y(4.5) - 22, '1.4 A', 42, DAMB, True)
    save(c, 'E8_topic2_battery.png')


LISTS = [('Cheapest list, only 2 m', '90 €', 'real a cheapest, 2 m, count'), ('Pack 7.4 V, only 2 m', '110 €', 'real c plastic pack7, 2 m, count'),
         ('Pack 7.4 V, whole task', '110 €', 'real d plastic pack7, 6 m, count'), ('… and a tape on the floor', '118 €', 'real e plastic pack7, 6 m, tape'),
         ('Metal motors, pack 11.1 V', '139 €', 'real i middle pack11, 6 m, count'), ('… and a tape on the floor', '147 €', 'real h middle pack11, 6 m, tape')]


@picture
def sixty():
    """E8_topic2_sixty.png: 60 robots of each list, all with unequal parts."""
    R = load('E8_webots_results.json')
    c = Cv(2400, 976)
    for i, (t, eur, job) in enumerate(LISTS):
        y = 20 + 158 * i + (0 if i < 2 else 12) + (0 if i < 4 else 12)
        r = sorted([x for x in R if x['job'] == job], key=lambda x: x['end'] != 'arrived')
        n = sum(x['end'] == 'arrived' for x in r)
        assert len(r) == 60
        c.rrect(0, y, 2400, 136, 14, fill=PALE)
        c.text(30, y + 84, t, 44, INK, True)
        c.text(790, y + 84, eur, 44, GRY, False, 'r')
        for k in range(60):
            X, Y = 850 + 41.5 * (k % 30), y + 44 + 48 * (k // 30)
            if k < n:
                c.circ(X, Y, 16, fill=GRN)
            else:
                c.circ(X, Y, 14, stroke=ACT, w=5)
        c.text(2370, y + 86, f'{n} of 60', 50, GRN if n > 55 else ACT, True, 'r')
    save(c, 'E8_topic2_sixty.png')


@picture
def reserve():
    """E8_topic2_reserve.png: share of random robots that are strong enough to start on the ramp, over the used torque on paper."""
    c = Cv(1400, 800)
    a = Axes(c, 130, 90, 1220, 540, (0, 120), (0, 100), range(0, 121, 20), range(0, 101, 25), 'Needed torque / available torque, on paper (%)', 'Strong enough for the ramp (%)')
    c.rrect(a.X(0), a.Y(100), a.X(50) - a.X(0), a.h, 1, fill=(0.88, 0.96, 0.90))
    c.text(a.X(25), a.Y(12), 'at most half', 46, GRN, True, 'c')
    p = sorted((100 * u, s) for u, s in DATA['reserve'])
    b = sorted({round(u / 5) * 5: 0 for u, _ in p})
    m = [(k, float(np.mean([s for u, s in p if round(u / 5) * 5 == k]))) for k in b]
    a.plot([k for k, _ in m], [s for _, s in m], GRY, 5)
    for u, s in p:
        c.circ(a.X(u), a.Y(s), 12, fill=ACT if u > 50 else GRN, stroke=WHITE, w=3)
    c.line([(a.X(100), a.Y(0)), (a.X(100), a.Y(100))], INK, 3, dash=[14, 12])
    c.text(a.X(100) + 14, a.Y(88), 'on paper', 38, INK)
    c.text(a.X(100) + 14, a.Y(78), 'enough', 38, INK)
    c.text(a.X(100) + 14, a.Y(68), 'up to here', 38, INK)
    save(c, 'E8_topic2_reserve.png')


def block(c, x, y, w, h, t, sub, col, ink=WHITE, fs=44):
    c.rrect(x, y, w, h, 16, fill=col)
    c.text(x + w / 2, y + h / 2 - (6 if sub else -14), t, fs, ink, True, 'c')
    if sub:
        c.text(x + w / 2, y + h / 2 + 46, sub, 38, ink, False, 'c')


@picture
def volts():
    """E8_topic2_volts.png: 5 V sensor at a 3.3 V computer, two resistors."""
    c = Cv(2400, 720)
    c.text(40, 60, 'Wrong', 50, ACT, True)
    block(c, 40, 110, 380, 200, 'Distance sensor', 'answers with 5 V', SENSE)
    block(c, 740, 110, 380, 200, 'Computer', 'allows 3.3 V', THINK)
    c.arrow(430, 210, 730, 210, ACT, 9, 34)
    c.text(580, 185, '5 V', 46, ACT, True, 'c')
    words(c, 40, 400, 'It may work today, and the input may be broken next week. The data sheets tell you both numbers.', 40, GRY, 1060)
    c.line([(1200, 20), (1200, 700)], LINE, 3)
    c.text(1260, 60, 'Right: two resistors share the 5 V', 50, GRN, True)
    block(c, 1260, 110, 380, 200, 'Distance sensor', 'answers with 5 V', SENSE)
    block(c, 1980, 110, 380, 200, 'Computer', 'allows 3.3 V', THINK)
    c.line([(1640, 210), (1690, 210)], INK, 6)
    c.rrect(1690, 180, 110, 60, 6, fill=WHITE, stroke=INK, lw=6)
    c.text(1745, 160, '1 kΩ', 42, INK, True, 'c')
    c.line([(1800, 210), (1860, 210)], INK, 6)
    c.arrow(1860, 210, 1972, 210, GRN, 7, 30)
    c.circ(1860, 210, 10, fill=INK)
    c.line([(1860, 210), (1860, 290)], INK, 6)
    c.rrect(1830, 290, 60, 110, 6, fill=WHITE, stroke=INK, lw=6)
    c.text(1812, 360, '2 kΩ', 42, INK, True, 'r')
    c.line([(1860, 400), (1860, 460)], INK, 6)
    for k, w in ((0, 50), (16, 32), (32, 14)):
        c.line([(1860 - w, 460 + k), (1860 + w, 460 + k)], INK, 6)
    c.text(1920, 480, 'minus (GND)', 40, GRY)
    c.text(1910, 185, '3.3 V', 46, GRN, True, 'c')
    c.text(1260, 600, '5 V × 2 kΩ / (1 kΩ + 2 kΩ) = 3.3 V', 48, INK, True)
    c.text(1260, 665, 'This is for a slow signal wire, never for a supply.', 40, GRY)
    save(c, 'E8_topic2_volts.png')


@picture
def tracks():
    """E8_topic2_tracks.png: the ways of 60 robots with unequal parts, twice."""
    T = load('E8_webots_tracks.json')
    c = Cv(2400, 960)
    for i, (job, t) in enumerate((('real d plastic pack7, 6 m, count', 'Counting its wheels'), ('real e plastic pack7, 6 m, tape', 'Following a tape'))):
        y0, kx, ky = 270 + 480 * i, 338, 300
        X, Y = lambda x: 90 + kx * x, lambda y, y0=y0: y0 - ky * y
        c.text(20, y0 - 205, t, 48, INK, True)
        sub = f"{sum(r['job'] == job and r['end'] == 'arrived' for r in T)} of 60 arrive"
        c.text(2360, y0 - 205, sub, 48, GRN if i else ACT, True, 'r')
        c.rrect(X(-0.15), Y(0.6), kx * 6.86, 1.2 * ky, 6, fill=PALE)
        c.rrect(X(3.0), Y(0.6), kx * 1.146, 1.2 * ky, 2, fill=(0.98, 0.92, 0.80))
        c.text(X(3.57), Y(-0.6) - 18, 'ramp', 38, DAMB, False, 'c')
        for v in (0.6, -0.6):
            c.line([(X(-0.15), Y(v)), (X(6.71), Y(v))], INK, 5)
        if i:
            c.line([(X(0), Y(0)), (X(6), Y(0))], INK, 9, 0.35)
        n = 0
        for r in T:
            if r['job'] != job:
                continue
            n += 1
            good = r['end'] == 'arrived'
            c.line([(X(p[1]), Y(p[2])) for p in r['trace'][::3]], GRN if good else ACT, 3, 0.55)
            c.circ(X(r['x']), Y(r['y']), 9, fill=GRN if good else ACT, stroke=WHITE, w=2)
        assert n == 60
        c.line([(X(6), Y(0.3)), (X(6), Y(-0.3))], INK, 7)
    save(c, 'E8_topic2_tracks.png')


# ───────────────────────────────────────────────────────────── topic 3
@picture
def wiring():
    """E8_topic3_wiring.png: the electric part on one page."""
    c = Cv(2400, 1190)
    RW, BW = (0.80, 0.18, 0.16), (0.12, 0.14, 0.17)
    y = 210
    block(c, 30, y - 100, 330, 200, 'Battery', '11.1 V, board inside', AMB, INK)
    block(c, 470, y - 70, 220, 140, 'Fuse', '', (0.18, 0.62, 0.36))
    block(c, 800, y - 70, 220, 140, 'Switch', '', INK)
    c.line([(360, y), (470, y)], RW, 11)
    c.line([(690, y), (800, y)], RW, 11)
    c.line([(1020, y), (1180, y)], RW, 11)
    c.circ(1180, y, 14, fill=RW)
    block(c, 1340, 60, 400, 190, 'Motor drivers', 'one for each motor', ACT)
    c.line([(1180, y), (1180, 155), (1340, 155)], RW, 11)
    block(c, 1340, 420, 400, 190, 'Converter', 'makes 5 V', BLUE)
    c.line([(1180, y), (1180, 515), (1340, 515)], RW, 11)
    block(c, 1340, 780, 400, 190, 'Computer', '3.3 V signals', THINK)
    c.line([(1540, 610), (1540, 780)], RW, 9)
    c.text(1566, 710, '5 V', 42, RW, True)
    for k, t in ((0, 'Motor left'), (1, 'Motor right')):
        block(c, 2030, 30 + 150 * k, 340, 120, t, '', ACT)
        c.line([(1740, 120 + 70 * k), (1880, 120 + 70 * k), (1880, 90 + 150 * k), (2030, 90 + 150 * k)], ACT, 9)
    for k, t in ((0, 'Wheel counters'), (1, 'Distance sensor'), (2, 'Tape sensor')):
        block(c, 2030, 610 + 150 * k, 340, 120, t, '', SENSE)
        c.line([(2030, 670 + 150 * k), (1880, 670 + 150 * k), (1880, 830 + 35 * k), (1740, 830 + 35 * k)], SENSE, 6)
    c.line([(1340, 860), (1265, 860), (1265, 205), (1340, 205)], THINK, 6)
    c.text(1242, 760, 'speed,', 40, THINK, True, 'r')
    c.text(1242, 808, 'on/off', 40, THINK, True, 'r')
    # the minus side
    g = 1090
    c.line([(200, y + 100), (200, g), (2330, g)], BW, 13)
    c.text(230, g - 24, 'Minus (GND): one common point for all', 40, BW, True)
    c.line([(1440, 250), (1440, 330), (1100, 330), (1100, g)], BW, 9)
    c.line([(1440, 610), (1440, 680), (1100, 680)], BW, 9)
    c.line([(1540, 970), (1540, g)], BW, 9)
    c.circ(1100, g, 13, fill=BW)
    c.circ(1100, 680, 11, fill=BW)
    c.circ(1540, g, 13, fill=BW)
    c.text(560, y - 142, 'as near as possible', 38, GRY, False, 'c')
    c.line([(415, y - 128), (415, y - 14)], GRY, 3)
    for k, (t, col) in enumerate((('plus', RW), ('minus', BW), ('commands', THINK), ('measured values', SENSE), ('to the motors', ACT))):
        c.line([(270, 480 + 74 * k), (360, 480 + 74 * k)], col, 11)
        c.text(385, 493 + 74 * k, t, 40, INK)
    c.text(30, 1168, 'A plan to understand, not a finished drawing. Missing here: the supply of the sensors, the other pins of the drivers, the resistors for echo and battery voltage.', 36, ACT, True)
    save(c, 'E8_topic3_wiring.png')


@picture
def check():
    """E8_topic3_check.png: the resistance between plus and minus before the battery goes in."""
    c = Cv(1400, 840)
    c.text(700, 48, 'The open plug of the robot. The battery is out.', 44, INK, True, 'c')
    c.c.translate(0, 74)
    c.rrect(500, 40, 400, 620, 40, fill=(0.95, 0.75, 0.25))
    c.rrect(530, 70, 340, 560, 26, fill=(0.20, 0.25, 0.30))
    c.rrect(565, 105, 270, 130, 10, fill=(0.80, 0.88, 0.80))
    c.text(700, 195, '1.8 kΩ', 66, INK, True, 'c')
    c.circ(700, 400, 104, fill=(0.30, 0.36, 0.41), stroke=GRY, w=4)
    c.circ(700, 400, 58, fill=INK)
    a = math.radians(-50)
    c.line([(700, 400), (700 + 52 * math.cos(a), 400 + 52 * math.sin(a))], WHITE, 9)
    c.text(700 + 128 * math.cos(a) + 6, 400 + 128 * math.sin(a) + 6, 'Ω', 46, WHITE, True, 'c')
    c.text(585, 330, 'V', 40, LINE, True, 'c')
    c.text(585, 500, 'A', 40, LINE, True, 'c')
    c.circ(620, 575, 17, fill=(0.05, 0.06, 0.07), stroke=GRY, w=4)
    c.circ(780, 575, 17, fill=RED, stroke=GRY, w=4)
    for s, x, col, t in ((-1, 620, (0.05, 0.06, 0.07), 'minus'), (1, 780, RED, 'plus')):
        k = c.c
        c.col(col)
        k.set_line_width(12)
        k.move_to(x, 575)
        k.curve_to(x, 760, 700 + s * 420, 760, 700 + s * 450, 520)
        k.stroke()
        c.line([(700 + s * 450, 520), (700 + s * 480, 330)], col, 26)
        c.line([(700 + s * 480, 330), (700 + s * 490, 262)], GRY, 8)
        c.rrect(700 + s * 490 - 85, 180, 170, 82, 10, fill=PALE, stroke=GRY, lw=4)
        c.text(700 + s * 490, 236, t, 44, col, True, 'c')
    for x in (210, 1190):
        c.arrow(x, 10, x, 165, GRY, 5, 22)
    save(c, 'E8_topic3_check.png')


# ───────────────────────────────────────────────────────────── topic 4
@picture
def tree():
    """E8_topic4_tree.png: from what we see to one test."""
    c = Cv(2400, 1000)
    block(c, 30, 400, 420, 200, 'Let it drive', '3 minutes: look', INK)
    R = [('Dead, or it starts again', 'Battery: at rest and on the ramp', '2 min', 'plug, empty battery, fuse', DAMB), ('It turns to one side', 'Push it 1 m, read both counters', '5 min', 'wheel size, loose wheel, counter', ACT),
         ('It stops too early, or too late', 'Put a box at 50 cm, read 100 values', '5 min', 'distance sensor and its plug', SENSE), ('It is weak, or one side is slow', 'Wheels in the air, half power', '5 min', 'tight gears, motor, driver', THINK)]
    for k, (a, b, t, e, col) in enumerate(R):
        y = 20 + 246 * k
        c.line([(450, 500), (520, 500), (520, y + 105), (590, y + 105)], GRY, 5)
        c.rrect(590, y, 560, 210, 16, fill=PALE)
        words(c, 625, y + (120 if len(a) < 27 else 92), a, 44, INK, 500, bold=True)
        c.arrow(1160, y + 105, 1230, y + 105, GRY, 6, 26)
        c.rrect(1240, y, 620, 210, 16, fill=col)
        words(c, 1275, y + 78, b, 44, WHITE, 560, bold=True)
        c.text(1830, y + 186, t, 40, WHITE, False, 'r')
        c.arrow(1870, y + 105, 1935, y + 105, GRY, 6, 26)
        words(c, 1955, y + 92, e, 42, INK, 440)
    save(c, 'E8_topic4_tree.png')


@picture
def plug():
    """E8_topic4_plug.png: a healthy and a sick battery cable, at rest and at the lowest point of the drive."""
    c = Cv(1400, 700)
    R = {x['job']: x for x in load('E8_webots_results.json') if x['job'] in ('sick 2 drive', 'healthy drive')}
    V = [('Healthy robot', 11.1, R['healthy drive']['volts'], SENSE), ('Bad plug', 10.1, R['sick 2 drive']['volts'], ACT)]
    a = Axes(c, 120, 80, 1240, 480, (0, 1), (0, 14), [], range(0, 11, 5), '', 'Voltage (V)')
    for k, (t, r, u, col) in enumerate(V):
        for j, (v, n) in enumerate(((r, 'at rest'), (u, 'on the ramp'))):
            x = 200 + 600 * k + 240 * j
            c.rrect(x, a.Y(v), 190, a.Y(0) - a.Y(v), 8, fill=col if j else GRY)
            c.text(x + 95, a.Y(v) - 16, f'{v:.1f}', 50, col if j else GRY, True, 'c')
            c.text(x + 95, a.Y(0) + 48, n, 40, INK, False, 'c')
        c.text(415 + 600 * k, a.Y(0) + 104, t, 46, INK, True, 'c')
    save(c, 'E8_topic4_plug.png')


@picture
def drift():
    """E8_topic4_drift.png: how far a robot with one smaller wheel goes to the side."""
    c = Cv(1400, 800)
    a = Axes(c, 130, 90, 1220, 540, (0, 6), (0, 100), range(0, 7), range(0, 101, 25), 'Way (m)', 'To the side (cm)')
    x = np.linspace(0, 6, 80)
    for e, col, t, px in ((0.2, SENSE, '0.2%', 5.95), (0.5, THINK, '0.5%', 5.95), (1.0, DAMB, '1%', 5.75), (2.0, ACT, '2%', 4.1)):
        k = 2 * (e / 100) / (2 - e / 100) / 0.18
        y = 100 * (1 - np.cos(k * x)) / k
        ok = y <= 100
        a.plot(x[ok], y[ok], col, 8)
        at = min(px, x[ok][-1])
        c.text(a.X(at) - 24, a.Y(100 * (1 - math.cos(k * at)) / k) - 18, t, 46, col, True, 'r')
    c.line([(a.X(0), a.Y(30)), (a.X(6), a.Y(30))], GRN, 4, dash=[16, 12])
    c.text(a.X(0.05), a.Y(30) - 16, '30 cm: end of the goal line', 38, GRN)
    save(c, 'E8_topic4_drift.png')


@picture
def string():
    """E8_topic4_string.png: three marks and a string."""
    c = Cv(1400, 700)
    x = np.linspace(0, 1, 60)
    X = lambda t: 110 + 1180 * t
    Y = lambda t: 330 + 186 * (4 * t * (1 - t)) - 200 * t             # seen from above, y down: the robot turns to the left
    c.line([(X(t), Y(t)) for t in x], THINK, 9, dash=[4, 18])
    c.line([(X(0), Y(0)), (X(1), Y(1))], INK, 5)
    for t, n, dy in ((0, 'start', -48), (0.5, 'middle', 84), (1, 'end', -48)):
        c.line([(X(t) - 22, Y(t) - 22), (X(t) + 22, Y(t) + 22)], ACT, 10)
        c.line([(X(t) - 22, Y(t) + 22), (X(t) + 22, Y(t) - 22)], ACT, 10)
        c.text(X(t), Y(t) + dy, n, 46, ACT, True, 'c')
    mx, my = X(0.5), (Y(0) + Y(1)) / 2
    c.line([(mx, Y(0.5) - 34), (mx, my + 6)], GRN, 7)
    c.text(mx + 24, (Y(0.5) + my) / 2 + 22, 's', 62, GRN, True)
    c.text(X(0.56), 150, 'string', 46, INK, True)
    c.text(X(0.0) - 60, 520, 'way of the robot', 46, THINK, True)
    c.line([(X(0), 655), (X(1), 655)], GRY, 4)
    for t in (0, 1):
        c.line([(X(t), 638), (X(t), 672)], GRY, 4)
    c.rrect(560, 625, 280, 62, 4, fill=WHITE)
    c.text(700, 672, 'L = 3 m', 46, GRY, True, 'c')
    save(c, 'E8_topic4_string.png')


@picture
def back():
    """E8_topic4_back.png: how wrong the simulator is before and after we put our numbers in."""
    c = Cv(1400, 760)
    N = {'nothing measured': 'Only data sheets', 'friction of both gears': '+ friction of both gears', 'weight': '+ weight', 'voltage of the battery': '+ battery voltage', 'rolling': '+ rolling on the floor'}
    for k, (t, v) in enumerate(DATA['back'][:5]):
        y = 20 + 146 * k
        c.text(20, y + 74, N[t], 44, INK, k == 0)
        w = 640 * v / 27
        c.rrect(560, y + 14, max(w, 6), 92, 10, fill=GRY if k == 0 else SENSE)
        c.text(580 + w, y + 78, f'{v:.0f}%', 50, INK, True)
    save(c, 'E8_topic4_back.png')


# ───────────────────────────────────────────────────────────── topic 5
@picture
def curve():
    """E8_topic5_curve.png: how often does a robot pass the test "9 of 10"?"""
    c = Cv(1400, 800)
    a = Axes(c, 130, 90, 1220, 540, (50, 100), (0, 100), range(50, 101, 10), range(0, 101, 25), 'Good runs in the long run (%)', 'Passes the test (%)')
    x = list(range(50, 101, 2))
    a.plot(x, DATA['oc']['27 of 30'], LINE, 7)
    a.plot(x, DATA['oc']['9 of 10'], THINK, 9)
    from math import comb
    P = lambda p: 100 * sum(comb(10, i) * (p / 100) ** i * (1 - p / 100) ** (10 - i) for i in (9, 10))
    for p, col in ((70, ACT), (80, DAMB), (95, GRN)):
        c.circ(a.X(p), a.Y(P(p)), 14, fill=col, stroke=WHITE, w=4)
        c.text(a.X(p) - 22, a.Y(P(p)) - 14, f'{P(p):.0f}%', 46, col, True, 'r')
    c.text(a.X(51), a.Y(88), 'at least 9 of 10', 42, THINK, True)
    c.text(a.X(51), a.Y(76), 'at least 27 of 30', 42, GRY, True)
    save(c, 'E8_topic5_curve.png')


# ───────────────────────────────────────────────────────────── versions
@picture
def versions():
    """E8_topic1_versions.png: three versions on three steps, each one a robot that works."""
    import E8_bookworm_model as B
    c = Cv(2400, 1040)
    r = B.build(700, 520, fovy=26, ss=2)
    r.view([-0.012, 0, 0.052], 0.56, 145, -16)
    whole = list(B.PARTS)
    small = [n for n in whole if n not in ('strip',)]
    V = [('Version 1', '2 m on the flat floor, stops at the table', 'useful in one room', small, SENSE), ('Version 2', '6 m with a ramp, follows a tape', 'the whole sentence', whole, THINK),
         ('Version 3', 'waits for people, finds the next table', 'only if there is time', whole, GRY)]
    for k, (t, a, b, show, col) in enumerate(V):
        x, top = 10 + 800 * k, 700 - 105 * k
        c.rrect(x, top, 780, 1030 - top, 16, fill=PALE)
        c.rrect(x, top, 780, 14, 5, fill=col)
        B.place(r, show=show)
        im = r.frame()
        if k == 2:
            im = im.copy()
            im[..., 3] = (im[..., 3] * 0.35).astype(np.uint8)
        put(c, im, x + 60, top - 476)
        c.text(x + 40, top + 80, t, 54, col, True)
        c.text(x + 40, top + 146, a, 41, INK)
        c.text(x + 40, top + 204, b, 41, GRY)
    r.r.close()
    save(c, 'E8_topic1_versions.png')


@picture
def lay():
    """E8_topic2_opener.png: the parts beside each other on a table."""
    import E8_bookworm_model as B
    W, H = 1100, 860
    r = B.build(W, H, fovy=26, ss=2)
    v = ([0.0, 0.025, 0.02], 0.98, 90, -72)
    r.view(*v)
    B.place(r)
    P = {'lower plate': (-0.15, 0.15), 'upper plate': (0.12, 0.15), 'wheel left': (-0.215, 0.01), 'wheel right': (-0.10, 0.01), 'motor left': (0.0, 0.01), 'motor right': (0.055, 0.01), 'battery': (0.17, 0.01),
         'computer': (-0.215, -0.09), 'driver': (-0.150, -0.09), 'driver 2': (-0.110, -0.09), 'converter': (-0.066, -0.09), 'fuse': (-0.012, -0.09), 'switch': (0.045, -0.09), 'caster': (0.105, -0.09), 'sonar': (0.17, -0.09), 'strip': (0.225, -0.09)}
    import mujoco
    mujoco.mj_forward(r.m, r.d)
    for n in B.PARTS:
        i = mujoco.mj_name2id(r.m, mujoco.mjtObj.mjOBJ_BODY, n)
        g = np.where(r.m.geom_bodyid == i)[0]
        r.m.geom_group[g] = 0 if n in P else 5
        if n in P:
            mid = (r.m.geom_pos[g].max(0) + r.m.geom_pos[g].min(0)) / 2
            r.m.body_pos[i] = [P[n][0] - mid[0], P[n][1] - mid[1], 0.04]
    from mjr import over
    save(over(r.frame(), (196, 207, 216))[:790], 'E8_topic2_opener.png')
    r.r.close()


@picture
def two():
    """E8_topic6_opener.png: the robot, and a second one that somebody else builds from the drawing."""
    import E8_bookworm_model as B
    r = B.build(1000, 1000, fovy=26, ss=2, robots=2)
    r.view([0.0, 0.0, 0.075], 1.62, 150, -22)
    B.place(r, at=(0.08, 0.14, 0), yaw=0.0)
    B.place(r, at=(-0.08, -0.14, 0), yaw=0.0, k=1)
    a = r.frame()
    B.place(r, at=(-0.08, -0.14, 0), yaw=0.0, k=1, show=[])
    one = r.frame()
    from mjr import over
    dark = np.array((34, 48, 60), np.uint8)
    base = over(one, tuple(int(v) for v in dark)).astype(np.float32)
    other = np.any(np.abs(a[..., :3].astype(int) - one[..., :3].astype(int)) > 6, 2) | (a[..., 3] != one[..., 3])
    e = np.zeros(a.shape[:2], np.float32)
    for ch in range(3):
        q = a[..., ch].astype(np.float32) * np.float32(a[..., 3] / 255.0)
        q = q.astype(np.float32)
        e = np.maximum(e, np.hypot(cv2.Sobel(q, cv2.CV_32F, 1, 0), cv2.Sobel(q, cv2.CV_32F, 0, 1)))
    m = cv2.dilate(other.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32)
    e = np.clip(e / 150, 0, 1) * m
    e = cv2.GaussianBlur(e, (0, 0), 0.7)[..., None]
    out = base * (1 - e) + np.array([150, 214, 240.0]) * e
    save(np.clip(out, 0, 255).astype(np.uint8)[230:740, 60:940], 'E8_topic6_opener.png')
    r.r.close()


# ───────────────────────────────────────────────────────────── Go deeper
@picture
def g1():
    """E8_G1_motor.png: torque and turns of the middle motor at two voltages, and the working points."""
    sys.path.insert(0, ROOT + '/webots_exercises/E8_build_before_you_buy/controllers/bookworm')
    import parts as S
    c = Cv(1400, 820)
    a = Axes(c, 130, 90, 1220, 550, (0, 400), (0, 140), range(0, 401, 100), range(0, 141, 20), 'Torque at one wheel (mNm)', 'Turns (rpm)')
    m = S.MOTORS['middle']
    for v, col, t in ((12.0, GRY, '12 V, as in the data sheet'), (11.1, ACT, '11.1 V, our battery'), (7.4, DAMB, '7.4 V')):
        free, st_ = m['turns'] * v / 12, 1000 * m['stall'] * v / 12
        q = min(400, st_)
        a.plot([0, q], [free, free * (1 - q / st_)], col, 8)
    c.text(a.X(140), a.Y(93), '12 V, as in the data sheet', 42, GRY, True)
    c.text(a.X(250), a.Y(58), '11.1 V, our battery', 42, ACT, True)
    c.text(a.X(58), a.Y(24), 'with 7.4 V', 42, DAMB, True)
    need = 1000 * S.needed_torque(S.mass('middle', 80, 'pack11', 'small', 'tape'), 80)
    rpm = 0.35 / (math.pi * 0.08) * 60
    c.line([(a.X(need), a.Y(0)), (a.X(need), a.Y(rpm))], INK, 3, dash=[12, 10])
    c.line([(a.X(0), a.Y(rpm)), (a.X(need), a.Y(rpm))], INK, 3, dash=[12, 10])
    c.circ(a.X(need), a.Y(rpm), 17, fill=INK, stroke=WHITE, w=4)
    c.text(a.X(need) + 26, a.Y(126) , 'Needed on the ramp: 43 mNm, 84 rpm', 42, INK, True)
    c.line([(a.X(need) + 60, a.Y(123)), (a.X(need) + 8, a.Y(rpm) - 20)], INK, 3)
    save(c, 'E8_G1_motor.png')


@picture
def g2():
    """E8_G2_power.png: how much power a battery with an internal resistance can give."""
    c = Cv(1400, 800)
    a = Axes(c, 130, 90, 1220, 540, (0, 5.5), (0, 10), range(0, 6), range(0, 11, 2), 'Current (A)', 'Power that arrives (W)')
    x = np.linspace(0, 5.45, 100)
    a.plot(x, (6 - 1.1 * x) * x, DAMB, 9)
    ip = 6 / 2.2
    c.circ(a.X(ip), a.Y(6 * ip - 1.1 * ip * ip), 15, fill=DAMB, stroke=WHITE, w=4)
    c.text(a.X(ip), a.Y(8.18) - 30, 'most: 8.2 W at 2.7 A and 3.0 V', 44, DAMB, True, 'c')
    il = 1.5 / 1.1
    c.line([(a.X(il), a.Y(0)), (a.X(il), a.Y(4.5 * il))], ACT, 5, dash=[14, 12])
    c.circ(a.X(il), a.Y(4.5 * il), 15, fill=ACT, stroke=WHITE, w=4)
    c.text(a.X(il) + 24, a.Y(1.6), 'the computer starts again:', 42, ACT, True)
    c.text(a.X(il) + 24, a.Y(0.8), '6.1 W at 1.4 A and 4.5 V', 42, ACT, True)
    save(c, 'E8_G2_power.png')


@picture
def g3():
    """E8_G3_methods.png: four ways to calibrate."""
    c = Cv(1400, 760)
    N = {'no calibration': 'No calibration', 'push 1 m along a ruler': 'Push 1 m along a ruler', 'string, 3 m, once': 'String, 3 m, once', 'string, 3 m, three times': 'String, 3 m, three times', 'squares both ways, 5 times': 'Squares, 5 times each way'}
    rows = [r for r in DATA['calibration'] if r[0] in N]
    for k, r in enumerate(rows):
        y = 60 + 140 * k
        c.text(20, y + 66, N[r[0]], 44, INK, k == 2)
        w = 560 * r[2] / 45
        c.rrect(580, y + 8, max(6, w), 86, 10, fill=GRY if k == 0 else SENSE)
        c.text(596 + w, y + 70, f'{r[2]:.0f} cm', 48, INK, True)
        c.text(1380, y + 70, f'{r[4]:.1f}%' if 99 < r[4] < 100 else f'{r[4]:.0f}%', 48, SENSE if r[4] > 95 else ACT, True, 'r')
    c.text(580, 40, 'To the side after 6 m (half of the robots)', 36, GRY)
    c.text(1380, 40, 'within 30 cm', 36, GRY, False, 'r')
    save(c, 'E8_G3_methods.png')


@picture
def g4():
    """E8_G4_loop.png: a program that waits, and a program with appointments."""
    c = Cv(2400, 760)
    k = 26.0                                      # pixels for a millisecond
    for i, (t, col) in enumerate((('It waits for the echo (wall at 4 m)', ACT), ('With appointments', GRN))):
        y = 60 + 360 * i
        c.text(20, y, t, 48, col, True)
        c.line([(60, y + 200), (60 + 88 * k, y + 200)], GRY, 4)
        for ms in range(0, 81, 10):
            c.line([(60 + ms * k, y + 190), (60 + ms * k, y + 212)], GRY, 4)
            c.text(60 + ms * k, y + 254, f'{ms}', 36, GRY, False, 'c')
        c.text(60 + 88 * k, y + 254, 'ms', 36, GRY, False, 'r')
        ms = 0.0
        n = 0
        while ms < 84:
            c.rrect(60 + ms * k, y + 60, 1.5 * k, 124, 5, fill=THINK)
            if i == 0:
                w = min(23.3, 88 - ms - 1.5)
                c.rrect(60 + (ms + 1.5) * k + 2, y + 84, w * k - 4, 76, 5, fill=(0.97, 0.82, 0.77))
                if w > 15:
                    c.text(60 + (ms + 1.5 + w / 2) * k, y + 136, 'waits', 40, ACT, False, 'c')
                ms += 24.8
            else:
                ms += 10
            n += 1
    c.rrect(1500, 20, 40, 40, 6, fill=THINK)
    c.text(1556, 56, 'reads the counters, sets the motors', 40, INK)
    save(c, 'E8_G4_loop.png')


@picture
def g5():
    """E8_G5_earth.png: a shared wire for motors and sensor, and two separate ones."""
    c = Cv(2400, 780)
    BW = (0.12, 0.14, 0.17)
    for i in (0, 1):
        x = 20 + 1220 * i
        c.text(x, 50, ('One thin wire for both', 'Each one has its own wire')[i], 50, (ACT, GRN)[i], True)
        block(c, x, 110, 300, 150, 'Motors', '1.8 A', ACT)
        block(c, x, 380, 300, 150, 'Tape sensor', '0.02 A', SENSE)
        block(c, x + 840, 245, 290, 150, 'Battery', 'minus', AMB, INK)
        if i == 0:
            c.line([(x + 300, 185), (x + 420, 185), (x + 420, 320)], BW, 10)
            c.line([(x + 300, 455), (x + 420, 455), (x + 420, 320)], BW, 6)
            c.line([(x + 420, 320), (x + 840, 320)], BW, 10)
            c.rrect(x + 530, 292, 180, 56, 6, fill=WHITE, stroke=BW, lw=6)
            c.text(x + 620, 270, '0.1 Ω', 46, INK, True, 'c')
            c.text(x + 620, 410, '1.8 A × 0.1 Ω = 0.18 V', 42, ACT, True, 'c')
        else:
            c.line([(x + 300, 185), (x + 420, 185), (x + 420, 290), (x + 840, 290)], BW, 10)
            c.line([(x + 300, 455), (x + 420, 455), (x + 420, 350), (x + 840, 350)], BW, 6)
            c.text(x + 620, 425, 'only 0.02 A here', 46, GRN, True, 'c')
        c.circ(x + 840, 320, 15, fill=GRN)
        c.text(x + 985, 455, 'the computer', 36, INK, False, 'c')
        c.text(x + 985, 500, 'measures from here', 36, INK, False, 'c')
        c.line([(x + 900, 420), (x + 846, 336)], INK, 3)
        words(c, x, 620, ('The computer measures against the common point near the battery. As soon as the motors pull, the minus of the sensor lies 0.18 V higher.', 'The wires meet only at the battery or at one common point near it.')[i], 42, INK, 1100)
    c.line([(1200, 20), (1200, 760)], LINE, 3)
    save(c, 'E8_G5_earth.png')


@picture
def g6():
    """E8_G6_chain.png: four parts in a row."""
    c = Cv(1400, 640)
    x = 60
    for k, (w, t) in enumerate(((260, 'plate'), (320, 'holder'), (320, 'motor'), (260, 'wheel'))):
        c.rrect(x, 120, w - 6, 200, 8, fill=(PALE, (0.86, 0.90, 0.93))[k % 2], stroke=GRY, lw=3)
        c.text(x + w / 2, 212, t, 46, INK, True, 'c')
        c.text(x + w / 2, 272, '± 0.2 mm', 42, THINK, False, 'c')
        x += w
    c.line([(60, 380), (x, 380)], INK, 4)
    for q in (60, x):
        c.line([(q, 340), (q, 400)], INK, 4)
    c.text((60 + x) / 2, 470, 'the worst case: ± 0.8 mm', 48, ACT, True, 'c')
    c.text((60 + x) / 2, 535, '92 of 100 robots: inside ± 0.40 mm', 46, SENSE, True, 'c')
    c.text((60 + x) / 2, 600, '95 of 100 robots: inside ± 0.45 mm', 46, SENSE, True, 'c')
    save(c, 'E8_G6_chain.png')


@picture
def g10():
    """E8_G10_job.png: how much longer one job takes in our model."""
    c = Cv(1400, 740)
    a = Axes(c, 60, 60, 1290, 520, (0, 4), (0, 1), (0, 1, 2, 3, 4), [], 'Real time / planned time of one job', '')
    x = np.linspace(0.05, 4, 300)
    f = np.exp(-(np.log(x / 1.3)) ** 2 / (2 * 0.45 ** 2)) / x
    f /= f.max() * 1.08
    c.line([(a.X(0), a.Y(0))] + [(a.X(p), a.Y(q)) for p, q in zip(x, f)] + [(a.X(4), a.Y(0))], THINK, 5, close=True, fill=(0.87, 0.86, 0.95))
    late = x >= 2.3
    c.line([(a.X(2.3), a.Y(0))] + [(a.X(p), a.Y(q)) for p, q in zip(x[late], f[late])] + [(a.X(4), a.Y(0))], ACT, 4, close=True, fill=(0.97, 0.82, 0.77))
    c.line([(a.X(1), a.Y(0)), (a.X(1), a.Y(1.02))], INK, 4, dash=[14, 12])
    c.text(a.X(1) - 14, a.Y(0.96), 'as planned', 42, INK, False, 'r')
    c.text(a.X(1.72), a.Y(0.86), 'half of the jobs: more than 1.3', 42, THINK, True)
    c.text(a.X(2.35), a.Y(0.30), 'one of ten: more than 2.3', 42, ACT, True)
    save(c, 'E8_G10_job.png')


@picture
def turns():
    """E8_topic2_turns.png: from 6 m in 30 s to 84 turns per minute."""
    c = Cv(1400, 860)
    c.text(700, 56, 'One turn of the wheel: 3.14 × 8 cm = 25 cm', 48, INK, True, 'c')
    g = 420
    c.line([(40, g), (1360, g)], INK, 6)
    r, x0, k = 125, 220, 125 / 4.0                             # pixels for one cm
    for i in range(2):
        x = x0 + i * 25.13 * k
        c.circ(x, g - r, r, fill=(0.24, 0.28, 0.33) if i == 0 else None, stroke=(0.24, 0.28, 0.33), w=12)
        c.circ(x, g - r, r - 34, fill=(0.93, 0.95, 0.97) if i == 0 else None, stroke=GRY, w=4)
        c.circ(x, g - 12, 15, fill=ACT)
        c.line([(x, g - r), (x, g - 26)], ACT, 7)
    c.arrow(x0 + 170, g - r, x0 + 25.13 * k - 170, g - r, GRY, 7, 30)
    y = g + 52
    c.line([(x0, y), (x0 + 25.13 * k, y)], SENSE, 6)
    for x in (x0, x0 + 25.13 * k):
        c.line([(x, y - 20), (x, y + 20)], SENSE, 6)
    c.text(x0 + 12.5 * k, y + 62, '25 cm', 54, SENSE, True, 'c')
    for i, (a, b, col) in enumerate((('6 m in 30 s', '0.20 m/s', GRY), ('we choose', '0.35 m/s', THINK), ('for the motor', '84 rpm', ACT))):
        x = 30 + 465 * i
        c.rrect(x, 610, 400, 210, 18, fill=PALE)
        c.text(x + 200, 676, a, 42, INK, False, 'c')
        c.text(x + 200, 772, b, 66, col, True, 'c')
        if i < 2:
            c.arrow(x + 408, 715, x + 458, 715, INK, 6, 24)
    save(c, 'E8_topic2_turns.png')


@picture
def folder():
    """E8_topic6_folder.png: the folder that another person gets."""
    c = Cv(1400, 1000)
    F = [('1_sentence_and_test.html', 'what it does, 9 of 10 runs', THINK), ('2_parts_list.html', 'numbers, prices, weights', THINK), ('drawings', 'plate, holder: original files and STEP', SENSE), ('wiring', 'plan, photographs with a ruler', SENSE),
         ('program_v2.3', 'and calibration, robot 1', ACT), ('building.html', 'eight steps, eight tests', THINK), ('what_did_not_work.html', 'the fault diary', DAMB), ('LICENCE.txt', 'who may do what', GRN)]
    c.rrect(20, 20, 300, 60, 14, fill=(0.96, 0.80, 0.42))
    c.rrect(20, 50, 1360, 930, 18, fill=(0.99, 0.95, 0.85), stroke=(0.96, 0.80, 0.42), lw=6)
    c.text(60, 124, 'bookworm', 54, INK, True)
    for i, (n, t, col) in enumerate(F):
        y = 160 + 100 * i
        c.rrect(60, y, 1280, 84, 10, fill=WHITE, stroke=LINE, lw=3)
        if '.' in n and 'program' not in n:
            c.rrect(88, y + 14, 44, 56, 5, fill=WHITE, stroke=col, lw=5)
            for q in (30, 42, 54):
                c.line([(97, y + q), (123, y + q)], col, 4)
        else:
            c.rrect(82, y + 16, 28, 18, 5, fill=col)
            c.rrect(82, y + 24, 58, 46, 6, fill=col)
        c.text(164, y + 56, n, 40, INK, True)
        c.text(1318, y + 56, t, 36, GRY, False, 'r')
    save(c, 'E8_topic6_folder.png')


if __name__ == '__main__':
    for n in sys.argv[1:] or todo:
        todo[n]()
        print(n, end=' ', flush=True)
    print()
