"""Animations of lecture A6. Every motion is computed with A6/A6_model.py or with the few lines beside the drawing.

    .venv/bin/python A6/A6_animations.py            all
    .venv/bin/python A6/A6_animations.py opening    one"""

import sys

from A6_draw import *

which = sys.argv[1:]
do = lambda n: not which or n in which
L3 = np.array(LOADS)


def three(name, o, heads, foot, t0, T, slow, lo, hi, loads, hold, cols=COL, H=690, fps=20, back=None):
    """three arms side by side, each with its curve"""
    fr = []
    n = int(T * slow * fps) + 1
    for f in range(n):
        k = min(round((t0 + f / fps / slow) / DT), len(o['t']) - 1)
        c = Cv(W, H)
        for i in range(3):
            x = i * 420
            panel(c, x, 0, 400, H, heads[i][0], heads[i][1], cols[i])
            org = (x + 78, 268)
            target(c, x + 28, x + 372, org[1])
            load = loads[i] if o['t'][k] >= o['load_at'] else 0.0
            arm(c, org, 225, o['q'][k, i], load, post=118)
            X, Y = scale(x + 30, 440, 340, 170, t0, t0 + T, lo, hi)
            axes(c, x + 30, 440, 340, 170)
            target(c, x + 30, x + 370, Y(0), 3)
            curve(c, X, Y, o['t'], o['q'][:, i], round(t0 / DT), k, cols[i])
            txt, cc = foot(i, k)
            c.text(x + 28, 662, txt, 32, cc, True)
        fr.append(c.arr())
    write_gif(fr, GIF + name, fps, 110, hold_last=hold, hold_first=4)


def pushed(t):
    """The word under the picture. The force acts from 4.0 to 4.1 s, as in A6_model.run."""
    return '' if t < 4.0 else 'push' if t < 4.1 else 'after the push'


# FIGURE A6_opening_three_arms.gif   the same program, three loads, data 60 ms old; bump at 4 s
if do('opening'):
    o = run(load=L3, delay=0.06)
    f = facts(o)
    print('opening: works', f['works'], 'swing at the end', f['swing'])
    three('A6_opening_three_arms.gif', o, [('Empty hand', ''), ('0.5 kg', 'a small bottle'), ('1 kg', 'a carton of milk')],
          lambda i, k: ('trembles on and on', ACT) if i == 0 and o['t'][k] > 5.2 else ('back at the target', GRN) if i and o['t'][k] > 5.2 else (pushed(o['t'][k]), INK),
          3.8, 3.2, 2.6, -16, 12, LOADS, 30)

