import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from D2_shared_drawing_helpers import *

W, H = 1240, 640
Q5 = QQ[-1]

# FIGURE D2_part1_opening_weak.gif
#        D2, part 1 "The arm that is too weak" | Opening
#        only this one: python3 D2/D2_part1_animations_rl_basics.py weak
if do('weak'):
    N = 100
    L = life(Q5, 200, sub=10)
    fr = []
    # left: push up with full force
    a, w = -PI / 2, 0.0
    LL = []
    for t in range(N):
        LL.append((a, w, 2.0))
        for _ in range(10):
            w += (2.0 - 3.5316 * math.cos(a) - 0.1 * w) / 0.12804 * 0.005
            a += w * 0.005
    for k in range(N):
        c = Cv(W, H)
        panel(c, 0, 610, H, 'Full force upwards', '2 Nm in one direction, all the time')
        panel(c, 630, 610, H, 'What the arm has learned', 'first away, then up')
        hold = math.asin(2 / (1.2 * 9.81 * 0.30)) - PI / 2  # here 2 Nm and gravity balance
        c.line([(305, 330), (305 + 258 * math.cos(hold), 330 - 258 * math.sin(hold))], GRY, 3, 1, [9, 9])
        c.text(330 + 258 * math.cos(hold), 330 - 258 * math.sin(hold) + 8, f'{math.degrees(hold) + 90:.0f}°', 34, GRY, True)
        c.text(586, 160, 'dashed: here gravity', 28, GRY, False, 'r')
        c.text(586, 194, 'needs exactly 2 Nm', 28, GRY, False, 'r')
        arm(c, (305, 330), 175, LL[k][0], SENSE, 2.0)
        arm(c, (935, 330), 175, L[k][0], ACT, L[k][2])
        c.text(24, H - 30, f'{k*.05:.1f} s', 36, INK, True)
        c.text(586, H - 30, f'{math.degrees(LL[k][0])+90:.0f}° from the bottom', 34, SENSE, True, 'r')
        up = math.sin(L[k][0]) > 0.87
        c.text(1216, H - 30, 'it stands' if up else f'{abs(math.degrees(L[k][0])+90):.0f}° from the bottom', 34, GRN if up else ACT, True, 'r')
        fr.append(c.arr())
    write_gif(fr[:80], GIF + 'D2_part1_opening_weak.gif', 14, 48, dither='none', hold_last=8)

# FIGURE D2_part1_topic1_loop.gif
#        D2, part 1 "Three words: state, action, reward" | topic D2.1 Learning by trying
#        only this one: python3 D2/D2_part1_animations_rl_basics.py loop
if do('loop'):
    L = life(Q5, 60)
    fr = []
    for k in range(0, 46):
        a, w, u = L[k]
        a2, w2, _ = L[k + 1]
        r = (math.sin(a2) - 1) / 2
        c = Cv(W, H)
        panel(c, 0, 470, H, 'The world', 'one step is 50 ms')
        arm(c, (235, 300), 165, a, ACT, u)
        c.text(24, H - 28, f'step {k}', 34, INK, True)
        for i, (t, v, col, x) in enumerate(
            (
                ('state', f'{(math.degrees(a)+90+180)%360-180:.0f}°, {w:+.1f} rad/s'.replace('-', '−'), SENSE, 'Where am I, and how fast?'),
                ('action', f'{u:+.0f} Nm'.replace('-', '−') if u else '0 Nm', ACT, 'What do I do?'),
                ('reward', f'{r + 0.0 if abs(r) >= 0.005 else 0:.2f}'.replace('-', '−'), (0.72, 0.47, 0.05), 'How good was that?'),
            )
        ):
            y = 40 + i * 200
            c.rrect(560, y, 660, 172, 18, fill=LT)
            c.rrect(560, y, 16, 172, 6, fill=col)
            c.text(606, y + 48, t, 32, col, True)
            c.text(1196, y + 48, x, 28, GRY, False, 'r')
            c.text(606, y + 128, v, 66, INK, True)
        for x0, y0, x1, y1 in ((478, 126, 548, 126), (548, 326, 478, 326), (478, 526, 548, 526)):
            c.arrow(x0, y0, x1, y1, GRY, 8, 26)
        fr += [c.arr()]
    write_gif([fr[28]] * 10 + fr, GIF + 'D2_part1_topic1_loop.gif', 5, 48, dither='none')

