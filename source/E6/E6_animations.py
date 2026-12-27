"""Animations of lecture E6.   python3 E6/E6_animations.py [name ...]     names: opening layers seal update runs"""
import json
import sys

from E6_draw import *

J = json.load(open(ROOT + '/E6/E6_numbers.json'))
do = lambda n: not sys.argv[1:] or n in sys.argv[1:]
lerp = lambda a, b, t: a + (b - a) * t


# FIGURE E6_opening_who_sent_it.gif | slide "The tea drives away, and nobody here has sent it"
if do('opening'):
    H, fps, fr = 760, 14, []
    for k in range(112):
        t = k / fps
        c = Cv(W, H)
        c.rrect(0, 0, 790, H, 20, fill=LT)
        c.rrect(810, 0, 430, H, 20, fill=(0.99, 0.96, 0.90))
        c.text(30, 60, 'Our ward', 44, THINK, True)
        c.text(840, 60, 'The next ward', 44, (0.60, 0.40, 0.05), True)
        c.line([(0, 660), (W, 660)], (0.70, 0.75, 0.79), 6)
        c.rrect(785, 90, 30, 170, 6, fill=(0.62, 0.69, 0.75))
        go = ease((t - 2.4) / 3.6)
        x = lerp(330, 655, go)
        person(c, 130, 658, 330, THINK)
        person(c, 1130, 658, 330, AMB)
        tablet(c, 985, 420, 170, RED)
        c.text(985, 555, 'robot 12', 38, INK, True, 'c')
        if 1.0 < t < 6.4:
            q = (t * 1.6) % 1
            for d in (0, 0.33, 0.66):
                u = (q + d) % 1
                waves(c, 920, 400, 40 + 230 * u, RED, 1, math.pi - 0.45, math.pi + 0.45, 7, 1 - u)
        robot(c, x, 656, 430)
        c.rrect(x - 78, 656 - 0.40 * 430, 150, 50, 10, fill=WHITE)
        c.text(x - 3, 656 - 0.40 * 430 + 37, 'robot 12', 34, INK, True, 'c')
        if t > 3.6:
            a = ease((t - 3.6) / 0.5)
            c.circ(205, 270, 52, fill=WHITE, stroke=THINK, w=6, a=a)
            c.text(205, 293, '?', 70, THINK, True, 'c', a)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E6_opening_who_sent_it.gif', fps, 96, hold_last=22)

# FIGURE E6_topic1_layers.gif | slide "Several layers, because each one can fail"
if do('layers'):
    H, fps, fr = 800, 14, []
    G_ = [(300, 'Name', THINK), (500, 'Seal', THINK), (700, 'Number', THINK), (900, 'Limits', ACT)]
    # start (s), colour, label, gate that stops it (4: none), too fast
    M = [(-0.9, GRN, 4, 0), (1.2, RED, 0, 0), (2.2, GRN, 4, 0), (3.2, RED, 1, 0), (4.3, GRN, 4, 0), (5.3, (0.55, 0.62, 0.68), 2, 0), (6.4, AMB, 4, 1)]
    T, V = 10.0, 290.0
    for k in range(int(T * fps)):
        t = k / fps
        c = Cv(W, H)
        c.line([(0, 470), (W, 470)], LINE, 4)
        for x, n, col in G_:
            c.rrect(x - 13, 130, 26, 340, 8, fill=col)
            c.text(x, 100, n, 44, col, True, 'c')
        robot(c, 1072, 468, 315)
        c.rrect(60, 610, 1000, 176, 18, fill=LT)
        c.text(90, 662, 'Record', 42, INK, True)
        c.text(90, 706, 'what was refused, when and why', 34, GRY)
        for t0, col, stop, fast in M:
            u = t - t0
            if u < 0:
                continue
            x, y, s = -50 + V * u, 330, 92
            if stop < 4:
                gx = G_[stop][0] - 72
                th = (gx + 50) / V
                if u > th:
                    f = ease((u - th - 0.25) / 0.7)
                    x, y = lerp(gx, 690 + 130 * stop, f), 330 + (672 - 330) * f
                    if f > 0.98:
                        c.text(x, 768, ('name', 'seal', 'number')[stop], 32, INK, True, 'c')
                    if u - th < 0.7:
                        cross(c, gx + 40, 262, 26)
            if x > 990:
                continue
            if fast:
                L = 150 if x < 880 else 60
                c.arrow(x + 50, y, x + 50 + L, y, AMB, 14, 36)
                if x < 880:
                    c.text(x, y - 52, 'too fast', 36, (0.65, 0.42, 0.02), True, 'c')
            packet(c, x, y, s, col, sealed=stop != 1 and stop != 0)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E6_topic1_layers.gif', fps, 96, hold_last=14)

