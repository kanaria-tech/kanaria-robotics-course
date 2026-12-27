"""Flat pictures of lecture B4.   DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib .venv/bin/python B4/B4_figures_2d.py [name ...]
-> pictures/B4_*.png. Numbers: B4_numbers.py. Text in pictures: at least 14 pt on the slide (39 px at a width of 1400 px)."""

import math
import sys

from B4_draw import *  # noqa: F403

which = sys.argv[1:]
PI = math.pi
FIGS = {}


def fig(f):
    FIGS[f.__name__] = f
    return f


@fig
def topic1_circle():
    c = Cv(1400, 940)
    v = View(c, 470, 500, 640)
    door_top(v, 0)
    for a in (30, 60, 90):
        door_top(v, math.radians(a), a=0.28 if a < 90 else 0.55, wall=False)
    circle_of_handle(v)
    v.arrow(*bar(math.radians(84)), *bar(math.radians(89)), GRN, 6, 30)
    v.text(-0.68, 0.50, 'hinge', 40)
    v.arrow(-0.47, 0.515, -0.05, 0.46, INK, 3, 16)
    v.text(-0.70, -0.33, 'handle', 40)
    v.arrow(-0.48, -0.32, -0.10, -0.345, INK, 3, 16)
    v.text(0.62, -0.42, 'the handle', 42, GRN, bold=True)
    v.text(0.62, -0.49, 'travels 1.26 m', 42, GRN, bold=True)
    v.text(0.99, 0.50, 'door open', 40)
    v.text(-0.70, 0.02, 'robot side', 40, GRY)
    save(c, 'B4_topic1_circle')


@fig
def topic1_arm_only():
    c = Cv(1400, 940)
    v = View(c, 700, 500, 640)
    s = (-0.66, -0.06)
    v.c.circ(*v(*s), 0.86 * v.k, fill=(0.93, 0.97, 0.97))
    v.arc(*s, 0.86, -1.05, 1.05, SENSE, 5, dash=[16, 12])
    door_top(v, 0, a=0.35)
    circle_of_handle(v)
    a = math.radians(15)
    door_top(v, a, wall=False)
    robot_top(v, *s, hand=bar(a))
    v.text(0.30, -0.40, 'the hand would have', 40, GRN, bold=True)
    v.text(0.30, -0.47, 'to go on along here', 40, GRN, bold=True)
    v.text(-1.06, 0.53, 'limit of the program: 86 cm', 40, SENSE, bold=True)
    v.arrow(-0.36, 0.545, -0.14, 0.60, SENSE, 4, 18)
    v.text(0.24, 0.53, 'the end: door open by 15°', 40, INK, bold=True)
    save(c, 'B4_topic1_arm_only')


@fig
def topic1_wheels_only():
    c = Cv(1400, 940)
    v = View(c, 560, 500, 640)
    door_top(v, 0, a=0.3)
    circle_of_handle(v)
    a = math.radians(30)
    door_top(v, a, wall=False)
    b0, b1 = bar(0), bar(a)
    dx = b1[0] - b0[0]
    s = (-0.66 + dx, -0.06)
    e0 = inverse(-0.66, -0.06, *b0)
    robot_top(v, *s, hand=(b0[0] + dx, b0[1]), elbow=(e0[0] + dx, e0[1]))
    v.line([(b0[0], b0[1]), (b0[0] + 0.86, b0[1])], ACT, 5, dash=[16, 12])
    v.text(0.43, -0.44, 'the stiff hand goes straight', 40, ACT, bold=True)
    v.text(0.86, 0.12, 'the handle', 40, GRN, bold=True)
    v.text(0.86, 0.05, 'goes round', 40, GRN, bold=True)
    v.line([(b0[0] + dx, b0[1]), b1], INK, 4)
    v.text(-0.85, 0.50, 'door open by 30°:', 40)
    v.text(-0.85, 0.43, 'already 8 cm apart', 40, bold=True)
    v.arrow(-0.30, 0.41, b1[0] - 0.02, b1[1] + 0.03, INK, 3, 16)
    save(c, 'B4_topic1_wheels_only')


@fig
def topic1_count():
    c = Cv(1400, 720)
    v = View(c, 230, 640, 440)
    robot_side(v, 0, lean=0.0, reach=0.72)
    v.line([(-0.5, 0), (0.9, 0)], GRY, 5)
    v.arrow(-0.10, -0.08, 0.24, -0.08, ACT, 8, 28)
    v.arrow(0.13, 0.62, 0.36, 0.62, ACT, 8, 28)
    v.arc(0, 1.20, 0.10, 0.4, 5.6, ACT, 7)
    v.arc(0.36, 1.20, 0.10, 0.4, 5.6, ACT, 7)
    for x, z, n in ((-0.20, -0.115, '1'), (0.41, 0.59, '2'), (-0.025, 1.17, '3'), (0.335, 1.17, '4')):
        v.text(x, z, n, 44, INK, bold=True)
    c.text(720, 110, 'Four drives', 48, INK, bold=True)
    for i, (n, h, d) in enumerate((('1', 'wheels', 'the whole robot rolls'), ('2', 'body', 'the upper body slides'), ('3', 'shoulder', 'turns the whole arm'), ('4', 'elbow', 'turns the forearm'))):
        y = 200 + i * 78
        c.text(720, y, n, 44, INK, bold=True)
        c.text(770, y, h, 44, ACT, bold=True)
        c.text(975, y, d, 42, INK)
    c.text(720, 560, 'Two numbers', 48, INK, bold=True)
    c.text(720, 635, 'hand: how far ahead, how far aside', 42, SENSE, bold=True)
    save(c, 'B4_topic1_count')


