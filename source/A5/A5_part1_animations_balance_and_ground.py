import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
_args = sys.argv[1:]
sys.argv = [sys.argv[0], 'none']
from A5_part1_animations_2d import *  # Rob, com, spring, glow and the drawing helpers

do = do_(_args)
DARK = (0.72, 0.46, 0.05)  # amber that can be read on light grey


def scale(c, x, y, w, kg, col=INK):
    """a bathroom scale with a display; y = its upper side"""
    c.rrect(x - w / 2, y, w, 26, 6, fill=GRY)
    c.rrect(x - 62, y + 34, 124, 52, 8, fill=INK)
    c.text(x, y + 71, f'{kg:.1f} kg', 34, WHITE if kg > 0.05 else (1, 0.62, 0.45), True, 'c')


# FIGURE A5_part1_topic1_scales.gif
#        A5, part 1, slide 7 "Two scales under a robot" | A5.1 Loads and balance
#        only this one: python3 A5/A5_part1_animations_balance_and_ground.py scales
if do('scales'):
    W, H = 1240, 640
    N = 110
    fr = []
    s = 640
    for k in range(N):
        u = k / N
        v = ease(u / 0.60) if u < 0.80 else 1 - ease((u - 0.82) / 0.17)
        q = 0.51 * v
        cm = 5 * q / 17
        front = 17 * (0.5 + cm / 0.30)
        back = max(0, 17 - front)
        over = ease((u - 0.60) / 0.06) * (1 - ease((u - 0.76) / 0.05))
        tl = 0.035 * over
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        x, y = 430, 480
        kc = c.c
        c.line([(60, y + 110), (1180, y + 110)], GRY, 5)
        for sx, kg in ((-0.15, back), (0.15, front)):
            scale(c, x + sx * s, y, 150, kg)
        kc.save()
        kc.translate(x + 0.15 * s, y)
        kc.rotate(tl)
        kc.translate(-0.15 * s, 0)
        c.rrect(-0.20 * s, -0.155 * s, 0.40 * s, 0.10 * s, 8, fill=SENSE)
        c.rrect(-0.02 * s, -0.36 * s, 0.04 * s, 0.21 * s, 3, fill=GRY)
        c.rrect(-0.02 * s, -0.375 * s, 0.66 * s, 0.03 * s, 3, fill=GRY)
        for w in (-0.15, 0.15):
            c.circ(w * s, -0.06 * s, 0.06 * s, fill=INK)
            c.circ(w * s, -0.06 * s, 0.022 * s, fill=AMB)
        c.rrect(q * s - 48, -0.36 * s - 6 - 78, 96, 78, 8, fill=ACT)
        c.text(q * s, -0.36 * s - 34, '5 kg', 32, WHITE, True, 'c')
        # robot 12 kg at 0.093 m, load at 0.42 m
        zc = (12 * 0.0933 + 5 * 0.42) / 17
        com(c, (cm * s, -zc * s), 21)
        kc.restore()
        px = x + cm * s
        c.line([(px, y - zc * s + 24), (px, y - 4)], INK, 4, 1, [9, 9])
        c.text(24, 50, 'Robot of 12 kg, load of 5 kg moves outwards', 35, INK, True)
        c.text(24, 90, 'the two scales show how the weight is shared', 29, GRY)
        c.text(1216, 50, f'load: {q*100:.0f} cm', 38, ACT, True, 'r')
        c.text(1216, 90, 'in front of the middle', 27, GRY, False, 'r')
        t = 'back scale zero: tipping begins' if back < 0.06 else 'both scales carry: it stands'
        c.text(1190, 540, t, 36, ACT if back < 0.06 else GRN, True, 'r')
        fr.append(c.arr())
    j = int(N * 0.34)
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part1_topic1_scales.gif', 16, 64, dither='none', hold_first=14)

