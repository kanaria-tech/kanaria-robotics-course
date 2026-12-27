"""A3, part 2: the pictures and animations of the number 0.59, from the drive to the counter to the corrected value.
The numbers come from A3_part2_model.py: nine values, the balance of the error, the sensor of the exercise."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
from A3_part1_plot import Plot, save_png
from A3_part2_model import *

do = do_(sys.argv[1:])
PALE = {'a': (0.98, 0.87, 0.83), 't': (0.88, 0.87, 0.95), 's': (0.80, 0.91, 0.91), 'p': (0.99, 0.92, 0.80)}


# FIGURE A3_part2_opening_counter.gif
#        A3, part 2, "The program says 0.59, the tape measure says 0.50" | Opening
#        only this one: python3 A3/A3_part2_running_example_figures.py open
if do('open'):
    W, H = 1240, 640
    XC, S = 1090, 880.0  # face of the counter, pixels per metre
    # One drive with the sensor of the exercise, see counter_drive in the model. The random numbers 9 were chosen so that the robot stops at
    # 10 mm, and at 100 mm with the correction. Other drives stop at other places: on average 16 mm, see A3_part2_numbers.py.
    DRIVE = 9

    def robot(c, x, y):
        """side view, x: front, y: floor"""
        c.rrect(x - 170, y - 66, 164, 40, 12, fill=INK)
        for q in (-134, -44):
            c.circ(x + q, y - 20, 20, fill=GRY)
            c.circ(x + q, y - 20, 8, fill=LT)
        for q in (-154, -30):
            c.line([(x + q, y - 66), (x + q, y - 226)], INK, 7)
        for h in (120, 172, 224):
            c.line([(x - 158, y - h), (x - 26, y - h)], INK, 8)
        for q, h, col in ((-120, 120, AMB), (-66, 120, GRN), (-112, 172, SENSE), (-60, 172, AMB)):
            c.rrect(x + q - 18, y - h - 26, 40, 22, 7, fill=col)
        c.rrect(x - 12, y - 60, 14, 26, 4, fill=SENSE)

    def scene(truth, number, t1, note, ncol, freeze):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, 424, 18, fill=LT)
        c.text(24, 46, t1, 34, INK, True)
        fl = 330
        c.line([(20, fl), (1220, fl)], GRY, 6)
        c.rrect(XC, 130, 130, fl - 130, 6, fill=(0.62, 0.50, 0.38))
        c.rrect(XC - 14, 118, 150, 20, 5, fill=(0.42, 0.33, 0.25))
        c.text(XC + 67, 246, 'counter', 30, WHITE, True, 'c')
        xg = XC - 100 * S / 1000
        c.line([(xg, 100), (xg, fl)], GRN, 5, 1, [12, 9])
        c.text(xg + 40, 88, 'stop here: 10 cm', 30, GRN, True, 'r')
        x = XC - truth * S / 1000
        c.line([(x + 6, fl - 47), (XC - 2, fl - 47)], SENSE, 5, 0.85)
        robot(c, x, fl)
        # tape measure
        c.rrect(x, fl + 16, max(4, XC - x), 26, 2, fill=AMB)
        for q in range(0, 11):
            xx = XC - q * 0.1 * S
            if xx > x:
                c.line([(xx, fl + 16), (xx, fl + 30)], INK, 3)
        c.text((x + XC) / 2 if XC - x > 220 else XC - 110, fl + 78, 'tape measure', 29, INK, False, 'c')
        c.rrect(1, 440, 608, 198, 18, fill=PALE['a'] if freeze else LT)
        c.rrect(631, 440, 608, 198, 18, fill=PALE['p'] if freeze else LT)
        c.text(26, 484, 'the program says', 32, ACT, True)
        c.text(26, 572, f'{number/1000:.2f} m', 78, ACT, True)
        c.text(656, 484, 'the tape measure says', 32, INK, True)
        c.text(656, 572, f'{truth/1000:.2f} m', 78, INK, True)
        c.text(26, 620, note, 32, ncol, True)
        return c.arr()

    fr, still = [], None
    T, P = counter_drive(DRIVE)
    assert T[116] == 500 and P[116] == 590
    say = 'The robot uses the number as it is'
    for k in range(0, len(T), 4):
        fr.append(scene(T[k], P[k], say, '', INK, False))
        if still is None and T[k] <= 500:
            still = len(fr)
            fr += [scene(T[k], P[k], say, '9 cm too much', ACT, True)] * 26
    print('stops at mm', round(T[-1], 1))
    assert round(T[-1]) == 10
    fr += [scene(T[-1], P[-1], say, '', RED, False)] * 3 + [scene(T[-1], P[-1], say, f'It stops {T[-1]/10:.0f} cm before the counter.', RED, False)] * 24
    T, P = counter_drive(DRIVE, corrected=True)
    say = 'The same sensor, and the number is corrected'
    for k in range(0, len(T), 4):
        fr.append(scene(T[k], P[k], say, '', INK, False))
    print('corrected: stops at mm', round(T[-1], 1))
    assert round(T[-1]) == 100
    fr += [scene(T[-1], P[-1], say, f'It stops {T[-1]/10:.0f} cm before the counter.', GRN, False)] * 24
    fr = fr[still:] + fr[:still]
    write_gif(fr, GIF + 'A3_part2_opening_counter.gif', 16.5, 64, dither='none')

# FIGURE A3_part2_opening_balance.png, A3_part2_topic3_balance.png, A3_part2_topic5_balance.png, A3_part2_topic6_balance.png
#        A3, part 2, "Nine centimetres, and we want to explain all of them", "What we know about 0.59 now", "Three of the four parts have a name", "All nine centimetres are found"
#        only these: python3 A3/A3_part2_running_example_figures.py bar
if do('bar'):
    B = balance()
    W, H = 1860, 390
    for name, known in (('opening', 0), ('topic3', 2), ('topic5', 3), ('topic6', 4)):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        x, y, h = 40, 104, 124
        c.rrect(x, y, 330, h, 6, fill=INK)
        c.text(x + 165, y + 55, 'the truth', 36, WHITE, True, 'c')
        c.text(x + 165, y + 98, '500 mm', 40, WHITE, True, 'c')
        for q in (0, 16):  # the bar is cut: the first part is not drawn to scale
            c.line([(x + 34 + q, y + h + 8), (x + 54 + q, y - 8)], LT, 7)
        x += 334
        k = 16.1
        parts = [
            ('noise', B['noise'], AMB, 'noise', INK),
            ('filter', B['filter'], THINK, 'filter, 40 ms late', WHITE),
            ('offset', B['offset'], ACT, 'offset', WHITE),
            ('sensor', B['sensor'], SENSE, 'sensor, 60 ms late', WHITE),
        ]
        order = parts
        for i, (_, mm, col, label, tc) in enumerate(order):
            w = mm * k
            on = i < known
            if on:
                c.rrect(x, y, w - 4, h, 6, fill=col)
                c.text(x + w / 2 - 2, y + 74, f'{mm:.0f}' + (' mm' if mm > 5 else ''), 42, tc, True, 'c')
                c.text(x + w / 2 - 2, y - 26, label, 36, INK if col == AMB else col, True, 'c')
            else:
                c.rrect(x, y, w - 4, h, 6, fill=WHITE, stroke=GRY, lw=4)
                c.text(x + w / 2 - 2, y + 78, '?', 54, GRY, True, 'c')
            x += w
        x1 = 40 + 334 + 90 * k
        c.line([(374, y + h + 26), (374, y + h + 46), (x1 - 4, y + h + 46), (x1 - 4, y + h + 26)], INK, 4)
        c.text((374 + x1) / 2, y + h + 92, '90 mm too much: the program says 590', 38, INK, True, 'c')
        c.text(40, y + h + 92, 'drawn shorter', 28, GRY)
        save_png(c, AS + f'A3_part2_{name}_balance.png')

# FIGURE A3_part2_topic3_standing_still.png
#        A3, part 2, "Look first: the robot stands still for ten seconds" | topic A3.3 Signals
#        the values are the ones that the exercise prints with CALIBRATE = True
#        only this one: python3 A3/A3_part2_running_example_figures.py still
if do('still'):
    v = standing()
    W, H = 1240, 720
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(24, 48, 'Robot stands still, exactly 500 mm before the wall', 33, INK, True)
    P = Plot(c, (100, 100, 760, 520), (0, 10), (0, 650))
    P.axes(range(0, 11, 2), range(0, 601, 100), 'seconds', 'mm')
    t = np.arange(len(v)) / 100
    for a, b in zip(t, v):
        c.circ(P.X(a), P.Y(b), 4, fill=ACT if b < 460 else SENSE, a=0.8)
    c.line([(P.X(0), P.Y(500)), (P.X(10), P.Y(500))], INK, 4, 1, [14, 9])
    Q = (900, 300)
    hist, ed = np.histogram(v, np.arange(0, 651, 10))
    for n, a in zip(hist, ed):
        if n:
            y1, y2 = P.Y(a), P.Y(a + 10)
            c.rrect(Q[0], y2, max(3, n / hist.max() * 290), y1 - y2 - 1, 1, fill=ACT if a < 460 else SENSE)
    c.line([(Q[0], 100), (Q[0], 620)], GRY, 2.5)
    c.line([(Q[0], P.Y(500)), (Q[0] + Q[1], P.Y(500))], INK, 4, 1, [14, 9])
    c.text(Q[0] + 6, 654, 'how many values', 28, INK)
    c.text(1200, P.Y(500) + 38, 'truth: 500', 30, INK, True, 'r')
    c.text(1200, P.Y(610) + 6, 'a hill, too high', 30, SENSE, True, 'r')
    c.text(1200, P.Y(255), 'dust: a few', 30, ACT, True, 'r')
    c.text(1200, P.Y(255) + 34, 'far too short', 30, ACT, True, 'r')
    save_png(c, AS + 'A3_part2_topic3_standing_still.png')

# FIGURE A3_part2_topic5_offset.png
#        A3, part 2, "Our sensor shows 35 mm too much" | topic A3.5 Calibration
#        only this one: python3 A3/A3_part2_running_example_figures.py offset
if do('offset'):
    v = standing()
    W, H = 1240, 660
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(24, 48, '1,000 values at 500 mm, the dust values are outside on the left', 32, INK, True)
    P = Plot(c, (60, 190, 1120, 360), (480, 600), (0, 150))
    hist, ed = np.histogram(v, np.arange(480, 601, 5))
    P.y1 = hist.max() * 1.06
    P.axes(range(480, 601, 20), (), 'the sensor shows (mm)')
    for n, a in zip(hist, ed):
        if n:
            c.rrect(P.X(a) + 2, P.Y(n), P.X(a + 5) - P.X(a) - 4, P.Y(0) - P.Y(n), 3, fill=SENSE, a=0.55)
    mean, med = v.mean(), np.median(v)
    for x, col, t, ty, al in ((500, INK, 'truth 500', 100, 'l'), (mean, AMB, f'mean {mean:.0f}', 146, 'r'), (med, ACT, f'median {med:.0f}', 100, 'l')):
        c.line([(P.X(x), ty + 14), (P.X(x), P.Y(0))], col, 6)
        c.text(P.X(x) + (-10 if al == 'r' else 10 if x > 510 else -60), ty, t, 34, INK if col == AMB else col, True, 'r' if al == 'r' else 'l')
    y = 330
    c.arrow(P.X(500) + 6, y, P.X(med) - 8, y, ACT, 6, 24)
    c.arrow(P.X(med) - 6, y, P.X(500) + 8, y, ACT, 6, 24)
    c.rrect((P.X(500) + P.X(med)) / 2 - 150, y - 58, 130, 46, 8, fill=LT)
    c.text((P.X(500) + P.X(med)) / 2 - 85, y - 22, '35 mm', 38, ACT, True, 'c')
    save_png(c, AS + 'A3_part2_topic5_offset.png')

# FIGURE A3_part2_topic3_median_of_nine.gif
#        A3, part 2, "The median ignores a speck of dust" | topic A3.3 Signals
#        only this one: python3 A3/A3_part2_running_example_figures.py median
if do('median'):
    W, H = 1240, 640
    n = len(NINE)
    order = sorted(range(n), key=lambda i: NINE[i])
    rank = [order.index(i) for i in range(n)]
    X = lambda q: 116 + q * 126
    Y = lambda v: 400 - (v - 200) * 0.62

    def frame(u, mid, mean):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, 500, 18, fill=LT)
        c.text(24, 46, 'The last nine values, in the order in which they came' if u < 0.5 else 'The same nine values, sorted by size', 33, INK, True)
        for i, v in enumerate(NINE):
            e = ease(u)
            q = i + (rank[i] - i) * e
            y = Y(v)
            m = mid and rank[i] == 4
            col = ACT if v < 400 else GRN if m else SENSE
            c.rrect(X(q) - 46, y, 92, 440 - y, 8, fill=col, a=1 if m or not mid else 0.45)
            c.text(X(q), y - 14, str(v), 36, col if v < 400 or m else INK, True, 'c')
            if u > 0.98:
                c.text(X(q), 480, str(rank[i] + 1), 30, GRN if m else GRY, bool(m), 'c')
        if u < 0.02:
            c.text(X(0), 480, 'oldest', 29, GRY, False, 'c')
            c.text(X(8), 480, 'newest', 29, GRY, False, 'c')
            c.text(X(3), 480, 'dust', 30, ACT, True, 'c')
        c.rrect(1, 518, 608, 120, 18, fill=LT)
        c.rrect(631, 518, 608, 120, 18, fill=LT)
        if mean:
            c.text(26, 592, 'mean', 34, GRY, True)
            c.text(130, 596, f'{sum(NINE)/n:.0f} mm', 50, GRY, True)
            c.text(330, 592, 'pulled down by dust', 30, GRY)
        if mid:
            c.text(656, 592, 'median', 34, GRN, True)
            c.text(790, 596, f'{NINE[order[4]]} mm', 50, GRN, True)
            c.text(990, 592, 'the fifth of nine', 30, GRY)
        return c.arr()

    end = frame(1, True, True)
    fr = [end] * 40 + [frame(0, False, False)] * 26 + [frame(0, False, True)] * 22 + [frame(k / 24, False, True) for k in range(25)] + [frame(1, False, True)] * 8 + [end] * 20
    write_gif(fr, GIF + 'A3_part2_topic3_median_of_nine.gif', 14, 64, dither='none')

# FIGURE A3_part2_topic3_filter_before.png
#        A3, part 2, "Filter before sampling, afterwards it is too late" | topic A3.3 Signals
#        simulation: slow movement 1.5 per second, vibration 190 per second, 200 samples per second; low-pass of 4th order at 40 Hz
#        only this one: python3 A3/A3_part2_running_example_figures.py before
if do('before'):
    from scipy import signal

    fs, F = 200, 20000
    t = np.arange(0, 1.6, 1 / F)
    slow = 6 * np.sin(2 * pi * 1.5 * t)
    vib = 4 * np.sin(2 * pi * 190 * t)
    b, a = signal.butter(4, 40, fs=F)
    filt = signal.lfilter(b, a, slow + vib)
    k = np.arange(0, len(t), F // fs)
    raw, good = (slow + vib)[k], filt[k]
    after = moving(np.mean, 9, raw)
    sel = (t[k] >= 0.5) & (t[k] <= 1.5)
    f10 = lambda x: round(2 * abs(np.mean(x[sel][:200] * np.exp(-2j * pi * 10 * t[k][sel][:200]))), 3)  # for the vibration alone
    print('strength of the false 10 Hz: raw', f10(vib[k]), ' mean of 9 afterwards', f10(moving(np.mean, 9, vib[k])), ' filter before', f10(signal.lfilter(b, a, vib)[k]))
    W, H = 1240, 800
    c = Cv(W, H)
    rows = (
        ('No filter', raw, ACT, 'a false swing, ten times per second'),
        ('Filter in software, after sampling', after, AMB, 'most of the false swing is still there'),
        ('Filter in front of the converter', good, GRN, 'the slow movement, a little late'),
    )
    for i, (n, y, col, s) in enumerate(rows):
        y0 = i * 268
        c.rrect(1, y0 + 1, W - 2, 256, 18, fill=LT)
        c.text(24, y0 + 42, n, 33, INK, True)
        c.text(1216, y0 + 42, s, 30, INK if col == AMB else col, True, 'r')
        P = Plot(c, (30, y0 + 58, 1180, 186), (0.5, 1.5), (-11, 11))
        P.curve(t, slow, GRY, 4, dash=[12, 9])
        P.curve(t[k], y, col, 4.5)
        for a_, b_ in zip(t[k][sel], y[sel]):
            c.circ(P.X(a_), P.Y(b_), 5, fill=col)
    c.text(40, 772, 'dashed: the real movement', 28, GRY)
    save_png(c, AS + 'A3_part2_topic3_filter_before.png')

# FIGURE A3_part2_topic3_digits.png
#        A3, part 2, "How many digits can you believe?" | topic A3.3 Signals
#        only this one: python3 A3/A3_part2_running_example_figures.py digits
if do('digits'):
    W, H = 1240, 400
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    x = 70
    groups = ((('0', '.', '5', '9'), GRN, 'the sensor can tell'), (('0',), AMB, 'the noise decides'), (('3', '1', '2'), ACT, 'made by the arithmetic'))
    for g_, col, lab in groups:
        x0 = x
        for d in g_:
            w = 60 if d == '.' else 118
            c.text(x + w / 2, 200, d, 190, INK if col == AMB else col, True, 'c')
            x += w
        c.line([(x0 + 12, 232), (x - 12, 232)], col, 12)
        x += 26
    c.text(x + 6, 200, 'm', 110, GRY, True)
    c.text(270, 292, 'the sensor', 34, GRN, True, 'c')
    c.text(270, 332, 'can tell', 34, GRN, True, 'c')
    c.text(568, 292, 'the noise', 34, INK, True, 'c')
    c.text(568, 332, 'decides', 34, INK, True, 'c')
    c.text(828, 292, 'made by', 34, ACT, True, 'c')
    c.text(828, 332, 'the arithmetic', 34, ACT, True, 'c')
    save_png(c, AS + 'A3_part2_topic3_digits.png')

# FIGURE A3_part2_topic4_two_bytes.png
#        A3, part 2, "Two bytes become 0.590 m" | topic A3.4 Buses and drivers
#        only this one: python3 A3/A3_part2_running_example_figures.py bytes
if do('bytes'):
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(24, 48, 'On the wire: the small byte first, then the large one', 33, INK, True)
    lo, hi = 590 & 255, 590 >> 8
    for j, (v, col, x0) in enumerate(((lo, SENSE, 40), (hi, THINK, 650))):
        for i, b in enumerate(f'{v:08b}'):
            c.rrect(x0 + i * 69, 90, 61, 80, 8, fill=col if b == '1' else WHITE, stroke=col, lw=4)
            c.text(x0 + i * 69 + 30, 146, b, 46, WHITE if b == '1' else col, True, 'c')
        cx = x0 + 275
        c.arrow(cx, 184, cx, 232, col, 6, 22)
        c.text(cx, 290, f'0x{v:02X} = {v}', 50, col, True, 'c')
        c.text(cx, 334, 'counts ones' if j == 0 else 'counts 256s', 32, GRY, False, 'c')
        c.arrow(cx, 352, 620 + (cx - 620) * 0.42, 420, col, 6, 22)
    c.rrect(250, 432, 740, 86, 14, fill=WHITE)
    c.text(620, 492, f'{hi} × 256 + {lo} = {hi*256+lo}', 54, INK, True, 'c')
    c.text(620, 588, '590 mm  ÷  1000  =  0.590 m', 46, ACT, True, 'c')
    save_png(c, AS + 'A3_part2_topic4_two_bytes.png')

# FIGURE A3_part2_topic4_one_minute_test.png
#        A3, part 2, "Test a driver in one minute" | topic A3.4 Buses and drivers
#        only this one: python3 A3/A3_part2_running_example_figures.py positions
if do('positions'):
    W, H = 1240, 560
    c = Cv(W, H)
    for i, (t, ang, x_, z_) in enumerate((('flat', 0, '0', '+9.8'), ('upside down', pi, '0', '−9.8'), ('on the side', pi / 2, '−9.8', '0'))):
        x0 = i * 418
        c.rrect(x0 + 1, 1, 402, H - 2, 18, fill=LT)
        c.text(x0 + 201, 50, t, 36, INK, True, 'c')
        o = (x0 + 201, 250)
        k = c.c
        k.save()
        k.translate(*o)
        k.rotate(ang)
        c.rrect(-92, -22, 184, 44, 6, fill=GRN, a=0.9)
        c.rrect(-38, -46, 76, 26, 4, fill=INK)
        c.arrow(0, -48, 0, -140, BLUE, 7, 24)
        c.arrow(94, 0, 160, 0, RED, 7, 24)
        k.restore()
        zp = {0: (24, -112), 1: (24, 128), 2: (118, -20)}[i]
        xp = {0: (134, 42), 1: (-150, -20), 2: (24, 142)}[i]
        c.text(o[0] + zp[0], o[1] + zp[1], 'z', 38, BLUE, True)
        c.text(o[0] + xp[0], o[1] + xp[1], 'x', 38, RED, True)
        c.text(x0 + 60, 470, 'z', 36, BLUE, True)
        c.text(x0 + 96, 470, z_, 44, INK, True)
        c.text(x0 + 60, 526, 'x', 36, RED, True)
        c.text(x0 + 96, 526, x_, 44, INK, True)
        c.text(x0 + 380, 500, 'm/s²', 32, GRY, False, 'r')
    save_png(c, AS + 'A3_part2_topic4_one_minute_test.png')
