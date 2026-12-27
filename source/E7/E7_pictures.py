"""Still pictures of lecture E7, topics E7.1 to E7.6.     .venv/bin/python E7/E7_pictures.py            all of them
.venv/bin/python E7/E7_pictures.py lever sleeve     only these"""
import sys

from E7_draw import *
from E7_model import Person, people


# ============================================================ E7.1
def hand(c, x, y, s, col, grip=0.0, a=1, face=1):
    """a simple hand with fingers, seen from the side; x, y is the wrist, the fingers point to the right"""
    seg(c, (x, y), (x + 0.09 * s, y), 0.085 * s, col, a)
    for i, d in enumerate((-0.028, -0.009, 0.010, 0.029)):
        b = (x + 0.10 * s, y + d * s)
        t = grip * 1.1
        m = (b[0] + 0.045 * s * math.cos(t), b[1] + 0.045 * s * math.sin(t))
        e = (m[0] + 0.04 * s * math.cos(2 * t), m[1] + 0.04 * s * math.sin(2 * t))
        c.line([b, m, e], col, 0.017 * s, a)
    c.line([(x + 0.04 * s, y - 0.03 * s), (x + 0.075 * s, y - 0.075 * s), (x + 0.12 * s, y - 0.075 * s + grip * 0.03 * s)], col, 0.02 * s, a)