@fig
def topic1_push_pull():
    c = Cv(1400, 860)
    for x0, sgn, head, x, a, t1, t2 in ((330, 1, 'Push', -0.42, 28, 'The robot follows', 'the door.'), (1210, -1, 'Pull', -0.98, 38, 'The door sweeps through', 'the place of the robot.')):
        v = View(c, x0, 400, 400)
        door_top(v, 0, a=0.3, near=0.30)
        circle_of_handle(v, 0, sgn * PI / 2)
        door_top(v, sgn * math.radians(a), wall=False)
        robot_top(v, x, -0.06, hand=bar(sgn * math.radians(a)))
        v.arrow(x - sgn * 0.15, 0.30, x + sgn * 0.17, 0.30, ACT, 9, 32)
        x1 = 40 if sgn > 0 else 720
        c.text(x1, 66, head, 54, INK, bold=True)
        c.text(x1, 775, t1, 42, INK)
        c.text(x1, 828, t2, 42, INK)
    c.line([(665, 30), (665, 830)], LINE, 4)
    save(c, 'B4_topic1_push_pull')


@fig
def topic2_comfort():
    import json

    d = json.load(open(ROOT + '/B4/B4_chart_data.json'))['comfort']
    c = Cv(1400, 860)
    x0, y0, w, h = 110, 700, 1200, 520
    X = lambda m: x0 + w * m / 0.9
    Y = lambda q: y0 - h * q
    c.rrect(X(0.45), Y(1.06), X(0.80) - X(0.45), y0 - Y(1.06), 8, fill=(0.89, 0.96, 0.91))
    c.line([(x0, y0), (x0 + w, y0)], GRY, 4)
    c.line([(X(m), Y(q)) for m, q in zip(d['x'], d['w'])], SENSE, 8)
    for m in (0, 0.2, 0.4, 0.6, 0.8):
        c.line([(X(m), y0), (X(m), y0 + 12)], GRY, 3)
        c.text(X(m), y0 + 55, f'{100 * m:.0f}', 40, GRY, al='c')
    c.text(x0 + w, y0 + 115, 'from the shoulder to the hand (cm)', 40, GRY, al='r')
    c.circ(X(0.6), Y(math.sin(2 * math.acos(0.6 / 0.9))), 17, fill=ACT)
    c.text(X(0.60) - 26, Y(1.10), 'our rule: 60', 42, ACT, bold=True, al='c')
    c.text(X(0.17), Y(0.89), 'folded: it loses', 40, INK, al='c')
    c.text(X(0.17), Y(0.80), 'one direction', 40, INK, al='c')
    c.text(X(0.62), Y(0.42), 'stretched: it', 40, INK, al='c')
    c.text(X(0.62), Y(0.33), 'loses one direction', 40, INK, al='c')
    c.arrow(X(0.76), Y(0.38), X(0.875), Y(0.38), INK, 4, 18)
    c.text(x0, 60, 'How well can the arm move its hand?', 44, INK, bold=True)
    save(c, 'B4_topic2_comfort')


@fig
def topic2_directions():
    c = Cv(1400, 940)
    v = View(c, 800, 330, 760)
    s, hnd = (-0.66, -0.06), bar(0)
    door_top(v, 0, a=0.5, near=0.3)
    robot_top(v, *s, hand=hnd)
    e = inverse(*s, *hnd)
    k = 0.30
    v.arrow(*hnd, hnd[0] + k, hnd[1], INK, 9, 32)
    d = (-(hnd[1] - s[1]), hnd[0] - s[0])
    v.arrow(*hnd, hnd[0] + d[0] * k / 0.667, hnd[1] + d[1] * k / 0.667, THINK, 9, 32)
    d2 = (-(hnd[1] - e[1]), hnd[0] - e[0])
    v.arrow(*hnd, hnd[0] + d2[0] * k / 0.667, hnd[1] + d2[1] * k / 0.667, SENSE, 9, 32)
    v.text(hnd[0] + k + 0.03, hnd[1] - 0.015, 'wheels', 42, INK, bold=True)
    v.text(hnd[0] + 0.165, hnd[1] + 0.27, 'shoulder', 42, THINK, bold=True)
    v.text(hnd[0] - 0.33, hnd[1] + 0.20, 'elbow', 42, SENSE, bold=True)
    save(c, 'B4_topic2_directions')


@fig
def topic3_two_turns():
    c = Cv(1400, 900)
    v = View(c, 420, 800, 640)
    v.line([(-0.6, 0), (1.5, 0)], GRY, 5)
    robot_side(v, 0, reach=0.60)
    v.box(0.68, 0.62, 0.05, 1.24, fill=DOORC)
    v.box(0.625, 1.0, 0.03, 0.3, fill=AMB)
    com(v, 0.013, 0.44, 0.045)
    v.arrow(0.013, 0.44, 0.013, 0.02, THINK, 9, 32)
    v.text(0.05, 0.17, 'weight', 40, WHITE, bold=True)
    v.arrow(0.58, 1.08, 0.18, 1.08, ACT, 9, 32)
    v.text(-0.10, 1.15, 'the door pushes back', 42, ACT, bold=True)
    v.line([(-0.2, -0.05), (-0.2, 1.0)], GRY, 3, dash=[12, 10])
    v.line([(-0.33, 0), (-0.33, 1.0)], ACT, 5)
    v.text(-0.57, 0.52, '1.0 m', 42, ACT, bold=True)
    v.line([(-0.2, -0.05), (0.013, -0.05)], THINK, 6)
    v.text(-0.22, -0.13, '21 cm', 42, THINK, bold=True)
    v.circ(-0.2, 0, 0.018, fill=RED)
    v.text(-0.62, -0.13, 'edge', 42, RED, bold=True)
    v.arrow(-0.43, -0.10, -0.23, -0.01, RED, 4, 18)
    v.text(0.80, 0.75, 'turns the robot back:', 40, ACT)
    v.text(0.80, 0.67, 'push × 1.0 m', 42, ACT, bold=True)
    v.text(0.80, 0.52, 'holds it down:', 40, THINK)
    v.text(0.80, 0.44, 'weight × 0.21 m', 42, THINK, bold=True)
    save(c, 'B4_topic3_two_turns')