# FIGURE A5_part1_topic1_lever.gif
#        A5, part 1, slide 8 "Far out, a small weight becomes strong" | A5.1 Loads and balance
#        only this one: python3 A5/A5_part1_animations_balance_and_ground.py lever
if do('lever'):
    W, H = 1240, 560
    N = 110
    fr = []
    s = 480
    for k in range(N):
        u = k / N
        d = 0.30 + 0.70 * (ease(u / 0.55) if u < 0.80 else 1 - ease((u - 0.82) / 0.17))
        big, small = 5 * G9 * 0.20, 1 * G9 * d
        a = -0.13 * min(1, (big - small) / 2.0)
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        o = (470, 330)
        R = lambda x, y: (o[0] + x * c_(a) - y * s_(a), o[1] + x * s_(a) + y * c_(a))
        c.line([o, (o[0] - 60, o[1] + 130), (o[0] + 60, o[1] + 130)], GRY, 4, close=True, fill=LINE)
        c.line([(120, o[1] + 132), (1120, o[1] + 132)], GRY, 5)
        c.line([R(-0.42 * s, 0), R(1.12 * s, 0)], INK, 14)
        c.circ(*o, 13, fill=AMB)
        kc = c.c
        for x, m, col, sz in ((-0.20, 5, ACT, 104), (d, 1, SENSE, 62)):
            kc.save()
            kc.translate(*R(x * s, 0))
            kc.rotate(a)
            c.rrect(-sz / 2, -7 - sz, sz, sz, 8, fill=col)
            c.text(0, -sz / 2 + 4, f'{m} kg', 34 if sz > 80 else 26, WHITE, True, 'c')
            kc.restore()
        c.text(24, 50, 'A plank on an edge', 35, INK, True)
        c.text(24, 90, 'the small weight walks outwards', 29, GRY)
        c.text(60, 512, f'49 N × 0.20 m = {big:.1f} Nm', 34, ACT, True)
        c.text(1190, 512, f'9.8 N × {d:.2f} m = {small:.1f} Nm', 34, SENSE, True, 'r')
        if abs(big - small) < 0.12:
            c.text(1216, 50, 'balance', 40, GRN, True, 'r')
        fr.append(c.arr())
    j = int(N * 0.66)
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part1_topic1_lever.gif', 16, 64, dither='none', hold_first=20)

# FIGURE A5_part1_topic1_com_mast.gif
#        A5, part 1, slide 11 "Heavy parts pull the centre towards themselves" | A5.1 Loads and balance
#        only this one: python3 A5/A5_part1_animations_balance_and_ground.py com
if do('com'):
    W, H = 1240, 620
    N = 100
    fr = []
    s = 400
    for k in range(N):
        u = k / N
        h = 0.2 + 1.0 * (0.5 - 0.5 * c_(2 * pi * u))
        h = round(h, 2)  # the height that is shown, so that the sum on the right can be checked by hand
        z = (12 * 0.093 + 5 * h) / 17
        c = Cv(W, H)
        c.rrect(1, 1, 600, H - 2, 18, fill=LT)
        c.rrect(621, 1, 618, H - 2, 18, fill=LT)
        x, y = 210, 570
        c.line([(30, y), (570, y)], GRY, 5)
        c.rrect(x - 5, y - 1.30 * s, 10, 1.15 * s, 3, fill=GRY)
        c.rrect(x - 0.2 * s, y - 0.155 * s, 0.4 * s, 0.10 * s, 8, fill=SENSE)
        [(c.circ(x + q * s, y - 0.06 * s, 0.06 * s, fill=INK), c.circ(x + q * s, y - 0.06 * s, 0.022 * s, fill=AMB)) for q in (-0.15, 0.15)]
        c.rrect(x - 40, y - h * s - 32, 80, 64, 8, fill=ACT)
        c.text(x, y - h * s + 10, '5 kg', 30, WHITE, True, 'c')
        c.text(x + 58, y - h * s + 10, f'{h*100:.0f} cm', 32, ACT, True)
        com(c, (x, y - z * s), 19)
        c.line([(x + 26, y - z * s), (x + 200, y - z * s)], INK, 3, 1, [6, 8])
        c.text(x + 210, y - z * s + 12, f'{z*100:.0f} cm', 38, INK, True)
        c.text(x - 92, y - 0.09 * s + 6, '12 kg', 28, SENSE, True, 'r')
        X = 645
        c.text(X, 52, 'Average height, each part', 35, INK, True)
        c.text(X, 92, 'counts with its mass', 35, INK, True)
        c.text(X, 190, '12 kg × 9.3 cm', 38, SENSE, True)
        c.text(X, 240, f'+ 5 kg × {h*100:.0f} cm', 38, ACT, True)
        c.line([(X, 262), (X + 330, 262)], INK, 4)
        c.text(X, 306, '17 kg', 38, INK, True)
        c.text(X + 350, 276, f'= {z*100:.0f} cm', 56, INK, True)
        c.text(X, 420, 'The load rises by 100 cm,', 32, GRY)
        c.text(X, 462, 'the centre of mass by 29 cm:', 32, GRY)
        c.text(X, 504, '5 kg are 29% of 17 kg.', 32, GRY)
        fr.append(c.arr())
    j = int(N * 0.34)
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part1_topic1_com_mast.gif', 16, 64, dither='none', hold_first=8)

