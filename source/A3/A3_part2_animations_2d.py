import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *

do = do_(sys.argv[1:])
WH = (1, 1, 1)


def save(path, c):
    cv2.imwrite(path, c.arr()[..., ::-1])
    print(os.path.basename(path), c.w, 'x', c.h)


def wheel(c, o, R, a, fg=INK, bg=LT, n=6):
    c.circ(*o, R, fill=fg)
    c.circ(*o, R * 0.80, fill=bg)
    [c.line([o, (o[0] + R * 0.86 * c_(a + 2 * pi * i / n), o[1] - R * 0.86 * s_(a + 2 * pi * i / n))], fg if i else ACT, R * 0.09) for i in range(n)]
    c.circ(*o, R * 0.17, fill=fg)
    c.circ(o[0] + R * 0.62 * c_(a), o[1] - R * 0.62 * s_(a), R * 0.10, fill=ACT)


# FIGURE A3_part2_slide05_topic3_wheel.gif
#        A3, part 2, "Why wheels turn backwards in films" | topic A3.3 Signals
#        only this one: python3 A3/A3_part2_animations_2d.py wheel
if do('wheel'):
    W, H = 1240, 620
    N = 160
    fr = []
    f = 9.0
    fs = 10.0
    for k in range(N):
        t = k / N
        j = int(t * fs + 1e-9)
        c = Cv(W, H)
        panel(c, 0, 560, H, 'What really happens', '9 turns per second, to the left (slow motion)')
        panel(c, 580, 660, H, 'What the camera sees', '10 pictures per second')
        wheel(c, (280, 300), 170, 2 * pi * f * t)
        fl = (t * fs - j) < 0.22
        c.rrect(690, 118, 440, 364, 14, fill=WHITE if fl else (0.86, 0.89, 0.92))
        wheel(c, (910, 300), 150, 2 * pi * f * j / fs, bg=WHITE if fl else (0.86, 0.89, 0.92))
        c.text(604, 560, '“1 turn per second, to the right”', 38, ACT, True)
        c.text(604, 602, f'picture {j+1}', 29, GRY)
        c.text(24, 560, f'{t*1000:.0f} ms', 38, INK, True)
        c.text(24, 602, f'{f*t:.1f} turns to the left', 29, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A3_part2_slide05_topic3_wheel.gif', 18, 48, dither='none')

# FIGURE A3_part2_slide13_topic4_can.gif
#        A3, part 2, "CAN: the smaller number goes on" | topic A3.4 Buses and drivers
#        only this one: python3 A3/A3_part2_animations_2d.py can
if do('can'):
    W, H = 1240, 620
    ids = [('brake!', '00011000101', ACT), ('motor speed', '00011010010', SENSE), ('temperature', '00101100100', THINK)]
    fr = []
    n = 11
    alive = [[True] * 3]
    bus = []
    for b in range(n):
        on = [ids[i][1][b] if alive[-1][i] else '1' for i in range(3)]
        v = '0' if '0' in on else '1'
        bus.append(v)
        alive.append([alive[-1][i] and ids[i][1][b] == v for i in range(3)])
    print('CAN winner', alive[-1], hex(int(ids[0][1], 2)), hex(int(ids[1][1], 2)), hex(int(ids[2][1], 2)))

    def frame(k, part):
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        x0, dx = 330, 78
        c.text(24, 46, 'Three devices start at the same moment', 34, INK, True)
        c.text(24, 84, '0 pulls the wire down and always wins against 1', 29, GRY)
        for i, (nm, bits, col) in enumerate(ids):
            y = 170 + i * 96
            c.text(24, y + 12, nm, 34, col, True)
            for b in range(k + 1):
                if b < k or part > 0:
                    if alive[b][i]:
                        lose = not alive[b + 1][i]
                        one = bits[b] == '1'
                        c.rrect(x0 + b * dx, y - 34, dx - 8, 64, 8, fill=(WHITE if one else col), stroke=ACT if lose else col, lw=6 if lose else 3)
                        c.text(x0 + b * dx + 35, y + 13, bits[b], 38, (col if one else WHITE), True, 'c')
                        if lose:
                            c.text(x0 + (b + 1) * dx + 6, y + 12, 'heard 0, sent 1: goes quiet', 29, GRY, True)
        y = 490
        c.line([(24, 430), (1216, 430)], LINE, 3)
        c.text(24, y + 12, 'on the wire', 34, INK, True)
        for b in range(k + 1):
            if b < k or part > 1:
                one = bus[b] == '1'
                c.rrect(x0 + b * dx, y - 34, dx - 8, 64, 8, fill=WHITE if one else INK, stroke=INK, lw=3)
                c.text(x0 + b * dx + 35, y + 13, bus[b], 38, INK if one else WHITE, True, 'c')
        if k == n - 1 and part > 1:
            c.text(24, 586, 'The brake goes first. The other two try again right after it.', 34, ACT, True)
        return c.arr()

    for k in range(n):
        fr += [frame(k, 1)] * 7 + [frame(k, 2)] * 7
    write_gif([fr[-1]] * 36 + fr, GIF + 'A3_part2_slide13_topic4_can.gif', 16, 48, dither='none')

# FIGURE A3_part2_slide14_topic4_ecat.gif
#        A3, part 2, "EtherCAT: one message for all motors" | topic A3.4 Buses and drivers
#        only this one: python3 A3/A3_part2_animations_2d.py ecat
if do('ecat'):
    W, H = 1240, 560
    N = 150
    fr = []
    dev = [(330, 'motor 1'), (560, 'motor 2'), (790, 'motor 3'), (1020, 'force sensor')]
    for k in range(N):
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        c.text(24, 46, 'One train for everybody', 34, INK, True)
        c.text(24, 84, 'each device reads and writes its own wagon while the train drives through', 29, GRY)
        ya, yb = 250, 430
        c.line([(150, ya), (1130, ya)], LINE, 10)
        c.line([(1130, ya), (1130, yb)], LINE, 10)
        c.line([(1130, yb), (150, yb)], LINE, 10)
        u = k / N
        L = 980
        S = 2 * L + 180
        p = u * (S + 330) - 10

        def at(s):
            if s < L:
                return (150 + s, ya)
            if s < L + 180:
                return (1130, ya + (s - L))
            return (1130 - (s - L - 180), yb)

        c.rrect(24, ya - 60, 140, 300, 14, fill=INK)
        c.text(94, ya + 80, 'computer', 29, WHITE, True, 'c')
        for x, nm in dev:
            c.rrect(x - 78, ya - 94, 156, 66, 12, fill=(0.80, 0.84, 0.88))
            c.text(x, ya - 50, nm, 25, INK, True, 'c')
            c.line([(x, ya - 28), (x, ya - 6)], GRY, 6)
        for i in range(4):
            s = p - i * 72
            if 0 <= s <= S:
                x, y = at(s)
                done = s > (dev[i][0] - 150)
                c.rrect(x - 33, y - 24, 66, 48, 8, fill=SENSE if done else ACT)
                c.text(x, y + 11, str(i + 1), 30, WHITE, True, 'c')
            elif s > S:
                pass
        c.rrect(560, 476, 30, 30, 6, fill=ACT)
        c.text(602, 502, 'command', 30, INK)
        c.rrect(800, 476, 30, 30, 6, fill=SENSE)
        c.text(842, 502, 'measured value', 30, INK)
        c.text(200, 502, 'again and again', 32, INK, True)
        fr.append(c.arr())
    j = 42  # the first frame shows two wagons before and two behind their device
    write_gif(fr[j:] + fr[:j], GIF + 'A3_part2_slide14_topic4_ecat.gif', 18, 48, dither='none')

# FIGURE A3_part2_slide27_topic6_late.gif
#        A3, part 2, "Old news from the camera" | topic A3.6 Time synchronisation
#        only this one: python3 A3/A3_part2_animations_2d.py late
if do('late'):
    W, H = 1240, 640
    N = 130
    fr = []
    v = 0.5
    d = 0.2
    sc = 480.0

    def grip(c, x, y, cl, col):
        c.rrect(x - 52, y - 44, 104, 24, 6, fill=col)
        [c.rrect(x + sg * (46 - 16 * cl) - 7, y - 24, 14, 72, 4, fill=col) for sg in (-1, 1)]

    for k in range(N):
        u = k / N
        c = Cv(W, H)
        for r, (t1, t2, comp) in enumerate(
            (('Uses the picture as it is', 'grips where the box was', 0), ('Reads the time stamp', 'grips where the box is now', 1))
        ):
            y0 = r * 325
            c.rrect(1, y0 + 1, 1238, 312, 18, fill=LT)
            c.text(24, y0 + 44, t1, 34, INK, True)
            c.text(24, y0 + 80, t2, 29, GRY)
            yb = y0 + 250
            c.rrect(24, yb, 1192, 16, 8, fill=GRY)
            [c.circ(60 + i * 112, yb + 26, 13, fill=INK) for i in range(11)]
            x = -60 + 1500 * u
            tg = 700
            ug = (tg + 60) / 1500
            see = x - v * d * sc * 2.0
            hold = u >= ug + 0.0
            gx = (see if not comp else x) if not hold else None
            xg = tg - (0 if comp else v * d * sc * 2.0)
            gx = min(xg, max(430, gx)) if gx is not None else xg
            dn = ease((u - ug + 0.11) / 0.10) if u < ug + 0.02 else 1
            ok = comp and u > ug
            liftu = ease((u - ug - 0.03) / 0.14)
            gy = yb - 140 + dn * 76 - liftu * 86
            bx = x if not ok else xg
            by = yb - 58 - (liftu * 86 if ok else 0)
            if x < 1260:
                c.rrect(bx - 29, by, 58, 58, 6, fill=AMB)
            if u < ug and x > 60:
                c.rrect(see - 29, yb - 58, 58, 58, 6, stroke=THINK, lw=4)
            grip(c, gx, gy, ease((u - ug) / 0.03), SENSE if comp else ACT)
            c.text(
                1216,
                y0 + 46,
                'got it' if ok and liftu > 0.2 else 'missed by 10 cm' if (not comp and u > ug + 0.03) else '',
                36,
                GRN if comp else ACT,
                True,
                'r',
            )
            if r == 0:
                c.rrect(870, y0 + 64, 24, 24, 4, stroke=THINK, lw=4)
                c.text(904, y0 + 86, 'in the picture, 0.2 s old', 27, GRY)
        fr.append(c.arr())
    j = int(N * 0.72)
    write_gif(fr[j:] + fr[:j], GIF + 'A3_part2_slide27_topic6_late.gif', 18, 48, dither='none', hold_first=14)

# FIGURE A3_part2_slide29_topic6_roll.gif
#        A3, part 2, "One picture, many moments" | topic A3.6 Time synchronisation
#        only this one: python3 A3/A3_part2_animations_2d.py roll
if do('roll'):
    S = 520
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    X = (xx - S / 2) / (S / 2)
    Y = -(yy - S / 2) / (S / 2)
    Rr = np.hypot(X, Y)
    Th = np.arctan2(Y, X)
    fr = []

    def prop(th, rows=None):
        a = Th - th
        m = np.zeros((S, S), np.float32)
        for i in range(3):
            q = (a - 2 * pi * i / 3 + pi) % (2 * pi) - pi
            w = 0.16 * np.clip(np.sin(np.clip(Rr / 0.92, 0, 1) * pi), 0, 1) ** 0.6
            m = np.maximum(m, np.clip((w - np.abs(np.sin(q)) * Rr) * 70 + 0.5, 0, 1) * (np.cos(q) > 0) * (Rr < 0.92))
        return np.maximum(m, np.clip((0.11 - Rr) * 70 + 0.5, 0, 1))

    turns = 0.9
    N = 90
    full = np.zeros((S, S), np.float32)
    K = 130
    for i in range(K):
        r0, r1 = i * S // K, (i + 1) * S // K
        full[r0:r1] = prop(2 * pi * turns * i / K)[r0:r1]

    def draw(m, col, bg):
        return (np.array(bg) * 255 * (1 - m[..., None]) + np.array(col) * 255 * m[..., None]).astype(np.uint8)

    for k in range(N):
        u = min(1, k / (N - 1))
        c = Cv(1240, 640)
        panel(c, 0, 610, 640, 'The propeller', 'straight blades')
        panel(c, 630, 610, 640, 'The picture', 'read line by line, from top to bottom')
        a = c.arr()
        a[104 : 104 + S, 45 : 45 + S] = draw(prop(2 * pi * turns * u), INK, LT)
        r = int(S * u)
        g_ = draw(full, ACT, LT)
        a[104 : 104 + r, 675 : 675 + S] = g_[:r]
        c = from_arr(a)
        y = 104 + r
        c.line([(45, y), (565, y)], ACT, 3, 0.9)
        c.line([(675, y), (1195, y)], ACT, 4) if u < 1 else None
        fr.append(c.arr())
    write_gif([fr[-1]] * 34 + fr, GIF + 'A3_part2_slide29_topic6_roll.gif', 18, 48, dither='none')

# FIGURE A3_part2_slide31_topic6_ptp.gif
#        A3, part 2, "How can two clocks be compared?" | topic A3.6 Time synchronisation
#        only this one: python3 A3/A3_part2_animations_2d.py ptp
if do('ptp'):
    W, H = 1240, 640
    fr = []
    N = 110
    xa, xb = 200, 560
    Y = lambda t: 150 + (t - 1000) * 1.9e0 * 1.35
    ev = [('t1', 1000), ('t2', 1003), ('t3', 1100), ('t4', 1103)]
    for k in range(N):
        u = k / N
        c = Cv(W, H)
        panel(c, 0, 740, H, 'Four time stamps')
        panel(c, 760, 480, H, 'The calculation')
        c.text(xa, 100, 'reference clock', 32, SENSE, True, 'c')
        c.text(xb, 100, 'sensor clock', 32, THINK, True, 'c')
        c.line([(xa, 120), (xa, 560)], LINE, 8)
        c.line([(xb, 120), (xb, 560)], LINE, 8)
        a, b = (180, 250), (420, 490)

        def msg(p, q, t0, t1, col, t):
            z = np.clip((u - t0) / (t1 - t0), 0, 1)
            if z > 0:
                e = (p[0] + (q[0] - p[0]) * z, p[1] + (q[1] - p[1]) * z)
                c.line([p, e], col, 6)
                c.circ(*e, 10, fill=col)
                c.text((xa + xb) / 2, (p[1] + q[1]) / 2 - 18, t, 28, GRY, False, 'c')

        msg((xa, a[0]), (xb, a[1]), 0.04, 0.2, SENSE, '“it is …”')
        msg((xb, b[0]), (xa, b[1]), 0.32, 0.48, THINK, '“and now?”')

        def lab(x, y, t, al, col, t0):
            if u >= t0:
                c.circ(x, y, 11, fill=col)
                c.text(x + (-22 if al == 'r' else 22), y + 11, t, 34, INK, True, al)

        lab(xa, a[0], '1,000', 'r', SENSE, 0.04)
        lab(xb, a[1], '1,503', 'l', THINK, 0.2)
        lab(xb, b[0], '1,600', 'l', THINK, 0.32)
        lab(xa, b[1], '1,103', 'r', SENSE, 0.48)
        c.text(24, 612, 'all numbers in microseconds', 28, GRY)
        x = 784
        L = [
            (0.24, 'way there:', '1,503 − 1,000 = 503', INK),
            (0.52, 'way back:', '1,103 − 1,600 = −497', INK),
            (0.62, 'delay of the cable:', '(503 − 497) / 2 = 3', SENSE),
            (0.74, 'error of the clock:', '(503 + 497) / 2 = 500', ACT),
        ]
        for i, (t0, p, q, col) in enumerate(L):
            if u >= t0:
                c.text(x, 130 + i * 118, p, 30, GRY)
                c.text(x, 172 + i * 118, q, 38, col, True)
        if u >= 0.84:
            c.text(x, 612, 'turn back by 500 µs', 36, ACT, True)
        fr.append(c.arr())
    write_gif([fr[-1]] * 44 + fr, GIF + 'A3_part2_slide31_topic6_ptp.gif', 14, 48, dither='none')

# FIGURE A3_part2_topic4_uart.png
#        A3, part 2, "UART: two devices agree on a speed" | topic A3.4 Buses and drivers
# FIGURE A3_part2_topic4_i2c_spi.png
#        A3, part 2, "I²C and SPI: a wire for the clock" | topic A3.4 Buses and drivers
#        only these: python3 A3/A3_part2_animations_2d.py wave
if do('wave'):
    B = '01010011'

    def sig(c, y, bits, dx, col, x, h=44):
        p = []
        for i, b in enumerate(bits):
            Yv = y - h * b
            p += [(x + i * dx, Yv), (x + (i + 1) * dx, Yv)]
        c.line(p, col, 6)

    W, H = 1240, 600
    c = Cv(W, H)
    c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
    c.text(24, 48, 'The byte 01010011, the letter “S”', 34, INK, True)
    ub = [1, 0] + [int(b) for b in B[::-1]] + [1, 1]
    dx, x0 = 96, 44
    for row, (t, y) in enumerate((('sent', 160), ('read at the agreed speed', 420))):
        c.text(24, y - 44 if not row else y - 60, t, 31, GRY, True)
        sig(c, y + 96, ub, dx, ACT if not row else SENSE, x0, 78)
    for i, t in enumerate(['', 'start'] + list(B[::-1]) + ['stop', '']):
        x = x0 + (i + 0.5) * dx
        num = len(t) == 1
        c.text(x, 300, t, 34 if num else 30, INK if num else GRY, num, 'c')
        if t and t != 'start':
            yy = 420 + 96 - 78 * ub[i]
            c.line([(x, 420 + 4), (x, 420 + 110)], INK, 3, 1, [8, 8])
            c.circ(x, yy, 9, fill=INK)
            c.text(x, 574, t, 34 if num else 30, INK if num else GRY, num, 'c')
    save(AS + 'A3_part2_topic4_uart.png', c)

    W, H = 1240, 760
    c = Cv(W, H)
    x0 = 292
    c.rrect(1, 1, 1238, 350, 18, fill=LT)
    c.text(24, 52, 'I²C', 42, SENSE, True)
    c.text(24, 92, '2 wires for all', 29, GRY)
    c.text(24, 128, 'devices', 29, GRY)
    c.text(x0 - 14, 150, 'clock', 29, GRY, False, 'r')
    c.text(x0 - 14, 260, 'data', 29, GRY, False, 'r')
    clk = [0, 0]
    [clk.extend([0, 1]) for _ in range(9)]
    clk += [0, 0, 0]
    hx = 40.2
    sig(c, 160, clk, hx, INK, x0, 62)
    da = [0, 0] + sum([[int(b)] * 2 for b in B], []) + [0, 0] + [0, 0, 0]  # one byte from the middle of a message
    c.text(x0, 48, 'one byte of data; the address was sent before it', 29, GRY)
    sig(c, 270, da, hx, SENSE, x0, 62)
    [c.text(x0 + (2 + 2 * i + 1) * hx, 322, t, 32 if len(t) == 1 else 29, INK if len(t) == 1 else GRY, len(t) == 1, 'c') for i, t in enumerate(list(B) + ['“got it”'])]
    c.rrect(1, 370, 1238, 388, 18, fill=LT)
    c.text(24, 422, 'SPI', 42, THINK, True)
    c.text(24, 462, '3 wires, and one', 29, GRY)
    c.text(24, 498, 'more for each', 29, GRY)
    c.text(24, 534, 'device', 29, GRY)
    sg = 48
    sel = [1] + [0] * 16 + [1, 1]
    sck = [0] + [0, 1] * 8 + [0, 0]
    mo = [0] + sum([[int(b)] * 2 for b in B], []) + [0, 0]
    sig(c, 466, sel, sg, GRY, x0, 46)
    sig(c, 566, sck, sg, INK, x0, 56)
    sig(c, 672, mo, sg, THINK, x0, 58)
    [c.text(x0 + (1 + 2 * i + 1) * sg, 726, b, 32, INK, True, 'c') for i, b in enumerate(B)]
    [c.text(x0 - 14, y, t, 29, GRY, False, 'r') for y, t in ((570, 'clock'), (668, 'data'))]
    c.text(x0 - 14, 428, 'select', 29, GRY, False, 'r')
    save(AS + 'A3_part2_topic4_i2c_spi.png', c)

# FIGURE A3_part2_slide19_topic5_targets.png
#        A3, part 2, "Precise is not the same as right" | topic A3.5 Calibration
#        only this one: python3 A3/A3_part2_animations_2d.py targets
if do('targets'):
    W, H = 1200, 430
    c = Cv(W, H)
    r = np.random.default_rng(5)
    for i, (t, b, s) in enumerate((('precise and right', 0, 11), ('precise, but wrong', 58, 11), ('right on average, not precise', 0, 42), ('neither', 52, 40))):
        x = i * 300
        c.rrect(x + 1, 1, 290, 428, 18, fill=LT)
        o = (x + 146, 170)
        [c.circ(*o, q, fill=f) for q, f in ((124, WHITE), (92, (0.80, 0.90, 0.90)), (60, WHITE), (28, GRN))]
        p = r.normal(size=(14, 2)) * s
        p -= p.mean(0)
        p += np.array([b * 0.8, -b * 0.6])
        [c.circ(o[0] + q[0], o[1] + q[1], 7, fill=INK) for q in p]
        w = t.split(', ') if ', ' in t else t.split(' and ')
        c.text(x + 146, 344, w[0] + (',' if ', ' in t else ' and' if ' and ' in t else ''), 30, INK, True, 'c')
        c.text(x + 146, 382, w[1] if len(w) > 1 else '', 30, INK, True, 'c')
        c.text(x + 24, 40, str(i + 1), 32, GRY, True)
    a = c.arr()
    cv2.imwrite(AS + 'A3_part2_slide19_topic5_targets.png', a[..., ::-1])

# FIGURE A3_part2_slide42_simulation_stops.png
#        A3, part 2, "The whole lecture in one picture" | Exercise and wrap-up
#        only this one: python3 A3/A3_part2_animations_2d.py stops
if do('stops'):
    import json

    RES = json.load(open(ROOT + '/A3/A3_part2_webots_results.json'))  # measured with A3_part2_webots_experiments.py
    D = [
        (t, RES[k]['stops'], col, f"{RES[k]['average']} ± {RES[k]['spread']} mm" + (', 1 crash' if RES[k]['crashes'] == 1 else ''))
        for t, k, col in (('As delivered', 'nothing', INK), ('Mean of 9', 'mean9', GRY), ('Median of 9', 'med9', THINK), ('… and OFFSET', 'offset', SENSE), ('… and DELAY', 'full', GRN))
    ]
    W, H = 1240, 600
    c = Cv(W, H)
    c.rrect(1, 1, 1238, 598, 18, fill=LT)
    x0, x1 = 300, 980
    X = lambda mm: x0 + (x1 - x0) * mm / 450
    c.rrect(x0 - 16, 40, 14, 500, 3, fill=ACT)
    c.line([(X(100), 40), (X(100), 540)], GRN, 5)
    [c.text(X(m), 580, t, 28, GRY, False, 'c') for m, t in ((0, 'wall'), (100, '10 cm'), (200, '20 cm'), (300, '30 cm'), (400, '40 cm'))]
    r = np.random.default_rng(1)
    for i, (t, v, col, s) in enumerate(D):
        y = 94 + i * 98
        c.text(24, y + 12, t, 33, col, True)
        [c.circ(X(m), y + ((j % 5) - 2) * 13, 9, fill=col if m else ACT) for j, m in enumerate(v)]
        c.text(1000, y + 12, s.split(', ')[0], 33, INK, True)
        c.text(1000, y + 46, s.split(', ')[1], 27, ACT, True) if ', ' in s else None
        print(t, np.mean(v), np.std(v, ddof=1).round())
        if i < 4:
            c.line([(24, y + 49), (1216, y + 49)], LINE, 2)
    a = c.arr()
    cv2.imwrite(AS + 'A3_part2_slide42_simulation_stops.png', a[..., ::-1])