@fig
def topic3_pressure():
    c = Cv(1400, 640)
    for i, (F, p, t) in enumerate(((0, 0.0, 'no push'), (41, -0.104, '41 N'), (77, -0.196, '77 N'), (98, -0.25, '98 N: tips'))):
        v = View(c, 200 + i * 340, 480, 330)
        v.line([(-0.42, 0), (0.48, 0)], GRY, 4)
        robot_side(v, 0, reach=0.45, tilt=0.12 if F == 98 else 0)
        v.box(0, -0.10, 0.40, 0.045, fill=GRN)
        q = max(0.013 + p, -0.2)
        v.circ(q, -0.10, 0.062 if F == 0 else 0.045, fill=ACT)
        com(v, 0.013, -0.10, 0.04)
        c.text(200 + i * 340, 600, t, 44, RED if F == 98 else INK, bold=True, al='c')
    c.text(20, 50, 'orange: here the floor pushes back', 42, ACT, bold=True)
    c.text(1380, 50, 'green: between the wheels', 42, GRN, bold=True, al='r')
    save(c, 'B4_topic3_pressure')


@fig
def topic3_lean():
    c = Cv(1400, 760)
    for x0, lean, cm, n, f in ((330, 0.0, 0.013, '21 cm', '84 N'), (1010, 0.15, 0.083, '28 cm', '111 N')):
        v = View(c, x0, 590, 480)
        v.line([(-0.55, 0), (0.75, 0)], GRY, 4)
        robot_side(v, 0, lean=lean, reach=0.60)
        com(v, cm, 0.44, 0.05)
        v.line([(cm, 0.38), (cm, -0.06)], THINK, 4, dash=[10, 8])
        v.line([(-0.2, -0.06), (cm, -0.06)], THINK, 8)
        v.text(-0.22, -0.17, n, 44, THINK, bold=True)
        c.text(x0 - 40, 745, f'tips at {f}', 46, ACT, bold=True, al='c')
    c.text(250, 60, 'upright', 46, INK, bold=True, al='c')
    c.text(1010, 60, 'leans by 15 cm', 46, INK, bold=True, al='c')
    save(c, 'B4_topic3_lean')


def stripes(c, xa, xb, ya, yb, d=24):
    # diagonal white lines inside a rectangle
    k = math.floor((xa + ya) / d) * d
    while k < xb + yb:
        a, b = max(xa, k - yb), min(xb, k - ya)
        if b - a > 2:
            c.line([(a, k - a), (b, k - b)], (0.55, 0.80, 0.80), 4)
        k += d


def outcome_map(name, prefix, ys, ylab, line_tip, line_slide=None, title=''):
    import json

    d = json.load(open(ROOT + '/B4/B4_webots_maps.json'))
    cells = {}
    for r in d:
        k, a, b = r['job'].split()
        if k == prefix:
            # "turned away" and "stuck" get the same colour. In the grip map the measured slip of the wheels came first in all of them
            end = {'turned away': 'stuck'}.get(r['end'], r['end'])
            assert end in ('through', 'fell over', 'stuck') and (end != 'stuck' or prefix == 'lean' or r['first'] == 'slide'), r
            cells.setdefault((float(a), int(b)), []).append(end)
    fx = sorted({k[1] for k in cells})
    c = Cv(1400, 940)
    x0, y0, w, h = 190, 730, 1160, 600
    lo, hi = min(fx), max(fx)
    st = fx[1] - fx[0]
    X = lambda f: x0 + w * (f - lo + st / 2) / (hi - lo + st)
    n = len(ys)
    H = h / n
    col = {'through': GRN, 'fell over': RED, 'stuck': SENSE}
    for j, y in enumerate(ys):
        cy = y0 - (j + 0.5) * H
        for f in fx:
            e = cells.get((y, f), [])
            cw = w / len(fx) - 6
            for i, k in enumerate(sorted(e, key=lambda q: list(col).index(q))):
                xa, xb, ya, yb = X(f) - cw / 2 + i * cw / len(e), X(f) - cw / 2 + (i + 1) * cw / len(e), cy - H / 2 + 3, cy + H / 2 - 3
                c.rrect(xa, ya, xb - xa, yb - ya, 1, fill=col[k])
                if k == 'stuck':
                    stripes(c, xa, xb, ya, yb)
            c.text(X(f), cy + 14, str(sum(k == 'through' for k in e)), 40, WHITE, bold=True, al='c')
        c.text(x0 - 18, cy + 14, ylab(y), 40, INK, al='r')
    for f in fx[:: 2 if len(fx) > 12 else 1]:
        c.text(X(f), y0 + 50, str(f), 40 if len(fx) < 12 else 39, GRY, al='c')
    c.text(x0 + w, y0 + 105, 'force of the closer at the handle (N)', 40, GRY, al='r')
    if line_tip:
        c.line([(X(line_tip(y)), y0 - (j + e) * H) for j, y in enumerate(ys) for e in (0.0, 1.0)], INK, 7, dash=[18, 12])
    if line_slide:
        c.line([(max(x0, min(x0 + w, X(line_slide(y)))), y0 - (j + e) * H) for j, y in enumerate(ys) for e in (0.0, 1.0)], WHITE, 11)
        c.line([(max(x0, min(x0 + w, X(line_slide(y)))), y0 - (j + e) * H) for j, y in enumerate(ys) for e in (0.0, 1.0)], INK, 6)
    c.text(x0 - 170, 60, title, 44, INK, bold=True)
    c.text(1380, 60, 'number: how many of 5 tries went through', 40, GRY, al='r')
    x = 20
    for t, k in (('through the door', GRN), ('fell over', RED), ('turned away' if prefix == 'lean' else 'slid, then turned away or stuck', SENSE)):
        c.rrect(x, y0 + 145, 44, 40, 6, fill=k)
        if k == SENSE:
            stripes(c, x, x + 44, y0 + 145, y0 + 185)
        x += 58 + c.text(x + 58, y0 + 179, t, 40, INK) + 50
    save(c, name)


@fig
def topic3_map_lean():
    cen = {0.0: 0.2129, 0.05: 0.2361, 0.10: 0.2593, 0.15: 0.2826}
    outcome_map('B4_topic3_map_lean', 'lean', [0.0, 0.05, 0.10, 0.15], lambda y: f'{100 * y:.0f} cm', lambda y: 40 * 9.81 * cen[y], title='How far does the body lean?')