# FIGURE A5_part1_topic1_brake_scales.gif
#        A5, part 1, slide 15 "Braking moves the weight to the front wheels" | A5.1 Loads and balance
#        only this one: python3 A5/A5_part1_animations_balance_and_ground.py brake
if do('brake'):
    W, H = 1240, 640
    N = 120
    fr = []
    s = 440
    Hc = (12 * 0.0933 + 5 * 0.8) / 17
    lim = G9 * 0.15 / Hc
    for k in range(N):
        u = k / N
        A = 5.6 * (ease(u / 0.62) if u < 0.80 else 1 - ease((u - 0.82) / 0.17))
        c = Cv(W, H)
        c.rrect(1, 1, 740, H - 2, 18, fill=LT)
        c.rrect(761, 1, 478, H - 2, 18, fill=LT)
        x, y = 350, 520
        c.line([(30, y), (710, y)], GRY, 5)
        [c.line([(q, y + 4), (q - 16, y + 24)], GRY, 3) for q in range(60, 710, 40)]
        over = A > lim
        tl = min(0.045, (A - lim) * 0.06) if over else 0
        R = Rob(s, 0.8)
        p, _ = R.draw(c, x, y, tl)
        # pendulum on the mast: shows the direction of "down" for things on board
        kc = c.c
        th = math.atan(A / G9)
        o = (x + 0.15 * s, y)
        a0 = np.array((-0.15 * s, -0.66 * s))
        P0 = np.array(o) + np.array((a0[0] * c_(tl) - a0[1] * s_(tl), a0[0] * s_(tl) + a0[1] * c_(tl)))
        P0 = P0 + np.array((56, 0))
        c.line([tuple(P0 - np.array((56, 0))), tuple(P0)], GRY, 7)
        L = 104
        e = P0 + L * np.array((s_(th), c_(th)))
        c.line([tuple(P0), (P0[0], P0[1] + L)], GRY, 2, 1, [5, 7])
        c.line([tuple(P0), tuple(e)], THINK, 5)
        c.circ(*e, 15, fill=THINK)
        # line of the com in the direction of the pendulum
        d = np.array((s_(th), c_(th)))
        t = (y - p[1]) / d[1]
        g = np.array(p) + d * t
        c.line([p, tuple(g)], THINK, 4, 1, [10, 9])
        c.circ(*g, 10, fill=THINK)
        c.text(24, 50, 'Robot brakes harder and harder', 35, INK, True)
        c.text(24, 90, 'it drives to the right', 29, GRY)
        c.arrow(585, 150, 585 - 24 * A - 1, 150, ACT, 9, 26) if A > 1.2 else None
        c.text(600, 162, 'brake', 30, ACT, True)
        fN = 17 * (0.5 + A * Hc / G9 / 0.30)
        bN = max(0, 17 - fN)
        fN = min(17, fN)
        c.text(785, 52, 'Braking', 35, INK, True)
        c.text(1215, 52, f'{A:.1f} m/s²', 42, ACT, True, 'r')
        c.text(785, 130, 'Weight on the wheels', 32, INK, True)
        for i, (t_, v, col) in enumerate((('back', bN, SENSE), ('front', fN, ACT))):
            yy = 180 + i * 92
            c.text(785, yy + 36, t_, 32, INK)
            c.rrect(870, yy, 220, 48, 6, fill=LINE)
            if v > 0.2:
                c.rrect(870, yy, 220 * v / 17, 48, 6, fill=col)
            c.text(1215, yy + 36, f'{v:.1f} kg', 34, col if v > 0.05 else ACT, True, 'r')
        c.text(785, 430, 'back wheels lift' if over else 'all wheels carry', 42, ACT if over else GRN, True)
        c.text(785, 500, 'Violet: “down” for', 30, THINK)
        c.text(785, 536, 'everything on board.', 30, THINK)
        c.text(785, 584, f'Limit here: {lim:.1f} m/s²', 34, INK, True)
        fr.append(c.arr())
    j = int(N * 0.36)
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part1_topic1_brake_scales.gif', 16, 64, dither='none', hold_first=12)

