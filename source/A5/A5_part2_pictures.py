"""New pictures and animations of the deck A5_2 (part 2 of lecture A5).

    DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib .venv/bin/python A5/A5_part2_pictures.py            # all
    DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib .venv/bin/python A5/A5_part2_pictures.py tank turn   # only these
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json

A_ = sys.argv
sys.argv = ['x', 'none']
from A5_part1_animations_2d import *

do = do_(A_[1:])
PIC = ROOT + '/pictures/'
BLU = (0.35, 0.62, 0.83)
WATER = (0.72, 0.84, 0.92)
SKIN = (0.93, 0.72, 0.58)
BOX = (0.80, 0.84, 0.88)


def save(c, name):
    im = c.arr() if hasattr(c, 'arr') else c
    cv2.imwrite(PIC + name + '.png', im[..., ::-1])
    print(name)


def back(W, H):
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    return c


def courier(c, x, y, s=1.0, col=SENSE, face=1):
    """side view, wheels on y, 200 s wide"""
    c.rrect(x - 95 * s, y - 118 * s, 190 * s, 88 * s, 16 * s, fill=col)
    c.rrect(x - 95 * s, y - 136 * s, 190 * s, 24 * s, 9 * s, fill=GRY)
    c.rrect(x + face * 62 * s - 16 * s, y - 100 * s, 32 * s, 26 * s, 7 * s, fill=INK)
    for d in (-60, 0, 60):
        c.circ(x + d * s, y - 25 * s, 25 * s, fill=INK)
        c.circ(x + d * s, y - 25 * s, 9 * s, fill=YL)


# FIGURE A5_part2_topic3_tank.png | A5.3 "Volts, ampere-hours, watt-hours"
if do('tank'):
    W, H = 1240, 640
    c = back(W, H)
    poly(c, [(40, 600), (40, 250), (430, 250), (640, 600)], (0.80, 0.86, 0.80))
    c.rrect(90, 90, 280, 160, 12, fill=WHITE, stroke=INK, lw=7)
    c.rrect(95, 130, 270, 116, 8, fill=BLU)
    c.text(230, 205, 'charge: Ah', 38, WHITE, True, 'c')
    c.line([(365, 232), (440, 232), (655, 575)], INK, 24)
    c.line([(365, 232), (440, 232), (655, 575)], BLU, 14)
    # wheel = motor
    o = (740, 545)
    c.circ(*o, 74, fill=WHITE, stroke=INK, w=7)
    for i in range(8):
        a = i * pi / 4 + 0.2
        c.line([o, (o[0] + 74 * c_(a), o[1] + 74 * s_(a))], INK, 6)
    c.circ(*o, 18, fill=YL)
    c.text(832, 560, 'motor', 36, INK, True)
    c.arrow(505, 598, 505, 260, ACT, 6, 20) if False else None
    c.line([(850, 250), (1040, 250)], GRY, 3, 1, [10, 8])
    c.line([(850, 600), (1040, 600)], GRY, 3, 1, [10, 8])
    c.line([(430, 250), (850, 250)], GRY, 3, 0.6, [10, 8])
    c.arrow(1000, 420, 1000, 258, SENSE, 7, 22)
    c.arrow(1000, 420, 1000, 594, SENSE, 7, 22)
    c.text(1022, 412, 'voltage: V', 38, SENSE, True)
    c.text(1022, 450, 'height', 32, GRY)
    c.text(600, 400, 'power: W', 38, ACT, True)
    c.text(600, 438, 'flow × height', 32, GRY)
    c.text(450, 125, 'energy: Wh', 38, THINK, True)
    c.text(450, 163, 'charge × voltage', 32, GRY)
    c.text(450, 201, 'all the work the water can do', 32, GRY)
    save(c, 'A5_part2_topic3_tank')

# FIGURE A5_part2_topic3_board.png | A5.3 "The board that watches the cells"
if do('board'):
    W, H = 1240, 620
    c = back(W, H)
    for i in range(4):
        x = 50 + i * 118
        c.rrect(x, 330, 96, 210, 12, fill=SENSE)
        c.rrect(x + 32, 312, 32, 20, 5, fill=GRY)
        c.text(x + 48, 445, f'{i+1}', 40, WHITE, True, 'c')
        c.line([(x + 48, 312), (x + 48, 235)], THINK, 5)
    c.text(50, 590, 'cells in a row', 32, INK, True)
    c.rrect(40, 120, 490, 118, 14, fill=THINK)
    c.text(285, 172, 'protection board', 38, WHITE, True, 'c')
    c.text(285, 214, 'measures every cell', 32, WHITE, False, 'c')
    # main wire with switch
    c.line([(500, 435), (610, 435), (610, 330)], INK, 9)
    c.circ(610, 330, 13, fill=INK)
    c.circ(610, 210, 13, fill=INK)
    c.line([(610, 330), (668, 232)], ACT, 11)
    c.line([(610, 210), (610, 120), (760, 120)], INK, 9)
    c.arrow(535, 180, 588, 268, THINK, 6, 20)
    c.text(690, 300, 'opens the switch', 36, ACT, True)
    courier(c, 880, 175, 0.85)
    for i, (t, u) in enumerate((('a cell is too full or too empty', 'charging or driving stops'), ('the current is too large', 'a motor is blocked, a wire is damaged'), ('it is too hot or too cold', 'cells below 0 °C must not be charged'))):
        y = 340 + i * 88
        c.rrect(690, y, 520, 78, 12, fill=WHITE)
        c.text(712, y + 34, t, 32, INK, True)
        c.text(712, y + 65, u, 28, GRY)
    save(c, 'A5_part2_topic3_board')

# FIGURE A5_part2_topic3_way_home.png | A5.3 "Plan the way home, piece by piece"
if do('way'):
    W, H = 1240, 560
    c = back(W, H)
    X = lambda m: 130 + m * 1.43
    gy = lambda m: 170 + (120 * min(m, 400) / 400)
    poly(c, [(X(0) - 70, gy(0)), (X(0), gy(0)), (X(400), gy(400)), (X(700) + 60, gy(400)), (X(700) + 60, 345), (X(0) - 70, 345)], (0.80, 0.86, 0.80))
    c.rrect(X(0) - 72, gy(0) - 92, 74, 92, 5, fill=GRY)
    poly(c, [(X(0) - 84, gy(0) - 90), (X(0) - 35, gy(0) - 135), (X(0) + 14, gy(0) - 90)], ACT)
    c.text(X(0) - 35, gy(0) - 38, 'home', 26, WHITE, True, 'c')
    courier(c, X(700) - 30, gy(400), 0.62, face=-1)
    c.arrow(X(590), gy(400) - 50, X(500), gy(400) - 50, INK, 6, 20)
    for a, b, t, u, col in ((0, 400, '400 m uphill, 119 W', '119 × 400 / 1 / 3600 = 13.2 Wh', ACT), (400, 700, '300 m flat, 66 W', '66 × 300 / 1 / 3600 = 5.5 Wh', THINK)):
        c.line([(X(a) + 6, 372), (X(b) - 6, 372)], col, 9)
        [c.line([(X(q), 356), (X(q), 388)], col, 5) for q in (a + 3, b - 3)]
        c.text((X(a) + X(b)) / 2, 428, t, 36, col, True, 'c')
        c.text((X(a) + X(b)) / 2, 466, u, 30, INK, False, 'c')
    c.text(620, 530, '13.2 + 5.5 + reserve 3.0 = 21.7 Wh', 42, INK, True, 'c')
    c.text(X(480), 125, 'watts × metres / speed / 3600', 34, GRY, False, 'c')
    save(c, 'A5_part2_topic3_way_home')

# FIGURE A5_part2_topic3_danger.png | A5.3 "What can go wrong in a battery"
if do('danger'):
    W, H = 1240, 600
    c = back(W, H)
    L = [('Short circuit', 'metal joins + and −'), ('Too full', 'wrong charger'), ('Damage', 'a fall, a nail'), ('Heat from outside', 'sun, a hot motor')]
    for i, (t, u) in enumerate(L):
        y = 40 + i * 134
        c.rrect(36, y, 400, 112, 14, fill=WHITE)
        c.text(60, y + 48, t, 37, INK, True)
        c.text(60, y + 88, u, 31, GRY)
        c.arrow(446, y + 56, 560, 300 + (y + 56 - 300) * 0.35, GRY, 6, 20)
    c.rrect(575, 215, 220, 170, 85, fill=YL)
    c.text(685, 292, 'the cell', 38, INK, True, 'c')
    c.text(685, 336, 'gets hot', 38, INK, True, 'c')
    c.arrow(800, 300, 905, 300, ACT, 9, 26)
    c.rrect(915, 190, 290, 220, 20, fill=ACT)
    for i, t in enumerate(('It heats itself', 'faster and', 'faster')):
        c.text(1060, 268 + i * 46, t, 38, WHITE, True, 'c')
    k = c.c
    k.set_dash([])
    k.move_to(1060, 185)
    k.curve_to(1050, 60, 720, 60, 690, 205)
    c.col(ACT)
    k.set_line_width(8)
    k.stroke()
    poly(c, [(688, 214), (674, 180), (706, 182)], ACT)
    c.text(875, 78, 'more heat', 34, ACT, True, 'c')
    c.text(1060, 462, 'fire, poisonous smoke', 34, ACT, True, 'c')
    c.text(1060, 504, 'and the next cell', 34, ACT, True, 'c')
    save(c, 'A5_part2_topic3_danger')

# FIGURE A5_part2_topic4_turn.gif | A5.4 "Look at the whole movement"
if do('turn'):
    W, H = 1240, 600
    N = 90
    J = json.load(open(ROOT + '/A5/A5_part2_chart_data.json'))['gap']
    fr = []
    mm = 1.18
    cx, cy = 290, 300
    wall = cx + 225 * mm
    for k in range(N):
        a = 45 - 45 * c_(2 * pi * k / N) if False else (90 * k / N + 45) % 90
        r_ = math.radians(a)
        g = 225 - 150 * (c_(r_) + s_(r_))
        bad = g < 25
        c = back(W, H)
        c.rrect(wall, 60, 46, 480, 4, fill=GRY)
        c.text(wall + 58, 100, 'wall', 32, GRY, True)
        k_ = c.c
        k_.save()
        k_.translate(cx, cy)
        k_.rotate(r_)
        c.rrect(-150 * mm, -150 * mm, 300 * mm, 300 * mm, 10, fill=SENSE)
        c.rrect(-60, -60, 120, 120, 12, fill=(0.03, 0.42, 0.44))
        k_.restore()
        c.text(cx, cy + 12, 'top view', 32, WHITE, True, 'c')
        # nearest corner: the corner with the largest x
        b = pi / 4 - r_
        q = max(((150 * 2**0.5 * c_(b + i * pi / 2), 150 * 2**0.5 * s_(b + i * pi / 2)) for i in range(4)), key=lambda p: p[0])
        px, py = cx + q[0] * mm, cy - q[1] * mm
        c.line([(px, py), (wall, py)], ACT if bad else GRN, 12)
        c.text(cx, 578, f'gap now: {g:.0f} mm', 40, ACT if bad else GRN, True, 'c')
        # chart
        gx, gy, gw, gh = 760, 500, 420, 380
        Xp = lambda q: gx + gw * q / 90
        Y = lambda q: gy - gh * q / 100
        for q in (0, 25, 50, 75, 100):
            c.line([(gx, Y(q)), (gx + gw, Y(q))], LINE, 2)
            c.text(gx - 12, Y(q) + 10, str(q), 28, GRY, False, 'r')
        c.rrect(gx, Y(25), gw, Y(0) - Y(25), 1, fill=ACT, a=0.16)
        c.text(gx, 90, 'gap in mm while the top turns', 34, INK, True)
        for q in (0, 45, 90):
            c.text(Xp(q), gy + 38, f'{q}°', 28, GRY, False, 'c')
        c.text(gx + 14, Y(4), 'a finger is caught', 30, ACT, True)
        c.line([(Xp(u), Y(v)) for u, v in zip(J['a'], J['near'])], INK, 6)
        c.circ(Xp(a), Y(g), 13, fill=ACT if bad else GRN)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A5_part2_topic4_turn.gif', 15, 80, dither='none', hold_first=6)

# FIGURE A5_part2_topic4_edge.png | A5.4 "The same force on a sharp edge"
if do('edge'):
    W, H = 1240, 560
    c = back(W, H)
    for i, (t, a, b, col) in enumerate((('Round and wide', '80 cm²', '2.5 N per cm²', GRN), ('Sharp edge', '0.5 cm²', '400 N per cm²', ACT))):
        x0 = 20 + i * 610
        c.rrect(x0, 20, 590, 520, 14, fill=WHITE)
        c.text(x0 + 28, 72, t, 40, INK, True)
        c.rrect(x0 + 380, 120, 110, 260, 40, fill=SKIN)
        if i == 0:
            c.rrect(x0 + 60, 165, 200, 170, 12, fill=SENSE)
            c.rrect(x0 + 250, 150, 134, 200, 60, fill=YL)
            for q in range(5):
                c.arrow(x0 + 400, 180 + q * 34, x0 + 440, 180 + q * 34, col, 6, 16)
        else:
            c.rrect(x0 + 60, 165, 200, 170, 12, fill=SENSE)
            poly(c, [(x0 + 258, 190), (x0 + 392, 250), (x0 + 258, 310)], INK)
            c.arrow(x0 + 400, 250, x0 + 478, 250, col, 14, 30)
        c.arrow(x0 + 70, 250, x0 + 230, 250, WHITE, 8, 26)
        c.text(x0 + 145, 222, '200 N', 36, WHITE, True, 'c')
        c.text(x0 + 435, 420, 'arm', 32, INK, True, 'c')
        c.text(x0 + 28, 450, 'area ' + a, 34, GRY)
        c.text(x0 + 28, 508, b, 48, col, True)
    save(c, 'A5_part2_topic4_edge')

# FIGURE A5_part2_topic4_breath.gif | A5.4 "A closed box breathes"
if do('breath'):
    W, H = 1240, 510
    N = 110
    r = np.random.default_rng(6)
    D = r.uniform(0, 1, (40, 3))
    fr = []
    for k in range(N):
        u = k / N
        warm = u < 0.42
        T = 15 + 45 * ease(u / 0.38) if warm else 60 - 45 * ease((u - 0.44) / 0.46)
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=(0.99, 0.95, 0.86) if warm else (0.86, 0.90, 0.96))
        bx, by, bw, bh = 110, 170, 460, 300
        lv = 0 if warm else 34 * ease((u - 0.60) / 0.35)
        c.rrect(bx, by, bw, bh, 16, fill=WHITE, stroke=INK, lw=14)
        for i in range(14):
            rad = 8 + 10 * (T - 15) / 45
            x = bx + 50 + (D[i][0] * 360 + 40 * s_(2 * pi * (u * 2 + D[i][1])))
            y = by + 45 + D[i][2] * 190
            c.circ(x, y, 7, fill=mix(BLU, ACT, (T - 15) / 45) if 'mix' in globals() else (ACT if T > 40 else BLU), a=0.55)
        if lv > 1:
            c.rrect(bx + 9, by + bh - 9 - lv, bw - 18, lv, 5, fill=BLU, a=0.8)
        c.rrect(bx + 150, by + 130, 170, 80, 8, fill=GRN if lv < 20 else ACT)
        c.text(bx + 235, by + 181, 'board', 32, WHITE, True, 'c')
        # tiny leak at the right wall, rain drop hangs there
        lx, ly = bx + bw, by + 232
        c.line([(lx - 8, ly), (lx + 8, ly)], WHITE, 12)
        for i in range(5):
            q = ((u * 6 + i / 5) % 1) * 110
            if warm and 0.05 < u < 0.38:
                c.circ(lx + 12 + q, ly, 7, fill=ACT, a=1 - q / 120)
        if not warm:
            c.circ(lx + 26, ly, 17, fill=BLU)
            if u > 0.55:
                for i in range(5):
                    q = ((u * 6 + i / 5) % 1) * 60
                    c.circ(lx + 10 - q, ly + (q / 60) ** 2 * 26, 7, fill=BLU)
        c.text(110, 78, 'The robot works in the sun' if warm else 'Rain and evening', 46, INK, True)
        c.text(110, 128, 'warm air pushes its way out' if warm else 'cool air shrinks and sucks the water in', 36, ACT if warm else (0.12, 0.38, 0.62), True)
        # thermometer and pressure
        c.rrect(860, 130, 46, 340, 23, fill=WHITE, stroke=INK, lw=6)
        h = 300 * (T - 5) / 60
        c.rrect(871, 460 - h, 24, h, 12, fill=ACT if T > 40 else BLU)
        c.text(930, 250, f'{T:.0f} °C', 64, INK, True)
        c.text(930, 295, 'air in the box', 32, GRY)
        c.text(930, 385, 'a box of 10 litres', 32, GRY)
        c.text(930, 425, 'draws in 1.35 litres', 32, INK, True)
        c.text(930, 465, 'every evening', 32, GRY)
        fr.append(c.arr())
    j = int(N * 0.93)
    write_gif(fr[j:] + fr[:j], GIF + 'A5_part2_topic4_breath.gif', 13, 96, dither='none', hold_first=5)

# FIGURE A5_part2_topic4_dry_box.png | A5.4 "How to keep a box dry"
if do('dry'):
    W, H = 1240, 600
    c = back(W, H)
    bx, by, bw, bh = 400, 130, 440, 300
    c.rrect(bx, by, bw, bh, 16, fill=WHITE, stroke=INK, lw=14)
    c.rrect(bx - 22, by - 40, bw + 44, 44, 10, fill=INK)
    c.rrect(bx + 2, by + 2, bw - 4, 14, 5, fill=ACT)
    c.rrect(bx + 110, by + 95, 220, 90, 10, fill=GRN)
    c.rrect(bx + 102, by + 87, 236, 106, 14, stroke=YL, lw=8)
    c.text(bx + 220, by + 151, 'board', 34, WHITE, True, 'c')
    c.rrect(bx + bw - 12, by + 60, 24, 60, 6, fill=THINK)  # vent
    c.circ(bx + 60, by + bh, 12, fill=BLU)  # drain
    for i in range(3):
        c.circ(bx + 60, by + bh + 30 + 24 * i, 7, fill=BLU, a=1 - i * 0.25)
    c.rrect(bx + 290, by + bh - 6, 50, 34, 6, fill=GRY)
    c.line([(bx + 315, by + bh + 28), (bx + 318, by + bh + 90), (bx + 380, by + bh + 118), (bx + 470, by + bh + 60), (bx + 540, by + bh + 40)], INK, 14)
    T = [
        ('1', 'lid like a roof, with a seal', 60, 70, bx + 40, by - 18, ACT),
        ('2', 'a thin coat of', 60, 225, bx + 102, by + 140, YL),
        ('3', 'small hole at the', 60, 440, bx + 48, by + bh, BLU),
        ('4', 'a vent: air may pass,', 900, 190, bx + bw + 12, by + 90, THINK),
        ('5', 'plugs below, cable', 900, 400, bx + 340, by + bh + 12, GRY),
    ]
    U = {'1': '', '2': 'varnish on the board', '3': 'lowest point', '4': 'drops may not', '5': 'with a loop'}
    for n, t, x, y, tx, ty, col in T:
        c.circ(x, y - 11, 23, fill=col)
        c.text(x, y, n, 32, WHITE, True, 'c')
        c.text(x + 36, y, t, 32, INK, True)
        c.text(x + 36, y + 38, U[n], 32, INK, True)
    save(c, 'A5_part2_topic4_dry_box')

# FIGURE A5_part2_topic4_sun.png | A5.4 "The sun heats the box, too"
if do('sun'):
    W, H = 1240, 560
    c = back(W, H)
    c.circ(620, 40, 90, fill=YL)
    for i, (t, col, w, n, tc) in enumerate((('dark lid', INK, '180 W', 9, ACT), ('white lid', WHITE, '50 W', 3, SENSE))):
        x = 310 + i * 620
        for q in range(9):
            xx = x - 180 + q * 45
            c.arrow(xx + (620 - x) * 0.12, 150, xx, 262, YL, 6, 18)
            if q >= n:
                c.arrow(xx + 8, 256, xx + 8 - (620 - x) * 0.10, 180, GRY, 4, 14)
        c.rrect(x - 200, 270, 400, 34, 8, fill=col, stroke=INK, lw=4)
        c.rrect(x - 180, 304, 360, 110, 10, fill=BOX)
        c.rrect(x - 150, 330, 130, 60, 8, fill=GRN)
        c.text(x - 85, 371, '40 W', 34, WHITE, True, 'c')
        c.text(x + 80, 371, 'computer: 40 W' if False else 'electronics', 30, INK, False, 'c')
        for d in (-120, 0, 120):
            c.circ(x + d, 430, 30, fill=INK)
            c.circ(x + d, 430, 10, fill=YL)
        c.text(x, 520, f'{t}: {w} of sun', 40, tc, True, 'c')
    save(c, 'A5_part2_topic4_sun')

# FIGURE A5_part2_topic6_loop.png | A5.6 "What about bars that form a loop?"
if do('loop'):
    W, H = 1240, 600
    c = back(W, H)
    P = lambda x0: dict(A=(x0 + 90, 440), B=(x0 + 170, 200), C=(x0 + 400, 170), D=(x0 + 400, 440))
    for i, t in enumerate(('The real mechanism', 'In the robot file')):
        x0 = 30 + i * 610
        c.rrect(x0 - 10, 20, 590, 560, 14, fill=WHITE)
        c.text(x0 + 14, 70, t, 40, INK, True)
        p = P(x0 + 20)
        c.rrect(p['A'][0] - 60, 440, 440, 40, 8, fill=GRY)
        c.line([p['A'], p['B']], SENSE, 28)
        C2 = p['C'] if i == 0 else (p['C'][0] + 10, p['C'][1] + 6)
        c.line([p['B'], C2], THINK, 28)
        if i == 0:
            c.line([p['C'], p['D']], ACT, 28)
        else:
            Dq = (p['D'][0], p['D'][1])
            tip = (Dq[0] + 40, 214)
            c.line([Dq, tip], ACT, 28)
            c.circ(*tip, 12, fill=ACT)
        for n in ('A', 'B', 'D') + (('C',) if i == 0 else ()):
            c.circ(*p[n], 21, fill=INK)
            c.circ(*p[n], 8, fill=YL)
        if i:
            c.circ(C2[0] + 12, C2[1] + 20, 62, stroke=ACT, w=7)
            c.text(x0 + 14, 122, 'joint 4 cannot be written', 32, ACT, True)
        c.text(x0 + 14, 550, ('4 joints, a closed loop', '3 joints, a tree with two branches')[i], 35, INK, True)
    save(c, 'A5_part2_topic6_loop')

# FIGURE A5_part2_topic6_matrix.png | A5.6 "Which test finds which mistake?"   data: A5_part2_robot_file_tests.json
if do('matrix'):
    J = json.load(open(ROOT + '/A5/A5_part2_robot_file_tests.json'))
    R = [
        ('A name is written wrongly', 'name written wrongly'),
        ('An inertia that cannot exist', 'impossible inertia'),
        ('Drawing in millimetres', 'drawing in millimetres'),
        ('One axis points the wrong way', 'axis points the wrong way'),
        ('A limit in degrees', 'limit in degrees'),
        ('Wheels without collision shape', 'all wheels without collision shape'),
        ('One wheel without it', 'one wheel without collision shape'),
        ('One wheel sits 3 cm too high', 'wheel 3 cm too high'),
        ('3 kg written instead of 30 kg', 'mass 3 instead of 30 kg'),
        ('Inertia “1 1 1” for the lid', 'inertia 1 1 1'),
        ('Inertia in kg mm²', 'inertia in kg mm2'),
    ]
    K = ['1 load', '2 look', '3 move joints', '4 let it stand', '5 add the masses', '6 box of the inertia', '7 drive']
    N = ['load', 'look', 'move', 'stand', 'weigh', 'box', 'drive']
    W, H = 1240, 720
    c = back(W, H)
    x0, dx = 560, 98
    for j, n in enumerate(N):
        c.text(x0 + j * dx, 58, n, 32, INK, True, 'c')
    for i, (t, k) in enumerate(R):
        y = 80 + i * 57
        c.rrect(20, y, 1200, 50, 8, fill=WHITE)
        c.text(40, y + 36, t, 32, INK)
        stop = False
        for j, q in enumerate(K):
            X = x0 + j * dx
            z = J[k].get(q)
            if z is None:
                continue
            if z[1]:
                c.circ(X, y + 25, 6, fill=LINE)
            else:
                c.circ(X, y + 25, 20, fill=GRN)
                c.line([(X - 10, y + 26), (X - 3, y + 34), (X + 11, y + 16)], WHITE, 6)
    save(c, 'A5_part2_topic6_matrix')

# FIGURE A5_part2_G11_circuit.png | A5.G11
if do('circuit'):
    W, H = 1240, 470
    c = back(W, H)
    y = 130
    c.line([(150, y), (1080, y)], INK, 7)
    c.line([(150, 380), (1080, 380)], INK, 7)
    c.line([(150, y), (150, 380)], INK, 7)
    c.rrect(70, 200, 160, 110, 14, fill=SENSE)
    c.text(150, 268, 'U₀', 46, WHITE, True, 'c')
    c.rrect(330, y - 34, 160, 68, 8, fill=WHITE, stroke=ACT, lw=7)
    c.text(410, y + 13, 'R₀', 42, ACT, True, 'c')
    c.line([(640, y), (640, 60), (860, 60), (860, y)], INK, 7)
    c.rrect(640 - 4, y - 5, 228, 10, 1, fill=LT)
    c.line([(640, y), (640, 205), (860, 205), (860, y)], INK, 7)
    c.rrect(680, 28, 140, 62, 8, fill=WHITE, stroke=THINK, lw=7)
    c.text(750, 72, 'R₁', 40, THINK, True, 'c')
    c.rrect(738, 170, 26, 70, 1, fill=LT)
    c.line([(738, 168), (738, 242)], THINK, 9)
    c.line([(764, 168), (764, 242)], THINK, 9)
    c.text(780, 262, 'C₁', 40, THINK, True)
    c.line([(1080, y), (1080, 380)], INK, 7)
    c.circ(1080, 255, 62, fill=WHITE, stroke=INK, w=7)
    c.text(1080, 268, 'motor', 34, INK, True, 'c')
    c.arrow(525, y, 590, y, INK, 7, 26)
    c.text(555, y + 56, 'I', 40, INK, True, 'c')
    c.text(330, 432, 'at once', 34, ACT, True)
    c.text(690, 432, 'after some seconds', 34, THINK, True)
    c.text(60, 432, 'chemistry', 34, SENSE, True)
    save(c, 'A5_part2_G11_circuit')

# FIGURE A5_part2_G15_fuse.png | A5.G15
if do('fuse'):
    W, H = 1240, 480
    c = back(W, H)
    c.rrect(40, 150, 210, 180, 16, fill=SENSE)
    c.text(145, 232, 'battery', 38, WHITE, True, 'c')
    c.text(145, 276, '36 V', 34, WHITE, False, 'c')
    c.line([(250, 240), (560, 240)], INK, 12)
    c.rrect(305, 212, 110, 56, 14, fill=WHITE, stroke=ACT, lw=7)
    c.line([(318, 240), (402, 240)], ACT, 6)
    c.text(360, 190, 'fuse', 36, ACT, True, 'c')
    c.text(360, 316, 'close to', 30, GRY, False, 'c')
    c.text(360, 350, 'the battery', 30, GRY, False, 'c')
    c.rrect(500, 206, 120, 68, 34, fill=INK)
    c.text(560, 190, 'main switch', 34, INK, True, 'c')
    for i, (t, u, col) in enumerate((('motors', 'large, sudden currents', ACT), ('computer', 'own converter and capacitor', THINK), ('sensors', 'own small fuse', SENSE))):
        y = 100 + i * 140
        c.line([(620, 240), (700, 240), (700, y), (810, y)], INK, 8)
        if i:
            c.rrect(728, y - 18, 56, 36, 10, fill=WHITE, stroke=ACT, lw=5)
        c.rrect(810, y - 52, 400, 104, 14, fill=WHITE)
        c.rrect(810, y - 52, 14, 104, 5, fill=col)
        c.text(842, y - 6, t, 38, col, True)
        c.text(842, y + 34, u, 30, GRY)
    save(c, 'A5_part2_G15_fuse')

# FIGURE A5_part2_G18_network.png | A5.G18
if do('network'):
    W, H = 1240, 430
    c = back(W, H)
    N = [('chip', 90, ACT), ('air inside', 400, YL), ('wall inside', 690, GRY), ('wall outside', 900, GRY), ('air outside', 1140, SENSE)]
    y = 215
    for (a, xa, _), (b, xb, _), t, v in zip(N[:-1], N[1:], ('small surface', 'moving air', '', 'air and radiation'), ('large!', '1.07', '0.13', '0.71')):
        c.line([(xa, y), (xb, y)], INK, 6)
        m = (xa + xb) / 2
        w = min(150, (xb - xa) * 0.52)
        c.rrect(m - w / 2, y - 28, w, 56, 7, fill=WHITE, stroke=INK, lw=6)
        c.text(m, y + 11, v, 31, INK, True, 'c')
        c.text(m, y + 72, t, 29, GRY, False, 'c')
    c.text(795, y - 105, '3 mm of plastic', 29, GRY, False, 'c')
    for t, x, col in N:
        c.circ(x, y, 19, fill=col, stroke=INK, w=5)
        c.text(x, y - 60, t, 31, INK, True, 'c')
    c.arrow(90, 395, 90, 245, ACT, 8, 24)
    c.text(112, 385, 'heat, 10 W', 34, ACT, True)
    c.arrow(900, 395, 900, 245, YL, 8, 24)
    c.text(922, 385, 'in the sun: 20 W more', 32, (0.75, 0.48, 0.05), True)
    save(c, 'A5_part2_G18_network')