def four_places():
    c = Cv(W, 800)
    T = [('on the body', 'it works together with a joint'), ('instead of a part', 'it takes over a task of a hand or leg'), ('through the skin', 'a person steers a tool inside the body'), ('beside the person', 'it is not fastened, it reaches out')]
    for i, (a, b) in enumerate(T):
        x, y = 10 + (i % 2) * 615, 8 + (i // 2) * 396
        c.rrect(x, y, 605, 386, 18, fill=LT)
        c.text(x + 24, y + 46, a, 36, INK, True)
        c.text(x + 24, y + 366, b, 29, GRY)
    person(c, (250, 150), 250, 95, sleeve=True, box=1, legs=False)
    # a hand prosthesis: forearm of a person, socket, motorised hand
    x, y = 660, 220
    seg(c, (x + 30, y + 30), (x + 210, y), 88, SKIN2)
    seg(c, (x + 170, y + 6), (x + 300, y - 14), 104, DARK)
    c.circ(x + 235, y - 4, 13, fill=SENSE)
    seg(c, (x + 330, y - 20), (x + 372, y - 27), 60, ACT)
    hand(c, x + 392, y - 30, 560, (0.60, 0.66, 0.71), 0.75)
    # keyhole surgery
    k = c.c
    k.rectangle(40, 600, 545, 130)
    c.col((0.985, 0.94, 0.915))
    k.fill()
    c.line([(48, 600), (290, 600)], (0.90, 0.70, 0.60), 18)
    c.line([(334, 600), (578, 600)], (0.90, 0.70, 0.60), 18)
    c.line([(470, 470), (380, 505), (270, 482)], ACT, 26)
    c.line([(270, 482), (353, 700)], INK, 12)
    c.circ(470, 470, 20, fill=DARK)
    c.circ(270, 482, 20, fill=DARK)
    c.circ(312, 588, 10, fill=GRN, stroke=WHITE, w=3)
    for g in (0.4, -0.4):
        c.line([(353, 700), (353 + 26 * math.cos(1.2 + g), 700 + 26 * math.sin(1.2 + g))], INK, 6)
    # a robot arm beside a person who sits at a table
    person(c, (740, 590), 215, 55, legs=False, skin=SKIN3, shirt=SHIRT2, hair=(0.1, 0.1, 0.1))
    c.line([(830, 708), (1200, 708)], WOOD, 14)
    c.line([(1130, 700), (1130, 590), (1030, 520), (960, 590)], ACT, 24)
    for p in ((1130, 700), (1130, 590), (1030, 520)):
        c.circ(*p, 18, fill=DARK)
    c.line([(960, 590), (905, 560)], INK, 8)
    c.circ(900, 557, 12, fill=INK)
    save(c, 'E7_topic1_four_places.png')


def sleeve():
    c = Cv(W, 800)
    sh, s = (470, 70), 1250
    arm(c, sh, s, 82, sleeve=True, box=0)
    el = (sh[0], sh[1] + 0.30 * s)
    c.rrect(sh[0] - 46, sh[1] + 90, 92, 56, 10, fill=AMB)
    c.circ(sh[0] + 34, sh[1] + 195, 13, fill=SENSE, stroke=WHITE, w=4)
    callout(c, 330, 185, sh[0] - 46, sh[1] + 118, 'battery and\nsmall computer', T_AMB, 'r', 33, True)
    callout(c, 720, 200, sh[0] + 34, sh[1] + 195, 'electrode on the skin:\nlistens to the muscle', T_TEAL, 'l', 33, True)
    callout(c, 330, 560, el[0] - 20, el[1] + 20, 'motor with gears,\nup to 10 Nm', T_ACT, 'r', 33, True)
    callout(c, 770, 640, el[0] + 0.20 * s, el[1] + 20, 'cuff: here the motor\npulls the forearm up', INK, 'l', 33, True)
    callout(c, 330, 330, sh[0] - 55, sh[1] + 0.13 * s, 'cuff: here it\npushes back', INK, 'r', 33, True)
    c.text(40, 770, 'The sleeve weighs 0.6 kg on the forearm. It is invented for this lecture.', 31, GRY)
    save(c, 'E7_topic1_sleeve.png')


def lever():
    c = Cv(W, 760)
    s, el = 2350, (190, 300)
    ha = (el[0] + 0.33 * s, el[1])
    seg(c, el, (el[0], 60), 0.095 * s * 0.75, SHIRT)
    seg(c, el, (el[0] + 0.27 * s, el[1]), 0.075 * s * 0.75, SKIN)
    c.circ(*el, 70, fill=SKIN)
    c.circ(*ha, 72, fill=SKIN)
    c.circ(*el, 15, fill=INK)
    b = 0.10 * s
    c.rrect(ha[0] - b / 2, ha[1] + 95, b, b * 0.82, 14, fill=AMB)
    c.text(ha[0], ha[1] + 95 + b * 0.5, '2 kg', 44, INK, True, 'c')
    m = (el[0] + 0.16 * s, el[1])
    c.arrow(m[0], m[1], m[0], m[1] + 130, T_TEAL, 9, 30)
    words(c, m[0] - 6, m[1] + 175, 'arm and hand\n14.7 N', 33, T_TEAL, True, 'c')
    c.arrow(ha[0], ha[1] + 95 + b * 0.82, ha[0], ha[1] + 95 + b * 0.82 + 95, T_AMB, 9, 30)
    c.text(ha[0] + 26, ha[1] + 95 + b * 0.82 + 72, '19.6 N', 38, T_AMB, True)
    for y, x1, t, col in ((170, m[0], '16 cm', T_TEAL), (110, ha[0], '33 cm', T_AMB)):
        c.line([(el[0], y), (x1, y)], col, 4)
        for x in (el[0], x1):
            c.line([(x, y - 14), (x, y + 14)], col, 4)
        c.text((max(el[0] + 90, el[0]) + x1) / 2, y - 14, t, 34, col, True, 'c')
    c.rrect(30, 590, 760, 150, 18, fill=LT)
    c.text(56, 634, 'arm and hand:  14.7 N × 0.16 m = 2.4 Nm', 34, T_TEAL, True)
    c.text(56, 680, 'box:  19.6 N × 0.33 m = 6.5 Nm', 34, T_AMB, True)
    c.text(56, 726, 'together about 8.8 Nm', 34, INK, True)
    save(c, 'E7_topic1_lever.png')


def skin_force():
    c = Cv(W, 760)
    for i, (r, t) in enumerate(((0.20, 'cuff 20 cm from the elbow'), (0.10, 'cuff 10 cm from the elbow'))):
        x = 10 + 615 * i
        c.rrect(x, 6, 605, 748, 18, fill=LT)
        c.text(x + 302, 56, t, 35, INK, True, 'c')
        s, el = 1330, (x + 120, 480)
        seg(c, el, (el[0], 170), 105, SHIRT)
        seg(c, el, (el[0] + 0.27 * s, el[1]), 84, SKIN)
        c.circ(el[0] + 0.31 * s, el[1], 48, fill=SKIN)
        seg(c, el, (el[0] + (r + 0.015) * s, el[1]), 32, ACT)
        c.circ(*el, 62, fill=ACT)
        c.circ(*el, 24, fill=DARK)
        cx = el[0] + r * s
        c.line([(cx, el[1] - 60), (cx, el[1] + 60)], DARK, 44)
        F = 4.86 / r
        c.arrow(cx, el[1] + 80 + 3.4 * F, cx, el[1] + 74, T_ACT, 14, 38)
        c.text(cx + 34, el[1] + 80 + 2.6 * F, f'{F:.0f} N', 50, T_ACT, True)
        c.line([(el[0], el[1] - 95), (cx, el[1] - 95)], GRY, 4)
        for q in (el[0], cx):
            c.line([(q, el[1] - 108), (q, el[1] - 82)], GRY, 4)
        c.text((el[0] + cx) / 2 + (62 if i else 0), el[1] - 112, f'{100 * r:.0f} cm', 32, GRY, True, 'c')
        c.text(x + 330, 170, 'the motor carries', 31, GRY)
        c.text(x + 330, 212, 'half: 4.9 Nm', 34, T_ACT, True)
    save(c, 'E7_topic1_skin.png')


def who_leads():
    c = Cv(W, 800)
    T = [('The person leads', 'the machine adds force', 'prosthetic hand, walking aid,\nsurgical robot', 1.0), ('Both lead', 'each one gives a part', 'training after a stroke,\nwheelchair at a door', 0.5), ('The machine leads', 'the person is moved', 'first days of training,\nwhen a leg cannot move yet', 0.0)]
    for i, (a, b, d, p) in enumerate(T):
        y = 8 + i * 264
        c.rrect(10, y, W - 20, 252, 18, fill=LT)
        c.text(40, y + 54, a, 38, INK, True)
        c.text(40, y + 98, b, 32, GRY)
        words(c, 40, y + 168, d, 32, INK)
        x0, w = 640, 540
        c.rrect(x0, y + 90, w, 74, 12, fill=ACT)
        if p > 0:
            c.rrect(x0, y + 90, w * max(p * 0.88, 0.0) + (0 if p < 1 else 0), 74, 12, fill=SENSE)
        c.text(x0, y + 72, 'who decides where it goes', 28, GRY)
        if p > 0.2:
            c.text(x0 + 24, y + 139, 'person', 34, WHITE, True)
        if p < 0.8:
            c.text(x0 + w - 24, y + 139, 'machine', 34, WHITE, True, 'r')
        c.text(x0, y + 212, ('the computer smooths and limits', 'who may overrule whom, and how is it shown?', 'the person needs a way to say stop')[i], 30, INK)
    save(c, 'E7_topic1_who_leads.png')


# ============================================================ E7.2
def timeline():
    """who knows first that the person wants to lift (times of the motor and of the elbow: first lift of the model, mean of five runs)"""
    c = Cv(W, 760)
    o = N['onset']
    ten = lambda v: 10 * round(v / 10)
    a, b, m = ten(o['muscle']['two_nm']), ten(o['movement']['two_nm']), ten(o['movement']['fast'])
    X = lambda t: 470 + t * 2.9
    rows = [('signal of the muscle', 0, SENSE, T_TEAL, 'at once'), ('the muscle pulls', 50, SENSE, T_TEAL, 'about 50 ms (measured on people)'), ('motor that listens to the muscle', a, ACT, T_ACT, f'2 Nm after {a} ms'), ('the elbow turns with 10° per second', m, GRY, INK, f'{m} ms'), ('motor that waits for the movement', b, ACT, T_ACT, f'2 Nm after {b} ms')]
    for t in (0, 50, 100, 150, 200):
        c.line([(X(t), 40), (X(t), 690)], LINE, 3)
        c.text(X(t), 732, f'{t} ms', 30, GRY, al='c')
    for i, (n, t, col, tc, v) in enumerate(rows):
        y = 50 + i * 128
        words(c, 450, y + 62 - (18 if len(n) > 26 else 0), n.replace('listens to', 'listens\nto').replace('waits for', 'waits\nfor').replace('turns with', 'turns\nwith'), 32, INK, True, 'r')
        c.rrect(X(t), y + 24, X(248) - X(t), 58, 10, fill=col)
        c.text(X(t) + 4, y + 14, v, 30, tc, True, 'l') if t < 100 else c.text(X(t) - 14, y + 64, v, 30, tc, True, 'r')
    save(c, 'E7_topic2_timeline.png')
    print('timeline', a, m, b, b - a)


def four_ways():
    c = Cv(W, 800)
    T = [('a button or the voice', 'clear, but the hand or the mouth is busy', SENSE), ('the movement', 'needs no contact with the skin, comes last', SENSE), ('the force between person and machine', 'works while the person can still push', SENSE), ('the signal of a muscle', 'comes first, is weak and full of noise', SENSE)]
    for i, (a, b, col) in enumerate(T):
        y = 8 + i * 198
        c.rrect(10, y, W - 20, 188, 18, fill=LT)
        c.text(330, y + 82, a, 40, INK, True)
        c.text(330, y + 130, b, 33, GRY)
    s = 420
    # button
    c.rrect(80, 60, 170, 86, 20, fill=DARK)
    c.circ(130, 103, 25, fill=GRN)
    c.circ(200, 103, 25, fill=ACT)
    # movement
    el = (110, 318)
    for q, a in ((70, 0.25), (92, 0.5), (114, 1)):
        f = (math.sin(rad(q)), math.cos(rad(q)))
        seg(c, el, (el[0] + 130 * f[0], el[1] + 130 * f[1]), 30, SKIN, a)
        c.circ(el[0] + 142 * f[0], el[1] + 142 * f[1], 20, fill=SKIN, a=a)
    seg(c, el, (el[0], 245), 38, SHIRT)
    # force
    seg(c, (60, 500), (230, 500), 40, SKIN2)
    c.circ(250, 500, 26, fill=SKIN2)
    c.line([(150, 465), (150, 535)], DARK, 26)
    c.arrow(186, 566, 186, 526, T_TEAL, 9, 24)
    c.arrow(114, 434, 114, 474, T_ACT, 9, 24)
    # muscle signal
    r = np.random.default_rng(5)
    x = np.linspace(40, 290, 260)
    env = np.exp(-((x - 170) / 55) ** 2) + 0.06
    c.line(list(zip(x, 696 + 27 * env * r.standard_normal(260))), T_TEAL, 2.2)
    save(c, 'E7_topic2_four_ways.png')


def twelve_signals():
    c = Cv(W, 760)
    ps = people(1)
    ch = Chart(c, 110, 60, 1100, 560, (0.3, 12.7), (0, 1.8))
    ch.ty([0, 0.5, 1.0, 1.5], ['0', '0.5', '1', '1.5'])
    ch.h0(1, T_ACT, 4, [14, 10])
    for i, p in enumerate(ps):
        x = ch.X(i + 1)
        c.rrect(x - 32, ch.Y(p.signal), 64, ch.Y(0) - ch.Y(p.signal), 6, fill=SENSE)
        c.text(x, ch.Y(p.signal) - 12, f'{p.signal:.2f}', 27, T_TEAL, True, 'c')
        c.text(x, 660, str(i + 1), 29, GRY, al='c')
    c.text(660, 712, 'person', 31, INK, al='c')
    c.text(ch.X(5), ch.Y(1) - 14, 'what the program expects', 26, T_ACT, True, 'c')
    c.text(110, 40, 'strength of the signal, while everybody lifts the same box', 31, INK)
    save(c, 'E7_topic2_twelve_signals.png')
    print([round(p.signal, 2) for p in ps])


def same_movement():
    c = Cv(W, 700)
    T = [('lift a box', 'help is welcome', T_GRN, True), ('greet a friend', 'help is a surprise', T_ACT, False), ('scratch the nose', 'help could hurt', T_ACT, False)]
    for i, (a, b, col, box) in enumerate(T):
        x = 10 + i * 410
        c.rrect(x, 6, 400, 688, 18, fill=LT)
        c.text(x + 200, 60, a, 38, INK, True, 'c')
        person(c, (x + 150, 290), 400, 112 if i == 0 else 135 if i == 1 else 163, sleeve=True, box=1 if box else 0, legs=False, skin=(SKIN, SKIN2, SKIN3)[i], shirt=(SHIRT, SHIRT2, SHIRT3)[i])
        c.text(x + 200, 656, b, 36, col, True, 'c')
    save(c, 'E7_topic2_same_movement.png')


def two_signals():
    c = Cv(W, 760)
    r = np.random.default_rng(8)
    T = [('inner side of the forearm', 'close', 0.8, (1, 0)), ('outer side of the forearm', 'open', 0.0, (0, 1)), ('both at once', 'next grip', 0.45, (1, 1))]
    for i, (a, b, g, on) in enumerate(T):
        y = 8 + i * 250
        c.rrect(10, y, W - 20, 240, 18, fill=LT)
        seg(c, (70, y + 120), (250, y + 120), 92, SKIN2)
        seg(c, (215, y + 120), (330, y + 120), 104, DARK)
        hand(c, 370, y + 120, 640, (0.60, 0.66, 0.71), g)
        for k, (yy, o) in enumerate(((y + 90, on[1]), (y + 150, on[0]))):
            c.circ(262, yy, 13, fill=SENSE if o else WHITE, stroke=SENSE, w=4)
        x = np.linspace(600, 830, 220)
        for k, o in ((0, on[1]), (1, on[0])):
            e = (np.exp(-((x - 715) / 45) ** 2) if o else 0) + 0.05
            c.line(list(zip(x, y + (78 if k == 0 else 166) + 16 * e * r.standard_normal(220))), T_TEAL if o else GRY, 2)
        c.arrow(850, y + 122, 910, y + 122, GRY, 6, 22)
        c.text(930, y + 112, b, 46, T_ACT, True)
        c.text(930, y + 156, a, 25, GRY)
    save(c, 'E7_topic2_two_signals.png')


def patterns():
    """eight electrodes around the forearm: every grip has its own pattern; the next day the ring sits a little turned"""
    c = Cv(W, 800)
    P = np.array([[0.9, 0.7, 0.3, 0.1, 0.15, 0.2, 0.3, 0.6], [0.15, 0.2, 0.4, 0.8, 0.95, 0.6, 0.3, 0.1], [0.5, 0.95, 0.6, 0.2, 0.1, 0.3, 0.75, 0.4]])
    names = ['close', 'open', 'pinch']
    def star(x, y, v, col, title, r=95):
        c.circ(x, y, r + 36, fill=WHITE)
        c.circ(x, y, 34, fill=SKIN2)
        for k in range(8):
            t = 2 * math.pi * k / 8 - math.pi / 2
            a, b = 36, 36 + r * v[k]
            c.line([(x + a * math.cos(t), y + a * math.sin(t)), (x + b * math.cos(t), y + b * math.sin(t))], col, 17)
        c.text(x, y + r + 78, title, 34, INK, True, 'c')
    c.rrect(10, 8, W - 20, 385, 18, fill=LT)
    c.rrect(10, 405, W - 20, 385, 18, fill=LT)
    c.text(34, 52, 'Monday: the program learns', 34, INK, True)
    c.text(34, 449, 'Tuesday: the ring sits a little turned', 34, INK, True)
    for i in range(3):
        x = 260 + i * 370
        star(x, 205, P[i], T_TEAL, names[i])
        star(x, 602, 0.5 * np.roll(P[i], 1) + 0.5 * P[i], T_ACT, names[i] + '?')
    save(c, 'E7_topic2_patterns.png')


def two_mistakes():
    c = Cv(W, 780)
    g = N['guess']
    ch = Chart(c, 120, 60, 1080, 560, (40, 230), (0, 36))
    ch.ty([0, 10, 20, 30], ['0%', '10%', '20%', '30%'])
    ch.tx([50, 100, 150, 200], ['50 ms', '100 ms', '150 ms', '200 ms'], title='the help starts so much after the wish')
    x, y = [a['late'] for a in g], [a['early'] for a in g]
    ch.line(x, y, THINK, 6)
    ch.dots(x, y, THINK, 11, WHITE)
    c.text(120, 38, 'the motor pulls although nobody wants to lift', 32, INK)
    words(c, ch.X(97), ch.Y(32.5), 'low threshold:\nquick, but often wrong', 32, T_THINK, True)
    words(c, ch.X(229), ch.Y(13), 'high threshold:\nalmost never wrong, but late', 32, T_THINK, True, 'r')
    save(c, 'E7_topic2_two_mistakes.png')


# ============================================================ E7.3
def share():
    c = Cv(W, 700)
    for i, (h, t) in enumerate(((0.0, 'the motor rests'), (0.5, 'half and half'), (0.75, 'three quarters'), (0.9, 'nearly all'))):
        x = 60 + i * 295
        H_ = 430
        c.rrect(x, 90, 190, H_, 14, fill=SENSE)
        if h:
            c.rrect(x, 90, 190, H_ * h, 14, fill=ACT)
            c.text(x + 95, 90 + H_ * h / 2 + 14, f'{h / (1 - h):.0f} ×', 44, WHITE, True, 'c')
        c.text(x + 95, 60, f'share {h:g}', 36, INK, True, 'c')
        c.text(x + 95, 90 + H_ - 11, '1', 36, WHITE, True, 'c')
        c.text(x + 95, 570, t, 32, GRY, al='c')
    c.rrect(60, 625, 28, 28, 5, fill=ACT)
    c.text(100, 651, 'motor, compared with the muscle', 32, T_ACT, True)
    c.rrect(640, 625, 28, 28, 5, fill=SENSE)
    c.text(680, 651, 'muscle', 32, T_TEAL, True)
    save(c, 'E7_topic3_share.png')


def per_lift():
    c = Cv(W, 760)
    L = N['lifts']
    ch = Chart(c, 110, 70, 1090, 540, (0.6, 12.4), (0, 5))
    ch.ty([0, 1, 2, 3, 4, 5], ['0', '1', '2', '3', '4', '5 Nm'])
    ch.tx([1, 3, 6, 9, 12], title='lift')
    for v, col in ((L['bare']['per'], GRY), (L['half']['per'], SENSE)):
        ch.line(range(1, 13), v, col, 6, None if col == SENSE else [16, 10])
        ch.dots(range(1, 13), v, col, 11, WHITE)
    c.text(110, 44, 'effort in each lift: average size of the muscle torque', 32, INK)
    c.text(ch.X(6), ch.Y(4.0), 'bare arm', 34, GRY, True, 'c')
    c.text(ch.X(6), ch.Y(1.4), 'arm with the sleeve, share 0.5', 34, T_TEAL, True, 'c')
    ch.line([1, 12], [1.8, 1.8], T_ACT, 3, [4, 10])
    c.text(ch.X(12.3), ch.Y(1.8) + 34, 'half of the bare arm', 29, T_ACT, True, 'r')
    save(c, 'E7_topic3_per_lift.png')


def too_much():
    """angle over time: share 0.5 and 0.75"""
    c = Cv(W, 780)
    L = N['lifts']
    for i, (k, t, col) in enumerate((('half', 'share 0.5', SENSE), ('0.75', 'share 0.75', ACT))):
        log = L[k]['log']
        j = [n for n, a in enumerate(log) if a[6] in (8, 9)]
        t0 = log[j[0]][0]
        y = 60 + i * 350
        ch = Chart(c, 110, y, 1090, 250, (0, 5.4), (30, 150))
        ch.ty([35, 75, 115], ['35°', '75°', '115°'])
        xs = [log[n][0] - t0 for n in j]
        ch.line(xs, [log[n][2] for n in j], GRN, 4, [4, 10])
        ch.line(xs, [log[n][1] for n in j], col, 6)
        c.text(110, y - 14, t, 36, T_TEAL if i == 0 else T_ACT, True)
        if i:
            ch.tx([0, 1, 2, 3, 4, 5], [f'{v} s' for v in range(6)])
    c.text(1200, 46, 'plan', 32, T_GRN, True, 'r')
    c.text(1120, 46, 'angle of the elbow in lifts 8 and 9,', 32, INK, al='r')
    save(c, 'E7_topic3_too_much.png')


def curves():
    from json import load
    L = lambda k: webots(k)
    # share
    c = Cv(W, 780)
    ch = Chart(c, 130, 70, 1070, 480, (0, 0.95), (-65, 30))
    ch.ty([-60, -40, -20, 0, 20], ['−60%', '−40%', '−20%', '0%', '+20%'])
    ch.h0(0)
    x = [0, 0.35, 0.5, 0.65, 0.75, 0.9]
    ks = ['off', 'help 0.35', 'as delivered', 'help 0.65', 'help 0.75', 'help 0.9']
    y = [L(k) for k in ks]
    b = [webots(k, 'boxes') for k in ks]
    ch.line(x, y, SENSE, 6)
    ch.dots(x, y, SENSE, 13, WHITE)
    c.text(130, 44, 'effort of the muscles, compared with the bare arm', 32, INK)
    for a, q in zip(x, y):
        c.text(ch.X(a) + (66 if a == 0 else 0), ch.Y(q) + (54 if a else 4), pct(q), 34, T_TEAL, True, 'c')
    c.text(130, 640, 'boxes on the shelf, of 12', 32, INK)
    for a, q in zip(x, b):
        c.text(ch.X(a) + (12 if a == 0 else 0), 690, f'{q:.0f}', 40, T_ACT if q < 10 else INK, True, 'c')
        c.text(ch.X(a) + (12 if a == 0 else 0), 742, f'{a:g}', 32, GRY, al='c')
    c.text(1200, 640, 'share of the motor below', 28, GRY, al='r')
    save(c, 'E7_topic3_share_curve.png')
    # late
    c = Cv(W, 780)
    ch = Chart(c, 130, 70, 1070, 480, (-0.03, 0.64), (-58, 45))
    k = c.c
    k.rectangle(ch.x, ch.y, ch.w, ch.Y(0) - ch.y)
    c.col(ACT, 0.10)
    k.fill()
    ch.ty([-40, -20, 0, 20, 40], ['−40%', '−20%', '0%', '+20%', '+40%'])
    ch.h0(0)
    x = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6]
    ks = ['as delivered'] + [f'late {v}' for v in x[1:]]
    y = [L(k) for k in ks]
    b = [webots(k, 'boxes') for k in ks]
    ch.line(x, y, SENSE, 6)
    ch.dots(x, y, SENSE, 13, WHITE)
    for a, q in zip(x, y):
        c.text(ch.X(a) + (-46 if a > 0.25 else 10), ch.Y(q) + (-20 if a > 0.25 else 52), pct(q), 34, T_ACT if q > 0 else T_TEAL, True, 'c')
    c.text(150, 118, 'harder than without the sleeve', 34, T_ACT, True)
    c.text(130, 44, 'effort of the muscles, compared with the bare arm', 32, INK)
    c.text(130, 610, 'boxes on the shelf, of 12', 32, INK)
    c.text(1200, 610, 'the help comes later by', 28, GRY, al='r')
    for a, q in zip(x, b):
        c.text(ch.X(a), 670, f'{q:.0f}', 40, T_ACT if q < 10 else INK, True, 'c')
        c.text(ch.X(a), 728, f'{a:g} s', 32, GRY, al='c')
    save(c, 'E7_topic3_late_curve.png')
    print('late', [round(v) for v in y], b)