@fig
def topic3_map_grip():
    outcome_map('B4_topic3_map_grip', 'grip', [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50], lambda y: f'{y:.2f}', lambda y: 40 * 9.81 * 0.2129, title='Grip of the floor')


@fig
def topic4_feet():
    c = Cv(1400, 620)
    v = View(c, 330, 330, 900)
    v.box(0, 0, 0.40, 0.50, fill=(0.89, 0.96, 0.91), stroke=GRN, lw=5)
    for u in (-0.2, 0.2):
        for w in (-0.23, 0.23):
            v.box(u, w, 0.12, 0.045, fill=DARK)
    com(v, 0, 0, 0.03)
    c.text(330, 610, 'our robot: 40 cm', 42, INK, bold=True, al='c')
    v = View(c, 880, 330, 900)
    v.line([(-0.05, -0.149), (0.12, -0.149), (0.12, 0.149), (-0.05, 0.149)], GRN, 5, close=True, fill=(0.89, 0.96, 0.91))
    for w in (-0.119, 0.119):
        v.box(0.035, w, 0.19, 0.065, fill=DARK)
    com(v, 0.003, 0, 0.03)
    c.text(910, 610, 'G1: 17 cm', 42, INK, bold=True, al='c')
    v = View(c, 1210, 330, 900)
    v.line([(-0.125, -0.13), (0.125, -0.13), (0.125, 0.13), (-0.125, 0.13)], GRN, 5, close=True, fill=(0.89, 0.96, 0.91))
    for w in (-0.10, 0.10):
        v.box(0, w, 0.25, 0.09, fill=DARK)
    com(v, 0, 0, 0.03)
    c.text(1215, 610, 'person: 25 cm', 42, INK, bold=True, al='c')
    save(c, 'B4_topic4_feet')


@fig
def topic4_three_ways():
    c = Cv(1400, 900)
    names = ('1  ankles', '2  hips and arms', '3  a step')
    for i in range(3):
        x0 = 230 + i * 470
        v = View(c, x0, 750, 370)
        v.line([(-0.5, 0), (0.62, 0)], GRY, 4)
        if i == 0:
            person_side(v, (0, 0), (0.05, 0.92), (0.10, 1.42), (0.16, 0.95), knee=0.03)
            v.arc(0, 0.07, 0.16, 0.2, 2.6, ACT, 8)
        if i == 1:
            person_side(v, (0, 0), (-0.13, 0.90), (0.22, 1.28), (-0.24, 1.36), head=(0.38, 1.42), knee=-0.03)
            v.arc(-0.13, 0.92, 0.20, 0.4, 2.8, ACT, 8)
        if i == 2:
            person_side(v, (-0.18, 0), (0.12, 0.88), (0.17, 1.38), (0.33, 0.98), foot2=(0.38, 0))
            v.arrow(-0.02, -0.10, 0.42, -0.10, ACT, 8, 28)
        c.text(x0 + 10, 875, names[i], 44, INK, bold=True, al='c')
        v.arrow(-0.52, 1.25, -0.24, 1.25, GRY, 7, 24)
    c.text(30, 60, 'a push from behind:', 42, GRY)
    save(c, 'B4_topic4_three_ways')


@fig
def topic4_free():
    c = Cv(1400, 900)
    for i, (x0, t) in enumerate(((340, 'pulls with 60 N'), (1040, 'the door comes free'))):
        v = View(c, x0, 750, 370)
        v.line([(-0.65, 0), (0.85, 0)], GRY, 4)
        off = -0.10 if i == 0 else -0.16
        person_side(v, (-0.065, 0), (off, 0.90), (off - 0.08, 1.38), (0.42 if i == 0 else 0.36, 1.0), head=(off - 0.06, 1.62), knee=-0.02)
        com(v, off, 0.92, 0.045)
        v.line([(off, 0.86), (off, 0)], THINK, 4, dash=[10, 8])
        ang = 0.10 if i == 0 else 0.95
        if i == 0:
            v.box(0.46, 0.75, 0.05, 1.5, fill=DOORC)
            v.arrow(0.13, 1.17, 0.42, 1.17, ACT, 9, 30)
            v.text(0.02, 1.24, '', 40)
        else:
            v.box(0.40, 0.75, 0.05, 1.5, fill=DOORC)
            v.arrow(off + 0.02, -0.08, off - 0.22, -0.08, RED, 9, 30)
        c.text(x0, 865, t, 44, INK, bold=True, al='c')
    c.text(30, 60, 'door and weight hold each other', 42, THINK, bold=True)
    c.text(1370, 60, 'only the weight is left', 42, RED, bold=True, al='r')
    save(c, 'B4_topic4_free')


@fig
def topic4_third_foot():
    c = Cv(1400, 900)
    v = View(c, 420, 840, 440)
    v.line([(-0.6, 0), (1.9, 0)], GRY, 4)
    v.box(0.60, 0.80, 0.10, 1.6, fill=WALL)
    person_side(v, (-0.10, 0), (0.05, 0.90), (0.13, 1.38), (0.54, 1.20), foot2=(0.10, 0))
    v.arrow(0.53, 1.06, 0.28, 1.06, ACT, 9, 30)
    v.text(0.20, 0.95, '20 N', 42, ACT, bold=True)
    v.text(0.78, 1.16, '20 N × 1.2 m = 24 N m', 44, ACT, bold=True)
    v.text(0.78, 1.03, 'the hand holds back', 42, INK)
    v.text(0.78, 0.78, '589 N × 0.04 m = 24 N m', 44, THINK, bold=True)
    v.text(0.78, 0.65, 'the weight, 4 cm in front', 42, INK)
    v.text(0.78, 0.55, 'of the toes', 42, INK)
    save(c, 'B4_topic4_third_foot')


