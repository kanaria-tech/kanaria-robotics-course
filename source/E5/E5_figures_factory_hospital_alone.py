"""New pictures of E5: robot cell, four ways to move boxes, why chance decides, the cable in a building, camera and pixel.
   DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib .venv/bin/python E5/E5_figures_factory_hospital_alone.py [cell ways chance cable camera]"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *

do = do_(sys.argv[1:])


def png(c, name):
    a = c.arr()
    save(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]), AS + name)
    print(name, a.shape)


def person(c, x, y, h, col, a=1):
    """a person from the side or front, feet at y"""
    c.circ(x, y - h * 0.88, h * 0.11, fill=col, a=a)
    c.rrect(x - h * 0.13, y - h * 0.74, h * 0.26, h * 0.40, h * 0.08, fill=col, a=a)
    c.line([(x - h * 0.06, y - h * 0.36), (x - h * 0.06, y)], col, h * 0.09, a)
    c.line([(x + h * 0.06, y - h * 0.36), (x + h * 0.06, y)], col, h * 0.09, a)


def tag(c, x, y, n, col=THINK):
    c.circ(x, y, 25, fill=col)
    c.text(x, y + 11, str(n), 32, WHITE, True, 'c')


# FIGURE E5_topic2_cell.png
#        E5, "An arm is not yet a robot cell" | topic E5.2
if do('cell'):
    c = Cv(1240, 800)
    c.rrect(0, 0, 1240, 800, 18, fill=LT)
    c.rrect(40, 660, 1160, 26, 6, fill=(0.75, 0.79, 0.82))
    # belt with parts
    c.rrect(70, 500, 430, 34, 17, fill=(0.33, 0.41, 0.48))
    for x in (100, 285, 470):
        c.circ(x, 517, 12, fill=(0.75, 0.79, 0.82))
    for x in (120, 455):
        c.rrect(x - 8, 534, 16, 126, 4, fill=(0.33, 0.41, 0.48))
    for x in (100, 205, 310):
        c.rrect(x, 452, 54, 48, 6, fill=AMB)
    # machine or table on the right of the arm
    c.rrect(800, 520, 190, 140, 10, fill=(0.62, 0.68, 0.73))
    c.rrect(828, 472, 54, 48, 6, fill=AMB)
    c.rrect(900, 472, 54, 48, 6, fill=AMB)
    # arm
    J_ = [(640, 560), (560, 330), (430, 270), (430, 372)]
    c.rrect(588, 596, 104, 64, 10, fill=INK)
    for w, col in ((46, SENSE), (0, None)):
        if col:
            c.line(J_[:3], col, w)
            c.line([(640, 600), (640, 560)], col, 56)
            c.line(J_[2:], col, 34)
    for p in J_[:3]:
        c.circ(*p, 30, fill=(0.03, 0.40, 0.42))
        c.circ(*p, 12, fill=WHITE)
    c.rrect(396, 372, 68, 20, 5, fill=INK)
    c.line([(402, 392), (402, 440)], INK, 12)
    c.line([(458, 392), (458, 440)], INK, 12)
    c.rrect(404, 402, 52, 46, 6, fill=AMB)
    # camera on a pole
    c.line([(200, 180), (200, 128), (90, 128), (90, 500)], GRY, 10)
    poly(c, [(200, 200), (90, 446), (330, 446)], (0.27, 0.78, 0.80), 0.18)
    c.rrect(168, 160, 64, 46, 8, fill=INK)
    # cabinet
    c.rrect(1040, 380, 140, 280, 10, fill=THINK)
    c.rrect(1062, 404, 96, 66, 6, fill=(0.86, 0.84, 0.97))
    for i in range(3):
        c.circ(1076 + i * 34, 500, 9, fill=(GRN, AMB, ACT)[i])
    # laser scanner on the floor and its field
    poly(c, [(740, 650), (560, 742), (930, 742)], (0.95, 0.66, 0.23), 0.30)
    c.rrect(716, 622, 50, 36, 8, fill=AMB)
    # person
    person(c, 1010, 770, 230, (0.45, 0.32, 0.25))
    c.rrect(960, 640, 54, 36, 5, fill=INK)
    for x, y, n in ((700, 440, 1), (500, 400, 2), (50, 470, 3), (268, 170, 4), (1200, 372, 5), (690, 742, 6), (1080, 735, 7)):
        tag(c, x, y, n, ACT)
    png(c, 'E5_topic2_cell.png')

# FIGURE E5_topic2_ways.png
#        E5, "400 boxes per day: which way would you choose?" | topic E5.2
if do('ways'):
    c = Cv(1500, 760)
    wood = (0.80, 0.70, 0.58)
    names = ['1  Mobile arm', '2  Conveyor belt', '3  Shelf moves to the table', '4  Person with a trolley']
    for i in range(4):
        x0, y0 = (i % 2) * 758, (i // 2) * 386
        c.rrect(x0 + 2, y0 + 2, 738, 370, 18, fill=LT)
        c.text(x0 + 28, y0 + 52, names[i], 36, (THINK, SENSE, GRN, ACT)[i], True)
        g = y0 + 322
        c.line([(x0 + 28, g), (x0 + 712, g)], (0.70, 0.75, 0.78), 8)
        sx = x0 + 50 if i != 2 else x0 + 440
        # shelf with boxes
        c.rrect(sx, g - 200, 108, 200, 6, fill=wood)
        for r in range(3):
            c.rrect(sx + 8, g - 190 + r * 64, 92, 54, 4, fill=(0.95, 0.92, 0.87))
            for q in range(3):
                c.rrect(sx + 13 + q * 29, g - 164 + r * 64, 24, 26, 3, fill=AMB)
        # table with lorry side
        tx = x0 + 590
        c.rrect(tx, g - 92, 112, 14, 4, fill=(0.45, 0.32, 0.25))
        c.line([(tx + 12, g - 80), (tx + 12, g)], (0.45, 0.32, 0.25), 9)
        c.line([(tx + 100, g - 80), (tx + 100, g)], (0.45, 0.32, 0.25), 9)
        c.rrect(tx + 40, g - 118, 26, 26, 3, fill=AMB)
        if i == 0:
            c.rrect(x0 + 300, g - 66, 132, 50, 12, fill=THINK)
            c.circ(x0 + 326, g - 13, 13, fill=INK)
            c.circ(x0 + 406, g - 13, 13, fill=INK)
            c.line([(x0 + 340, g - 66), (x0 + 340, g - 138), (x0 + 410, g - 168), (x0 + 440, g - 128)], (0.62, 0.68, 0.73), 17)
            c.rrect(x0 + 428, g - 124, 26, 26, 3, fill=AMB)
            c.arrow(x0 + 470, g - 40, x0 + 560, g - 40, GRY, 6, 24)
        if i == 1:
            c.rrect(x0 + 168, g - 96, 412, 26, 13, fill=(0.33, 0.41, 0.48))
            for q in range(5):
                c.rrect(x0 + 196 + q * 80, g - 122, 26, 26, 3, fill=AMB)
            for q in (0, 1, 2):
                c.line([(x0 + 200 + q * 174, g - 72), (x0 + 200 + q * 174, g)], (0.33, 0.41, 0.48), 9)
            c.arrow(x0 + 320, g - 150, x0 + 440, g - 150, GRY, 6, 24)
        if i == 2:
            c.rrect(x0 + 50, g - 200, 108, 200, 6, stroke=(0.62, 0.55, 0.47), lw=4, a=0.55)
            c.arrow(x0 + 180, g - 100, x0 + 400, g - 100, GRY, 6, 26)
            c.text(x0 + 290, g - 122, 'once', 32, GRY, al='c')
        if i == 3:
            person(c, x0 + 300, g, 176, ACT)
            c.line([(x0 + 326, g - 100), (x0 + 372, g - 40)], INK, 8)
            c.rrect(x0 + 362, g - 40, 118, 14, 4, fill=INK)
            c.circ(x0 + 384, g - 14, 13, fill=INK)
            c.circ(x0 + 460, g - 14, 13, fill=INK)
            for q in range(10):
                c.rrect(x0 + 366 + (q % 4) * 28, g - 68 - (q // 4) * 28, 25, 25, 3, fill=AMB)
            c.arrow(x0 + 500, g - 60, x0 + 570, g - 60, GRY, 6, 24)
        if i != 2:
            c.text(x0 + 712, y0 + 52, '30 m', 32, GRY, al='r')
    png(c, 'E5_topic2_ways.png')

# FIGURE E5_topic3_chance.gif
#        E5, "Why chance decides" | topic E5.3
if do('chance'):
    W, H = 1240, 760
    rng = np.random.default_rng(12)
    n = 40
    hard = np.zeros(n, bool)
    hard[rng.permutation(n)[:20]] = True
    # left: a person chooses. The robot gets a hard case with probability 0.2, an easy one with 0.8. right: a coin with equal groups
    order = rng.permutation(n)
    want = np.where(hard, 0.2, 0.8) + 0  # wish of the surgeon to use the robot
    rob1 = np.zeros(n, bool)
    rob1[np.argsort(-(want + rng.normal(0, 0.45, n)))[:20]] = True
    rob2 = np.zeros(n, bool)
    rob2[rng.permutation(n)[:20]] = True
    E_, H_ = (0.55, 0.80, 0.62), (0.45, 0.25, 0.20)
    f1 = [int((hard & r).sum()) for r in (rob1, ~rob1, rob2, ~rob2)]
    print('hard cases: chosen', f1[:2], 'by chance', f1[2:])
    fr = []

    def spots(r, ox):
        """end places: robot group on the left, the other on the right, in a 5 x 4 grid"""
        out = np.zeros((n, 2))
        for grp, gx in ((r, ox + 62), (~r, ox + 340)):
            idx = [i for i in np.where(grp)[0]]
            idx.sort(key=lambda i: hard[i])
            for k, i in enumerate(idx):
                out[i] = (gx + (k % 5) * 44, 440 + (k // 5) * 48)
        return out

    S0 = {}
    for ox in (16, 632):
        S0[ox] = np.array([(ox + 62 + (k % 10) * 52, 158 + (k // 10) * 40) for k in range(n)], float)
    E1 = {16: spots(rob1, 16), 632: spots(rob2, 632)}
    N = 60
    for k in range(N):
        c = Cv(W, H)
        t = k / (N - 1)
        for ox, r, t1, t2, col, f in ((16, rob1, 'A person chooses', 'and takes the robot for the easy cases', ACT, f1[:2]), (632, rob2, 'Chance decides', 'a coin for every patient', SENSE, f1[2:])):
            c.rrect(ox, 16, 592, 728, 16, fill=LT)
            c.text(ox + 24, 62, t1, 36, col, True)
            c.text(ox + 24, 102, t2, 28, GRY)
            c.rrect(ox + 26, 352, 256, 286, 12, fill=WHITE)
            c.rrect(ox + 304, 352, 256, 286, 12, fill=WHITE)
            c.text(ox + 154, 392, 'with robot', 28, INK, True, 'c')
            c.text(ox + 432, 392, 'without robot', 28, INK, True, 'c')
            done = True
            for j, i in enumerate(order):
                u = np.clip((t * 1.25 - 0.02 - 0.0145 * j) / 0.35, 0, 1)
                done &= u >= 1
                p = S0[ox][i] + (E1[ox][i] - S0[ox][i]) * ease(u)
                c.circ(*p, 16, fill=H_ if hard[i] else E_)
            if done:
                c.text(ox + 154, 692, f'{f[0]} of 20 hard', 34, INK, True, 'c')
                c.text(ox + 432, 692, f'{f[1]} of 20 hard', 34, INK, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E5_topic3_chance.gif', 10, 96, 'none', 26)

# FIGURE E5_topic4_cable.png
#        E5, "Fukushima, 2011: a robot on the third floor" | topic E5.4
if do('cable'):
    c = Cv(1240, 760)
    c.rrect(0, 0, 1240, 760, 18, fill=LT)
    wall = (0.33, 0.39, 0.44)
    bx, by, bw, fh = 300, 90, 880, 190
    c.rrect(bx, by, bw, 3 * fh + 10, 4, fill=(0.98, 0.98, 0.99))
    for f in range(4):
        y = by + f * fh
        gap = [(860, 1010), (420, 570), (860, 1010), None][f]
        if f == 0 or gap is None:
            c.line([(bx, y), (bx + bw, y)], wall, 14)
        else:
            c.line([(bx, y), (gap[0], y)], wall, 14)
            c.line([(gap[1], y), (bx + bw, y)], wall, 14)
    c.line([(bx, by), (bx, by + 2 * fh + 60)], wall, 14)
    c.line([(bx + bw, by), (bx + bw, by + 3 * fh)], wall, 14)
    g = by + 3 * fh
    c.line([(40, g + 2), (bx, g + 2)], (0.70, 0.62, 0.52), 14)
    # stairs: ground to second floor on the right, second to third on the left
    st = lambda x, y, dx, n=6: [(x + dx * (k // 2 + k % 2) , y - fh / n * (k // 2)) for k in range(2 * n + 1)]
    A_ = [(860 + 25 * ((k + 1) // 2), g - 7 - (fh / 6) * (k // 2)) for k in range(13)]
    B_ = [(570 - 25 * ((k + 1) // 2), g - fh - 7 - (fh / 6) * (k // 2)) for k in range(13)]
    for q in (A_, B_):
        c.line(q, GRY, 6)
    # cable
    cb = [(120, g - 40), (290, g - 16), (850, g - 16), (1010, g - fh - 22), (1000, g - fh - 24), (590, g - fh - 20), (430, g - 2 * fh - 18), (470, g - 2 * fh - 22), (800, g - 2 * fh - 18)]
    c.line(cb, ACT, 6)
    for x in (680, 716):
        c.rrect(x - 40, g - fh - 40, 34, 34, 4, fill=(0.62, 0.68, 0.73))
    c.circ(1008, g - fh - 24, 32, stroke=ACT, w=7)
    c.text(1012, g - fh - 76, 'the cable is caught', 30, ACT, True, 'c')
    # robot with flippers
    x, y = 850, g - 2 * fh - 8
    c.rrect(x - 62, y - 52, 124, 34, 10, fill=SENSE)
    for dx in (-56, 0, 56):
        c.circ(x + dx, y - 16, 16, fill=INK)
    c.line([(x + 60, y - 18), (x + 104, y - 50)], INK, 20)
    c.line([(x - 60, y - 18), (x - 100, y - 48)], INK, 20)
    c.line([(x, y - 52), (x, y - 104)], INK, 9)
    c.rrect(x - 20, y - 128, 48, 28, 6, fill=INK)
    # team
    c.rrect(48, g - 110, 116, 104, 10, fill=THINK)
    c.rrect(64, g - 94, 84, 50, 5, fill=(0.86, 0.84, 0.97))
    c.text(106, g - 130, 'team', 32, THINK, True, 'c')
    for f in range(3):
        c.text(620, g - f * fh - 142, ('first floor', 'second floor', 'third floor')[f], 27, GRY)
    c.text(620, 734, 'Sketch: the real building looks different', 27, GRY, al='c')
    png(c, 'E5_topic4_cable.png')

# FIGURE E5_G3_camera.png
#        E5, "From a pixel to a place in the field" | E5.G3
if do('camera'):
    c = Cv(1240, 760)
    c.rrect(0, 0, 1240, 760, 18, fill=LT)
    g = 640
    cam = (560, 150)
    f_, h_ = 132.4, 1.02
    s = (g - cam[1]) / h_  # pixels of this drawing per metre
    half = 80 / f_ * h_ * s
    c.rrect(40, g, 1160, 40, 8, fill=(0.80, 0.70, 0.60))
    poly(c, [cam, (cam[0] - half, g), (cam[0] + half, g)], (0.27, 0.78, 0.80), 0.18)
    c.line([(cam[0], cam[1]), (cam[0], g)], GRY, 4, dash=[10, 12])
    c.rrect(cam[0] - 42, cam[1] - 62, 84, 50, 10, fill=INK)
    # picture plane below the lens, drawn larger
    yp = cam[1] + 120
    kp = (yp - cam[1]) / (g - cam[1])
    c.line([(cam[0] - half * kp, yp), (cam[0] + half * kp, yp)], THINK, 8)
    px = 53
    X_ = px / f_ * h_
    wx = cam[0] + X_ * s
    for a in (-0.9, -0.45, 0, 0.45, 0.9):
        c.line([(wx, g), (wx + 40 * s_(a), g - 40 * c_(a))], ACT, 9)
    c.line([cam, (wx, g)], ACT, 5)
    c.circ(cam[0] + X_ * s * kp, yp, 11, fill=ACT)
    c.circ(*cam, 9, fill=WHITE)
    c.text(cam[0] + half * kp + 26, yp + 10, 'picture: 53 pixels from the middle', 30, THINK, True)
    c.arrow(cam[0] + 10, g + 78, wx, g + 78, ACT, 5, 20)
    c.arrow(wx - 10, g + 78, cam[0], g + 78, ACT, 5, 20)
    c.text(wx + 26, g + 88, '%.2f m on the ground' % X_, 32, ACT, True)
    c.arrow(cam[0] - 330, cam[1], cam[0] - 330, g - 4, GRY, 4, 20)
    c.arrow(cam[0] - 330, g - 20, cam[0] - 330, cam[1], GRY, 4, 20)
    c.text(cam[0] - 350, 320, 'height', 30, GRY, al='r')
    c.text(cam[0] - 350, 358, '1.02 m', 34, INK, True, 'r')
    print('53 pixels ->', X_, 'm;  half width of the view', 80 / f_ * h_)
    png(c, 'E5_G3_camera.png')

# FIGURE E5_topic3_forest.png
#        E5, "13 studies together: what changed, what did not" | topic E5.3, E5.G6
if do('forest'):
    import json

    c = Cv(1240, 560)
    c.rrect(0, 0, 1240, 560, 18, fill=LT)
    # mohammed2026, bowel (colorectal) cancer, robot against keyhole surgery by hand: middle, lower and upper end of the 95% interval
    rows = [('Change to open surgery', 0.52, 0.35, 0.78, SENSE), ('Problems afterwards', 0.95, 0.76, 1.19, THINK)]
    X = lambda r: 720 + 380 * math.log(r) / math.log(2)  # logarithmic: half and double are equally far from 1
    c.line([(X(1), 96), (X(1), 372)], INK, 4)
    c.text(X(1), 74, '1 = no difference', 30, INK, True, 'c')
    c.text(X(1) - 150, 130, 'fewer with robot', 28, GRY, al='r')
    c.text(X(1) + 150, 130, 'more with robot', 28, GRY)
    for i, (t, m, lo, hi, col) in enumerate(rows):
        y = 220 + i * 130
        c.text(X(1) + (26 if i == 0 else 165), y - 14 + 24 * (i == 0), t, 32, col, True)
        c.line([(X(lo), y), (X(hi), y)], col, 9)
        for q in (lo, hi):
            c.line([(X(q), y - 16), (X(q), y + 16)], col, 7)
        c.circ(X(m), y, 18, fill=col)
        c.text(X(m) - 34 * i, y + 52, '%.2f' % m, 34, col, True, 'c')
        c.text(X(lo), y - 28, '%.2f' % lo, 27, GRY, al='c')
        c.text(X(hi), y - 28, '%.2f' % hi, 27, GRY, al='c')
    c.line([(X(0.3), 440), (X(2), 440)], GRY, 4)
    for q in (0.33, 0.5, 1, 2):
        c.line([(X(q), 440), (X(q), 452)], GRY, 4)
        c.text(X(q), 486, {0.33: 'one third', 0.5: 'half', 1: 'the same', 2: 'double'}[q], 28, GRY, al='c')
    c.text(620, 536, 'risk with the robot divided by the risk without it', 28, INK, al='c')
    png(c, 'E5_topic3_forest.png')