def late_story():
    """help and need over time, in one lift"""
    c = Cv(W, 780)
    L = N['lifts']
    for i, (k, t) in enumerate((('half', 'help in time'), ('late 0.6', 'the same help, 0.6 s late'))):
        log = L[k]['log']
        j = [n for n, a in enumerate(log) if a[6] == 9]
        t0 = log[j[0]][0]
        y = 60 + i * 350
        ch = Chart(c, 110, y, 1090, 260, (0, 2.55), (-8, 11))
        ch.h0(0, LINE)
        ch.ty([-5, 0, 5, 10], ['−5', '0', '5', '10 Nm'], grid=False)
        xs = [log[n][0] - t0 for n in j]
        ch.band(xs, [0] * len(xs), [log[n][4] for n in j], ACT, 0.35)
        ch.line(xs, [log[n][4] for n in j], ACT, 4)
        ch.line(xs, [log[n][3] for n in j], SENSE, 6)
        up = [log[n][0] - t0 for n in j if log[n][5] > 0]
        c.rrect(ch.X(up[0]), y + 266, ch.X(up[-1]) - ch.X(up[0]), 16, 6, fill=AMB)
        c.text(ch.X(up[-1]) + 14, y + 284, 'box in the hand', 28, T_AMB, True)
        c.text(110, y - 14, t, 36, T_GRN if i == 0 else T_ACT, True)
    c.text(940, 46, 'motor', 34, T_ACT, True)
    c.text(1060, 46, 'muscles', 34, T_TEAL, True)
    c.text(ch.X(1.52), 60 + 350 + 14, 'the motor lifts an empty arm,', 31, INK)
    c.text(ch.X(1.52), 60 + 350 + 50, 'the muscles push it down', 31, INK)
    save(c, 'E7_topic3_late_story.png')