@fig
def topic4_footsteps():
    c = Cv(1400, 860)
    v = View(c, 560, 470, 480)
    door_top(v, 0, a=0.3, near=0.55)
    door_top(v, math.radians(82), wall=False)
    circle_of_handle(v, dash=[14, 12])
    st = [(-0.62, -0.02, 0), (-0.60, -0.26, 0), (-0.30, -0.02, 1), (0.02, -0.26, 2), (0.34, -0.02, 3), (0.66, -0.24, 4), (0.98, -0.04, 5)]
    for i, (x, y, n) in enumerate(st):
        left = y > -0.15
        v.box(x, y, 0.25, 0.095, fill=SENSE if left else THINK)
        if n:
            v.text(x - 0.025, y - 0.03, str(n), 42, WHITE, bold=True)
    v.text(-1.12, 0.62, 'the hand opens', 40, INK)
    v.text(-1.12, 0.53, 'during steps 1 to 3', 40, INK)
    v.text(0.98, 0.40, 'then the', 40, INK)
    v.text(0.98, 0.31, 'body holds', 40, INK)
    v.text(0.98, 0.22, 'the door', 40, INK)
    v.text(-1.12, -0.62, 'left foot', 42, SENSE, bold=True)
    v.text(-0.75, -0.62, 'right foot', 42, THINK, bold=True)
    save(c, 'B4_topic4_footsteps')


@fig
def topic5_compromise():
    c = Cv(1400, 620)
    x0, w = 90, 1220
    X = lambda f: x0 + w * (f - 40) / 80
    y = 330
    c.rrect(X(40), y - 32, X(83.5) - X(40), 64, 6, fill=(0.80, 0.92, 0.84))
    c.rrect(X(83.5), y - 32, X(120) - X(83.5), 64, 6, fill=(0.97, 0.83, 0.80))
    for f in range(40, 121, 20):
        c.line([(X(f), y + 32), (X(f), y + 46)], GRY, 3)
        c.text(X(f), y + 90, f'{f} N', 40, GRY, al='c')
    c.text(X(46), y + 14, 'stands', 42, GRN, bold=True)
    c.text(X(119), y + 14, 'falls over', 42, RED, bold=True, al='r')
    for f, t, col, dy in ((60, 'balance wants', THINK, -150), (110, 'the door wants', ACT, -150)):
        c.text(X(f), y + dy, t, 42, col, bold=True, al='c')
        c.arrow(X(f), y + dy + 18, X(f), y - 36, col, 8, 28)
    c.circ(X(85), y, 24, fill=INK)
    c.text(X(85), y - 235, 'middle: 85 N', 46, INK, bold=True, al='c')
    c.arrow(X(85), y - 218, X(85), y - 32, INK, 6, 26)
    c.text(x0, y + 175, 'Limit of our robot when it stands upright: 84 N.', 40, GRY)
    save(c, 'B4_topic5_compromise')


@fig
def G2_null():
    c = Cv(1400, 760)
    v = View(c, 960, 330, 700)
    hnd = bar(0)
    door_top(v, 0, a=0.6, near=0.25)
    for x, a in ((-0.86, 0.22), (-0.76, 0.35), (-0.66, 1.0)):
        robot_top(v, x, -0.06, hand=hnd, a=a)
    v.arrow(-0.62, 0.26, -0.90, 0.26, INK, 8, 28)
    v.text(-0.76, 0.33, 'the wheels roll back', 42, INK, al='c')
    v.text(0.06, -0.37, 'the hand', 42, SENSE, bold=True)
    v.text(0.06, -0.45, 'stays', 42, SENSE, bold=True)
    save(c, 'B4_G2_null')


@fig
def G7_schedule():
    # five steps, one after the other: the left foot swings in steps 1, 3, 5, the right one in 2 and 4 (as in topic4_footsteps)
    c = Cv(1400, 700)
    X = lambda t: 420 + 185 * t
    swing = [(0.45 + 0.85 * k, 0.45 + 0.85 * k + 0.6) for k in range(5)]
    stand = lambda which: list(zip([0] + [swing[k][1] for k in which], [swing[k][0] for k in which] + [5]))
    rows = (('left foot', stand((0, 2, 4)), SENSE), ('right foot', stand((1, 3)), THINK), ('hand on the bar', [(0.2, 3.1)], ACT), ('shoulder on the door', [(2.8, 4.7)], AMB))
    c.rrect(X(0.25), 14, X(4.65) - X(0.25), 60, 6, fill=(1.0, 0.93, 0.85))
    c.text((X(0.25) + X(4.65)) / 2, 58, 'the door must be held', 42, INK, al='c')
    for i, (n, iv, col) in enumerate(rows):
        y = 100 + i * 105
        c.text(395, y + 42, n, 42, INK, al='r')
        c.rrect(X(0), y, X(5) - X(0), 62, 6, fill=LT)
        for a, b in iv:
            c.rrect(X(a), y, X(b) - X(a), 62, 6, fill=col)
    for k, (a, b) in enumerate(swing):
        c.text((X(a) + X(b)) / 2, 100 + 105 * (k % 2) + 47, str(k + 1), 42, INK, bold=True, al='c')
    c.arrow(X(0), 540, X(5), 540, GRY, 4, 18)
    c.text(X(5), 592, 'time', 42, GRY, al='r')
    c.text(20, 660, 'coloured: it touches.   1 to 5: the foot is in the air during this step.', 42, INK)
    save(c, 'B4_G7_schedule')