# FIGURE A5_part1_topic5_slide_or_tip.gif
#        A5, part 1, slide 23 "Does it slide or does it tip?" | A5.5 Terrain
#        only this one: python3 A5/A5_part1_animations_balance_and_ground.py slidetip
if do('slidetip'):
    W, H = 1240, 640
    N = 110
    s = 250
    Hc = (12 * 0.0933 + 5 * 0.8) / 17
    m, L2 = 17.0, 0.15**2 + Hc**2
    Io = 1.978 + m * L2
    fps = 16
    v0 = 2.0

    def run(mu, want=8.8):
        """drive, then brake with 8.8 m/s2; the wheels block only if this is more than the friction allows (2.9 wet, 8.83 dry)"""
        a = min(want, mu * G9)
        x = -1.15
        v = v0
        f = w = 0.0
        out = []
        dt = 1 / (fps * 60)
        slow = 0.42  # slow motion
        for q in range(int(N * 60)):
            out.append((x, f, v, x >= 0)) if q % 60 == 0 else None
            h = dt * slow
            br = x >= 0
            aa = a if br and v > 0 else 0
            v = max(0, v - aa * h)
            x += v * h
            X = -0.15 * c_(f) + Hc * s_(f)
            Y = 0.15 * s_(f) + Hc * c_(f)
            al = (m * aa * Y + m * G9 * X) / Io
            w += al * h
            f += w * h
            if f <= 0:
                f, w = 0.0, max(0.0, w)
                if al < 0:
                    w = 0.0
            if f > 1.36:
                f, w = 1.36, 0.0
        return out

    A, B = run(0.3), run(0.9)
    print('wet: stops after', round(A[-1][0], 2), 'm, tilt', round(math.degrees(max(q[1] for q in A)), 1), '| dry:', round(B[-1][0], 2), round(math.degrees(max(q[1] for q in B)), 1))
    fr = []
    for k in range(N):
        c = Cv(W, H)
        for i, (t, t2, D, col) in enumerate((('Wet floor, friction 0.3', 'grip ends first', A, SENSE), ('Dry floor, friction 0.9', 'balance ends first', B, ACT))):
            y0 = i * 325
            c.rrect(1, y0 + 1, 1238, 311, 18, fill=LT)
            c.text(24, y0 + 44, t, 34, INK, True)
            x, f, v, br = D[k]
            y = y0 + 286
            c.line([(20, y), (1220, y)], (0.35, 0.62, 0.80) if i == 0 else GRY, 7)
            gx = 520
            c.rrect(gx - 3, y - 6, 6, 18, 2, fill=GRN)
            c.text(gx + 14, y - 22, 'brakes from here', 28, GRN, True) if not br else None
            Rob(s, 0.8).draw(c, gx + x * s - 0.15 * s, y, f)
            done = v <= 0
            if br:
                c.text(1216, y0 + 44, ('slides, stops after %.1f m' % x if done else 'the wheels slide') if i == 0 else ('has fallen over' if f > 1.3 else 'tips over'), 36, col, True, 'r')
                if i == 0 and x > 0.02:
                    c.line([(gx, y + 0), (gx + (x) * s, y)], ACT, 7)
        fr.append(c.arr())
    j = N - 1
    write_gif([fr[-1]] * 18 + fr[:], GIF + 'A5_part1_topic5_slide_or_tip.gif', fps, 64, dither='none')

