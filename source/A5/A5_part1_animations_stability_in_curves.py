import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json

A = sys.argv
sys.argv = ['x', 'none']
from A5_part1_animations_2d import *

do = do_(A[1:])

# FIGURE A5_part1_slide12_topic1_curve.gif
#        A5, part 1, slides 14, 17 "A slope can tip a robot that stands still" | A5.1 Loads and balance
#        only this one: python3 A5/A5_part1_animations_stability_in_curves.py curve
if do('curve'):
    W, H = 1240, 640
    N = 120
    fr = []
    s = 430
    h = 0.8
    Hc = (1.12 + 5 * h) / 17
    al_l = math.atan(0.15 / Hc)
    v_l = math.sqrt(G9 * 1.0 * 0.15 / Hc)
    for k in range(N):
        u = k / N
        e = ease(u / 0.62) if u < 0.72 else 1 - ease((u - 0.74) / 0.2)
        c = Cv(W, H)
        # slope
        al = math.radians(31 * e)
        panel(c, 0, 610, H, 'On a slope', 'standing still')
        F = (330, 470)
        t_ = math.tan(al)
        y = lambda x: F[1] + (x - F[0]) * t_
        poly(c, [(24, y(24)), (586, y(586)), (586, 640 - 24), (24, 640 - 24)], LINE)
        c.line([(24, y(24)), (586, y(586))], INK, 6)
        up = al > al_l
        tl = min(0.10, (al - al_l) * 1.4) if up else 0
        R = Rob(s, h)
        p, _ = R.draw(c, F[0] - 0.15 * s, F[1], al + tl)
        q = (p[0], y(p[0]))
        c.line([p, q], ACT if up else GRN, 6, 1, [12, 10])
        c.circ(*q, 12, fill=ACT if up else GRN)
        c.text(586, 46, f'{math.degrees(al):.0f}°', 38, INK, True, 'r')
        c.text(24, 136, 'tips over!' if up else 'stands', 34, ACT if up else GRN, True)
        c.text(24, 604, f'limit {math.degrees(al_l):.0f}°', 34, INK, True)
        # curve, seen from behind
        v = 2.5 * e
        a = v * v / 1.0
        x0 = 630
        panel(c, x0, 610, H, 'In a curve', 'radius 1 m, seen from behind')
        yy = 545
        c.line([(x0 + 30, yy), (x0 + 580, yy)], GRY, 5)
        up = v > v_l
        tl = min(0.10, (a - G9 * 0.15 / Hc) * 0.06) if up else 0
        x = x0 + 250
        p, _ = Rob(s, h).draw(c, x, yy, tl)
        f = x + 0.15 * s
        if a > 0.4:
            c.arrow(p[0], p[1], p[0] + a * 13, p[1], ACT, 6, 18)
        g = (p[0] + a / G9 * (yy - p[1]), yy)
        c.line([p, g], ACT if up else GRN, 6, 1, [12, 10])
        c.line([(x - 0.15 * s, yy + 26), (f, yy + 26)], GRN, 9)
        c.circ(*g, 12, fill=ACT if up else GRN)
        c.text(x0 + 586, 46, f'{v:.1f} m/s', 38, INK, True, 'r')
        c.text(x0 + 586, 130, 'tips over!' if up else 'stands', 34, ACT if up else GRN, True, 'r')
        c.text(x0 + 24, 618, f'limit {v_l:.1f} m/s', 34, INK, True)
        fr.append(c.arr())
    j = int(N * 0.62)
    print('limits', math.degrees(al_l), v_l)
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part1_slide12_topic1_curve.gif', 16, 96, dither='none', hold_first=14)

# FIGURE A5_part1_topic2_play.gif
#        A5, part 1, slide 51 "Half a degree of play is a large error at the hand" | A5.2 Materials and processes
#        only this one: python3 A5/A5_part1_animations_stability_in_curves.py play
if do('play'):
    W, H = 1240, 560
    N = 72
    fr = []
    O = (170, 300)
    s = 960
    for k in range(N):
        a = math.radians(0.25) * s_(2 * pi * k / N) * 24  # from -0.25 to +0.25 degrees: half a degree in all
        c = Cv(W, H)
        panel(c, 0, W, H, 'The shoulder has a play of half a degree', 'drawn 24 times larger')
        for L, t in ((0.3, '2.6 mm'), (0.6, '5.2 mm'), (1.0, '8.7 mm')):
            r = L * s
            b = math.radians(0.25) * 24
            pts = [(O[0] + r * c_(q), O[1] + r * s_(q)) for q in np.linspace(-b, b, 20)]
            c.line(pts, ACT, 9, 0.35)
            c.text(O[0] + r - 6, O[1] + r * s_(b) + 50, t, 36, ACT, True, 'c')
            c.text(O[0] + r - 6, O[1] - r * s_(b) - 26, f'{L:.1f} m', 30, GRY, False, 'c')
        c.rrect(96, 130, 40, 340, 8, fill=INK)
        e = (O[0] + s * c_(a), O[1] + s * s_(a))
        c.line([O, e], SENSE, 20)
        c.circ(*O, 34, fill=INK)
        c.circ(*O, 13, fill=YL)
        for L in (0.3, 0.6, 1.0):
            c.circ(O[0] + L * s * c_(a), O[1] + L * s * s_(a), 13, fill=ACT)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A5_part1_topic2_play.gif', 18, 64, dither='none')