@fig
def G9_hinge():
    # a real fit: 60 points, 1 mm of noise, as in B4_numbers.py. Hinge at (0, 0.45), radius of the bar 0.80 m
    import numpy as np

    c = Cv(1400, 800)
    v = View(c, 330, 330, 520)
    door_top(v, 0, a=0.35, near=0.25)
    rng = np.random.default_rng(4)
    out = {}
    for d, col, w in ((30, GRN, 6), (10, ACT, 6)):
        a = np.radians(np.linspace(0, d, 60))
        x, y = 0.80 * np.sin(a) + rng.normal(0, 0.001, 60), 0.45 - 0.80 * np.cos(a) + rng.normal(0, 0.001, 60)
        k = np.linalg.lstsq(np.column_stack([x, y, np.ones(60)]), -(x * x + y * y), rcond=None)[0]
        cx, cy, r = -k[0] / 2, -k[1] / 2, math.sqrt(k[0] ** 2 / 4 + k[1] ** 2 / 4 - k[2])
        out[d] = (cx, cy, r)
        s = np.linspace(math.radians(-90), math.radians(-5 if d == 30 else 80), 80)
        v.line([(cx + r * math.cos(q), cy + r * math.sin(q)) for q in s], col, 4, dash=[14, 12])
        v.line([(p, q) for p, q in zip(x, y)], col, 14 if d == 10 else 9)
        v.circ(cx, cy, 0.028, fill=col)
    print('   fitted:', {d: [round(float(q), 3) for q in o] for d, o in out.items()})
    r10, r30 = 100 * out[10][2], 100 * out[30][2]
    v.text(0.98, 0.50, f'after 30°: hinge {r30:.0f} cm away', 42, GRN, bold=True)
    v.text(0.98, 0.06, f'after 10°: {r10:.0f} cm, wrong', 42, ACT, bold=True)
    v.text(0.98, -0.35, 'the true distance is 80 cm', 42, INK)
    v.arrow(0.96, 0.515, out[30][0] + 0.05, out[30][1] + 0.01, GRN, 4, 18)
    v.arrow(0.96, 0.075, out[10][0] + 0.05, out[10][1], ACT, 4, 18)
    save(c, 'B4_G9_hinge')


# ------------------------------------------------------------------ charts
def series():
    import json

    return json.load(open(ROOT + '/B4/B4_webots_series.json'))


def nice(v):
    return f'{v:g}'.replace('-', '−')


def chart(name, curves, xr, yr, xt, yt, xlab, title, zero=False, marks=(), size=(1400, 900), dots=()):
    """curves: (xs, ys, colour, label, label x, label y, dash). marks: (y, colour, text). Lengths of the axes in data units."""
    c = Cv(*size)
    x0, y0, w, h = 130, size[1] - 150, size[0] - 180, size[1] - 270
    X = lambda q: x0 + w * (q - xr[0]) / (xr[1] - xr[0])
    Y = lambda q: y0 - h * (q - yr[0]) / (yr[1] - yr[0])
    for q in yt:
        c.line([(x0, Y(q)), (x0 + w, Y(q))], LINE, 2)
        c.text(x0 - 18, Y(q) + 14, nice(q), 40, GRY, al='r')
    base = 0 if zero else yr[0]
    c.line([(x0, Y(base)), (x0 + w, Y(base))], GRY, 4)
    for q in xt:
        c.line([(X(q), y0), (X(q), y0 + 12)], GRY, 3)
        c.text(X(q), y0 + 56, nice(q), 40, GRY, al='c')
    c.text(x0 + w, y0 + 118, xlab, 40, GRY, al='r')
    for y, col, s in marks:
        c.line([(x0, Y(y)), (x0 + w, Y(y))], col, 5, dash=[14, 10])
        c.text(x0 + w, Y(y) - 16, s, 40, col, bold=True, al='r')
    for xs, ys, col, lab, lx, ly, dash in curves:
        p = [(X(a), Y(min(max(b, yr[0]), yr[1]))) for a, b in zip(xs, ys) if xr[0] <= a <= xr[1]]
        c.line(p, col, 8, dash=dash)
        if lab:
            c.text(X(lx), Y(ly), lab, 42, col, bold=True)
    for x, y, col in dots:
        c.circ(X(x), Y(y), 15, fill=col)
    c.text(20, 56, title, 44, INK, bold=True)
    save(c, name)


@fig
def topic2_wheels():
    s = series()
    a, b = s['push'], s['pull']
    chart('B4_topic2_wheels', [(a['t'], a['v'], ACT, 'push door: forwards', 1.4, 0.33, None), (b['t'], b['v'], THINK, 'pull door: backwards', 1.7, -0.325, None)],
          (0, 8), (-0.4, 0.4), (0, 2, 4, 6, 8), (-0.4, -0.2, 0, 0.2, 0.4), 'time (s)', 'Speed of the wheels (m/s)', zero=True)


@fig
def topic3_reserve():
    s = series()
    f = lambda n: (s[n]['t'], s[n]['reserve'])
    chart('B4_topic3_reserve', [(*f('push'), GRN, '30 N', 1.7, 15.3, None), (*f('heavy'), ACT, '60 N', 2.75, 11.4, None), (*f('falls'), RED, '90 N', 0.85, -3.9, None),
                                (*f('leans'), THINK, '90 N, leans', 2.5, 1.9, [22, 12])],
          (0, 5), (-6, 28), (0, 1, 2, 3, 4, 5), (0, 5, 10, 15, 20, 25), 'time (s)', 'Reserve, estimated from the push (cm)', zero=True)


@fig
def topic4_late():
    import json

    d = json.load(open(ROOT + '/B4/B4_chart_data.json'))['free']
    t = [1000 * v for v in d['t']]
    chart('B4_topic4_late', [(t, d['cm'], ACT, 'capture point', 150, 26.5, None)], (0, 300), (0, 30), (0, 100, 200, 300), (0, 10, 20, 30), 'milliseconds after the door comes free',
          'Behind the middle of the foot (cm)', marks=[(12.5, RED, 'heel')], dots=[(62, 12.5, RED)])


@fig
def G10_sleep():
    s = series()
    a, b = s['tilt right'], s['tilt sleeping']
    f = lambda q: ([v - 2 for v in q['t']], q['tilt'])
    chart('B4_G10_sleep', [(*f(a), ACT, 'calculated all the time', 0.75, 8.6, None), (*f(b), GRY, 'with automatic sleep', 2.2, 1.5, None)], (0, 5), (0, 10), (0, 1, 2, 3, 4, 5), (0, 2, 4, 6, 8, 10),
          'seconds after the push begins', 'Tilt of the robot (degrees), push of 95 N')


