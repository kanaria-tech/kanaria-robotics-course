"""Pictures and animations of A2 part 2 with the arm of the exercise (one joint, 1.2 kg, 12 Nm), and a few small drawings.
Every curve and every bar is computed with A2/A2_part2_arm.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from scene3d import *
from A2_part2_arm import run, facts, WEIGHT, MASS, C as LEVER
from PIL import Image

which = sys.argv[1:]
do = lambda n: not which or n in which
pi, s_, c_, rad = math.pi, math.sin, math.cos, math.radians
W = 1240
mi = lambda s: str(s).replace('-', '−')
nm = lambda v, n=1: mi(f'{round(v, n) + 0.0:.{n}f}')
GRID = LINE


def panel(c, x, y, w, h, t1='', t2='', col=INK):
    c.rrect(x + 1, y + 1, w - 2, h - 2, 18, fill=LT)
    if t1:
        c.text(x + 24, y + 46, t1, 35, col, True)
    if t2:
        c.text(x + 24, y + 84, t2, 30, GRY)


def dash_line(c, x1, x2, y, col=GRN, w=4):
    c.line([(x1, y), (x2, y)], col, w, 0.9, [4, 10])


def arm(c, o, L, degrees, extra=0.0, al=1.0, col=ACT, tail=None):
    """the arm of the exercise; extra: additional load in kg (drawn as a darker block below the weight)"""
    a = rad(degrees)
    e = (o[0] + L * c_(a), o[1] - L * s_(a))
    c.line([o, e], col, L * 0.10, al)
    k = c.c
    k.save()
    k.translate(*e)
    k.rotate(-a)
    b = L * 0.24 * (1 + 0.9 * extra)
    c.rrect(-b * 0.5, -b * 0.5, b, b, b * 0.12, fill=AMB, a=al)
    k.restore()
    c.circ(*o, L * 0.085, fill=INK, a=al)
    c.circ(*o, L * 0.03, fill=WHITE, a=al)
    return e


def curve(c, x, y, w, h, o, k, T, lo, hi, col=ACT, t0=0.0, mark=(0,)):
    Y = lambda v: y + h * (hi - max(lo, min(hi, v))) / (hi - lo)
    X = lambda t: x + w * (t - t0) / T
    for m in mark:
        dash_line(c, x, x + w, Y(m), w=3.5)
    c.line([(x, y), (x, y + h), (x + w, y + h)], LINE, 3)
    if k > 6:
        out = np.where(o.q[: k + 1] > hi)[0]
        end = int(out[0]) if len(out) else k  # the curve leaves the picture: stop there and say so
        c.line([(X(o.t[i]), Y(o.q[i])) for i in list(range(round(t0 / 0.002), end, 5)) + [end]], col, 5)
        if len(out):
            c.arrow(X(o.t[end]), Y(hi) + 14, X(o.t[end]), Y(hi) - 34, col, 5, 22)
            c.text(X(o.t[end]) + 22, Y(hi) + 26, 'off the scale', 30, col)
    return X, Y


def spring(c, x, y1, y2, col=ACT, w=5, r=15, n=6):
    """a coil spring drawn as a zigzag from (x, y1) to (x, y2)"""
    d = y2 - y1
    p = [(x, y1), (x, y1 + d * 0.12)]
    for i in range(2 * n):
        p.append((x + (r if i % 2 else -r), y1 + d * (0.12 + 0.76 * (i + 0.5) / (2 * n))))
    p += [(x, y1 + d * 0.88), (x, y2)]
    c.line(p, col, w)


def damper(c, x, top, y, col=THINK, w=5, hub=150, rod=190):
    """a shock absorber: the cylinder hangs at the height top, the piston rod ends at the height y of the arm"""
    c.line([(x - 26, top), (x + 26, top)], INK, w + 2)
    c.line([(x, top), (x, top + 14)], col, w)
    c.line([(x - 18, top + 14 + hub), (x - 18, top + 14), (x + 18, top + 14), (x + 18, top + 14 + hub)], col, w)
    p = y - rod
    c.line([(x - 13, p), (x + 13, p)], col, w + 4)
    c.line([(x, p), (x, y)], col, w)


def bars(c, x, y, w, h, items, top=12.0, title='Who pushes? Torque in Nm', limit=True):
    """items: (letter, value, colour, explanation). Up = lifts the arm, down = pulls it down"""
    zero = y + h / 2
    per = (h / 2 - 34) / top
    c.text(x, y - 16, title, 30, GRY)
    n = len(items)
    step = w / n
    for v in (-10, 10):
        c.line([(x + 40, zero - v * per), (x + w, zero - v * per)], LINE, 2)
        c.text(x + 32, zero - v * per + 10, mi(v), 30, GRY, False, 'r')
    for i, (name, v, col, sub) in enumerate(items):
        cx = x + 40 + (i + 0.5) * (w - 40) / n
        b = min(92, step * 0.55)
        vv = max(-top, min(top, v))
        if abs(vv) * per > 1:
            c.rrect(cx - b / 2, zero - max(vv, 0) * per, b, abs(vv) * per, min(8, abs(vv) * per / 2), fill=col)
        up = v >= 0 or abs(vv) * per < 2
        c.text(cx, zero - max(vv, 0) * per - 12 if up else zero - vv * per + 32, nm(v), 32, col if col != AMB else INK, True, 'c')
        c.text(cx, zero + 38 if up else zero - 16, name, 34, INK, True, 'c')
    c.line([(x + 40, zero), (x + w, zero)], INK, 4)


def scene(o, k, letters, words, T, lo=-40, hi=20, slow='', t0=0.0, end=None):
    """left: the arm; right: the bars of the torques and the angle over time"""
    H = 700
    c = Cv(W, H)
    panel(c, 0, 0, 590, H)
    panel(c, 610, 0, 630, H)
    q = o.q[k]
    org, L = (102, 330), 330
    dash_line(c, org[0], 560, org[1])
    c.text(320, org[1] - 50, 'target 0°', 30, GRN, True, 'c')
    e = (org[0] + L * c_(rad(q)), org[1] - L * s_(rad(q)))
    c.line([e, (e[0] + (112 if 'D' in letters else 68), e[1])], GRY, 9)
    if abs(e[1] - org[1]) > 8:
        spring(c, e[0] + 66, org[1], e[1], ACT)
    if 'D' in letters:
        damper(c, e[0] + 110, 140, e[1])
    arm(c, org, L, q)
    c.text(24, 46, words[0], 35, INK, True)
    c.text(24, 84, words[1], 30, GRY)
    if slow:
        c.text(566, 676, slow, 30, GRY, False, 'r')
    c.text(24, 676, f'angle {nm(q, 0)}°', 36, ACT, True)
    val = dict(P=(o.p[k], ACT), I=(o.i[k], SENSE), D=(o.d[k], THINK), weight=(o.weight[k], GRY))
    bars(c, 636, 50, 580, 380, [(n, val[n][0], val[n][1], '') for n in letters])
    c.text(636, 478, 'Angle over time', 30, GRY)
    curve(c, 650, 496, 560, 160, o, k, T, lo, hi, t0=t0)
    c.text(1210, 690, end or f'{T:g} s', 30, GRY, False, 'r')
    return c


# FIGURE A2_part2_topic5_p_bars.gif
#        A2, part 2, slide 31 "P: a spring between the arm and the target" and slide 32 "Why P stops below the line" | topic A2.5 Feedback and PID
#        only this one: python3 A2/A2_part2_animations_arm.py pbars
if do('pbars'):
    o = run(kp=20, start=-30, T=30.0)
    fr, slow, T = [], 4, 1.7
    k1 = round(T / 0.002)
    for f in range(int(T * slow * 20) + 1):
        k = min(round(f / 20 / slow / 0.002), k1)
        q = o.q[k]
        words = ('P pulls like a spring', 'far below the line: strong pull') if q < -12 else ('P pulls like a spring', 'near the line: weak pull') if q < 0 else ('P pulls like a spring', 'above the line: it pulls down')
        fr.append(scene(o, k, ['P', 'weight'], words, T, slow='4 times slower').arr())
    rest = scene(o, len(o.t) - 1, ['P', 'weight'], ('30 seconds later: at rest', 'P equals the weight, 10° too low'), T, t0=30 - T, end='30 s')
    fr += [rest.arr()] * 60
    write_gif(fr, GIF + 'A2_part2_topic5_p_bars.gif', 20, 110, dither='none', hold_last=10)
    print('rest', o.q[-1], o.p[-1], o.weight[-1], 'top', o.q[:k1].max())

# FIGURE A2_part2_topic5_d_bars.gif
#        A2, part 2, slide 34 "D: a brake that grows with the speed" | topic A2.5 Feedback and PID
#        only this one: python3 A2/A2_part2_animations_arm.py dbars
if do('dbars'):
    o = run(kp=20, kd=3, start=-30, T=6.0)
    fr, slow, T = [], 8, 0.8
    for f in range(int(T * slow * 20) + 1):
        k = min(round(f / 20 / slow / 0.002), round(T / 0.002))
        v = o.d[k]
        words = ('D brakes like a shock absorber', 'moving fast: it pushes back hard' if v < -1.5 else 'slow: hardly any brake' if v < -0.12 else 'standing still: D is zero')
        fr.append(scene(o, k, ['P', 'D', 'weight'], words, T, slow='8 times slower').arr())
    write_gif(fr, GIF + 'A2_part2_topic5_d_bars.gif', 20, 110, dither='none', hold_last=44, hold_first=6)
    print('largest brake', o.d.min(), 'at', o.t[o.d.argmin()], 'top', o.q.max(), 'end', o.q[-1], o.p[-1], o.d[-1])

# FIGURE A2_part2_topic5_i_bars.gif
#        A2, part 2, slide 37 "I: a memory that keeps pushing" | topic A2.5 Feedback and PID
#        only this one: python3 A2/A2_part2_animations_arm.py ibars
if do('ibars'):
    t_on = 1.0
    o = run(kp=20, ki=20, kd=3, start=-9.96, T=6.0, ki_from=t_on)
    fr, T = [], 5.0
    for f in range(int(T * 20) + 1):
        k = round(f / 20 / 0.002)
        t = o.t[k]
        words = ('I is still switched off', 'P carries the weight, 10° too low') if t < t_on else ('I adds up the error', 'it grows, and P can let go' if o.q[k] < -0.7 else 'I carries the weight, no error left')
        c = scene(o, k, ['P', 'I', 'D', 'weight'], words, T, lo=-15, hi=5, slow='real time')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part2_topic5_i_bars.gif', 20, 110, dither='none', hold_last=44)
    print('I at the end', o.i[2500], 'angle', o.q[2500])


def threes(name, runs, labels, T, hold, slow=1.0, lo=-100, hi=60, last=None, extra=(0, 0, 0), wrap=False, foot=None):
    H = 690
    fr = []
    for f in range(int(T * slow * 20) + 1):
        k = min(round(f / 20 / slow / 0.002), len(runs[0].t) - 1)
        c = Cv(W, H)
        for i, (o, (t1, t2, col)) in enumerate(zip(runs, labels)):
            x = i * 420
            panel(c, x, 0, 400, H, t1, t2, col)
            org = (x + (200 if wrap else 110), 280 if wrap else 262)
            dash_line(c, x + 28, x + 372, org[1])
            arm(c, org, 150 if wrap else 190, o.q[k], extra[i])
            curve(c, x + 28, 476, 344, 140, o, k, T, lo, hi)
            txt, cc = foot(i, o, k)
            c.text(x + 28, 662, txt, 33, cc, True)
        fr.append(c.arr())
    write_gif(fr, GIF + name, 20, 96, dither='none', hold_first=6, hold_last=hold)


# FIGURE A2_part2_topic5_open_loop.gif
#        A2, part 2, slide 29 "Open loop: send the torque and hope" | topic A2.5 Feedback and PID
#        only this one: python3 A2/A2_part2_animations_arm.py loops
# FIGURE A2_part2_topic5_closed_loop.gif
#        A2, part 2, slide 30 "Closed loop: measure, compare, correct" | topic A2.5 Feedback and PID
#        only this one: python3 A2/A2_part2_animations_arm.py loops
if do('loops'):
    ex = (0.0, 0.1, -0.1)
    lab = [('As planned', 'the load of the model', INK), ('100 g heavier', 'one bar of chocolate more', INK), ('100 g lighter', 'one bar of chocolate less', INK)]
    T = 3.0
    on = lambda m: (lambda t: m)
    R = [run(constant=WEIGHT, start=0, extra=on(m), T=T) for m in ex]
    print('open', [[round(float(o.q[round(x / 0.002)])) for x in (0.5, 1, 1.5, 2, 3)] for o in R])
    threes('A2_part2_topic5_open_loop.gif', R, lab, T, 40, 1.6, -100, 180, extra=(0, 0.35, -0.35), wrap=True,
           foot=lambda i, o, k: ('turns over and over', ACT) if o.q[k] > 180 else (f'angle {nm(o.q[k], 0)}°', GRN if abs(o.q[k]) < 2 else ACT))
    R = [run(kp=20, ki=40, kd=3, base=WEIGHT, start=0, extra=on(m), T=T) for m in ex]
    print('closed', [facts(o) | dict(low=round(o.q.min(), 1)) for o in R])
    threes('A2_part2_topic5_closed_loop.gif', R, lab, T, 40, 1.6, -100, 180, extra=(0, 0.35, -0.35), wrap=True,
           foot=lambda i, o, k: (f'angle {nm(o.q[k], 0)}°', GRN if abs(o.q[k]) < 2 else ACT))

# FIGURE A2_part2_topic5_compare.gif
#        A2, part 2, slide 40 "P, PD and PID on the same arm" | topic A2.5 Feedback and PID
#        only this one: python3 A2/A2_part2_animations_arm.py compare
if do('compare'):
    T = 3.5
    R = [run(kp=20, T=T), run(kp=20, kd=3, T=T), run(kp=20, kd=3, ki=40, T=T)]
    print('compare', [facts(o) for o in R])
    threes('A2_part2_topic5_compare.gif', R, [('P', 'spring', ACT), ('P and D', 'spring and brake', THINK), ('P, I and D', 'spring, memory, brake', SENSE)], T, 44, 1.5, -95, 55,
           foot=lambda i, o, k: ((['still swinging', 'calm, but 10° too low', 'calm, and on the line'][i], [ACT, ACT, GRN][i]) if o.t[k] > T - 0.06 else (f'angle {nm(o.q[k], 0)}°', INK)))

# FIGURE A2_part2_topic5_windup.gif
#        A2, part 2, slide 41 "Windup: the memory fills while the arm is held" | topic A2.5 Feedback and PID
#        only this one: python3 A2/A2_part2_animations_arm.py windup
if do('windup'):
    H, T, slow = 690, 3.2, 2.0
    R = [run(kd=3, ki=40, clamp=cl, held_until=1.0, T=T) for cl in (False, True)]
    lab = [('Keeps adding up', 'the sum grows although nothing moves', ACT), ('Stops at the motor limit', 'the sum waits as well', SENSE)]
    print('windup', [(facts(o), o.i.max().round(1)) for o in R])
    fr = []
    for f in range(int(T * slow * 20) + 1):
        k = min(round(f / 20 / slow / 0.002), len(R[0].t) - 1)
        t = R[0].t[k]
        c = Cv(W, H)
        for i, (o, (t1, t2, col)) in enumerate(zip(R, lab)):
            x = i * 630
            panel(c, x, 0, 610, H, t1, t2, col)
            org = (x + 240, 300)
            dash_line(c, x + 40, x + 455, org[1])
            e = arm(c, org, 170, o.q[k])
            if t < 1.0:  # the hand of a person
                c.rrect(e[0] - 74, e[1] - 34, 50, 68, 20, fill=INK)
                c.rrect(e[0] + 24, e[1] - 34, 50, 68, 20, fill=INK)
                c.text(e[0] - 92, e[1] + 12, 'held', 33, INK, True, 'r')
            # the memory as a gauge
            gx, gy, gh = x + 505, 130, 330
            c.rrect(gx, gy, 58, gh, 8, fill=WHITE, stroke=LINE, lw=3)
            v = max(0.0, min(75.0, o.i[k])) / 75
            if v > 0.003:
                c.rrect(gx + 3, gy + gh - 3 - v * (gh - 6), 52, v * (gh - 6), min(6, v * (gh - 6) / 2), fill=SENSE)
            c.text(gx + 29, gy + gh + 38, f'I: {nm(o.i[k], 0)} Nm', 31, SENSE, True, 'c')
            curve(c, x + 28, 516, 420, 120, o, k, T, -100, 180)
            c.text(x + 28, 672, f'angle {nm(o.q[k], 0)}°', 34, ACT if abs(o.q[k]) > 2 else GRN, True)
            c.text(x + 584, 672, f'{t:.1f} s', 34, GRY, False, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part2_topic5_windup.gif', 20, 96, dither='none', hold_last=36, hold_first=4)

# FIGURE A2_part2_topic4_lever.gif
#        A2, part 2, slide 8 "Weight times horizontal distance" | topic A2.4 Dynamics, the intuition
#        only this one: python3 A2/A2_part2_animations_arm.py lever
if do('lever'):
    H = 660
    fr = []
    N = 200
    seq = [-90 + 180 * (0.5 - 0.5 * c_(2 * pi * f / N)) for f in range(N)]
    for part in (range(0, N // 2), range(N // 2, N)):  # the posture of the text exactly: 60 degrees below the line
        k = min(part, key=lambda i: abs(seq[i] + 60))
        seq[k] = -60.0
    for f, a in enumerate(seq):
        c = Cv(W, H)
        panel(c, 0, 0, 640, H)
        panel(c, 660, 0, 580, H)
        o, L = (250, 322), 232
        ce = (o[0] + L * 0.714 * c_(rad(a)), o[1] - L * 0.714 * s_(rad(a)))  # centre of mass 0.30 m of 0.42 m
        c.line([(o[0], o[1] - 230), (o[0], o[1] + 304)], LINE, 3, 1, [10, 10])
        arm(c, o, L, a)
        yb = 626
        c.line([(ce[0], ce[1]), (ce[0], yb)], LINE, 3, 1, [6, 8])
        c.arrow(*ce, ce[0], ce[1] + 92, INK, 8, 26)
        c.circ(*ce, 11, fill=WHITE, stroke=INK, w=4)
        c.text(616, 46, 'weight 11.77 N', 32, INK, True, 'r')
        if ce[0] - o[0] > 6:
            c.line([(o[0], yb), (ce[0], yb)], AMB, 14)
        d = 0.30 * c_(rad(a))
        c.text(ce[0] + 18, yb + 14, f'{d:.3f} m', 34, INK, True)
        c.text(24, 46, f'Arm at {nm(a, 0)}°', 35, INK, True)
        # right: the product and a bar
        tau = 11.77 * round(d, 3)  # from the printed numbers, so that the reader can check it
        c.text(690, 46, 'Torque that holds the arm', 35, INK, True)
        c.text(690, 112, 'weight × horizontal distance', 32, GRY)
        c.text(690, 166, f'11.77 N × {d:.3f} m = {tau:.2f} Nm', 40, ACT, True)
        gx, gy, gw, gh = 770, 240, 420, 330
        Y = lambda v: gy + gh * (1 - v / 4)
        X = lambda v: gx + gw * (v + 90) / 180
        for v in (0, 1, 2, 3, 4):
            c.line([(gx, Y(v)), (gx + gw, Y(v))], LINE, 2)
            c.text(gx - 14, Y(v) + 10, f'{v} Nm' if v in (0, 4) else str(v), 30, GRY, False, 'r')
        for v, al in ((-90, 'c'), (0, 'c'), (90, 'c')):
            c.text(X(v), gy + gh + 40, mi(v) + '°', 30, GRY, False, al)
        c.line([(X(v), Y(WEIGHT * c_(rad(v)))) for v in range(-90, 91, 3)], ACT, 5, 0.45)
        c.circ(X(a), Y(tau), 13, fill=ACT)
        c.text(X(0), gy + gh + 78, 'angle of the arm', 30, GRY, False, 'c')
        fr.append(c.arr())
    m = seq.index(min(seq, key=abs))
    fr = fr[m:] + fr[:m]  # first frame: horizontal
    print('frame at -60 degrees:', (seq[m:] + seq[:m]).index(-60.0))
    write_gif(fr, GIF + 'A2_part2_topic4_lever.gif', 20, 110, dither='none', hold_first=20)

# FIGURE A2_part2_topic4_stickslip.gif
#        A2, part 2, slide 12 "Friction holds, then lets go" | topic A2.4 Dynamics, the intuition
#        only this one: python3 A2/A2_part2_animations_arm.py stick
if do('stick'):
    H, T, dt = 640, 10.0, 0.0005
    m_, ks, v0, Fs, Fk = 1.0, 40.0, 0.04, 0.5 * 9.81, 0.3 * 9.81
    x = v = 0.0
    out = []
    for k in range(int(T / dt) + 1):
        F = ks * (v0 * k * dt - x)
        if v == 0.0 and abs(F) <= Fs:
            pass
        else:
            v1 = v + dt * (F - Fk) / m_
            v = 0.0 if v1 <= 0 else v1
        x += dt * v
        out.append((k * dt, x, F, v))
    out = np.array(out)
    jumps = np.where((out[1:, 3] > 0) & (out[:-1, 3] == 0))[0]
    print('jumps at', out[jumps, 0].round(2), 'length', [round(float(out[min(len(out) - 1, j + 1200), 1] - out[j, 1]), 3) for j in jumps], 'spring force before', out[jumps, 2].round(2))
    fr = []
    PX = 1500
    for f in range(int(T * 20)):
        k = round(f / 20 / dt)
        t, x, F, v = out[k]
        c = Cv(W, H)
        panel(c, 0, 0, W, 300)
        panel(c, 0, 320, W, 320)
        y = 235
        c.line([(30, y), (W - 30, y)], INK, 5)
        bx = 60 + x * PX
        hx = 60 + 130 + (0.16 + v0 * t) * PX
        c.rrect(bx, y - 112, 130, 110, 10, fill=AMB if v == 0 else ACT)
        c.text(bx + 65, y - 44, '1 kg', 34, INK if v == 0 else WHITE, True, 'c')
        # spring (horizontal)
        n = 9
        x1, x2, yy = bx + 130, hx, y - 57
        d = x2 - x1
        c.line([(x1, yy), (x1 + 14, yy)] + [(x1 + 14 + (d - 28) * (i + 0.5) / (2 * n), yy + (16 if i % 2 else -16)) for i in range(2 * n)] + [(x2 - 14, yy), (x2, yy)], INK, 4)
        c.circ(hx + 12, yy, 15, fill=GRN)
        c.arrow(hx + 34, yy, hx + 104, yy, GRN, 7, 24)
        c.text(24, 46, 'The block sticks' if v == 0 else 'The block jumps', 35, INK if v == 0 else ACT, True)
        c.text(24, 84, f'spring pulls with {F:.1f} N', 30, GRY)
        c.text(W - 24, 46, 'green end: always the same slow speed', 30, GRN, True, 'r')
        gx, gy, gw, gh = 120, 366, 1080, 218
        Y = lambda q: gy + gh * (1 - q / 0.4)
        X = lambda q: gx + gw * q / T
        for q in (0, 0.2, 0.4):
            c.line([(gx, Y(q)), (gx + gw, Y(q))], LINE, 2)
            c.text(gx - 14, Y(q) + 10, f'{q * 100:.0f} cm', 30, GRY, False, 'r')
        c.line([(X(0), Y(0)), (X(t), Y(v0 * t))], GRN, 5)
        if k > 40:
            c.line([(X(out[j, 0]), Y(out[j, 1])) for j in list(range(0, k, 40)) + [k]], ACT, 6)
        c.text(gx + gw, 626, '10 s', 30, GRY, False, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part2_topic4_stickslip.gif', 20, 110, dither='none', hold_last=20)

# FIGURE A2_part2_topic10_path_trajectory.gif
#        A2, part 2, slide 20 "A path says where, a trajectory also says when" | topic A2.10 Trajectories
#        only this one: python3 A2/A2_part2_animations_arm.py path
if do('path'):
    H, T = 620, 4.0
    P = lambda u: (120 + 900 * u, 140 - 62 * s_(2 * pi * u * 0.95 + 0.3) + 40 * u)
    us = np.linspace(0, 1, 2001)
    pts = np.array([P(u) for u in us])
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    s /= s[-1]
    where = lambda share: P(np.interp(share, s, us))
    smooth = lambda r: 10 * r**3 - 15 * r**4 + 6 * r**5
    even = lambda r: r
    fr = []
    for f in range(int(T * 20) + 1):
        r = f / 20 / T
        c = Cv(W, H)
        for i, (g, name, sub, col) in enumerate(((even, 'Trajectory 1: even speed', 'dots at equal times, equal distances', THINK), (smooth, 'Trajectory 2: gentle start, gentle stop', 'close dots: slow, wide gaps: fast', SENSE))):
            y0 = i * 315
            panel(c, 0, y0, W, 300)
            c.text(24, y0 + 46, name, 35, col, True)
            c.text(W - 24, y0 + 46, sub, 30, GRY, False, 'r')
            sh = lambda p: (p[0] + 40, p[1] + y0 + 30)
            c.line([sh(q) for q in pts[::20]], LINE, 6)
            for j in range(17):
                if j / 16 <= r + 1e-9:
                    c.circ(*sh(where(g(j / 16))), 9, fill=AMB)
            c.circ(*sh(where(g(r))), 19, fill=col)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part2_topic10_path_trajectory.gif', 20, 96, dither='none', hold_last=40, hold_first=6)

# FIGURE A2_part2_topic4_three_steps.png
#        A2, part 2, slide 16 "Three steps with a pencil" | topic A2.4 Dynamics, the intuition
#        only this one: python3 A2/A2_part2_animations_arm.py steps
if do('steps'):
    c = Cv(1240, 560)
    panel(c, 0, 0, 1240, 560)
    o, L = (330, 60), 420
    q, w = rad(50), 0.0
    A_ = [q]
    for _ in range(3):
        w += 0.1 * -9.81 * s_(q)
        q += 0.1 * w
        A_.append(q)
    c.line([o, (o[0], o[1] + L + 20)], LINE, 3, 1, [10, 10])
    for i, a in enumerate(A_):
        e = (o[0] + L * s_(a), o[1] + L * c_(a))
        ty = 236 + 72 * i
        c.line([o, e], INK, 9, (0.30, 0.5, 0.72, 1)[i])
        c.line([e, (770, ty - 12)], LINE, 3)
        c.circ(*e, 17, fill=AMB)
        c.text(790, ty, str(i), 38, ACT, True)
        c.text(830, ty, ('start', 'after 0.1 s', 'after 0.2 s', 'after 0.3 s')[i], 36, INK)
        c.text(1190, ty, f'{math.degrees(a):.1f}°', 38, INK, True, 'r')
    c.circ(*o, 14, fill=INK)
    c.text(790, 90, 'A ball on a light rod of 1 m', 36, INK, True)
    c.text(790, 134, 'let go at 50°, no friction', 32, GRY)
    Image.fromarray(c.arr()).save(AS + 'A2_part2_topic4_three_steps.png')
    print('steps', [round(math.degrees(a), 1) for a in A_])

# FIGURE A2_part2_topic9_four_numbers.png
#        A2, part 2, slide 57 "One motor, four numbers" | topic A2.9 State space, LQR, MPC
#        only this one: python3 A2/A2_part2_animations_arm.py four
if do('four'):
    c = Cv(1240, 640)
    panel(c, 0, 0, 1240, 640)
    y = 470
    c.line([(60, y), (1180, y)], GRY, 8)
    c.line([(420, 150), (420, 560)], LINE, 4, 1, [10, 10])
    cx, th = 690, rad(14)
    c.rrect(cx - 95, y - 66, 190, 62, 12, fill=INK)
    for d in (-55, 55):
        c.circ(cx + d, y - 4, 17, fill=GRY)
    top = (cx + 330 * s_(th), y - 66 - 330 * c_(th))
    c.line([(cx, y - 66), (cx, y - 400)], LINE, 4, 1, [8, 9])
    c.line([(cx, y - 66), top], ACT, 17)
    c.circ(*top, 32, fill=AMB)
    c.circ(cx, y - 66, 13, fill=WHITE, stroke=INK, w=5)
    arc_r = 210
    k = c.c
    k.new_sub_path()
    k.arc(cx, y - 66, arc_r, -pi / 2, -pi / 2 + th)
    c.col(THINK)
    k.set_line_width(7)
    k.stroke()
    lab = lambda n, x, y_, t, col, al='l': (c.circ(x, y_ - 12, 25, fill=col), c.text(x, y_, n, 34, WHITE, True, 'c'), c.text(x + 38, y_, t, 36, INK, True))
    c.line([(420, 540), (cx, 540)], SENSE, 8)
    c.arrow(cx - 40, 540, cx, 540, SENSE, 8, 26)
    lab('1', 130, 602, 'where is the cart?', SENSE)
    c.arrow(cx + 100, y - 36, cx + 230, y - 36, SENSE, 9, 28)
    lab('2', cx + 270, y - 24, 'how fast is it?', SENSE)
    lab('3', 130, 250, 'how far is the pole tilted?', THINK)
    c.line([(570, 240), (cx + 18, 208)], THINK, 3, 0.7)
    c.arrow(top[0] + 34, top[1] + 4, top[0] + 150, top[1] + 38, THINK, 9, 28)
    lab('4', top[0] + 80, top[1] - 24, 'how fast does it tip?', THINK)
    c.text(420, 128, 'middle of the rail', 30, GRY, False, 'c')
    Image.fromarray(c.arr()).save(AS + 'A2_part2_topic9_four_numbers.png')

# FIGURE A2_part2_G17_circle.png
#        A2, part 2, slide 101 "A test: draw a circle once per second" | Go deeper A2.G17
#        only this one: python3 A2/A2_part2_animations_arm.py circle
if do('circle'):
    import io, contextlib, importlib.util
    with contextlib.redirect_stdout(io.StringIO()):
        spec = importlib.util.spec_from_file_location('numbers', ROOT + '/A2/A2_part2_numbers.py')
        N_ = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(N_)
    S_ = N_.S
    H = 560
    c = Cv(W, H)
    for i, (mode, kw, t1, t2) in enumerate((('pd', {}, 'P and D only', 'no model'), ('pd+g', {}, 'plus gravity', 'the weight is known'), ('computed torque', {}, 'computed torque', 'the whole model'), ('computed torque', dict(believed=S_.Two(mh=0.4, g=9.81)), 'wrong load', 'half of the true load'))):
        P, D, e, U = N_.circle(mode, 1.0, **kw)
        x = i * 313
        panel(c, x, 0, 300, H, '', '')
        c.text(x + 20, 44, t1, 34, INK, True)
        c.text(x + 20, 80, t2, 30, GRY)
        K = 690
        X = lambda p: (x + 150 + (p[0] - 0.43) * K, 290 - (p[1] - 0.06) * K)
        c.line([X(p) for p in D[:1001:10]], GRN, 9, 0.55)
        c.line([X(p) for p in P[2000:3001:10]], ACT, 5)
        v = e[2000:].mean()
        c.text(x + 20, 530, f'{v:.0f} mm' if v > 1 else f'{v:.1f} mm', 40, ACT if v > 1 else GRN, True)
        print(mode, kw and 'wrong', v.round(1))
    Image.fromarray(c.arr()).save(AS + 'A2_part2_G17_circle.png')

# FIGURE A2_part2_G12_two_passes.png
#        A2, part 2, slide 85 "Newton-Euler: motion outwards, forces inwards" | Go deeper A2.G12
#        only this one: python3 A2/A2_part2_animations_arm.py passes
if do('passes'):
    H = 560
    c = Cv(W, H)
    panel(c, 0, 0, W, H)
    J_ = [(150, 420), (400, 250), (700, 290), (960, 170)]
    for i in range(3):
        c.line([J_[i], J_[i + 1]], INK if i % 2 == 0 else GRY, 44)
    for i, p in enumerate(J_[:3]):
        c.circ(*p, 30, fill=AMB)
        c.text(p[0], p[1] + 12, str(i + 1), 36, INK, True, 'c')
    c.rrect(J_[3][0] - 26, J_[3][1] - 26, 52, 52, 8, fill=INK)
    c.text(J_[3][0] + 44, J_[3][1] + 12, 'hand', 34, INK, True)
    off = lambda p, d: (p[0] + 10, p[1] + d)
    for i in range(3):
        a, b = off(J_[i], -74), off(J_[i + 1], -74)
        u = (b[0] - a[0], b[1] - a[1])
        c.arrow(a[0] + 0.08 * u[0], a[1] + 0.08 * u[1], a[0] + 0.92 * u[0], a[1] + 0.92 * u[1], THINK, 9, 30)
        a, b = off(J_[i + 1], 78), off(J_[i], 78)
        u = (b[0] - a[0], b[1] - a[1])
        c.arrow(a[0] + 0.08 * u[0], a[1] + 0.08 * u[1], a[0] + 0.92 * u[0], a[1] + 0.92 * u[1], ACT, 9, 30)
    c.text(40, 62, '1  outwards: speed and acceleration of each link', 36, THINK, True)
    c.text(W - 40, 520, '2  inwards: force and torque in each joint', 36, ACT, True, 'r')
    Image.fromarray(c.arr()).save(AS + 'A2_part2_G12_two_passes.png')

# FIGURE A2_part2_opening_arm_of_today.png
#        A2, part 2, slide 3 "The arm of today: one joint, one motor, one weight" | opening
#        only this one: python3 A2/A2_part2_animations_arm.py today
if do('today'):
    H = 760
    c = Cv(W, H)
    panel(c, 0, 0, W, H)
    o, L = (330, 250), 440
    arm(c, o, L, -90, al=0.22)
    dash_line(c, o[0], 1190, o[1], w=5)
    arm(c, o, L, 0)
    ce = (o[0] + L * 0.714, o[1])
    c.circ(*ce, 13, fill=WHITE, stroke=INK, w=5)
    c.arrow(*ce, ce[0], ce[1] + 170, INK, 9, 30)
    c.text(ce[0] + 24, ce[1] + 160, 'weight 11.77 N', 38, INK, True)
    y = 150
    c.line([(o[0], y - 18), (o[0], o[1] - 50)], LINE, 3, 1, [8, 9])
    c.line([(ce[0], y - 18), (ce[0], o[1] - 22)], LINE, 3, 1, [8, 9])
    c.arrow(ce[0] - 40, y, ce[0], y, INK, 6, 24)
    c.arrow(o[0] + 40, y, o[0], y, INK, 6, 24)
    c.line([(o[0] + 20, y), (ce[0] - 20, y)], INK, 6)
    c.text((o[0] + ce[0]) / 2, y - 24, '0.30 m', 38, INK, True, 'c')
    c.text(880, o[1] - 26, 'target: 0°', 38, GRN, True)
    c.text(880, o[1] + 52, 'mass 1.2 kg', 38, INK, True)
    c.text(o[0] + 85, 700, 'start: −90°, hanging', 38, GRY, True)
    k = c.c
    k.new_sub_path()
    k.arc(o[0], o[1], 96, pi * 0.74, pi * 1.38)  # the motor lifts the arm: against the clock, so on the left side downwards
    c.col(ACT)
    k.set_line_width(9)
    k.stroke()
    c.arrow(o[0] + 96 * c_(pi * 0.74), o[1] + 96 * s_(pi * 0.74), o[0] + 96 * c_(pi * 0.62), o[1] + 96 * s_(pi * 0.62), ACT, 9, 32)
    c.text(40, o[1] - 40, 'motor:', 38, ACT, True)
    c.text(40, o[1] + 8, 'at most', 38, ACT, True)
    c.text(40, o[1] + 56, '12 Nm', 38, ACT, True)
    Image.fromarray(c.arr()).save(AS + 'A2_part2_opening_arm_of_today.png')

# FIGURE A2_part2_topic10_three_profiles.png
#        A2, part 2, slide 20 "A path says where, a trajectory also says when" | topic A2.10 Trajectories
#        only this one: python3 A2/A2_part2_animations_arm.py profiles
if do('profiles'):
    from A2_part2_simulations import trap, mj
    H = 330
    c = Cv(W, H)
    T, ta = 2.5, 0.3
    v = 1 / (T - ta)
    f2, f3 = trap(1.0, v, v / ta)[0], mj(1.0, T)
    fs = (lambda t: 1 / T if 0 < t < T else 0.0, lambda t: f2(min(t, T))[1] if 0 < t < T else 0.0, lambda t: f3(min(t, T))[1] if 0 < t < T else 0.0)
    for i, (f, col, name) in enumerate(zip(fs, (INK, THINK, SENSE), 'ABC')):
        x = i * 420
        panel(c, x, 0, 400, H)
        X = lambda t: x + 44 + 312 * (t + 0.25) / 3.0
        Y = lambda u: 262 - 190 * u / 0.8
        c.line([(x + 34, 262), (x + 370, 262)], GRY, 3)
        c.line([(X(-0.25 + 3.0 * j / 600), Y(f(-0.25 + 3.0 * j / 600))) for j in range(601)], col, 8)
        c.text(x + 26, 56, name, 44, col, True)
        c.text(x + 370, 306, '2.5 s', 32, GRY, False, 'r')
        c.text(x + 34, 306, 'speed over time', 32, GRY)
    Image.fromarray(c.arr()).save(AS + 'A2_part2_topic10_three_profiles.png')