# FIGURE A5_part1_topic5_slip.gif
#        A5, part 1, slide 28 "A pulling wheel always slips a little" | A5.5 Terrain
#        only this one: python3 A5/A5_part1_animations_balance_and_ground.py slip
if do('slip'):
    W, H = 1240, 620
    N = 120
    fr = []
    r = 78
    turns = 1.5
    for k in range(N):
        u = min(1, k / (N * 0.80))
        c = Cv(W, H)
        for i, (sl, t) in enumerate(((0.0, 'Rolls freely: no pull, no slip'), (0.20, 'Pulls hard: slip 20%'))):
            y0 = i * 314
            c.rrect(1, y0 + 1, 1238, 304, 18, fill=LT)
            c.text(24, y0 + 44, t, 34, INK, True)
            y = y0 + 236
            x0 = 130
            D = 2 * pi * r * turns
            x = x0 + D * u * (1 - sl)
            th = 2 * pi * turns * u
            c.line([(20, y), (1220, y)], GRY, 6)
            # marks a coloured tooth prints on the ground
            for q in range(int(turns * 4) + 1):
                if q / 4 <= turns * u + 1e-6:
                    xx = x0 + 2 * pi * r * (q / 4) * (1 - sl)
                    c.rrect(xx - 4, y, 8, 20, 2, fill=ACT)
            c.circ(x, y - r, r, fill=INK)
            c.circ(x, y - r, r * 0.74, fill=LT)
            for q in range(4):
                a = th + q * pi / 2 + pi / 2
                c.line([(x, y - r), (x + r * 0.8 * c_(a), y - r + r * 0.8 * s_(a))], INK, 8)
                c.circ(x + r * 0.87 * c_(a), y - r + r * 0.87 * s_(a), 9, fill=ACT)
            c.circ(x, y - r, 13, fill=AMB)
            if i:
                c.arrow(x + 96, y - r, x + 190, y - r, ACT, 9, 26)
            yy = y0 + 290
            c.text(24, yy, f'wheel turned: {D*u/100*0.1*2:.2f} m' if 0 else f'the wheel turned {u*turns*0.4:.2f} m', 30, INK)
            c.text(700, yy, f'the robot moved {u*turns*0.4*(1-sl):.2f} m', 30, ACT if i else GRN, True)
        fr.append(c.arr())
    write_gif([fr[-1]] * 6 + fr, GIF + 'A5_part1_topic5_slip.gif', 16, 64, dither='none')

# FIGURE A5_part1_topic5_contact.png
#        A5, part 1, slide 30 "The same weight on more area sinks in less" | A5.5 Terrain
#        only this one: python3 A5/A5_part1_animations_balance_and_ground.py contact
if do('contact'):
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
    c.text(24, 50, 'What touches the ground, drawn to the same scale', 35, INK, True)
    c.text(1216, 50, 'tracks: cut off, 60 cm long', 27, GRY, False, 'r')
    e = 13.0  # px per cm
    y = 330
    kc = c.c
    # stiletto heel 1 cm2
    c.rrect(110 - e / 2, y - e / 2, e, e, 3, fill=ACT)
    # four wheels 4 cm2 each
    [c.rrect(300 + dx - e, y + dy - e, 2 * e, 2 * e, 4, fill=ACT) for dx in (-55, 55) for dy in (-75, 75)]
    # paws: four round feet, two carry when trotting -> 30 cm2 together
    rp = math.sqrt(15 / pi) * e
    [c.circ(530 + dx, y + dy, rp, fill=THINK) for dx, dy in ((-55, -70), (55, 70))]
    [c.circ(530 + dx, y + dy, rp, stroke=THINK, w=3) for dx, dy in ((55, -70), (-55, 70))]
    # two shoes 175 cm2 each: 7 x 25 cm
    [c.rrect(745 + dx - 3.5 * e, y - 12.5 * e, 7 * e, 25 * e, 3.4 * e, fill=SENSE) for dx in (-56, 56)]
    # tracks: two of 10 x 60 cm, only a part fits
    kc.save()
    kc.rectangle(905, 84, 320, 425)
    kc.clip()
    for dx in (-72, 72):
        c.rrect(1060 + dx - 5 * e, y - 30 * e, 10 * e, 60 * e, 10, fill=GRN)
        [c.line([(1060 + dx - 5 * e, q), (1060 + dx + 5 * e, q)], LT, 4) for q in range(100, 510, 26)]
    kc.restore()
    for x, t, a, p, col in (
        (110, 'heel', '1 cm²', '5,900', ACT),
        (300, 'four small wheels', '16 cm²', '370', ACT),
        (530, 'dog, trotting', '30 cm²', '110', THINK),
        (745, 'two shoes', '350 cm²', '21', SENSE),
        (1060, 'two tracks', '1,200 cm²', '5', GRN),
    ):
        c.rrect(x - 88, 520, 176, 112, 0.1, fill=LT)
        c.text(x, 548, t, 25, INK, True, 'c')
        c.text(x, 582, a, 28, GRY, False, 'c')
        c.text(x, 620, p + ' kPa', 32, col, True, 'c')
    cv2.imwrite(AS + 'A5_part1_topic5_contact.png', c.arr()[..., ::-1])