def training():
    c = Cv(W, 760)
    A, B = 'training same', 'training needed'
    for i, (t, k, hi, f, note) in enumerate((('own part of the lifting work', 'own', 70, '{:.0f}%', 'how much of it do the muscles do?'), ('boxes on the shelf', 'boxes', 13, '{:.0f} of 12', 'alone: 0 of 12'))):
        x = 10 + 615 * i
        c.rrect(x, 6, 605, 748, 18, fill=LT)
        c.text(x + 302, 58, t, 38, INK, True, 'c')
        c.text(x + 302, 100, note, 30, GRY, al='c')
        for j, (r, name, col) in enumerate(((A, 'always the\nsame help', ACT), (B, 'as much\nas needed', THINK))):
            v = webots(r, k)
            h = 440 * v / hi
            c.rrect(x + 90 + j * 240, 620 - h, 180, h, 10, fill=col)
            c.text(x + 180 + j * 240, 604 - h, f.format(v), 42, INK, True, 'c')
            words(c, x + 180 + j * 240, 666, name, 32, INK, al='c')
    save(c, 'E7_topic3_training.png')


# ============================================================ E7.4
from E7_animations import instrument, skin


def console():
    c = Cv(W, 760)
    c.rrect(10, 8, 520, 744, 18, fill=LT)
    c.rrect(710, 8, 520, 744, 18, fill=LT)
    c.text(270, 60, 'the surgeon', 38, T_TEAL, True, 'c')
    c.text(970, 60, 'the robot', 38, T_ACT, True, 'c')
    # sitting person at a console
    x, y, s = 170, 300, 400
    seg(c, (x + 10, y + 215), (x + 165, y + 225), 60, TROUSER)
    seg(c, (x + 165, y + 225), (x + 165, y + 370), 50, TROUSER)
    c.rrect(x - 60, y + 250, 170, 26, 8, fill=GRY)
    c.line([(x + 25, y + 276), (x + 25, y + 400)], GRY, 18)
    person(c, (x, y), s, 78, legs=False, shirt=(0.42, 0.66, 0.62))
    c.rrect(x + 170, y - 150, 150, 120, 14, fill=DARK)
    c.rrect(x + 160, y - 132, 34, 84, 8, fill=GRY)
    c.line([(x + 285, y - 30), (x + 285, y + 400)], DARK, 26)
    c.line([(x + 128, y + 95), (x + 285, y + 120)], GRY, 12)
    c.circ(x + 122, y + 94, 15, fill=SENSE)
    # robot
    k = c.c
    k.rectangle(740, 560, 460, 160)
    c.col((0.985, 0.94, 0.915))
    k.fill()
    c.line([(748, 560), (925, 560)], (0.90, 0.70, 0.60), 18)
    c.line([(975, 560), (1192, 560)], (0.90, 0.70, 0.60), 18)
    c.line([(1170, 520), (1170, 200), (1040, 180), (900, 290)], ACT, 30)
    for p in ((1170, 200), (1040, 180), (900, 290)):
        c.circ(*p, 22, fill=DARK)
    instrument(c, np.array([950.0, 560.0]), (992, 670), 275)
    c.circ(950, 560, 11, fill=GRN, stroke=WHITE, w=3)
    c.arrow(540, 230, 700, 230, T_TEAL, 8, 28)
    c.arrow(700, 460, 540, 460, T_THINK, 8, 28)
    c.text(620, 205, 'where to', 32, T_TEAL, True, 'c')
    words(c, 620, 500, 'picture,\nsometimes\nforce', 32, T_THINK, True, 'c')
    words(c, 620, 285, 'the computer\nsits here', 30, GRY, al='c')
    save(c, 'E7_topic4_console.png')