@fig
def topic6_studies():
    rows = [('ours, simulated, 30 N: passed', 10, 10, SENSE), ('ours, 90 N, leans: passed', 9, 10, SENSE), ('four legs, pull: passed', 20, 20, THINK), ('four legs, push: passed', 18, 20, THINK),
            ('humanoid Alex, pull: opened', 12, 12, ACT), ('humanoid Alex, push: opened', 11, 11, ACT)]
    from scipy.stats import beta

    c = Cv(1400, 860)
    X = lambda q: 640 + 640 * (q - 0.5) / 0.5
    for q in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
        c.line([(X(q), 90), (X(q), 740)], LINE, 3)
        c.text(X(q), 795, f'{100 * q:.0f}%', 40, GRY, al='c')
    for i, (n, k, m, col) in enumerate(rows):
        y = 140 + 106 * i
        lo = beta.ppf(0.025, k, m - k + 1)
        hi = 1 if k == m else beta.ppf(0.975, k + 1, m - k)
        c.text(20, y + 2, n, 38, INK)
        c.text(20, y + 44, f'{k} of {m}', 38, col, bold=True)
        c.line([(X(lo), y), (X(hi), y)], col, 22)
        c.circ(X(k / m), y, 17, fill=WHITE, stroke=col, w=7)
    c.text(1380, 850, 'share of successful tries, with 95% interval', 40, GRY, al='r')
    c.text(20, 50, 'Successful tries', 44, INK, bold=True)
    save(c, 'B4_topic6_studies')


@fig
def G6_weights():
    c = Cv(1400, 860)
    W = (1, 10, 100, 1000)
    a, b = (6.73, 0.69, 0.069, 0.0069), (83.3, 11.9, 1.24, 0.125)
    x0, y0, w, h = 150, 700, 1200, 540
    X = lambda q: x0 + w * (math.log10(q) + 0.15) / 3.3
    Y = lambda q: y0 - h * (math.log10(q) + 2.35) / 4.35
    for q in (0.01, 0.1, 1, 10, 100):
        c.line([(x0, Y(q)), (x0 + w, Y(q))], LINE, 2)
        c.text(x0 - 18, Y(q) + 14, f'{q:g}', 40, GRY, al='r')
    for q in W:
        c.text(X(q), y0 + 60, f'{q:,}', 40, GRY, al='c')
    for ys, col, lab, ly in ((b, ACT, 'arm almost stretched', 30), (a, SENSE, 'comfortable arm', 0.021)):
        c.line([(X(p), Y(q)) for p, q in zip(W, ys)], col, 8)
        for p, q in zip(W, ys):
            c.circ(X(p), Y(q), 14, fill=col)
        c.text(X(14) if ys is b else X(2.0), Y(ly), lab, 42, col, bold=True)
    c.text(x0 + w, y0 + 125, 'weight of the task “hand” against the task “wheels stand still”', 40, GRY, al='r')
    c.text(20, 56, 'Error of the hand (mm/s)', 44, INK, bold=True)
    save(c, 'B4_G6_weights')


# ------------------------------------------------------------------ more drawings
@fig
def opening_child():
    c = Cv(2000, 760)
    P = [('1  reach', lambda v: (person_side(v, (-0.10, 0), (-0.08, 0.90), (-0.05, 1.38), (0.50, 1.0), foot2=(0.02, 0)), v.box(0.56, 0.95, 0.05, 1.9, fill=DOORC))),
         ('2  lean back, pull', lambda v: (person_side(v, (0.0, 0), (-0.14, 0.88), (-0.24, 1.35), (0.40, 1.0), foot2=(-0.12, 0), head=(-0.21, 1.58)), v.box(0.46, 0.95, 0.05, 1.9, fill=DOORC))),
         ('3  step out of its way', lambda v: (person_side(v, (-0.42, 0), (-0.20, 0.88), (-0.18, 1.37), (0.10, 1.02), foot2=(0.02, 0)), v.box(0.10, 0.95, 0.34, 1.9, fill=DOORC, a=0.55))),
         ('4  hold it, walk on', lambda v: (v.box(0.02, 0.95, 0.60, 1.9, fill=DOORC, a=0.45), person_side(v, (-0.12, 0), (0.18, 0.88), (0.24, 1.37), (-0.12, 1.20), foot2=(0.42, 0))))]
    for i, (n, draw) in enumerate(P):
        x0 = 250 + 500 * i
        v = View(c, x0, 650, 310)
        v.line([(-0.72, 0), (0.72, 0)], GRY, 4)
        draw(v)
        c.text(x0, 735, n, 44, INK, bold=True, al='c')
    save(c, 'B4_opening_child')


@fig
def topic1_forces():
    c = Cv(1400, 700)
    X = lambda f: 60 + 1280 * f / 120
    y = 400
    c.rrect(X(0), y - 28, X(84) - X(0), 56, 8, fill=(0.80, 0.92, 0.84))
    c.rrect(X(84), y - 28, X(120) - X(84), 56, 8, fill=(0.97, 0.82, 0.80))
    for f in range(0, 121, 20):
        c.line([(X(f), y + 28), (X(f), y + 42)], GRY, 3)
        c.text(X(f), y + 92, f'{f}', 40, GRY, al='c')
    c.text(1380, y + 150, 'push at the handle (N)', 40, GRY, al='r')
    for f, n, up, x, al in ((22.2, 'indoors, at most: 22 N', 190, 60, 'l'), (30, 'light: 30 N', 280, X(30) + 22, 'l'), (60, 'heavy: 60 N', 190, X(60), 'c'), (90, 'very heavy: 90 N', 190, X(90), 'c')):
        c.arrow(X(f), up + (20 if f != 30 else -10), X(f), y - 34, INK, 5, 18)
        c.text(x, up, n, 42, INK, bold=True, al=al)
    c.text(1380, y + 230, 'above 84 N our robot tips over when it stands upright', 42, RED, bold=True, al='r')
    c.text(20, 60, 'What the hand needs at the handle', 44, INK, bold=True)
    save(c, 'B4_topic1_forces')