# FIGURE D2_part1_topic1_state.png
#        D2, part 1 "What must be in the state?" | topic D2.1 Learning by trying
#        only this one: python3 D2/D2_part1_animations_rl_basics.py state
if do('state'):
    c = Cv(W, 620)
    a = math.radians(-125)
    for x, t, s, wv, u in ((0, 'Swings away', 'speed −4 rad/s', -4, -2.0), (630, 'Swings back', 'speed +4 rad/s', 4, 2.0)):
        panel(c, x, 610, 620, t, s)
        arm(c, (x + 305, 270), 190, a, ACT, None)
        r = 205
        sg = 1 if wv > 0 else -1
        a0 = a
        arc(c, (x + 305, 270), r, a0 + sg * 0.16, a0 + sg * 0.62, SENSE, 11)
        e = (x + 305 + r * math.cos(a0 + sg * 0.62), 270 - r * math.sin(a0 + sg * 0.62))
        t_ = (-math.sin(a0 + sg * 0.62) * sg, -math.cos(a0 + sg * 0.62) * sg)
        q = 24
        poly(
            c, [(e[0] + t_[0] * q, e[1] + t_[1] * q), (e[0] + t_[1] * q * 0.7, e[1] - t_[0] * q * 0.7), (e[0] - t_[1] * q * 0.7, e[1] + t_[0] * q * 0.7)], SENSE
        )
        c.text(x + 24, 590, 'best push: ' + ('to the left' if u < 0 else 'to the right'), 36, THINK, True)
    cv2.imwrite(AS + 'D2_part1_topic1_state.png', c.arr()[..., ::-1])

# FIGURE D2_part1_topic1_dials.png
#        D2, part 1 "The reward says what you want, not how" | topic D2.1 Learning by trying
#        only this one: python3 D2/D2_part1_animations_rl_basics.py dials
if do('dials'):
    c = Cv(W, 560)
    n = 180
    for j, (t, s, f) in enumerate(
        (
            ('height', 'every centimetre counts', lambda a: (math.sin(a) - 1) / 2),
            ('top', 'only the last 20 degrees', lambda a: 0.0 if math.sin(a) > 0.94 else -1.0),
            ('speed', 'fast is good', None),
        )
    ):
        x = j * 420
        panel(c, x, 400, 560, '“' + t + '”', s)
        o = (x + 200, 330)
        for i in range(n):
            a0 = 2 * PI * i / n
            v = f(a0 + PI / n) if f else -0.45
            col = tuple(heat((v + 1))) if f else (0.80, 0.84, 0.87)
            k = c.c
            k.set_dash([])
            k.new_sub_path()
            k.arc(o[0], o[1], 140, -a0 - 2 * PI / n - 0.01, -a0)
            c.col(col)
            k.set_line_cap(0)
            k.set_line_width(44)
            k.stroke()
            k.set_line_cap(1)
        arm(c, o, 100, -PI / 2 if j < 1 else PI / 2 if j == 1 else -0.6, ACT, None, 1, False)
        if j < 2:
            c.text(o[0], o[1] - 172, '0', 34, INK, True, 'c')
            c.text(o[0], o[1] + 204, '−1', 34, INK, True, 'c')
        else:
            c.text(o[0], o[1] + 204, 'the place does not matter', 28, INK, True, 'c')
    cv2.imwrite(AS + 'D2_part1_topic1_dials.png', c.arr()[..., ::-1])