def dim(c, a, b, t, off=(0, 0), col=INK, sz=30, al='c'):
    """dimension line with small end marks"""
    a, b = np.array(a, float), np.array(b, float)
    v = (b - a) / np.hypot(*(b - a))
    n = np.array((-v[1], v[0])) * 9
    c.line([tuple(a), tuple(b)], col, 3)
    [c.line([tuple(p - n), tuple(p + n)], col, 3) for p in (a, b)]
    m = (a + b) / 2 + np.array(off)
    c.text(m[0], m[1], t, sz, col, True, al)


# FIGURE A5_part1_robot.png
#        A5, part 1, slide 2 "Four questions for part 1" | opening
#        only this one: python3 A5/A5_part1_animations_balance_and_ground.py robot
if do('robot'):
    W, H = 760, 900
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    s, x, y = 760, 330, 790
    c.line([(40, y), (720, y)], GRY, 5)
    c.rrect(x - 9, y - 0.93 * s, 18, 0.80 * s, 3, fill=GRY)
    c.rrect(x - 0.20 * s, y - 0.155 * s, 0.40 * s, 0.10 * s, 10, fill=SENSE)
    for q in (-0.15, 0.15):
        c.circ(x + q * s, y - 0.06 * s, 0.06 * s, fill=INK)
        c.circ(x + q * s, y - 0.06 * s, 0.022 * s, fill=AMB)
    c.rrect(x - 0.08 * s, y - 0.88 * s, 0.16 * s, 0.16 * s, 8, fill=ACT)
    c.text(x, y - 0.785 * s, '5 kg', 34, WHITE, True, 'c')
    c.text(x + 34, y - 0.092 * s, '12 kg', 30, WHITE, True, 'c')
    c.rrect(x - 14, y - 0.155 * s, 28, 2, 1, fill=SENSE)
    com(c, (x, y - 0.301 * s), 24)
    c.line([(x + 34, y - 0.301 * s), (x + 285, y - 0.301 * s)], INK, 2.5, 1, [8, 8])
    c.line([(x + 80, y - 0.80 * s), (x + 390, y - 0.80 * s)], INK, 2.5, 1, [8, 8])
    dim(c, (x + 385, y), (x + 385, y - 0.80 * s), '80 cm', (-14, -90), sz=32, al='r')
    dim(c, (x + 270, y), (x + 270, y - 0.301 * s), '30 cm', (-14, 20), sz=32, al='r')
    dim(c, (x - 0.15 * s, y + 38), (x + 0.15 * s, y + 38), '30 cm', (0, 42), sz=32)
    c.text(24, 50, 'Our robot', 36, INK, True)
    c.text(24, 90, 'with its load', 29, GRY)
    c.text(x - 40, y - 0.301 * s - 20, 'centre', 29, INK, True, 'r')
    c.text(x - 40, y - 0.301 * s + 14, 'of mass', 29, INK, True, 'r')
    cv2.imwrite(AS + 'A5_part1_robot.png', c.arr()[..., ::-1])