def mirror():
    c = Cv(W, 780)
    for i, (t, out, inn) in enumerate((('20 cm inside', 300, 200), ('10 cm inside', 400, 100))):
        x = 10 + 615 * i
        c.rrect(x, 6, 605, 768, 18, fill=LT)
        c.text(x + 302, 56, t, 36, INK, True, 'c')
        hole = np.array([x + 302.0, 450.0])
        k = c.c
        k.rectangle(x + 20, 450, 565, 310)
        c.col((0.985, 0.94, 0.915))
        k.fill()
        c.line([(x + 28, 450), (x + 270, 450)], (0.90, 0.70, 0.60), 18)
        c.line([(x + 334, 450), (x + 577, 450)], (0.90, 0.70, 0.60), 18)
        f = 0.88
        ang = 0.33
        for g, a in ((0.0, 0.28), (ang, 1.0)):
            top = hole + f * out * np.array([-math.sin(g), -math.cos(g)])
            tip = hole + f * inn * np.array([math.sin(g), math.cos(g)])
            c.line([tuple(top), tuple(tip)], INK, 14, a)
            c.circ(*top, 20, fill=SENSE, a=a)
            c.circ(*tip, 13, fill=ACT, a=a)
        t0 = hole + f * out * np.array([0, -1.0])
        b0 = hole + f * inn * np.array([0, 1.0])
        c.text(x + 330, t0[1] + (60 if i == 0 else 75), 'hand 10 mm left', 34, T_TEAL, True)
        c.text(x + 30, b0[1] + 60 if i == 0 else b0[1] + 70, f'tip {10 * inn / out:.1f} mm right', 34, T_ACT, True)
        c.circ(*hole, 11, fill=GRN, stroke=WHITE, w=3)
    save(c, 'E7_topic4_mirror.png')


def wrist():
    c = Cv(W, 740)
    for i, (t, w1) in enumerate((('stiff instrument', None), ('with a wrist behind the hole', 1))):
        x = 10 + 615 * i
        c.rrect(x, 6, 605, 728, 18, fill=LT)
        c.text(x + 302, 56, t, 36, INK, True, 'c')
        k = c.c
        k.rectangle(x + 20, 230, 565, 430)
        c.col((0.985, 0.94, 0.915))
        k.fill()
        c.line([(x + 28, 230), (x + 330, 230)], (0.90, 0.70, 0.60), 18)
        c.line([(x + 390, 230), (x + 577, 230)], (0.90, 0.70, 0.60), 18)
        hole, tip = np.array([x + 360.0, 230.0]), np.array([x + 240.0, 520.0])
        if w1 is None:
            instrument(c, hole, tuple(tip), 140)
        else:
            for wr, a in ((-0.95, 0.22), (0.15, 0.22), (1.15, 1.0)):
                instrument(c, hole, tuple(tip), 140, wrist=wr, a=a)
        c.circ(*hole, 11, fill=GRN, stroke=WHITE, w=3)
        words(c, x + 330, 560, 'one place,\none direction' if i == 0 else 'one place,\nmany directions', 36, T_ACT if i == 0 else T_GRN, True)
        c.text(x + 302, 706, ('4 motions: tilt, tilt, slide, turn', '4 motions, and 2 more of the wrist')[i], 32, INK, al='c')
    save(c, 'E7_topic4_wrist.png')


def filter_price():
    c = Cv(W, 780)
    r = [a for a in N['tremor']['rows']]
    names = ['no filter', '8 Hz', '4 Hz', '2 Hz']
    c.text(40, 50, 'error of the shape', 34, T_ACT, True)
    c.text(40, 90, 'after the delay is taken out', 28, GRY)
    c.text(660, 50, 'delay of the tip', 34, T_THINK, True)
    c.text(660, 90, 'the hand is already there', 28, GRY)
    for i, a in enumerate(r[:4]):
        y = 130 + i * 158
        c.rrect(10, y, W - 20, 146, 16, fill=LT)
        c.text(36, y + 56, names[i], 36, INK, True)
        c.text(36, y + 102, f'{a["left"]:.0f}% of the tremor left', 28, GRY)
        w = 1000 * a['shape'] * 5.0
        c.rrect(330, y + 46, w, 54, 8, fill=ACT)
        c.text(330 + w + 12, y + 85, f'{1000 * a["shape"]:.0f} µm', 34, T_ACT, True)
        w = a['lag'] * 2.3
        if w:
            c.rrect(700, y + 46, w, 54, 8, fill=THINK)
        c.text(700 + w + 12, y + 85, f'{a["lag"]:.0f} ms', 34, T_THINK, True)
    save(c, 'E7_topic4_filter_price.png')


def feel():
    c = Cv(W, 700)
    for i, (t, sub, on) in enumerate((('long instrument, no robot', 'the hand feels a little, mixed with friction', 0.45), ('robot without force signal', 'the hand feels the handle, not the tissue', 0.0), ('robot with force signal', 'a motor in the handle pushes back', 1.0))):
        x = 10 + 410 * i
        c.rrect(x, 6, 400, 688, 18, fill=LT)
        words(c, x + 200, 54, t.replace(', ', ',\n').replace(' without', '\nwithout').replace(' with ', '\nwith '), 34, INK, True, 'c')
        c.line([(x + 40, 560), (x + 360, 560)], (0.90, 0.70, 0.60), 34)
        c.line([(x + 260, 545), (x + 260, 420)] if i else [(x + 260, 545), (x + 170, 250)], INK, 12)
        if i:
            c.rrect(x + 222, 385, 76, 60, 10, fill=ACT)
            c.line([(x + 120, 250), (x + 120, 330), (x + 222, 415)], GRY, 4, 1, [4, 10])
            c.rrect(x + 84, 318, 72, 40, 8, fill=ACT if on else GRY)
        hx, hy = (x + 170, 235) if not i else (x + 120, 245)
        c.circ(hx, hy, 34, fill=SKIN)
        seg(c, (hx - 90, hy - 40), (hx - 20, hy - 8), 44, SHIRT)
        c.arrow(x + 310, 540, x + 310, 470, T_ACT, 9, 26)
        c.text(x + 322, 505, 'push', 28, T_ACT, True)
        if on:
            c.arrow(hx + 62, hy + 60, hx + 62, hy + 60 - 100 * on, T_ACT, 5 + 5 * on, 26)
        else:
            c.text(hx + 60, hy + 24, '?', 70, T_ACT, True)
        words(c, x + 200, 632, sub.replace(', ', ',\n').replace(' pushes', '\npushes'), 27, GRY, al='c')
    save(c, 'E7_topic4_feel.png')