# FIGURE D2_part1_topic1_value.gif
#        D2, part 1 "A table with 2,700 numbers" | topic D2.1 Learning by trying
#        only this one: python3 D2/D2_part1_animations_rl_basics.py value
if do('value'):
    px = 20
    fr = []
    ks = list(range(0, 41, 1)) + list(range(42, 101, 2))
    for k in ks:
        q = QQ[k]
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        im = vmap(q, px)
        arr = c.arr()
        paste(arr, im, 60, 70)
        c = from_arr(arr)
        for i, j in zip(*np.nonzero(((np.abs(q) > 0).any(1) & (q.max(1) == 0)).reshape(36, 25))):
            # the arm was here, but an action is still untried: the zero is the start value and no experience
            c.rrect(60 + i * px, 70 + (24 - j) * px, px, px, 0, fill=WHITE)
            c.circ(60 + (i + 0.5) * px, 70 + (24.5 - j) * px, 3.2, fill=GRY)
        c.text(60, 48, 'How many points will follow?', 34, INK, True)
        c.text(420, 612, 'hanging            leaning            standing            leaning            hanging', 27, GRY, False, 'c')
        c.c.save()
        c.c.translate(40, 320)
        c.c.rotate(-PI / 2)
        c.text(0, 0, 'speed', 28, GRY, False, 'c')
        c.c.restore()
        c.text(820, 48, f'{int(QN[k]):,} rounds', 38, ACT, True)
        c.text(1216, 48, f'{int(QN[k])*6//60} minutes', 30, GRY, False, 'r')
        c.rrect(820, 76, 396, 96, 14, fill=WHITE)
        c.text(842, 116, 'tried so far', 28, GRY)
        c.text(842, 154, f'{int((np.abs(q)>0).sum()):,} of 2,700 numbers', 32, INK, True)
        # exam curve
        c.rrect(820, 192, 396, 240, 14, fill=WHITE)
        c.text(842, 232, 'time at the top in the exam', 28, GRY)
        m = int(QN[k] // 20) + 1
        p = [(842 + 352 * i / 50, 412 - 165 * CUR[i]) for i in range(m)]
        c.line([(842, 412), (1194, 412)], LINE, 3)
        c.line(p if len(p) > 1 else [p[0], p[0]], GRN, 6)
        c.circ(*p[-1], 9, fill=GRN)
        for i in range(200):
            c.line([(830 + i * 1.86, 456), (830 + i * 1.86, 480)], tuple(heat(i / 199)), 3)
        c.text(824, 516, '−20 points', 29, INK)
        c.text(1206, 516, '0 points', 29, INK, False, 'r')
        c.text(824, 566, 'light grey: never visited', 28, GRY)
        c.rrect(824, 584, 24, 24, 0, fill=WHITE)
        c.circ(836, 596, 3.6, fill=GRY)
        c.text(858, 605, 'an action still untried', 28, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part1_topic1_value.gif', 7, 128, dither='none', hold_last=10)

# FIGURE D2_part1_topic1_ages.gif
#        D2, part 1 "Four ages of the same arm" | topic D2.1 Learning by trying
#        only this one: python3 D2/D2_part1_animations_rl_basics.py ages
if do('ages'):
    N = 120
    idx = [0, 10, 30, 100]
    fr = []
    LS = [life(QQ[i], 200) for i in idx]
    for k in range(N):
        c = Cv(W, 520)
        for j, i in enumerate(idx):
            x = j * 313
            panel(c, x, 301, 520, f'{int(QN[i]):,} rounds', ['no practice', '10 minutes', '30 minutes', '100 minutes'][j])
            a, w, u = LS[j][k]
            arm(c, (x + 150, 265), 118, a, ACT, u)
            s = (np.sin(LS[j][: k + 1, 0]) > 0.87).sum() * 0.05
            c.text(x + 24, 492, f'at the top: {s:.1f} s', 31, GRN if s > 0.5 else GRY, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part1_topic1_ages.gif', 16, 48, dither='none', hold_last=16)

# FIGURE D2_part1_topic1_policy.gif
#        D2, part 1 "What has it learned?" | topic D2.1 Learning by trying
#        only this one: python3 D2/D2_part1_animations_rl_basics.py policy
if do('policy'):
    L = life(Q5, 80)
    px = 20
    im = pmap(Q5, px)
    fr = []
    for k in range(60):
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        arr = c.arr()
        paste(arr, im, 60, 70)
        c = from_arr(arr)
        c.text(60, 48, 'What to do in every situation', 34, INK, True)
        c.text(420, 612, 'hanging            leaning            standing            leaning            hanging', 27, GRY, False, 'c')
        c.c.save()
        c.c.translate(40, 320)
        c.c.rotate(-PI / 2)
        c.text(0, 0, 'speed', 28, GRY, False, 'c')
        c.c.restore()
        P = [mpos(a, w, px) for a, w, _ in L[: k + 1]]
        for p, q in zip(P[:-1], P[1:]):
            if abs(p[0] - q[0]) < 300:
                c.line([(60 + p[0], 70 + p[1]), (60 + q[0], 70 + q[1])], INK, 6)
                c.line([(60 + p[0], 70 + p[1]), (60 + q[0], 70 + q[1])], AMB, 3)
        c.circ(60 + P[-1][0], 70 + P[-1][1], 13, fill=AMB, stroke=INK, w=4)
        arm(c, (1018, 210), 140, L[k][0], ACT, L[k][2])
        for i, (col, t) in enumerate((((0.36, 0.32, 0.72), 'turn clockwise'), ((0.80, 0.84, 0.87), 'let go'), ((0.89, 0.34, 0.18), 'turn the other way'))):
            c.rrect(830, 452 + i * 50, 34, 34, 6, fill=col)
            c.text(880, 479 + i * 50, t, 30, INK)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part1_topic1_policy.gif', 10, 64, dither='none', hold_last=16)