# FIGURE A5_part1_topic1_balance_point.png
#        A5, part 1, slide 10 "One point for the whole weight" | A5.1 Loads and balance
#        only this one: python3 A5/A5_part1_animations_balance_and_ground.py point
if do('point'):
    W, H = 1240, 560
    c = Cv(W, H)
    # ruler of 30 cm and 30 g; eraser of 30 g at its right end, 1.5 cm from the end
    q = (15 * 30 + 28.5 * 30) / 60
    s = 10.4
    for i, (t1, t2) in enumerate((('A ruler', 'balances in the middle'), ('Ruler with eraser', 'balances nearer to the eraser'), ('A ring', 'its point is in the hole'))):
        x0 = i * 418
        panel(c, x0, 404, H, t1, t2)
        cx = x0 + 202
        if i < 2:
            z = 15 if i == 0 else q
            left = cx - 15 * s
            y = 300
            c.rrect(left, y, 30 * s, 20, 4, fill=SENSE)
            [c.line([(left + k * s * 2, y), (left + k * s * 2, y + 9)], WHITE, 2) for k in range(1, 15)]
            if i:
                c.rrect(left + 27 * s, y - 36, 3 * s, 36, 5, fill=ACT)
                c.text(left + 28.5 * s, y - 52, '30 g', 26, ACT, True, 'c')
            c.text(left + 1 * s, y - 16, 'ruler: 30 g', 26, SENSE, True, 'l')
            fx = left + z * s
            c.line([(fx, y + 22), (fx - 26, y + 88), (fx + 26, y + 88)], AMB, 3, close=True, fill=AMB)
            com(c, (fx, y + 10), 19)
            c.text(fx, y + 128, 'finger', 27, DARK, True, 'c')
            c.text(cx, 510, f'at {z:.0f} cm of 30' if i == 0 else f'at {z:.0f} cm of 30', 31, INK, True, 'c')
        else:
            c.circ(cx, 310, 104, stroke=SENSE, w=34)
            com(c, (cx, 310), 19)
            c.text(cx, 510, 'not on the material', 31, INK, True, 'c')
    cv2.imwrite(AS + 'A5_part1_topic1_balance_point.png', c.arr()[..., ::-1])

# FIGURE A5_part1_topic5_board.png
#        A5, part 1, slide 22 "Measure friction with a board and a phone" | A5.5 Terrain
#        only this one: python3 A5/A5_part1_animations_balance_and_ground.py board
if do('board'):
    W, H = 1240, 600
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    a = math.asin(0.40)
    s = 800
    o = np.array((190.0, 500.0))
    u = np.array((c_(a), -s_(a)))
    n = np.array((-s_(a), -c_(a)))
    c.line([(60, 500), (1180, 500)], GRY, 5)
    e = o + u * s
    c.line([tuple(o), tuple(e)], INK, 16)
    c.rrect(e[0] - 34, e[1] + 12, 60, 500 - e[1] - 12, 4, fill=LINE)
    arc(c, tuple(o), 190, 0, a, ACT, 6)
    c.text(o[0] + 205, o[1] - 32, '23.6°', 38, ACT, True)
    dim(c, (e[0] + 70, 500), (e[0] + 70, e[1]), '40 cm', (14, 10), sz=34, al='l')
    m = o + u * s * 0.44 + n * 60
    c.text(m[0] - 130, m[1] - 60, 'board: 100 cm', 34, INK, True, 'r')
    kc = c.c
    # robot with blocked wheels
    kc.save()
    kc.translate(*(o + u * s * 0.52 + n * 8))
    kc.rotate(-a)
    c.rrect(-92, -78, 184, 52, 8, fill=SENSE)
    for q in (-62, 62):
        c.circ(q, -28, 28, fill=INK)
        c.circ(q, -28, 10, fill=AMB)
        c.line([(q - 34, -28), (q + 34, -28)], ACT, 6)
    kc.restore()
    # phone
    kc.save()
    kc.translate(*(o + u * s * 0.84 + n * 8))
    kc.rotate(-a)
    c.rrect(-80, -58, 160, 58, 8, fill=INK)
    c.rrect(-70, -50, 140, 42, 5, fill=WHITE)
    c.text(0, -17, '23.6°', 34, INK, True, 'c')
    kc.restore()
    c.text(24, 50, 'The robot begins to slide at this angle', 35, INK, True)
    c.text(24, 90, 'its wheels are blocked (orange)', 29, GRY)
    c.text(24, 565, 'tan 23.6° = 0.44, so the friction coefficient is 0.44', 34, INK, True)
    cv2.imwrite(AS + 'A5_part1_topic5_board.png', c.arr()[..., ::-1])