def far():
    c = Cv(W, 760)
    X = lambda t: 60 + t * 1.10
    y0 = 380
    zones = [(0, 200, (0.80, 0.92, 0.85), 'little effect'), (200, 300, (0.93, 0.94, 0.80), 'usable'), (300, 800, (0.98, 0.89, 0.80), 'harder and harder'), (800, 1000, (0.97, 0.80, 0.75), 'very difficult')]
    for a, b, col, t in zones:
        c.rrect(X(a), y0, X(b) - X(a) - 3, 120, 6, fill=col)
        if b - a > 150:
            c.text((X(a) + X(b)) / 2, y0 + 70, t, 31, INK, True, 'c')
        else:
            c.text((X(a) + X(b)) / 2, y0 + 70, t, 29, INK, True, 'c')
    for t in (0, 200, 300, 500, 800, 1000):
        c.text(X(t), y0 + 164, f'{t}' + (' ms' if t in (0, 1000) else ''), 30, GRY, al='c')
    c.text(X(0) - 10, y0 + 240, 'colours: added delay at a simulator, 16 students, 2014', 31, INK)
    for t, words_, yy, col in ((34, '2026: 1,000 to 2,800 km,\n20 to 48 ms in the network', 90, T_TEAL), (155, '2001: New York to Strasbourg,\n155 ms on average', 220, T_THINK)):
        c.line([(X(t), yy + 20), (X(t), y0)], col, 5)
        c.circ(X(t), y0, 12, fill=col)
        words(c, X(t) + 16, yy, words_, 33, col, True)
    c.text(X(0) - 10, y0 + 300, 'the three studies did not measure the delay in the same way', 28, GRY)
    save(c, 'E7_topic4_far.png')


def levels():
    c = Cv(W, 780)
    L = [('1', 'helps: follows and smooths the hand', 42), ('2', 'does a task that the surgeon chose', 4), ('3', 'proposes a plan, the surgeon approves', 3), ('4', 'decides, a surgeon supervises', 0), ('5', 'does everything alone', 0)]
    for i, (a, t, v) in enumerate(L):
        y = 10 + i * 152
        c.rrect(10, y, W - 20, 142, 16, fill=LT)
        c.circ(66, y + 71, 40, fill=THINK)
        c.text(66, y + 86, a, 44, WHITE, True, 'c')
        c.text(130, y + 56, t, 35, INK, True)
        w = max(4, v * 20)
        c.rrect(130, y + 78, w, 44, 7, fill=THINK if v else LINE)
        c.text(130 + w + 16, y + 112, f'{v} of 49' if v else 'none', 34, T_THINK if v else GRY, True)
    save(c, 'E7_topic4_levels.png')


def conversion():
    """difference with interval: robot against conventional keyhole surgery"""
    c = Cv(W, 700)
    for i, (n, v, col) in enumerate((('with the robot', 8.1, ACT), ('without the robot', 12.2, GRY))):
        y = 90 + i * 110
        c.text(360, y + 52, n, 36, INK, True, 'r')
        c.rrect(385, y + 10, v * 52, 66, 8, fill=col)
        c.text(385 + v * 52 + 16, y + 58, f'{v}%', 40, INK, True)
    c.text(40, 50, 'operations that had to be changed to a large cut', 34, INK)
    ch = Chart(c, 120, 400, 1000, 150, (-4, 12), (0, 1), frame=False)
    c.line([(120, 550), (1120, 550)], LINE, 3)
    ch.tx([-4, 0, 4, 8, 12], ['−4', '0', '4', '8', '12'])
    c.line([(ch.X(0), 400), (ch.X(0), 550)], INK, 4)
    c.line([(ch.X(-1.4), 475), (ch.X(9.6), 475)], THINK, 12)
    c.circ(ch.X(4.1), 475, 19, fill=THINK)
    c.text(ch.X(4.1), 440, '12.2 − 8.1 = 4.1 points', 34, T_THINK, True, 'c')
    c.text(ch.X(0) - 14, 430, 'no difference', 30, INK, al='r')
    c.text(620, 650, 'line: 95% interval from −1.4 to 9.6 points. It contains 0.', 32, INK, al='c')
    save(c, 'E7_topic4_conversion.png')


# ============================================================ E7.5
def against_what():
    c = Cv(W, 780)
    v = [('bare arm', webots('off', 'bare'), GRY), ('sleeve switched off', webots('off', 'effort'), AMB), ('sleeve with help', webots('as delivered', 'effort'), SENSE)]
    ch = Chart(c, 60, 70, 700, 560, (0, 3), (0, 5), frame=False)
    c.line([(60, 630), (760, 630)], LINE, 3)
    for i, (n, x, col) in enumerate(v):
        c.rrect(ch.X(i) + 25, ch.Y(x), 183, ch.Y(0) - ch.Y(x), 8, fill=col)
        c.text(ch.X(i) + 116, ch.Y(x) - 16, f'{x:.1f} Nm', 40, INK, True, 'c')
        words(c, ch.X(i) + 116, 672, n.replace(' ', '\n', 1), 32, INK, al='c')
    c.text(60, 46, 'effort: average size of the muscle torque', 32, INK)
    b, o, h = [x[1] for x in v]
    for y, t, r, col in ((ch.Y(o), 'compared with\n“switched off”', 100 * (h / o - 1), T_AMB), (ch.Y(b) + 210, 'compared with\nthe bare arm', 100 * (h / b - 1), T_GRN)):
        c.rrect(800, y - 30, 430, 195, 18, fill=LT)
        words(c, 826, y + 20, t, 33, INK)
        c.text(826, y + 138, pct(r), 66, col, True)
    save(c, 'E7_topic5_against_what.png')
    print('against', b, o, h, 100 * (h / o - 1), 100 * (h / b - 1), 100 * (o / b - 1))


def ankle_study():
    c = Cv(W, 760)
    v = [('without the device', 3.25, GRY, '±0.11'), ('worn, switched off', 3.72, AMB, '±0.19'), ('worn, pushes at 43%\nof the stride', 3.08, SENSE, '')]
    for i, (n, x, col, e) in enumerate(v):
        y = 90 + i * 170
        words(c, 420, y + (66 if '\n' not in n else 48), n, 34, INK, True, 'r')
        c.rrect(445, y + 10, x * 150, 100, 10, fill=col)
        c.text(445 + x * 150 + 18, y + 76, f'{x:.2f}', 44, INK, True)
    c.text(40, 50, 'energy per second for walking, W for each kg of the body', 34, INK)
    c.rrect(40, 610, 570, 130, 18, fill=LT)
    c.text(66, 660, 'against “switched off”', 32, INK)
    c.text(66, 716, '−17%', 50, T_AMB, True)
    c.rrect(630, 610, 570, 130, 18, fill=LT)
    c.text(656, 660, 'against “without the device”', 32, INK)
    c.text(656, 716, '−6%', 50, T_GRN, True)
    save(c, 'E7_topic5_ankle_study.png')


def dots(c, x, y, w, h, vals, xr=(-62, 22), title='', avg=True, lohi=None, tick=True, r=13):
    ch = Chart(c, x, y, w, h, xr, (0, 13), frame=False)
    for t in range(-60, 21, 20):
        c.line([(ch.X(t), y), (ch.X(t), y + h)], INK if t == 0 else LINE, 4 if t == 0 else 2)
        if tick:
            c.text(ch.X(t), y + h + 40, pct(t) if t else '0%', 30, GRY, al='c')
    for i, v in enumerate(vals):
        c.circ(ch.X(v), ch.Y(12 - i), r, fill=ACT if v > 0 else GRN, stroke=WHITE, w=2)
    if avg:
        m = sum(vals) / len(vals)
        if lohi:
            c.line([(ch.X(lohi[0]), ch.Y(-0.2)), (ch.X(lohi[1]), ch.Y(-0.2))], THINK, 12)
        c.circ(ch.X(m), ch.Y(-0.2), 17, fill=THINK)
    if title:
        c.text(x, y - 18, title, 34, INK, True)
    return ch