# FIGURE A6_topic1_three_rests.gif   a ball in a bowl, on a hill, on a table; each gets the same small push
if do('rests'):
    G9, T, h = 9.81, 5.0, 0.001
    kinds = [('In a bowl', 'it comes back', 1, GRN), ('On a hill', 'it runs away', -1, ACT), ('On a table', 'it stays where it is', 0, INK)]
    tracks = []
    for _, _, s, _ in kinds:
        x, v, out = 0.0, 0.0, []
        for k in range(int(T / h)):
            t = k * h
            push = 1.0 if 0.6 <= t < 0.8 else 0.0
            v += h * (push * (1.6 if s >= 0 else 0.5) - s * 2 * 1.1 * x * 2.4 - (0.9 if s else 1.4) * v)
            x += h * v
            x = min(x, 1.18)
            out.append(x)
        tracks.append(np.array(out))
    fr = []
    for f in range(int(T * 20)):
        c = Cv(W, 520)
        for i, (t1, t2, s, col) in enumerate(kinds):
            X0 = i * 420
            panel(c, X0, 0, 400, 520, t1, '', INK)
            cx, k = X0 + 200, min(int(f / 20 / h), len(tracks[i]) - 1)
            g_ = lambda u: 330 - 95 * s * u * u + (70 if s > 0 else -70 if s < 0 else 0)
            pts = [(cx + 115 * u, g_(u)) for u in np.linspace(-1.42 if s >= 0 else -1.25, 1.42 if s >= 0 else 1.25, 60)]
            c.line(pts + [(pts[-1][0], 455), (pts[0][0], 455)], (0.74, 0.79, 0.83), 2, fill=(0.80, 0.84, 0.87), close=True)
            c.line(pts, GRY, 5)
            u = tracks[i][k]
            sl = -2 * 95 * s * u / 115
            nx, ny = sl / math.hypot(1, sl), -1 / math.hypot(1, sl)
            r = 27
            c.circ(cx, g_(0) - r, r, stroke=GRY, w=2, a=0.7)
            c.circ(cx + 115 * u + nx * r, g_(u) + ny * r, r, fill=ACT)
            c.circ(cx + 115 * u + nx * r - 8, g_(u) + ny * r - 9, 6, fill=WHITE, a=0.7)
            if 0.45 <= f / 20 < 0.85:
                c.arrow(cx - 125, g_(0) - r, cx - 42, g_(0) - r, INK, 6, 22)
                c.text(cx - 128, g_(0) - r - 22, 'nudge', 30, INK)
            if f / 20 > 2.4:
                c.text(cx, 496, t2, 32, col, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A6_topic1_three_rests.gif', 20, 90, hold_last=30, hold_first=8)
    print('rests: end places', [round(float(t[-1]), 2) for t in tracks])

# FIGURE A6_topic1_motor_bowl.gif   the arm straight up: a weak spring loses against the weight, a strong one wins
if do('bowl'):

    def up(kp, kd=0.4, start=5.0, T=4.0, h=0.001):
        J, P, q, w, out = INERTIA, WEIGHT, rad(start), 0.0, []
        for k in range(int(T / h)):
            w += h * (P * math.sin(q) - kp * q - (kd + FRICTION) * w) / J
            q += h * w
            out.append(deg(q))
        return np.array(out)

    cases = [(2.0, 'P = 2', 'weaker than the weight', ACT), (5.0, 'P = 5', 'stronger than the weight', GRN)]
    R = [up(k[0]) for k in cases]
    E = lambda x, kp: 0.5 * kp * rad(x) ** 2 + WEIGHT * (math.cos(rad(x)) - 1)
    fr = []
    for f in range(int(4 * 1.5 * 20) + 1):
        k = min(round(f / 20 / 1.5 / 0.001), 3999)
        c = Cv(W, 640)
        for i, (kp, t1, t2, col) in enumerate(cases):
            x = i * 630
            panel(c, x, 0, 610, 640, t1 + ' Nm per rad', t2, col)
            org = (x + 92, 400)
            c.line([(org[0], 150), (org[0], 400)], GRN, 4, 0.9, [4, 10])
            arm(c, org, 188, 90 - R[i][k], post=160)
            c.text(x + 24, 616, f'{num(R[i][k], 0)}° beside the top', 32, INK, True)
            xs = np.linspace(-30, 130, 81)
            X = lambda a: x + 335 + 250 * (a + 30) / 160
            top = 2.7
            Y = lambda e: 470 - 250 * (e + 1.9) / (top + 1.9)
            pts = [(X(a), Y(min(E(a, kp), top))) for a in xs if E(a, kp) <= top]
            c.line(pts + [(pts[-1][0], 505), (pts[0][0], 505)], LINE, 1, fill=(0.83, 0.87, 0.89), close=True)
            c.line(pts, GRY, 5)
            a = R[i][k]
            c.circ(X(a), Y(E(a, kp)) - 20, 20, fill=ACT)
            for v in (0, 90):
                c.text(X(v), 540, f'{v}°', 30, GRY, False, 'c')
            c.text(x + 450, 585, 'angle beside the top', 30, GRY, False, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A6_topic1_motor_bowl.gif', 20, 100, hold_last=40, hold_first=6)
    print('bowl: ends', [round(float(r[-1]), 1) for r in R], 'deepest point of the landscape with P = 2:', max((-E(a, 2.0), a) for a in range(0, 180)))

# FIGURE A6_topic1_sticks.gif   a pencil and a broom fall from one degree, four times slower
if do('sticks'):
    T, h = 1.35, 0.0005
    sticks = [('Pencil, 18 cm', 0.18, 170, 13), ('Broom, 1.4 m', 1.4, 470, 13)]
    R = []
    for _, n, _, _ in sticks:
        q, w, out = rad(1), 0.0, []
        for k in range(int(T / h)):
            if q < math.pi / 2:
                w += h * 1.5 * 9.81 / n * math.sin(q)
                q += h * w
            out.append(min(deg(q), 90))
        R.append(np.array(out))
    fr = []
    for f in range(int(T * 4 * 20)):
        k = round(f / 20 / 4 / h)
        c = Cv(W, 640)
        for i, (t1, n, px, wd) in enumerate(sticks):
            x = i * 630
            r = math.sqrt(1.5 * 9.81 / n)
            panel(c, x, 0, 610, 640, t1, f'the tilt doubles every {math.log(2) / r:.2f} s'.replace('0.08', '0.08'), INK)
            org = (x + (190 if i == 0 else 90), 590)
            c.line([(x + 30, 597), (x + 580, 597)], GRY, 5)
            a = rad(R[i][k])
            e = (org[0] + px * math.sin(a), org[1] - px * math.cos(a))
            if i == 0:
                c.line([org, e], AMB, 15)
                c.line([(org[0] + 0.86 * px * math.sin(a), org[1] - 0.86 * px * math.cos(a)), e], INK, 9)
            else:
                c.line([org, e], ACT, 12)
                c.line([(org[0] + 0.8 * px * math.sin(a), org[1] - 0.8 * px * math.cos(a)), e], INK, 34)
            c.text(x + 586, 178, f'{num(R[i][k], 0)}°', 44, ACT, True, 'r')
        c.text(1216, 625, f'time {k * h:.2f} s, 4 times slower', 30, GRY, False, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A6_topic1_sticks.gif', 20, 90, hold_last=24, hold_first=10)
    print('sticks: on the ground after', [round(float(np.argmax(r >= 90)) * h, 2) for r in R])

# FIGURE A6_topic2_speed_and_push.gif   1 kg, P 20, hardly any brake: at the target the push is zero and the arm is still fast
if do('speed'):
    o = run(load=1.0, kp=20, ki=0, kd=0.25, knows=1.0, push=0, start=22.0, load_at=0.0, T=3.0, motor=99)
    t, q, w = o['t'], o['q'][:, 0], o['w'][:, 0]
    J = float(inertia(1.0))
    fr, slow, T = [], 3.0, 1.62
    top = 0.5 * KP * rad(22) ** 2
    for f in range(int(T * slow * 20) + 1):
        k = round(f / 20 / slow / DT)
        c = Cv(W, 640)
        panel(c, 0, 0, 760, 640, 'Above the target: the push points down' if q[k] > 1.5 else 'Below the target: the push points up' if q[k] < -1.5 else 'At the target: no push, but still fast')
        panel(c, 780, 0, 460, 640, 'Where is the energy?')
        org, n = (110, 350), 400
        target(c, 40, 735, org[1])
        e = arm(c, org, n, q[k], 1.0, post=200)
        p, v = -KP * rad(q[k]), w[k]
        x = e[0] + 95
        if abs(p) > 0.3:
            c.arrow(x, e[1], x, e[1] - 17 * p, ACT, 9, 30)
        if abs(v) > 0.12:
            c.arrow(x + 72, e[1], x + 72, e[1] - 42 * v, SENSE, 9, 30)
        c.text(x - 26, 560, 'push', 34, ACT, True)
        c.text(x + 60, 560, 'speed', 34, SENSE, True)
        ep, ek = 0.5 * KP * rad(q[k]) ** 2, 0.5 * J * w[k] ** 2
        for i, (v_, name, col) in enumerate(((ep, 'in the spring', ACT), (ek, 'in the motion', SENSE))):
            xb = 850 + i * 190
            c.rrect(xb, 130, 120, 380, 10, fill=WHITE)
            hh = 380 * v_ / top
            if hh > 2:
                c.rrect(xb, 510 - hh, 120, hh, min(10, hh / 2), fill=col)
            c.text(xb + 60, 552, name, 30, INK, True, 'c')
        c.text(1010, 612, f'time {t[k]:.2f} s', 30, GRY, False, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A6_topic2_speed_and_push.gif', 20, 110, hold_last=0, hold_first=16)
    print('speed: largest speed', round(float(abs(w).max()), 2), 'rad/s, lowest', round(float(q.min()), 1), 'store', round(top, 2), 'J')

# FIGURE A6_topic2_state.gif   the same three arms as points in the plane of angle and speed after the push (exercise, data 20 ms old)
if do('state'):
    o = run(load=L3, delay=0.02)
    k0 = round(4.0 / DT)
    q, w = o['q'], np.degrees(o['w'])
    fr, slow, T = [], 5.0, 1.0
    for f in range(int(T * slow * 20) + 1):
        k = k0 + round(f / 20 / slow / DT)
        c = Cv(W, 660)
        panel(c, 0, 0, 400, 660, 'In the room')
        for i in range(3):
            org = (70, 160 + i * 190)
            target(c, 40, 375, org[1])
            arm(c, org, 200, q[k, i], LOADS[i], post=62)
        panel(c, 420, 0, 820, 660, 'As a point: angle and speed')
        X = lambda a: 520 + 660 * (a + 8) / 12
        Y = lambda v: 100 + 470 * (100 - v) / 250
        c.line([(X(-8), Y(0)), (X(4), Y(0))], LINE, 3)
        c.line([(X(0), Y(100)), (X(0), Y(-150))], LINE, 3)
        for a in (-8, -4, 4):
            c.text(X(a), Y(0) + 36, mi(f'{a}°'), 30, GRY, False, 'c')
        for v in (-100, 100):
            c.text(X(0) - 14, Y(v) + (34 if v > 0 else 10), mi(f'{v}°/s'), 30, GRY, False, 'r')
        c.text(X(4), Y(0) - 16, 'angle', 30, GRY, False, 'r')
        c.text(X(0) - 14, 92, 'upwards: moving up', 30, GRY, False, 'r')
        c.circ(X(0), Y(0), 15, stroke=GRN, w=5)
        for i in range(3):
            pts = [(X(q[j, i]), Y(w[j, i])) for j in range(k0, k + 1, 3)] + [(X(q[k, i]), Y(w[k, i]))]
            if len(pts) > 1:
                c.line(pts, COL[i], 5, 0.9, DASH[i])
            c.circ(*pts[-1], 13, fill=COL[i], stroke=WHITE, w=3)
        for i in range(3):
            c.circ(452, 470 + 42 * i, 11, fill=COL[i])
            c.text(474, 480 + 42 * i, NAME[i], 30, COL[i], True)
        c.text(1215, 640, f'{t_:.2f} s after the push' if (t_ := k * DT - 4.0) >= 0 else '', 30, GRY, False, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A6_topic2_state.gif', 20, 110, hold_last=36, hold_first=4)
    print('state: largest speeds', np.round(w[k0:k0 + 500].min(0)), 'lowest', np.round(q[k0:k0 + 500].min(0), 1))

# FIGURE A6_topic3_shower.gif   two people under a shower with 3 s of pipe; the hasty one makes it hot and cold
if do('shower'):

    def shower(k, late=3.0, T=45.0, h=0.05):
        warm, pipe, out, tap = 20.0, [20.0] * int(late / h), [], []
        for _ in range(int(T / h)):
            felt = pipe.pop(0)
            warm = min(60.0, max(10.0, warm + h * k * (38 - felt)))
            pipe.append(warm)
            out.append(felt)
            tap.append(warm)
        return np.array(out), np.array(tap)

    cases = [(0.12, 'Patient', 'turns the tap a little', SENSE), (0.6, 'Hasty', 'turns it five times as far', ACT)]
    R = [shower(k[0]) for k in cases]
    mix = lambda v: tuple(np.array((0.18, 0.44, 0.86)) * (1 - z) + np.array((0.88, 0.25, 0.12)) * z) if (z := min(1, max(0, (v - 12) / 46))) is not None else INK
    fr = []
    for f in range(0, 225):
        k = min(int(f * 4), 899)
        c = Cv(W, 640)
        for i, (g, t1, t2, col) in enumerate(cases):
            x = i * 630
            felt, tap = R[i]
            panel(c, x, 0, 610, 640, t1, t2, col)
            # tap, pipe with the water that is on its way, shower head, person
            n = 60
            for j in range(n):
                v = tap[k - j] if k - j >= 0 else 20.0
                a0, a1 = x + 60 + 400 * j / n, x + 60 + 400 * (j + 1) / n
                c.line([(a0, 150), (a1, 150)], mix(v), 22)
            c.circ(x + 60, 150, 30, fill=INK)
            a = -math.pi / 2 + (tap[k] - 35) / 25 * 1.9
            c.line([(x + 60, 150), (x + 60 + 40 * math.cos(a), 150 + 40 * math.sin(a))], AMB, 10)
            c.rrect(x + 440, 150, 80, 24, 6, fill=INK)
            for j in range(5):
                c.line([(x + 452 + 14 * j, 182), (x + 446 + 17 * j, 236)], mix(felt[k]), 5, 0.85, [8, 10])
            c.circ(x + 480, 268, 26, fill=GRY)
            c.rrect(x + 452, 298, 56, 90, 22, fill=GRY)
            say = 'too hot!' if felt[k] > 41 else 'too cold!' if felt[k] < 35 else 'just right'
            c.text(x + 425, 285, say, 34, ACT if felt[k] > 41 else (0.18, 0.44, 0.86) if felt[k] < 35 else GRN, True, 'r')
            c.text(x + 425, 330, f'{felt[k]:.0f}°', 46, INK, True, 'r')
            X, Y = scale(x + 40, 420, 530, 160, 0, 45, 8, 62)
            axes(c, x + 40, 420, 530, 160)
            target(c, x + 40, x + 570, Y(38), 4)
            curve(c, X, Y, np.arange(900) * 0.05, felt, 0, k, col, step=4)
            c.text(x + 570, 620, '45 s', 30, GRY, False, 'r')
            c.text(x + 40, 620, 'water that arrives', 30, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A6_topic3_shower.gif', 20, 128, hold_last=24, hold_first=4)
    print('shower: last 15 s', [(round(float(r[0][-300:].min())), round(float(r[0][-300:].max()))) for r in R])

# FIGURE A6_topic3_late_look.gif   the empty hand with data 60 ms old: the program corrects an arm that is not there any more
if do('late'):
    o = run(load=0.0, delay=0.06)
    q, u, w = o['q'][:, 0], o['u'][:, 0], o['w'][:, 0]
    k0, slow, T = round(4.55 / DT), 10.0, 0.52
    fr = []
    for f in range(int(T * slow * 20) + 1):
        k = k0 + round(f / 20 / slow / DT)
        c = Cv(W, 640)
        panel(c, 0, 0, 640, 640, 'The arm and what the program sees')
        panel(c, 660, 0, 580, 640, 'P: does it help or hurt?')
        org, n = (90, 330), 420
        target(c, 40, 620, org[1])
        arm(c, org, n, q[k - 30], a=0.28, col=GRY)
        e = arm(c, org, n, q[k], post=210)
        c.text(610, 590, 'grey: seen by the program, 60 ms old', 30, GRY, False, 'r')
        p = -KP * rad(q[k - 30])
        c.arrow(e[0] + 90, org[1], e[0] + 90, org[1] - 42 * p, ACT, 9, 30)
        c.text(e[0] + 90, org[1] + (50 if p > 0 else -26), 'P', 38, ACT, True, 'c')
        feeds = p * w[k] > 0
        c.rrect(700, 90, 500, 92, 14, fill=ACT if feeds else SENSE)
        c.text(950, 150, 'pushes the swing on' if feeds else 'slows the swing down', 40, WHITE, True, 'c')
        # power of P over time
        X, Y = scale(700, 230, 500, 290, 0, T, -20, 20)
        tt = (np.arange(k0, k + 1) - k0) * DT
        pw = -KP * np.radians(q[np.arange(k0, k + 1) - 30]) * w[k0 : k + 1]
        for sgn, col in ((1, ACT), (-1, SENSE)):
            v = np.where(pw * sgn > 0, pw, 0)
            if len(tt) > 2:
                c.line([(X(tt[0]), Y(0))] + [(X(a), Y(b)) for a, b in zip(tt, v)] + [(X(tt[-1]), Y(0))], col, 1, 1, None, True, col)
        c.line([(700, Y(0)), (1200, Y(0))], INK, 3)
        c.text(700, 255, 'pushes on', 30, ACT, True)
        c.text(700, 515, 'slows down', 30, SENSE, True)
        c.text(1200, 590, f'{tt[-1]:.2f} s, 10 times slower', 30, GRY, False, 'r')
        c.text(700, 555, 'power of P over time', 30, GRY)
        fr.append(c.arr())
    pw = -KP * np.radians(q[np.arange(k0, k0 + 260) - 30]) * w[k0 : k0 + 260]
    write_gif(fr, GIF + 'A6_topic3_late_look.gif', 20, 110, hold_last=30, hold_first=4)
    print('late: P puts in', round(float(pw[pw > 0].sum() * DT), 2), 'J, takes out', round(float(-pw[pw < 0].sum() * DT), 2), 'J; largest power', round(float(abs(pw).max()), 1), 'W; swing', q[k0:k0+260].min().round(1), q[k0:k0+260].max().round(1))

# FIGURE A6_topic3_ages.gif   the empty hand with data 20, 40 and 60 ms old
if do('ages'):
    o = run(load=0.0, delay=np.array([0.02, 0.04, 0.06]))
    print('ages', facts(o)['works'], facts(o)['highest'])
    three('A6_topic3_ages.gif', o, [('20 ms old', ''), ('40 ms old', ''), ('60 ms old', '')],
          lambda i, k: ('swings on and on', ACT) if i == 2 and o['t'][k] > 5.2 else ('back at the target', GRN) if i < 2 and o['t'][k] > 4.9 else (pushed(o['t'][k]), INK),
          3.9, 2.1, 4.0, -16, 12, (0, 0, 0), 30, cols=(SENSE,) * 3)

# FIGURE A6_topic5_two_pushes.gif   1 kg at 45 degrees with a motor of 7 Nm: a push of 10 N and one of 15 N
if do('pushes'):
    o = run(load=1.0, target=45.0, motor=7.0, delay=0.02, push=np.array([10.0, 15.0]))
    print('pushes', facts(o)['works'], facts(o)['dip_push'])
    fr, slow, t0, T = [], 2.0, 3.8, 2.7
    edge = deg(math.acos(7 / float(pull(1.0))))
    for f in range(int(T * slow * 20) + 1):
        k = round((t0 + f / 20 / slow) / DT)
        c = Cv(W, 690)
        for i, (t1, ok) in enumerate((('Push of 10 N', 1), ('Push of 15 N', 0))):
            x = i * 630
            q, u = o['q'][k, i], o['u'][k, i]
            panel(c, x, 0, 610, 690, t1, '', INK)
            org, n = (x + 92, 420), 215
            for a_, col_, words in ((45, GRN, 'target'), (edge, ACT, 'point of no return')):
                a = rad(a_)
                c.line([org, (org[0] + 1.24 * n * math.cos(a), org[1] - 1.24 * n * math.sin(a))], col_, 4, 0.9, [4, 10])
                c.text(org[0] + 1.27 * n * math.cos(a), org[1] - 1.27 * n * math.sin(a) + 6, words, 30, col_, True)
            arm(c, org, n, q, 1.0, post=230)
            xb, yb = x + 505, 640
            c.rrect(xb, yb - 210, 64, 210, 8, fill=WHITE)
            hh = 210 * abs(u) / 7
            c.rrect(xb, yb - hh, 64, hh, 8, fill=ACT if hh > 208 else AMB)
            c.line([(xb - 8, yb - 210), (xb + 72, yb - 210)], INK, 5)
            c.text(xb - 14, yb - 200, 'limit 7 Nm', 30, INK, True, 'r')
            c.text(xb - 14, yb - 10, 'motor', 30, GRY, False, 'r')
            tt = k * DT
            c.text(x + 24, 92, ('comes back' if ok else 'falls, does not come back') if tt > 4.9 else pushed(tt), 36, INK if tt <= 4.9 else GRN if ok else ACT, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A6_topic5_two_pushes.gif', 20, 110, hold_last=30, hold_first=6)