# FIGURE E6_topic3_seal.gif | slide "A seal that needs a secret key"
if do('seal'):
    H, fps, fr = 800, 12, []
    A_, B_ = J['seal']['right'], J['seal']['one digit changed']
    four = lambda s: '  '.join(s[i : i + 4] for i in range(0, 16, 4)) + ' …'
    for k in range(120):
        t = k / fps
        c = Cv(W, H)
        second = t > 5.0
        now = B_ if second else A_
        u = (t - 5.0) if second else t
        card(c, 0, 0, W, 190, 'The message', '', INK, sz=40)
        x = 60
        parts = [('tablet-1', 0), ('418', 0), ('speed', 0), ('0.', 0), ('6' if second else '4', 1), ('50', 0)]
        for s, hot in parts:
            if hot and second:
                x += 12
                c.rrect(x - 7, 92, 50, 72, 10, fill=RED)
            n = c.text(x, 150, s, 66, WHITE if hot and second else INK, True)
            x += n + (0 if s in ('0.', '4') else 12 if s == '6' else 44)
        if second:
            c.text(x + 10, 150, 'one digit changed', 40, RED, True)
        c.rrect(330, 300, 580, 150, 24, fill=THINK)
        c.text(620, 392, 'mix with the key', 52, WHITE, True, 'c')
        key(c, 150, 375, 200, AMB)
        c.text(150, 450, 'secret', 38, GRY, al='c')
        c.arrow(262, 375, 320, 375, AMB, 9, 28)
        a = ease((u - 0.4) / 0.8)
        c.arrow(620, 200, 620, 200 + 90 * a + 1, GRY, 10, 30) if a > 0.05 else None
        a = ease((u - 1.4) / 0.8)
        c.arrow(620, 460, 620, 460 + 80 * a + 1, GRY, 10, 30) if a > 0.05 else None
        for yy, q, show, lab in ((560, A_, second or u > 2.2, 'the seal'), (690, B_, second and u > 2.2, 'the new seal')):
            if show:
                c.rrect(0, yy, W, 112, 18, fill=LT if q is A_ else PINK)
                seal(c, 80, yy + 56, 42, THINK)
                c.text(150, yy + 72, four(q['hmac']), 58, INK, True)
                c.text(W - 30, yy + 70, lab, 40, GRY, al='r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E6_topic3_seal.gif', fps, 96, hold_last=22)

# FIGURE E6_topic4_update.gif | slide "The way of a signed update"
if do('update'):
    H, fps, fr = 800, 14, []
    for k in range(154):
        t = k / fps
        c = Cv(W, H)
        c.rrect(420, 0, W - 420, H, 24, fill=LT)
        c.text(450, 60, 'Inside the robot', 42, INK, True)
        run_b = 6.6 < t < 8.8
        for y, n, v, on in ((420, 'Place A', 'version 6', not run_b), (610, 'Place B', 'version 7' if t > 4.6 else 'empty', run_b)):
            c.rrect(700, y, 510, 160, 18, fill=WHITE, stroke=GRN if on else LINE, lw=8 if on else 4)
            c.text(730, y + 66, n, 42, INK, True)
            c.text(730, y + 120, v, 40, GRY)
            if on:
                c.text(1180, y + 95, 'running', 40, GRN, True, 'r')
        # the gate that checks the seal
        c.rrect(700, 130, 510, 190, 18, fill=THINK)
        c.text(955, 205, 'Is the seal ours?', 46, WHITE, True, 'c')
        key(c, 910, 262, 150, WHITE)
        if t > 3.2:
            tick(c, 1040, 262, 32)

        def parcel(x, y, s=1.0, a=1):
            c.rrect(x - 110 * s, y - 80 * s, 220 * s, 160 * s, 12, fill=(0.80, 0.62, 0.42), a=a)
            c.text(x, y - 18 * s, 'version 7', 42 * s, WHITE, True, 'c', a)
            seal(c, x + 70 * s, y + 42 * s, 38 * s, THINK, a)

        if t < 4.6:
            a1, a2, a3 = ease(t / 1.6), ease((t - 1.8) / 0.8), ease((t - 3.8) / 0.8)
            x = lerp(130, 555, max(0, a1 * 0.45 + a2 * 0.55))
            y = 225
            if a3 > 0:
                x, y = lerp(555, 600, a3), lerp(225, 690, a3)
            parcel(x, y, lerp(1, 0.75, a3))
        steps = [(0.0, 1.8, 'It arrives', INK), (1.8, 3.7, 'Check first', THINK), (3.7, 5.2, 'Then install it', INK), (5.2, 6.6, 'Restart', INK), (6.6, 7.9, 'Test', AMB), (7.9, 8.8, 'A test fails', RED), (8.8, 99, 'Way back', GRN)]
        for a, b, s, col in steps:
            if a <= t < b:
                c.text(20, 470, s, 58, (0.65, 0.42, 0.02) if col is AMB else col, True)
        if t >= 8.8:
            wrap(c, 20, 530, 'Place A was never touched.', 40, 360, GRY)
        if 7.9 < t < 8.8:
            cross(c, 1165, 645, 30)
        if t >= 8.8:
            c.arrow(660, 690, 660, 505, GRN, 14, 44)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E6_topic4_update.gif', fps, 96, hold_last=12)