def group(name, g):
    return json.load(open(ROOT + '/E7/E7_webots.json'))[name][str(g)]


def twelve():
    g = group('twelve', 1)
    c = Cv(W, 780)
    ch = dots(c, 60, 60, 1130, 560, g['all'], avg=False)
    c.text(ch.X(-59), 46, 'less effort than the bare arm', 32, T_GRN, True)
    c.text(ch.X(1.5), 46, 'more effort', 32, T_ACT, True)
    for i, v in enumerate(g['all']):
        c.text(ch.X(v) + (24 if v < -6 else -24), ch.Y(12 - i) + 10, f'{i + 1}', 26, GRY, al='l' if v < -6 else 'r')      # not on the line at zero
    c.text(625, 718, 'change of the muscle effort, one dot for each person', 32, INK, al='c')
    save(c, 'E7_topic5_twelve.png')
    print('twelve', g['all'], g['mean'], g['low95'], g['high95'])


def two_groups():
    c = Cv(W, 780)
    for i, k in enumerate((1, 3)):
        g = group('twelve', k)
        x = 20 + 620 * i
        c.rrect(x - 10, 6, 600, 768, 18, fill=(0.965, 0.973, 0.98))
        ch = dots(c, x + 30, 80, 530, 500, g['all'], title=('twelve people', 'twelve other people')[i], lohi=(g['low95'], g['high95']), r=11)
        c.text(x + 295, 720, f'average {pct(g["mean"])}', 40, T_THINK, True, 'c')
        c.text(x + 295, 760, f'interval {pct(g["low95"])} to {pct(g["high95"])}', 30, T_THINK, al='c')
    save(c, 'E7_topic5_two_groups.png')


def order():
    c = Cv(W, 720)
    rows = [('half of the people', ['with the sleeve', 'pause', 'without'], [SENSE, LT, GRY]), ('the other half', ['without', 'pause', 'with the sleeve'], [GRY, LT, SENSE])]
    for i, (n, t, col) in enumerate(rows):
        y = 120 + i * 210
        c.text(40, y - 16, n, 34, INK, True)
        for j, (a, k, w) in enumerate(zip(t, col, (440, 240, 440))):
            x = 40 + (0, 460, 720)[j]
            c.rrect(x, y, w, 120, 14, fill=k, stroke=LINE if k == LT else None)
            c.text(x + w / 2, y + 74, a, 38, INK if k == LT else WHITE, True, 'c')
    c.arrow(40, 530, 1180, 530, GRY, 6, 24)
    c.text(610, 580, 'time', 32, GRY, al='c')
    for x, t in ((40, 'fresh, but not used to it'), (720, 'tired, but practised')):
        c.text(x, 640, t, 34, T_ACT, True)
    save(c, 'E7_topic5_order.png')


def ratuls():
    c = Cv(W, 740)
    v = [('training with a robot', '103 of 232', 44, ACT), ('the same time with a therapist', '118 of 234', 50, SENSE), ('usual care', '85 of 203', 42, GRY)]
    c.text(40, 46, 'people who reached the goal for their arm after three months', 34, INK)
    for i, (n, k, p, col) in enumerate(v):
        y = 90 + i * 200
        c.text(40, y + 34, n, 36, INK, True)
        c.text(1190, y + 34, f'{k} people', 32, GRY, al='r')
        c.rrect(40, y + 54, 1150, 86, 10, fill=LT)
        c.rrect(40, y + 54, 11.5 * p, 86, 10, fill=col)
        c.text(40 + 11.5 * p + 18, y + 114, f'{p}%', 48, INK, True)
    c.text(40, 710, '669 of the 770 people could be examined after three months.', 32, INK)
    save(c, 'E7_topic5_ratuls.png')


def small_effect():
    c = Cv(W, 740)
    c.text(40, 46, 'walking training with a robot in addition, 101 studies', 34, INK, True)
    # icon rows: nine people
    c.rrect(10, 80, W - 20, 300, 18, fill=LT)
    c.text(40, 128, 'one more of nine people walks without help', 34, T_GRN, True)
    for i in range(9):
        x = 110 + i * 125
        col = GRN if i == 4 else (0.72, 0.77, 0.81)
        c.circ(x, 185, 26, fill=col)
        seg(c, (x, 245), (x, 290), 52, col)
        seg(c, (x - 13, 300), (x - 13, 345), 18, col)
        seg(c, (x + 13, 300), (x + 13, 345), 18, col)
    c.rrect(10, 396, W - 20, 330, 18, fill=LT)
    c.text(40, 444, 'the average walking speed changes little', 34, T_ACT, True)
    for i, (n, v, col) in enumerate((('average gain', 0.05, ACT), ('went together with less disability', 0.16, GRY))):
        y = 480 + i * 112
        c.text(470, y + 50, n, 33, INK, al='r')
        c.rrect(490, y + 8, v * 3300, 66, 8, fill=col)
        c.text(490 + v * 3300 + 14, y + 54, f'{v} m/s', 38, INK, True)
    save(c, 'E7_topic5_small_effect.png')