@fig
def topic3_office_chair():
    c = Cv(1400, 900)
    v = View(c, 620, 800, 400)
    v.line([(-1.4, 0), (1.9, 0)], GRY, 4)
    v.box(0.62, 1.0, 0.14, 2.0, fill=WALL)
    # the chair: five wheels, of which three are seen, a column, seat and back
    v.line([(-0.56, 0.10), (0.04, 0.10)], DARK, 14)
    for x in (-0.56, -0.26, 0.04):
        v.circ(x, 0.045, 0.045, fill=DARK)
    v.line([(-0.26, 0.10), (-0.26, 0.44)], DARK, 20)
    v.box(-0.25, 0.47, 0.50, 0.07, fill=AMB)
    v.line([(-0.50, 0.50), (-0.56, 1.02)], AMB, 26)
    # the person sits, the feet are off the floor
    trousers, w = (0.36, 0.42, 0.50), 0.075
    v.line([(-0.28, 0.58), (0.14, 0.60), (0.12, 0.22)], trousers, w * 1.2 * v.k)
    v.line([(0.06, 0.17), (0.29, 0.17)], DARK, 0.055 * v.k)
    v.line([(-0.30, 0.60), (-0.20, 1.12)], trousers, w * 1.9 * v.k)
    v.line([(-0.20, 1.12), (0.16, 1.00), (0.53, 1.10)], SKIN, w * 0.8 * v.k)
    v.circ(-0.16, 1.36, 0.105, fill=SKIN)
    v.arrow(0.76, 1.10, 1.20, 1.10, ACT, 10, 34)
    v.text(0.76, 1.23, 'you push the wall', 42, ACT, bold=True)
    v.arrow(0.45, 1.52, 0.00, 1.52, THINK, 10, 34)
    v.text(-1.35, 1.55, 'the wall pushes you', 42, THINK, bold=True)
    v.arrow(-0.72, 0.30, -1.22, 0.30, THINK, 10, 34)
    v.text(-1.40, 0.42, 'and you roll away', 42, THINK, bold=True)
    save(c, 'B4_topic3_office_chair')


@fig
def topic3_load():
    c = Cv(1400, 900)
    v = View(c, 470, 640, 520)
    v.line([(-0.6, 0), (1.5, 0)], GRY, 4)
    robot_side(v, 0, reach=0.78)
    v.box(0.80, 0.88, 0.24, 0.20, fill=AMB)
    v.line([(0, -0.03), (0, -0.42)], GRY, 2, dash=[8, 8])
    v.line([(-0.2, -0.10), (0.2, -0.10)], GRN, 14)
    v.text(-0.72, -0.12, 'wheels', 40, GRN, bold=True)
    for kg, x in ((0, 0.022), (5, 0.108), (10, 0.178)):
        z = -0.20 - 0.09 * (0, 5, 10).index(kg)
        com(v, x, z, 0.026)
        v.text(0.27, z - 0.025, f'{kg} kg: {100 * (0.2 - x):.0f} cm left to the front wheels', 40, INK if kg < 10 else RED, bold=kg == 10)
    v.text(1.00, 0.86, '80 cm in front', 40)
    v.text(1.00, 0.77, 'of the middle', 40)
    save(c, 'B4_topic3_load')


@fig
def topic4_lean_back():
    c = Cv(1400, 900)
    v = View(c, 560, 785, 440)
    v.line([(-1.0, 0), (1.5, 0)], GRY, 4)
    person_side(v, (-0.045, 0), (-0.10, 0.90), (-0.19, 1.38), (0.44, 1.0), head=(-0.16, 1.62), knee=-0.02)
    v.box(0.50, 0.85, 0.05, 1.7, fill=DOORC)
    com(v, -0.10, 0.92, 0.045)
    v.line([(-0.10, 0.86), (-0.10, 0)], THINK, 4, dash=[10, 8])
    v.line([(0.0, 0.0), (0.0, -0.12)], INK, 3)
    v.line([(-0.10, 0.0), (-0.10, -0.12)], THINK, 3)
    v.text(-0.13, -0.16, '10 cm', 44, THINK, bold=True, al='r')
    v.arrow(0.06, 1.16, 0.44, 1.16, ACT, 10, 32)
    v.text(0.60, 1.14, 'the door pulls: 60 N', 44, ACT, bold=True)
    v.line([(0.62, 0.0), (0.62, 1.0)], ACT, 4)
    v.text(0.66, 0.46, '1.0 m', 44, ACT, bold=True)
    v.text(-0.20, 0.55, '589 N', 44, THINK, bold=True, al='r')
    v.text(-0.20, 0.64, 'weight', 44, THINK, bold=True, al='r')
    save(c, 'B4_topic4_lean_back')


@fig
def G4_contacts():
    c = Cv(1400, 960)
    v = View(c, 480, 840, 460)
    v.line([(-0.8, 0), (1.9, 0)], GRY, 4)
    v.box(0.62, 0.9, 0.14, 1.8, fill=WALL)

    def cone(x, z, ang, h, mu, col):
        p = [(x, z)] + [(x + h * math.cos(ang + s * math.atan(mu)), z + h * math.sin(ang + s * math.atan(mu))) for s in (1, -1)]
        v.line(p, col, 3, close=True, fill=col, a=0.25)

    cone(0.55, 1.2, PI, 0.42, 0.4, ACT)
    for x in (-0.06, 0.17):
        cone(x, 0, PI / 2, 0.42, 0.6, SENSE)
    person_side(v, (0, 0), (0.12, 0.90), (0.20, 1.36), (0.55, 1.2), head=(0.27, 1.58), knee=0.05)
    com(v, 0.17, 0.95, 0.045)
    v.arrow(0.17, 0.90, 0.17, 0.55, THINK, 8, 28)
    v.text(-0.98, 1.62, 'hand: narrow cone,', 40, ACT, bold=True)
    v.text(-0.98, 1.52, 'grip 0.4', 40, ACT, bold=True)
    v.text(-0.98, 0.46, 'foot: wide cone,', 40, SENSE, bold=True)
    v.text(-0.98, 0.36, 'grip 0.6', 40, SENSE, bold=True)
    v.text(0.78, 0.98, 'All forces inside', 42)
    v.text(0.78, 0.87, 'their cones, and', 42)
    v.text(0.78, 0.76, 'together they hold', 42)
    v.text(0.78, 0.65, 'the weight.', 42)
    save(c, 'B4_G4_contacts')

if __name__ == '__main__':
    import os

    for n, f in FIGS.items():
        if which and n not in which:
            continue
        if 'map' in n and not os.path.exists(ROOT + '/B4/B4_webots_maps.json'):
            print('no maps yet:', n)
            continue
        f()