# FIGURE E6_exercise_two_runs.gif | slide "The same day, twice" | data: E6_webots_traces.py
if do('runs'):
    sys.path.insert(0, ROOT + '/webots_exercises/E6_who_said_drive/controllers/tea_cart')
    from track import PATH, THINGS

    D = json.load(open(ROOT + '/E6/E6_webots_traces.json'))
    S = 97.0
    H, fps, step, fr = 590, 12, 0.6, []
    WR = ('next ward', 'copy', 'old', 'damaged')
    runs = [('No protection', D['1 as delivered | day 1'], RED), ('All six protections', D['5 checks and lowest layer | day 1'], GRN)]
    for q in runs:
        # colour of the way: was the last accepted command a wrong one (another sender, old, damaged)?
        d = q[1]
        acc = [(t, o in WR) for t, o, r in d['lines'] if not r]
        i, bad, d['bad'] = 0, False, []
        for p in d['track']:
            while i < len(acc) and acc[i][0] <= p[0]:
                bad = acc[i][1]
                i += 1
            d['bad'].append(bad)
    XY = lambda x, y, ox: (ox + 12 + (x + 1.05) * S, H - 14 - (y + 0.95) * S)
    for k in range(int(75 / step) + 1):
        t = k * step
        c = Cv(W, H)
        for j, (name, d, col) in enumerate(runs):
            ox = j * 630
            c.rrect(ox, 0, 610, H, 18, fill=LT)
            c.text(ox + 24, 56, name, 44, col, True)
            for x, y, r, kind in THINGS:
                c.circ(*XY(x, y, ox), r * S, fill=AMB if kind == 'person' else (0.78, 0.82, 0.86))
                if kind == 'person':
                    c.circ(*XY(x, y, ox), r * S * 0.45, fill=(0.80, 0.52, 0.10))
            c.line([XY(x, y, ox) for x, y in PATH[::6]], (0.62, 0.83, 0.68), 5)
            tr = [(p, b) for p, b in zip(d['track'], d['bad']) if p[0] <= t + 0.06]
            seg, cur = [], None
            for p, b in tr:
                if b != cur and seg:
                    c.line(seg, RED if cur else INK, 9 if cur else 5)
                    seg = seg[-1:]
                cur = b
                seg.append(XY(p[1], p[2], ox))
            if len(seg) > 1:
                c.line(seg, RED if cur else INK, 9 if cur else 5)
            p = tr[-1][0]
            c.bot(*XY(p[1], p[2], ox), -p[3], 0.13 * S, body=SENSE, eye=WHITE)
            done = t >= min(75, d['track'][-1][0])          # the track goes on for a moment, until the cart stands
            txt = ('tea is cold' if d['track'][-1][0] > 74 else f'arrived, {d["track"][-1][0]:.0f} s') if done else f'{t:.0f} s'
            c.text(ox + 586, 56, txt, 40, col if done else GRY, done, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E6_exercise_two_runs.gif', fps, 64, hold_last=16)
