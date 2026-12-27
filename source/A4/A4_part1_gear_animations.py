import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from A4_shared_gear_shapes import *

do = do_(sys.argv[1:])

# FIGURE A4_part1_slide25_topic3_planet.gif
#        A4, part 1, slide 35 "Count the turns of a planetary gear" | A4.3 Gears
#        only this one: python3 A4/A4_part1_gear_animations.py planet
if do('planet'):
    W, H = 1240, 640
    pl = Planet()
    N = 240  # one full turn of the carrier, four turns of the sun
    fr = []
    for k in range(N + 1):
        th = 2 * pi * 4 * k / N
        c = Cv(W, H)
        c.rrect(1, 1, 700, H - 2, 18, fill=LT)
        panel(c, 720, 520, H, '18 teeth in the middle', '54 outside, on the ring that stands still')
        pl.draw(c, (350, 320), 9.4, th, LT)
        rows = [('sun: driven by the motor', th, ACT), ('carrier: the output', th / 4, SENSE)]
        for i, (t, a, col) in enumerate(rows):
            y = 190 + i * 190
            c.circ(810, y + 40, 58, fill=WHITE, stroke=col, w=7)
            c.line([(810, y + 40), (810 + 46 * c_(a), y + 40 - 46 * s_(a))], col, 9)
            c.text(890, y + 20, t.split(': ')[0], 34, col, True)
            c.text(890, y + 56, t.split(': ')[1], 30, GRY)
            c.text(890, y + 96, f'{a/(2*pi):.2f} turns', 32, INK, True)
        c.text(744, 600, 'ratio = 1 + 54 / 18 = 4', 38, INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A4_part1_slide25_topic3_planet.gif', 20, 48, dither='none', hold_last=24)

# FIGURE A4_part1_slide26_topic3_harm.gif
#        A4, part 1, slide 36 "Strain wave gear: a cup that bends" | A4.3 Gears
#        only this one: python3 A4/A4_part1_gear_animations.py harm
if do('harm'):
    W, H = 1240, 640
    N = 120
    fr = []
    for k in range(N):
        ph = 2 * pi * k / N * 1.0
        sc = 9.2
        o = (350, 320)
        F, Cc, ro = flex(ph)
        c = Cv(W, H)
        c.rrect(1, 1, 700, H - 2, 18, fill=LT)
        panel(c, 720, 520, H, 'A gear that is bent', 'the thin cup has 2 teeth fewer')
        c.circ(*o, 33.6 * sc, fill=INK)
        dr(c, Cc, o, sc, LT)
        dr(c, F, o, sc, SENSE)
        e = [((28.0 + 0.95 * c_(2 * (t - ph))) * c_(t), (28.0 + 0.95 * c_(2 * (t - ph))) * s_(t)) for t in np.linspace(0, 2 * pi, 160)]
        dr(c, e, o, sc, LT)
        el = []
        for t in np.linspace(0, 2 * pi, 160):
            x, y = 28.5 * c_(t), 22.6 * s_(t)
            el.append(rot((x, y), ph))
        dr(c, el, o, sc, AMB)
        c.circ(*o, sc * 5, fill=LT)
        c.circ(*o, sc * 3, fill=INK)
        q = rot((21, 0), ph)
        c.circ(o[0] + q[0] * sc, o[1] - q[1] * sc, 12, fill=INK)
        r_ = 29.0
        m = (o[0] + (r_ - 0.6) * sc * c_(ro + pi / 2), o[1] - (r_ - 0.6) * sc * s_(ro + pi / 2))
        c.circ(*m, 13, fill=ACT, stroke=WHITE, w=3)
        for i, (t, t2, a, col) in enumerate((('oval: driven by the motor', '', ph, AMB), ('thin steel cup: the output', '', ro, SENSE))):
            y = 190 + i * 190
            c.circ(810, y + 40, 58, fill=WHITE, stroke=col, w=7)
            a_ = a + (pi / 2 if i else 0)
            c.line([(810, y + 40), (810 + 46 * c_(a_), y + 40 - 46 * s_(a_))], col if i else (0.75, 0.50, 0.10), 9)
            c.text(890, y + 20, t.split(': ')[0], 34, INK if not i else col, True)
            c.text(890, y + 56, t.split(': ')[1], 30, GRY)
            c.text(890, y + 96, mi(f'{a/(2*pi):.3f} turns').replace('−0.000', '0.000'), 32, INK, True)
        c.text(744, 600, '60 / (62 − 60) = 30 turns for one', 36, INK, True)
        fr.append(c.arr())
    fr = fr[-1:] * 0 + fr
    write_gif(fr, GIF + 'A4_part1_slide26_topic3_harm.gif', 20, 48, dither='none')

# FIGURE A4_part1_slide27_topic3_cyclo.gif
#        A4, part 1, slide 37 "Cycloidal gear: a disc that wobbles" | A4.3 Gears
#        only this one: python3 A4/A4_part1_gear_animations.py cyclo
if do('cyclo'):
    W, H = 1240, 640
    N = 132
    fr = []
    Np = 12
    E_ = 1.35
    D = cyclo(Np)
    hol = 17.0
    rh = 4.0
    for k in range(N):
        ph = 2 * pi * k / N
        sc = 8.6
        o = (350, 320)
        c = Cv(W, H)
        c.rrect(1, 1, 700, H - 2, 18, fill=LT)
        panel(c, 720, 520, H, 'A disc that wobbles', '12 pins, 11 waves')
        c.circ(*o, 34.8 * sc, fill=INK)
        c.circ(*o, 33.0 * sc, fill=LT)
        a = -ph / (Np - 1)
        cen = (o[0] + E_ * sc * c_(ph), o[1] - E_ * sc * s_(ph))
        dr(c, rotp(D * np.array([1, 1]), a), cen, sc, SENSE)
        for i in range(Np):
            t = 2 * pi * i / Np
            c.circ(o[0] + 30 * sc * c_(t), o[1] - 30 * sc * s_(t), 2.6 * sc, fill=(0.55, 0.61, 0.67))
        for i in range(6):
            t = 2 * pi * i / 6 + a
            c.circ(cen[0] + hol * sc * c_(t), cen[1] - hol * sc * s_(t), rh * sc, fill=LT)
            c.circ(o[0] + hol * sc * c_(t), o[1] - hol * sc * s_(t), (rh - E_) * sc, fill=ACT)
        c.circ(*cen, 7.5 * sc, fill=LT)
        c.circ(*cen, 6.6 * sc, fill=AMB)
        c.circ(*o, 2.6 * sc, fill=INK)
        for i, (t, ang, col) in enumerate((('eccentric: driven by the motor', ph, AMB), ('pins in the holes: the output', a, ACT))):
            y = 190 + i * 190
            c.circ(810, y + 40, 58, fill=WHITE, stroke=col, w=7)
            c.line([(810, y + 40), (810 + 46 * c_(ang), y + 40 - 46 * s_(ang))], col if i else (0.75, 0.50, 0.10), 9)
            c.text(890, y + 20, t.split(': ')[0], 34, INK if not i else col, True)
            c.text(890, y + 56, t.split(': ')[1], 30, GRY)
            c.text(890, y + 96, mi(f'{ang/(2*pi):.3f} turns').replace('−0.000', '0.000'), 32, INK, True)
        c.text(744, 600, '11 turns for one, backwards', 38, INK, True)
        fr.append(c.arr())
    write_gif(fr[100:] + fr[:100], GIF + 'A4_part1_slide27_topic3_cyclo.gif', 20, 48, dither='none')

# FIGURE A4_part1_slide29_topic3_back.gif
#        A4, part 1, slide 39 "Backlash: a small gap between the teeth" | A4.3 Gears
#        only this one: python3 A4/A4_part1_gear_animations.py back
if do('back'):
    W, H = 1240, 620
    Z = 20
    m = 1.0
    big_ = 1.1
    A_ = inv_gear(Z, bl=big_ / 2 * 1.0)
    g_ = big_ * 1.0 / (Z / 2)
    N = 150
    fr = []
    ti = []
    to = []
    y = 0.0
    lim = g_ / 2
    for k in range(N + 40):
        u = (k % N) / N
        x = 0.42 * s_(2 * pi * u)
        y = min(max(y, x - lim), x + lim)
    for k in range(N):
        u = k / N
        x = 0.42 * s_(2 * pi * u)
        y = min(max(y, x - lim), x + lim)
        ti.append(x)
        to.append(y)
    print('gap deg', math.degrees(g_))
    for k in range(N):
        c = Cv(W, H)
        panel(c, 0, 620, H, 'Two gears with backlash', 'the gap is drawn much too large')
        panel(c, 640, 600, H, 'Angle over time')
        sc = 13.6
        o1, o2 = (165, 330), (165 + 20.0 * sc, 330)
        k_ = c.c
        k_.save()
        k_.rectangle(3, 100, 614, 516)
        k_.clip()
        dr(c, rotp(A_, ti[k]), o1, sc, ACT)
        dr(c, rotp(A_, pi + pi / Z - to[k]), o2, sc, SENSE)
        k_.restore()
        for oo, a in ((o1, ti[k]), (o2, -to[k] + pi / 2 * 0)):
            c.circ(*oo, 34, fill=LT)
            c.circ(oo[0] + 92 * c_(a + pi / 2), oo[1] - 92 * s_(a + pi / 2), 13, fill=WHITE)
        c.text(24, 590, 'motor', 36, ACT, True)
        c.text(596, 590, 'output', 36, SENSE, True, 'r')
        X = lambda j: 672 + 540 * j / N
        Y = lambda v: 320 - v * 430
        c.line([(672, 320), (1212, 320)], LINE, 3)
        j = range(0, k + 1)
        if k > 1:
            c.line([(X(i), Y(ti[i])) for i in j], ACT, 6)
            c.line([(X(i), Y(to[i])) for i in j], SENSE, 6)
        st = k > 0 and abs(to[k] - to[k - 1]) < 1e-9
        c.text(664, 590, 'output stands still' if st else 'output follows', 36, INK if st else SENSE, True)
        fr.append(c.arr())
    (
        write_gif(fr[60:] + fr[:60], GIF + 'A4_part1_slide29_topic3_back.gif', 18, 48, dither='none')
        if 0
        else write_gif([fr[-1]] * 20 + fr, GIF + 'A4_part1_slide29_topic3_back.gif', 18, 48, dither='none')
    )

# FIGURE A4_part1_slide28_topic3_other.gif
#        A4, part 1, slide 38 "When the motor sits somewhere else" | A4.3 Gears
#        only this one: python3 A4/A4_part1_gear_animations.py other
if do('other'):
    W, H = 1240, 640
    N = 80
    fr = []
    for k in range(N):
        u = k / N
        c = Cv(W, H)
        th = 2 * pi * u
        # belt
        panel(c, 0, 610, 312, 'Belt', 'far apart, quiet, a little elastic')
        a, b = (150, 200), (470, 200)
        r1, r2 = 36, 72
        al = math.asin((r2 - r1) / 320)
        n1 = (s_(al), c_(al))
        for sg in (1, -1):
            p = (a[0] - r1 * s_(al) * 1, a[1] - sg * r1 * c_(al))
            q = (b[0] - r2 * s_(al), b[1] - sg * r2 * c_(al))
            c.line([p, q], INK, 11)
            s = (u * 10) % 1  # 10 of the 7 distances = 72 x 2 pi: the belt is as fast as the rim of the wheels
            [
                c.circ(
                    p[0] + (q[0] - p[0]) * (((j + (s if sg > 0 else 1 - s)) / 7) % 1),
                    p[1] + (q[1] - p[1]) * (((j + (s if sg > 0 else 1 - s)) / 7) % 1),
                    4,
                    fill=AMB,
                )
                for j in range(7)
            ]
        for oo, r, col, t in ((a, r1, ACT, -th * r2 / r1 * 1.0), (b, r2, SENSE, -th)):
            c.circ(*oo, r + 5, fill=INK)
            c.circ(*oo, r, fill=col)
            c.line([oo, (oo[0] + r * 0.8 * c_(t), oo[1] - r * 0.8 * s_(t))], WHITE, 7)
            c.circ(*oo, 9, fill=WHITE)
        # cable
        y0 = 328
        panel(c, 0, 610, 312, 'Cable', 'the motor stays in the arm, the finger moves', y=y0)
        d = (110, y0 + 205)
        ang = 0.35 + 0.55 * (1 - c_(th)) / 2 * 1.6
        pj = (450, y0 + 205)
        c.rrect(d[0], y0 + 198, 340, 14, 4, fill=(0.80, 0.84, 0.87))
        s = ang * 34
        c.line([(d[0], d[1] - 34), (pj[0], pj[1] - 34)], ACT, 5)
        c.line([(d[0], d[1] + 34), (pj[0], pj[1] + 34)], ACT, 5)
        c.circ(*d, 34, fill=ACT)
        c.line([d, (d[0] + 28 * c_(-ang * 1.0 - 1), d[1] - 28 * s_(-ang - 1))], WHITE, 6)
        e = (pj[0] + 118 * c_(-ang), pj[1] - 118 * s_(-ang))
        c.line([pj, e], SENSE, 34)
        c.circ(*pj, 34, fill=SENSE)
        c.circ(*pj, 9, fill=WHITE)
        # screw
        panel(c, 630, 610, 312, 'Screw', 'turning becomes pushing, very strong')
        x0, x1 = 690, 1200
        yy = 205
        c.rrect(x0, yy - 13, x1 - x0, 26, 6, fill=(0.62, 0.68, 0.73))
        ps = 26
        nx = 800 + 260 * (1 - c_(th)) / 2
        off = (nx - 800) % ps - ps  # the nut rides on the thread: both move by the same way
        [c.line([(x0 + j * ps + off, yy + 13), (x0 + j * ps + off + 12, yy - 13)], INK, 4) for j in range(int((x1 - x0) / ps) + 2) if x0 < x0 + j * ps + off and x0 + j * ps + off + 12 < x1]
        c.rrect(nx - 44, yy - 44, 88, 88, 10, fill=SENSE)
        c.rrect(nx - 30, yy - 74, 60, 34, 6, fill=AMB)
        c.rrect(646, yy - 40, 48, 80, 8, fill=ACT)
        # rack
        panel(c, 630, 610, 312, 'Rack and pinion', 'turning becomes a straight way', y=y0)
        R_ = 3.0 * 20 / 2
        Z = 20
        ms = 6.2
        cx = 935
        yy = y0 + 178
        xr = ((u * 1.0) * 2 * pi * Z / 2 * ms / (2 * pi)) * 0 + 100 * s_(th)
        G = inv_gear(Z, bl=0.05)
        pt = pi * ms
        yp = yy + Z / 2 * ms
        dr(c, rotp(G, xr / (Z / 2 * ms) + pi / 2), (cx, yy), ms, ACT)
        c.circ(cx, yy, 14, fill=WHITE)
        c.circ(cx + 38 * c_(pi / 2 + xr / (Z / 2 * ms)), yy - 38 * s_(pi / 2 + xr / (Z / 2 * ms)), 7, fill=WHITE)  # rack to the right: the wheel turns counterclockwise
        k_ = c.c
        k_.save()
        k_.rectangle(634, y0 + 4, 602, 304)
        k_.clip()
        teeth = []
        for j in range(-24, 25):
            bx = cx + xr + (j + 0.5) * pt
            teeth += [(bx - pt * 0.5, yp + 7), (bx - pt * 0.32, yp + 7), (bx - pt * 0.14, yp - 6), (bx + pt * 0.14, yp - 6), (bx + pt * 0.32, yp + 7)]
        c.line([(cx - 250 + xr if 0 else teeth[0][0], yp + 40)] + teeth + [(teeth[-1][0], yp + 40)], SENSE, 1, 1, None, True, SENSE)
        k_.restore()
        fr.append(c.arr())
    write_gif(fr, GIF + 'A4_part1_slide28_topic3_other.gif', 18, 48, dither='none')
