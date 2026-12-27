"""Animations of lecture E7.     .venv/bin/python E7/E7_animations.py            all of them
.venv/bin/python E7/E7_animations.py two_arms signal    only these"""
import random
import sys

from E7_draw import *
from E7_model import Person, lift

R = np.random.default_rng(3)


def person_log(sleeve=True, **k):
    r = lift(Person(), 1 if sleeve else 0, sleeve=sleeve, keep=True, **k)
    return r


def one_lift(r, n, before=0.25, length=2.6, fps=20):
    """rows of the log for lift n, one for each frame"""
    log = r['log']
    i0 = next(i for i, a in enumerate(log) if a[7] == n) - round(before / 0.004)
    return [log[min(len(log) - 1, i0 + round(j / fps / 0.004))] for j in range(round(length * fps))]


def boxes(c, sh, s, a, hand, col=AMB, high=False):
    """table and shelf of one person, and the box where it is. high: the arm was too high, the box has dropped"""
    x, y = sh
    ty, sx, sy = y + 0.735 * s, x + 0.40 * s, y + 0.385 * s
    c.line([(x + 0.13 * s, ty), (x + 0.78 * s, ty)], WOOD, 0.035 * s)
    c.line([(x + 0.72 * s, ty), (x + 0.72 * s, y + 1.32 * s)], tuple(v * 0.8 for v in WOOD), 0.03 * s)
    c.line([(x + 0.50 * s, sy), (x + 0.80 * s, sy)], WOOD, 0.03 * s)
    c.line([(x + 0.77 * s, sy), (x + 0.77 * s, ty)], tuple(v * 0.8 for v in WOOD), 0.02 * s)
    b = 0.17 * s
    where = {'up': 'hand', 'top': 'hand', 'down': 'hand' if a[5] else 'shelf', 'wait': 'table'}[a[8]]
    if where == 'shelf' and high:
        k = c.c
        k.save()
        k.translate(x + 0.60 * s, ty - 0.60 * b)
        k.rotate(0.5)
        c.rrect(-b / 2, -b / 2, b, b, 0.012 * s, fill=col)
        k.restore()
    elif where == 'shelf':
        c.rrect(x + 0.56 * s, sy - b - 0.012 * s, b, b, 0.012 * s, fill=col)
    if where == 'table':
        c.rrect(x + 0.18 * s - b / 2, ty - b - 0.015 * s, b, b, 0.012 * s, fill=col)
    return 1 if where == 'hand' else 0


def bar(c, x, y, w, h, v, top, col, label, val=None):
    c.rrect(x, y, w, h, 8, fill=LT)
    k = max(2, w * min(1, abs(v) / top))
    c.rrect(x, y, k, h, min(8, k / 2), fill=col)
    c.text(x, y - 10, label, 28, GRY)