# ============================================================ E7.6
def cupboard():
    c = Cv(W, 760)
    c.text(40, 48, 'of 100 devices, wheelchairs, walking aids and others (227 people were asked)', 32, INK)
    for i in range(100):
        x, y = 62 + (i % 20) * 58.5, 100 + (i // 20) * 62
        c.rrect(x - 22, y - 22, 44, 44, 9, fill=ACT if i < 29 else (0.75, 0.86, 0.87))
    c.text(40, 446, '29 are not used any more', 40, T_ACT, True)
    c.text(1200, 446, 'United States, 1993', 30, GRY, al='r')
    c.line([(40, 480), (1200, 480)], LINE, 3)
    c.text(40, 530, 'arm prostheses that adults gave up, average of 25 years of studies', 32, INK)
    for i, (n, v) in enumerate((('moved by the body', 26), ('moved by a motor', 23))):
        y = 560 + i * 92
        c.text(380, y + 50, n, 34, INK, True, 'r')
        c.rrect(405, y + 8, v * 24, 62, 8, fill=ACT)
        c.text(405 + v * 24 + 14, y + 52, f'{v}%', 40, INK, True)
    save(c, 'E7_topic6_cupboard.png')


def reasons():
    c = Cv(W, 780)
    T = [('weight', 'the arm carries it all day'), ('skin and heat', 'pressure, sweat, red spots'), ('noise', 'everybody looks'), ('battery', 'empty before the evening'), ('time', 'putting it on takes longer\nthan the lift'), ('not asked', 'it solves a problem that\nthe person does not have')]
    for i, (a, b) in enumerate(T):
        x, y = 10 + (i % 2) * 615, 8 + (i // 2) * 258
        c.rrect(x, y, 605, 246, 18, fill=LT)
        c.text(x + 250, y + 105, a, 40, INK, True)
        words(c, x + 250, y + 150, b, 30, GRY)
        ox, oy = x + 120, y + 125
        if i == 0:
            c.line([(ox - 55, oy + 60), (ox + 55, oy + 60), (ox + 38, oy - 20), (ox - 38, oy - 20)], DARK, 6, 1, None, True, DARK)
            c.circ(ox, oy - 40, 22, stroke=DARK, w=10)
            c.text(ox, oy + 40, 'kg', 44, WHITE, True, 'c')
        elif i == 1:
            seg(c, (ox - 75, oy), (ox + 75, oy), 76, SKIN2)
            c.circ(ox, oy, 34, fill=(0.85, 0.38, 0.30), a=0.55)
            for k in (-34, 0, 34):
                c.line([(ox + k, oy - 62), (ox + k + 8, oy - 74), (ox + k - 2, oy - 86), (ox + k + 6, oy - 98)], T_ACT, 5)
        elif i == 2:
            c.line([(ox - 60, oy - 22), (ox - 30, oy - 22), (ox + 5, oy - 55), (ox + 5, oy + 55), (ox - 30, oy + 22), (ox - 60, oy + 22)], DARK, 6, 1, None, True, DARK)
            for r in (30, 55, 80):
                k = c.c
                k.new_sub_path()
                k.arc(ox + 12, oy, r, -0.7, 0.7)
                c.col(ACT)
                k.set_line_width(8)
                k.stroke()
        elif i == 3:
            c.rrect(ox - 70, oy - 38, 128, 76, 12, stroke=DARK, lw=8)
            c.rrect(ox + 62, oy - 16, 14, 32, 4, fill=DARK)
            c.rrect(ox - 58, oy - 26, 18, 52, 4, fill=ACT)
        elif i == 4:
            c.circ(ox, oy, 62, stroke=DARK, w=9)
            c.line([(ox, oy), (ox, oy - 42)], DARK, 8)
            c.line([(ox, oy), (ox + 32, oy + 16)], ACT, 8)
        else:
            c.rrect(ox - 80, oy - 62, 160, 96, 20, fill=THINK)
            c.line([(ox - 30, oy + 30), (ox - 42, oy + 66), (ox + 4, oy + 32)], THINK, 6, 1, None, True, THINK)
            c.text(ox, oy + 14, '?', 84, WHITE, True, 'c')
    save(c, 'E7_topic6_reasons.png')


def weight_places():
    c = Cv(W, 780)
    c.rrect(10, 8, 480, 764, 18, fill=LT)
    person(c, (225, 235), 380, 10, skin=SKIN2, shirt=SHIRT3)
    T = [('waist', 470, 'the least'), ('thigh', 545, 'a little more'), ('shank', 640, 'more'), ('foot', 722, 'the most')]
    for i, (a, y, b) in enumerate(T):
        yy = 80 + i * 166
        c.circ(238, y, 17, fill=AMB, stroke=INK, w=3)
        c.line([(256, y), (520, yy + 56)], GRY, 2.5)
        c.rrect(520, yy, 710, 122, 16, fill=LT)
        c.text(548, yy + 76, a, 42, INK, True)
        c.rrect(720, yy + 38, (90, 150, 240, 370)[i], 46, 8, fill=AMB)
        c.text(720 + (90, 150, 240, 370)[i] + 14, yy + 74, b, 32, INK)
    c.text(520, 56, 'extra energy for walking with the same mass at the', 32, INK)
    c.text(520, 768, 'the bars show the order only, not the size', 28, GRY)
    save(c, 'E7_topic6_weight.png')


def empty():
    c = Cv(W, 760)
    log = N['lifts']['empty']['log']
    for i, (n, t, col) in enumerate(((8, 'lift 8: the last one with power', SENSE), (9, 'lift 9: the battery is empty', ACT))):
        j = [k for k, a in enumerate(log) if a[6] == n and a[7] in ('up', 'top')]
        t0 = log[j[0]][0]
        ch = Chart(c, 110 + i * 590, 110, 500, 500, (0, 1.15), (30, 125))
        ch.ty([35, 75, 115], ['35°', '75°', '115°'] if i == 0 else ['', '', ''])
        ch.tx([0, 0.5, 1.0], ['0 s', '0.5 s', '1 s'])
        xs = [log[k][0] - t0 for k in j]
        ch.line(xs, [log[k][2] for k in j], GRN, 6, [4, 12])
        ch.line(xs, [log[k][1] for k in j], col, 8)
        c.text(ch.x, 70, t, 34, T_TEAL if i == 0 else T_ACT, True)
        last = log[j[-1]]
        c.circ(ch.X(xs[-1]), ch.Y(last[1]), 13, fill=col)
        c.text(ch.X(1.12), ch.Y(last[1]) + 66, f'{last[1]:.0f}°', 40, T_TEAL if i == 0 else T_ACT, True, 'r')
        print('empty', n, last[1], last[2])
    c.text(110, 702, 'dotted: the plan', 32, T_GRN, True)
    c.text(1200, 702, 'point: the hand opens', 32, INK, True, 'r')
    c.text(1200, 742, 'a box counts between 103° and 127°', 30, GRY, al='r')
    save(c, 'E7_topic6_empty.png')


def purpose():
    c = Cv(W, 780)
    T = [('“makes lifting in the\nwarehouse easier”', 'a machine at work', 'machine rules, safety at work\n(lecture E3)', SHIRT3), ('“helps a person with a\nweak arm to eat alone”', 'a medical device', 'rules for medical devices:\nclass, studies, supervision', SHIRT)]
    for i, (a, b, d, sh) in enumerate(T):
        x = 10 + 615 * i
        c.rrect(x, 6, 605, 768, 18, fill=LT)
        person(c, (x + 250, 160), 300, 96, sleeve=True, box=1 if i == 0 else 0, legs=False, shirt=sh, skin=(SKIN3, SKIN)[i])
        words(c, x + 302, 450, a, 36, INK, True, 'c')
        c.arrow(x + 302, 510, x + 302, 556, GRY, 7, 24)
        c.rrect(x + 40, 574, 525, 74, 14, fill=(GRY, THINK)[i])
        c.text(x + 302, 624, b, 38, WHITE, True, 'c')
        words(c, x + 302, 696, d, 31, INK, al='c')
    save(c, 'E7_topic6_purpose.png')


def path_():
    c = Cv(W, 780)
    T = [('ask', 'what people need, with them at the table'), ('list what can go wrong', 'and what each fault would do to a person'), ('test without people', 'on the bench: strength, heat, battery, software'), ('a few people', 'with an ethics committee and written consent'), ('a trial', 'against the best present treatment, plan published first'), ('approval', 'class, documents, for higher classes an independent body'), ('watch', 'collect problems, report serious ones, improve')]
    for i, (a, b) in enumerate(T):
        y = 8 + i * 110
        c.rrect(10 + i * 14, y, W - 20 - i * 14, 100, 16, fill=LT)
        c.circ(66 + i * 14, y + 50, 34, fill=THINK)
        c.text(66 + i * 14, y + 63, str(i + 1), 40, WHITE, True, 'c')
        c.text(118 + i * 14, y + 46, a, 36, INK, True)
        c.text(118 + i * 14, y + 82, b, 29, GRY)
    save(c, 'E7_topic6_path.png')


def access():
    c = Cv(W, 640)
    for i, (n, v, col) in enumerate((('in some countries with low income', 3, ACT), ('in some countries with high income', 90, GRN))):
        y = 40 + i * 290
        c.text(40, y + 34, f'{v} of 100 people have the device that they need', 36, INK, True)
        c.text(40, y + 74, n, 32, GRY)
        for k in range(100):
            x, yy = 62 + (k % 25) * 46.5, y + 112 + (k // 25) * 42
            c.circ(x, yy, 15, fill=col if k < v else (0.82, 0.86, 0.89))
    save(c, 'E7_topic6_access.png')


ALL = dict(timeline=timeline, four_places=four_places, sleeve=sleeve, lever=lever, skin_force=skin_force, who_leads=who_leads, four_ways=four_ways, twelve_signals=twelve_signals, same_movement=same_movement, two_signals=two_signals,
           patterns=patterns, two_mistakes=two_mistakes, share=share, per_lift=per_lift, too_much=too_much, curves=curves, late_story=late_story, training=training,
           console=console, mirror=mirror, wrist=wrist, filter_price=filter_price, feel=feel, far=far, levels=levels, conversion=conversion,
           against_what=against_what, ankle_study=ankle_study, twelve=twelve, two_groups=two_groups, order=order, ratuls=ratuls, small_effect=small_effect,
           cupboard=cupboard, reasons=reasons, weight_places=weight_places, empty=empty, purpose=purpose, path_=path_, access=access)
if __name__ == '__main__':
    for k in sys.argv[1:] or ALL:
        ALL[k]()