# FIGURE A5_part1_topic5_three_frames.png
#        A5, part 1, slide 27 "Three ways to keep the wheels on the ground" | A5.5 Terrain
#        only this one: python3 A5/A5_part1_animations_balance_and_ground.py frames
if do('frames'):
    W, H = 2480, 640
    c = Cv(W, H)
    r = 62
    gnd = lambda q: 42 * math.exp(-((q - 0.0) / 95) ** 2)

    def wheel(p):
        c.circ(*p, r, fill=INK)
        c.circ(*p, 20, fill=AMB)

    for i, (t1, t2) in enumerate((('Three wheels', 'seen from the front and above'), ('A joint in the frame', 'seen from the side'), ('Springs', 'seen from the side'))):
        x0 = i * 834
        panel(c, x0, 812, H, t1, t2 if i else 'seen from above', sz=44)
        cx = x0 + 406
        if i == 0:
            P3 = [(cx - 190, 220), (cx - 190, 520), (cx + 190, 370)]
            c.line(P3, GRN, 7, close=True, fill=(0.80, 0.90, 0.85))
            c.rrect(cx - 235, 270, 470, 200, 26, fill=SENSE, a=0.45)
            for p in P3:
                c.rrect(p[0] - 52, p[1] - 22, 104, 44, 10, fill=INK)
            com(c, (cx - 60, 370), 24)
            c.text(cx + 40, 600, 'three points always touch', 36, INK, True, 'c')
            continue
        base = 560
        ax = [-250, 0, 250]
        hump = lambda q: 78 * math.exp(-((q - 0) / 105) ** 2)

        def wy(X):
            return max(hump(X + d) + math.sqrt(max(0, r * r - d * d)) for d in np.linspace(-r, r, 41))

        xs = np.arange(-385, 386, 6)
        poly(c, [(cx + q, base - hump(q)) for q in xs] + [(cx + 385, 625), (cx - 385, 625)], LINE)
        c.line([(cx + q, base - hump(q)) for q in xs], GRY, 6)
        w = [(cx + a, base - wy(a)) for a in ax]
        if i == 1:
            # a rocker: front wheel on a long beam, middle and back wheel on a short beam that turns in its end
            pv = ((w[0][0] + w[1][0]) / 2, (w[0][1] + w[1][1]) / 2 - 120)
            top = (cx + 60, 250)
            for q in w[:2]:
                c.line([q, pv], AMB, 20)
            c.line([pv, top, w[2]], GRY, 22)
            c.rrect(cx - 190, 170, 440, 66, 14, fill=SENSE)
            [wheel(q) for q in w]
            for q in (pv, top):
                c.circ(*q, 24, fill=WHITE, stroke=INK, w=8)
            c.text(cx + 110, 278, 'joint', 34, INK, True)
            c.text(pv[0] - 40, pv[1] - 6, 'joint', 34, INK, True, 'r')
        else:
            c.line([(cx - 300, 220), (cx + 300, 220)], SENSE, 62)
            for q in w:
                spring(c, q, (q[0], 246), 5, 22, ACT, 9)
            [wheel(q) for q in w]
            c.text(cx + 36, 330, 'pressed short', 29, ACT, True)
    cv2.imwrite(AS + 'A5_part1_topic5_three_frames.png', c.arr()[..., ::-1])