def two_arms():
    """the same lift three times: bare arm, help at the right moment, help 0.6 s late"""
    runs = [one_lift(person_log(False), 9), one_lift(person_log(), 9), one_lift(person_log(late=0.6), 9)]
    # a run with late help has its own rhythm of pauses, but the same clock
    names = [('without the sleeve', 'arm A', INK), ('help in time', 'arm B', INK), ('help 0.6 s later', 'arm C', INK)]      # no result here: slide 31 asks for it
    fr = []
    for j in range(len(runs[0])):
        c = Cv(W, 800)
        for i, r in enumerate(runs):
            a, x = r[j], 14 + i * 408
            c.rrect(x, 6, 396, 788, 18, fill=(0.965, 0.973, 0.98))
            c.text(x + 198, 52, names[i][0], 34, INK, True, 'c')
            sh = (x + 120, 188)
            last = [q for q in r if q[8] == 'top'][-1][1]
            on = boxes(c, sh, 335, a, None, high=last > 127)
            person(c, sh, 335, a[1], sleeve=i > 0, box=on, glow=min(1, a[4] / 8) if i else 0)
            bar(c, x + 24, 676, 165, 22, abs(a[3]), 11, SENSE, 'muscles')          # the size: pushing down is effort, too
            if i:
                bar(c, x + 210, 676, 165, 22, a[4], 11, ACT, 'motor')
            c.text(x + 198, 758, names[i][1], 36, names[i][2], True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E7_opening_three_arms.gif', 20, 128, hold_last=4)


def cuff():
    """the axis of the motor is not the axis of the elbow: the cuff slides"""
    N_ = json.load(open(ROOT + '/E7/E7_numbers.json'))['slide']
    fr = []
    path = list(np.linspace(35, 115, 26)) + [115] * 8 + list(np.linspace(115, 35, 26)) + [35] * 8
    s = 1380
    for q in path[34:] + path[:34]:
        c = Cv(W, 760)
        sh = (430, 40)
        u = (0, 1)
        el = (sh[0], sh[1] + 0.27 * s)
        f = (math.sin(rad(q)), math.cos(rad(q)))
        sl = float(np.interp(q, N_['angles'], N_['slide'])) / 1000
        er = float(np.interp(q, N_['angles'], N_['angle_error']))
        ha = (el[0] + 0.31 * s * f[0], el[1] + 0.31 * s * f[1])
        seg(c, el, (el[0] + 0.27 * s * f[0], el[1] + 0.27 * s * f[1]), 0.078 * s, SKIN)
        seg(c, sh, (el[0], el[1] - 0.03 * s), 0.095 * s, SHIRT)
        c.circ(*el, 0.042 * s, fill=SKIN)
        c.circ(*ha, 0.045 * s, fill=SKIN)
        m = (el[0] + 0.020 * s, el[1] - 0.010 * s)
        P = lambda r, side=0: (el[0] + r * s * f[0] - side * f[1], el[1] + r * s * f[1] + side * f[0])
        cu = P(0.200 + sl)
        seg(c, m, cu, 0.022 * s, ACT)
        seg(c, m, (m[0], m[1] - 0.15 * s), 0.022 * s, ACT)
        c.line([(m[0] - 0.075 * s, m[1] - 0.14 * s), (m[0] + 0.045 * s, m[1] - 0.14 * s)], DARK, 0.035 * s)
        h = 0.052 * s
        c.line([(cu[0] - f[1] * h, cu[1] + f[0] * h), (cu[0] + f[1] * h, cu[1] - f[0] * h)], DARK, 0.035 * s)
        mark = P(0.200, 0)
        k0, k1 = P(0.200, -0.066 * s), P(0.200, 0.066 * s)
        c.line([k0, k1], WHITE, 7)
        c.line([k0, k1], THINK, 4, 1, [3, 9])
        c.circ(*m, 0.034 * s, fill=ACT)
        c.circ(*m, 9, fill=WHITE)
        c.circ(*el, 11, fill=SENSE, stroke=WHITE, w=3)
        c.line([(el[0] - 60, el[1] + 80), (el[0] - 8, el[1] + 12)], GRY, 2.5)
        words(c, el[0] - 70, el[1] + 92, 'axis of the elbow,\ninside the arm', 31, T_TEAL, True, 'r')
        c.line([(el[0] - 90, el[1] - 92), (m[0] - 12, m[1] - 8)], GRY, 2.5)
        words(c, el[0] - 98, el[1] - 130, 'axis of the motor,\n2 cm in front,\n1 cm above', 31, T_ACT, True, 'r')
        c.rrect(880, 10, 345, 176, 18, fill=LT)
        c.text(905, 56, 'the cuff has moved', 31, GRY)
        c.text(905, 116, f'{abs(1000 * sl):.0f} mm', 52, T_ACT, True)
        c.text(905, 164, f'elbow at {q:.0f}°', 31, INK)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E7_topic1_cuff.gif', 16, 128, hold_last=0)


def signal():
    """from the skin to a number: raw signal, folded up, smoothed"""
    fs, T = 1000, 4.0
    n = int(fs * T)
    t = np.arange(n) / fs
    act = 0.04 + 0.96 * np.clip((np.sin(2 * np.pi * (t - 0.6) / 2.0)) * 1.4, 0, 1) ** 1.2
    raw = R.standard_normal(n)
    raw = np.convolve(raw, [0.25, 0.5, 0.25], 'same') * act * 1.5
    f1 = np.abs(raw)
    y, h, ys = 0, 0, []
    ff = np.concatenate([f1, f1])
    for v in ff:
        h += (v - h) / 30
        y += (h - y) / 30
        ys.append(y)
    env = np.array(ys[n:])
    fr = []
    F = 60
    for j in range(F):
        c = Cv(W, 800)
        o = int(j * n / F)
        idx = (np.arange(0, 2400) + o) % n
        for k, (d, lo, hi, col, name, w) in enumerate(((raw, -3, 3, GRY, '1  what the electrode on the skin sees', 1.6), (f1, 0, 3, GRY, '2  folded up: every value becomes positive', 1.6), (env, 0, 1.4, SENSE, '3  smoothed: about as strong as the muscle pulls', 6))):
            y0 = 14 + k * 262
            c.rrect(10, y0, W - 20, 248, 16, fill=LT)
            c.text(34, y0 + 40, name, 31, T_TEAL if k == 2 else INK, True)
            X = np.linspace(34, W - 34, 2400)
            Y = y0 + 236 - (d[idx] - lo) / (hi - lo) * 180
            st = 1 if k < 2 else 8
            c.line(list(zip(X[::st], Y[::st])), col, w)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E7_topic2_signal.gif', 15, 32, dither='none')


def step():
    """walking in phases: the foot tells the computer where in the step it is"""
    # angles of thigh, knee, ankle over one step (degrees), own smooth curves with the usual shape, not measured
    ph = np.array([0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
    thigh = np.array([24, 20, 12, 3, -6, -11, -5, 12, 24, 27, 24])
    knee = np.array([4, 14, 15, 9, 5, 9, 35, 60, 45, 12, 4])
    ankle = np.array([0, -5, 3, 7, 10, 7, -17, -8, 0, 1, 0])      # + toes up
    def at(p, a):
        from scipy.interpolate import CubicSpline
        return float(CubicSpline(ph, np.append(a[:-1], a[0]), bc_type='periodic')(p % 100))
    names = [(0, 12, 'the heel lands', 'carry the weight'), (12, 43, 'the whole foot stands', 'let the body roll over it'), (43, 62, 'the heel lifts', 'push'), (62, 100, 'the foot is in the air', 'lift the toes, swing')]
    fr, F, s = [], 56, 520
    for j in range(F):
        p = (100 * j / F + 52) % 100
        c = Cv(W, 800)
        c.line([(30, 640), (640, 640)], WOOD, 14)
        hip0 = (330, 120 + 6 * math.cos(4 * math.pi * p / 100))
        def leg(pp, a, near):
            th, kn, an = at(pp, thigh), at(pp, knee), at(pp, ankle)
            d1 = (math.sin(rad(th)), math.cos(rad(th)))
            d2 = (math.sin(rad(th - kn)), math.cos(rad(th - kn)))
            K = (d1[0] * 0.43 * s, d1[1] * 0.43 * s)
            A_ = (K[0] + d2[0] * 0.43 * s, K[1] + d2[1] * 0.43 * s)
            fa = rad(th - kn + an)
            toe = (math.cos(fa), -math.sin(fa))
            dn = (math.sin(fa), math.cos(fa))
            heel = (A_[0] - 0.05 * s * toe[0] + 0.07 * s * dn[0], A_[1] - 0.05 * s * toe[1] + 0.07 * s * dn[1])
            tip = (A_[0] + 0.17 * s * toe[0] + 0.07 * s * dn[0], A_[1] + 0.17 * s * toe[1] + 0.07 * s * dn[1])
            return K, A_, heel, tip
        L = [leg(p, 1, True), leg(p + 50, 1, False)]
        low = max(max(l[2][1], l[3][1]) for l in L)
        hip = (hip0[0], 633 - 0.02 * s - low)
        for l, near in ((L[1], False), (L[0], True)):
            K, A_, he, to = [(hip[0] + v[0], hip[1] + v[1]) for v in l]
            col = TROUSER if near else (0.72, 0.76, 0.81)
            seg(c, hip, K, 0.13 * s, col)
            seg(c, K, A_, 0.10 * s, col)
            c.line([he, A_, to], SKIN if near else (0.86, 0.84, 0.82), 0.045 * s)
            c.line([he, to], DARK if near else (0.60, 0.65, 0.70), 0.045 * s)
            if near:
                m = ((K[0] + A_[0]) / 2, (K[1] + A_[1]) / 2)
                push = 43 <= p <= 62
                if push:
                    c.circ(*A_, 0.10 * s, fill=ACT, a=0.3)
                seg(c, m, A_, 0.035 * s, ACT)
                c.circ(*A_, 0.055 * s, fill=ACT)
                c.circ(*A_, 0.02 * s, fill=DARK)
                for q, on in ((he, p < 43), (to, 8 < p < 62)):
                    c.circ(q[0], q[1] + 4, 13, fill=SENSE if on else WHITE, stroke=SENSE, w=4)
        k = next(i for i, x in enumerate(names) if x[0] <= p < x[1])
        c.text(690, 60, 'what the sole feels', 31, T_TEAL, True)
        c.text(690, 98, 'and what the motor does', 31, T_ACT, True)
        for i, (a, b, u, v) in enumerate(names):
            y = 130 + i * 160
            on = i == k
            c.rrect(690, y, 530, 142, 16, fill=(0.88, 0.95, 0.95) if on else LT, stroke=SENSE if on else None, lw=5)
            c.text(716, y + 58, u, 36, T_TEAL if on else GRY, on)
            c.text(716, y + 106, v, 33, T_ACT if on else GRY, on)
        c.rrect(40, 724, 610, 26, 8, fill=LT)
        for i, (a, b, u, v) in enumerate(names):
            c.rrect(40 + 6.1 * a + 2, 724, 6.1 * (b - a) - 4, 26, 6, fill=SENSE if i == k else LINE)
        c.line([(40 + 6.1 * p, 712), (40 + 6.1 * p, 762)], INK, 5)
        c.text(40, 792, 'one stride (two steps) of the dark leg', 28, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E7_topic2_step.gif', 14, 96)


def first_lift():
    """the first lift with help and the twelfth: the habit has changed"""
    r = person_log()
    a, b = one_lift(r, 1, 0.2, 2.4), one_lift(r, 12, 0.2, 2.4)
    worst = [max(abs(q[1] - q[2]) for q in r['log'] if q[7] == n and q[8] in ('up', 'top')) for n in (1, 12)]      # from all steps, not only from the pictures
    print('largest difference', worst)
    fr = []
    for j in range(len(a)):
        c = Cv(W, 780)
        for i, (d, name) in enumerate(((a, 'first lift with help'), (b, 'twelfth lift'))):
            x = 10 + i * 616
            c.rrect(x, 6, 604, 768, 18, fill=(0.965, 0.973, 0.98))
            c.text(x + 302, 54, name, 36, INK, True, 'c')
            sh = (x + 190, 215)
            on = boxes(c, sh, 335, d[j], None, high=[q for q in d if q[8] == 'top'][-1][1] > 127)
            arm(c, sh, 335, d[j][2], a=0.0)
            person(c, sh, 335, d[j][1], sleeve=True, box=on, glow=min(1, d[j][4] / 8))
            el = (sh[0], sh[1] + 0.30 * 335)
            f = (math.sin(rad(d[j][2])), math.cos(rad(d[j][2])))
            c.line([el, (el[0] + 0.42 * 335 * f[0], el[1] + 0.42 * 335 * f[1])], T_GRN, 5, 1, [3, 11])
            c.text(x + 30, 700, f'plan {d[j][2]:.0f}°', 32, T_GRN, True)
            c.text(x + 180, 700, f'arm {d[j][1]:.0f}°', 32, INK, True)
            c.text(x + 30, 748, f'largest difference {worst[i]:.0f}°', 32, T_ACT if i == 0 else INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E7_topic3_first_lift.gif', 20, 128, hold_last=6)


def needed():
    """help falls from lift to lift, as long as the box still reaches the shelf"""
    N_ = json.load(open(ROOT + '/E7/E7_numbers.json'))['training']
    s_, own = N_['needed']['shares'][:12], N_['same']['shares'][:12]
    fr = []
    for k in range(12):
        for f in range(5):
            c = Cv(W, 760)
            for i, (v, name) in enumerate(((own, 'always the same help'), (s_, 'as much as needed'))):
                y = 60 + i * 350
                c.text(40, y, name, 36, INK, True)
                for j in range(12):
                    x = 40 + j * 98
                    on = j <= k
                    c.rrect(x, y + 28, 82, 230, 10, fill=LT)
                    if on:
                        h = 230 * v[j]
                        c.rrect(x, y + 28, 82, 230, 10, fill=SENSE)
                        c.rrect(x, y + 28, 82, h, 10, fill=ACT)
                    c.text(x + 41, y + 292, str(j + 1), 28, INK if on else GRY, al='c')
            c.text(40, 740, 'lift 1 to 12; the program sets how much the motor takes', 28, GRY)
            c.rrect(860, 712, 26, 26, 5, fill=ACT)
            c.text(896, 736, 'motor', 30, T_ACT, True)
            c.rrect(1010, 712, 26, 26, 5, fill=SENSE)
            c.text(1046, 736, 'person', 30, T_TEAL, True)
            fr.append(c.arr())
    write_gif(fr, GIF + 'E7_topic3_needed.gif', 10, 48, hold_last=25, dither='none')


def instrument(c, hole, tip, s_out, col=INK, wrist=0.0, w=16, a=1):
    """a long instrument through a hole. s_out: length outside in pixels"""
    d = np.array(tip, float) - hole
    n = np.linalg.norm(d)
    d /= n
    out = np.array(hole) - d * s_out
    c.line([tuple(out), tuple(tip)], col, w, a)
    t = math.atan2(d[1], d[0]) + wrist
    e = (tip[0] + 34 * math.cos(t), tip[1] + 34 * math.sin(t))
    c.line([tip, e], col, w * 0.8, a)
    for g in (0.35, -0.35):
        c.line([e, (e[0] + 34 * math.cos(t + g), e[1] + 34 * math.sin(t + g))], col, w * 0.45, a)
    c.circ(*tip, w * 0.6, fill=ACT, a=a)
    return out


def skin(c, y, x0=30, x1=1210, hole=620, gap=20, depth=300):
    k = c.c
    k.rectangle(x0, y, x1 - x0, depth)
    c.col((0.985, 0.94, 0.915))
    k.fill()
    for a, b in ((x0, hole - gap), (hole + gap, x1)):
        c.line([(a + 8, y), (b - 8, y)], (0.90, 0.70, 0.60), 22)


def pivot():
    """everything goes through one point in the skin"""
    hole, fr, F = (620, 330), [], 64
    for j in range(F):
        t = 2 * math.pi * j / F
        c = Cv(W, 780)
        skin(c, 330, depth=430)
        ang, dep = 0.55 * math.sin(t), 270 + 60 * math.sin(2 * t + 0.6)
        tip = (hole[0] + dep * math.sin(ang), hole[1] + dep * math.cos(ang))
        for u in np.linspace(0, 2 * math.pi, 40):
            pass
        pts = [(hole[0] + (270 + 60 * math.sin(2 * u + 0.6)) * math.sin(0.55 * math.sin(u)), hole[1] + (270 + 60 * math.sin(2 * u + 0.6)) * math.cos(0.55 * math.sin(u))) for u in np.linspace(0, 2 * math.pi, 90)]
        c.line(pts, THINK, 3, 0.7, [3, 10])
        out = instrument(c, hole, tip, 560 - dep, wrist=0)
        c.circ(*out, 26, fill=ACT)
        c.line([(out[0] - 60, out[1] - 6), (out[0] - 20, out[1] - 4)], ACT, 16)
        c.circ(*hole, 13, fill=GRN, stroke=WHITE, w=4)
        c.text(700, 300, 'this point stays where it is', 34, T_GRN, True)
        c.text(60, 380, 'skin', 32, (0.60, 0.36, 0.26), True)
        words(c, 60, 200, 'outside:\nthe robot holds\nthe instrument', 34, INK, True)
        c.text(60, 740, 'inside: tilt in two directions, slide, turn', 34, INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E7_topic4_pivot.gif', 14, 96)


def tremor():
    """a trembling hand writes an eight, the tip writes a five times smaller, calmer one"""
    dt = 0.002
    t = np.arange(0, 12, dt)
    w = 2 * math.pi / 6
    want = np.stack([20 * np.sin(w * t), 10 * np.sin(2 * w * t)])
    f = 9 + np.convolve(R.standard_normal(len(t)), np.ones(250) / 250, 'same') * 5
    ph = np.cumsum(2 * np.pi * f * dt)
    am = 0.55                                   # mm, much more than in the calculation, so that one can see it
    hand = want + am * np.stack([np.sin(ph), 0.7 * np.sin(1.07 * ph + 1)])
    a = 1 - math.exp(-2 * math.pi * 4 * dt)
    y = hand.copy()
    for _ in range(2):
        for i in range(1, len(t)):
            y[:, i] = y[:, i - 1] + a * (y[:, i] - y[:, i - 1])
    tip = y / 5
    i0, F, fr = len(t) // 2, 72, []
    for j in range(F):
        c = Cv(W, 760)
        for k, (d, name, col, s, cx) in enumerate(((hand, 'the hand of the surgeon', SENSE, 12.6, 305), (tip, 'the tip of the instrument', ACT, 12.6, 935))):
            c.rrect(cx - 295, 6, 590, 748, 18, fill=LT)
            c.text(cx, 58, name, 36, INK, True, 'c')
            i = i0 + int((j + 1) * 6 / F / dt) - 1
            P = lambda q: (cx + s * d[0, q], 330 - s * d[1, q])
            c.line([P(q) for q in range(i - int(6 / dt) + 1, i + 1, 4)], col, 3.2)
            c.circ(*P(i), 13, fill=INK)
        for x, l, v in ((305, 252, '20 mm'), (935, 252, '20 mm')):
            c.line([(x - l / 2, 560), (x + l / 2, 560)], INK, 4)
            c.text(x, 602, v, 31, INK, al='c')
        c.text(305, 690, 'trembles 9 times a second', 32, T_TEAL, True, 'c')
        c.text(935, 690, 'five times smaller, calmer, 0.08 s later', 32, T_ACT, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E7_topic4_tremor.gif', 12, 64, dither='none')


def groups():
    """twelve people, twelve others, and so on: the average of a group is a matter of luck"""
    G = json.load(open(ROOT + '/E7/E7_numbers.json'))['groups']['muscle']
    r = random.Random(11)
    means = G['means'][:]
    pool, fr = [], []
    from E7_model import people, both
    show = 14
    stack = {}
    for g in range(show + 1):
        for f in range(5 if g < 8 else 3):
            c = Cv(W, 760)
            ch = Chart(c, 70, 40, 1110, 560, (-62, 12), (0, 15))
            ch.tx([-60, -50, -40, -30, -20, -10, 0, 10], ['−60%', '−50%', '−40%', '−30%', '−20%', '−10%', '0%', '+10%'])
            c.text(625, 684, 'average change of the muscle effort in a group of twelve people', 32, INK, al='c')
            c.line([(ch.X(0), 40), (ch.X(0), 600)], INK, 3)
            upto = means[: (g + 1) * 14 if g >= 4 else g + 1]
            stack = {}
            for i, m in enumerate(upto):
                b = round(m)
                h = stack.get(b, 0)
                stack[b] = h + 1
                last = i == len(upto) - 1 and g < 4
                c.rrect(ch.X(b) - 7.0, 600 - 17 * (h + 1), 13.6, 15, 3, fill=ACT if last else THINK)
            c.text(90, 90, f'{len(upto)} group{"s" if len(upto) > 1 else ""}', 44, INK, True)
            fr.append(c.arr())
    c = None
    write_gif(fr, GIF + 'E7_topic5_groups.gif', 6, 32, hold_last=14, dither='none')


ALL = dict(two_arms=two_arms, cuff=cuff, signal=signal, step=step, first_lift=first_lift, needed=needed, pivot=pivot, tremor=tremor, groups=groups)
if __name__ == '__main__':
    for k in sys.argv[1:] or ALL:
        ALL[k]()
