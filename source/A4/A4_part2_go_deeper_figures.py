"""Figures of the Go deeper part of lecture A4, part 2 (A4.G11 to A4.G24).

    .venv/bin/python A4/A4_part2_go_deeper_figures.py hit ring sea twist valve braid cups finger third loop dead legs stew toggle
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from A4_part2_drawing import *

do = do_(sys.argv[1:])
W, H = 1240, 600


def page(w=W, h=H):
    c = Cv(w, h)
    c.rrect(1, 1, w - 2, h - 2, 18, fill=LT)
    return c


def dim(c, a, b, t, col=INK, off=(0, -14), al='c', size=34):
    """a measured length between two points"""
    a, b = np.array(a, float), np.array(b, float)
    u = (b - a) / np.hypot(*(b - a))
    n = np.array([-u[1], u[0]]) * 13
    c.line([tuple(a), tuple(b)], col, 4)
    for q in (a, b):
        c.line([tuple(q - n), tuple(q + n)], col, 4)
    m = (a + b) / 2
    c.text(m[0] + off[0], m[1] + off[1], t, size, col, True, al)


# FIGURE A4_part2_G11_hit.png
#        A4, part 2, Go deeper A4.G11 "The hit, calculated" | book: Go deeper, A4.G11
if do('hit'):
    c = page()
    X = 330
    # body with the rotor on its side; the rotor turns only when body and foot come closer (like a wheel on a toothed bar)
    c.rrect(X - 250, 40, 500, 96, 12, fill=(0.62, 0.68, 0.73))
    c.text(X - 120, 100, 'body', 38, INK, True, 'c')
    c.rrect(X + 66, 120, 22, 118, 4, fill=(0.62, 0.68, 0.73))
    yw, r = 238, 64
    bar = X - 14
    c.rrect(bar - 13, 160, 26, 176, 3, fill=INK)
    for q in range(9):
        c.rrect(bar + 11, 166 + q * 19, 11, 9, 1, fill=INK)
    c.circ(bar + 22 + r, yw, r, fill=ACT)
    c.circ(bar + 22 + r, yw, 10, fill=WHITE)
    for q in range(3):
        a = q * 2 * pi / 3 + 0.5
        c.arrow(bar + 22 + r + 40 * c_(a), yw + 40 * s_(a), bar + 22 + r + 40 * c_(a + 0.9), yw + 40 * s_(a + 0.9), WHITE, 6, 16)
    c.text(bar + 22 + 2 * r + 16, yw + 12, 'rotor', 38, ACT, True)
    spring(c, (bar, 336), (bar, 420), 6, 22, AMB, 9, 0.06)
    c.text(bar + 46, 390, 'joint: stiff or a spring', 32, AMBD, True)
    c.rrect(bar - 70, 420, 140, 60, 10, fill=INK)
    c.text(bar, 462, 'foot', 34, WHITE, True, 'c')
    spring(c, (bar, 480), (bar, 546), 5, 18, GRY, 7, 0.05)
    c.text(bar + 46, 526, 'floor, stiffness k', 32, GRY, True)
    c.line([(80, 552), (600, 552)], GRY, 9)
    c.arrow(X - 215, 190, X - 215, 396, THINK, 12, 34)
    c.text(X - 233, 302, 'v', 44, THINK, True, 'r')
    c.text(720, 98, 'm body', 40, INK, True)
    c.text(720, 226, 'm rotor', 40, ACT, True)
    c.text(720, 266, 'as the foot feels it: gear² × rotor / lever²', 30, GRY)
    c.text(720, 304, 'turns when body and foot come closer', 28, GRY)
    c.text(720, 462, 'm foot', 40, INK, True)
    cv2.imwrite(AS + 'A4_part2_G11_hit.png', c.arr()[..., ::-1])

# FIGURE A4_part2_G12_ring.png
#        A4, part 2, Go deeper A4.G12 "Why a wide motor" | book: Go deeper, A4.G12
if do('ring'):
    c = page()
    o = (330, 316)
    R0 = 210
    c.circ(*o, R0, fill=(0.96, 0.74, 0.44))
    c.circ(*o, R0 - 40, fill=LT)
    c.circ(*o, R0 - 40, stroke=INK, w=5)
    c.circ(*o, R0, stroke=INK, w=5)
    c.circ(*o, 9, fill=INK)
    a = 0.55
    e = (o[0] + (R0 - 20) * c_(a), o[1] - (R0 - 20) * s_(a))
    c.arrow(*o, *e, GRN, 7, 26)
    c.text(o[0] + 62, o[1] - 74, 'r', 46, GRN, True, 'r')
    for j in range(6):
        b = j * pi / 3 + 0.18
        p = np.array([o[0] + (R0 - 20) * c_(b), o[1] - (R0 - 20) * s_(b)])
        u = np.array([-s_(b), -c_(b)])
        c.arrow(*(p - 34 * u), *(p + 38 * u), ACT, 9, 26)
    dim(c, (o[0] - R0, 560), (o[0] - R0 + 40, 560), 't', INK, (0, -20))
    c.text(o[0], 54, 'seen from the end', 32, GRY, False, 'c')
    x0, l = 760, 220
    c.rrect(x0, o[1] - R0, l, 2 * R0, 6, fill=(0.96, 0.74, 0.44), stroke=INK, lw=5)
    for q in (-1, 1):
        c.line([(x0, o[1] + q * (R0 - 40)), (x0 + l, o[1] + q * (R0 - 40))], INK, 3, 1, [10, 10])
    dim(c, (x0, 560), (x0 + l, 560), 'l', INK, (l / 2 + 34, 12))
    c.text(x0 + l / 2, 54, 'seen from the side', 32, GRY, False, 'c')
    c.text(1016, 300, 's: push', 36, ACT, True)
    c.text(1016, 340, 'per area', 36, ACT, True)
    cv2.imwrite(AS + 'A4_part2_G12_ring.png', c.arr()[..., ::-1])

# FIGURE A4_part2_G14_sea.png
#        A4, part 2, Go deeper A4.G14 "Controlling a joint with a spring" | book: Go deeper, A4.G14
if do('sea'):
    c = page(W, 420)
    y = 210
    c.line([(60, y + 96), (1180, y + 96)], LINE, 6)
    c.rrect(90, y - 80, 250, 160, 12, fill=ACT)
    c.text(215, y - 8, 'rotor', 40, WHITE, True, 'c')
    c.text(215, y + 38, 'G² J', 40, WHITE, False, 'c')
    spring(c, (340, y), (700, y), 8, 36, AMB, 11, 0.06)
    c.text(520, y - 62, 'spring k', 40, AMBD, True, 'c')
    c.rrect(700, y - 80, 250, 160, 12, fill=INK)
    c.text(825, y - 8, 'arm', 40, WHITE, True, 'c')
    c.text(825, y + 38, 'J arm', 40, WHITE, False, 'c')
    c.arrow(110, y - 118, 320, y - 118, ACT, 9, 28)
    c.text(215, y - 140, 'angle of the motor', 34, ACT, True, 'c')
    c.arrow(720, y - 118, 930, y - 118, INK, 9, 28)
    c.text(825, y - 140, 'angle of the arm', 34, INK, True, 'c')
    c.arrow(1130, y, 962, y, THINK, 10, 30)
    c.text(1050, y - 24, 'load', 36, THINK, True, 'c')
    c.text(620, y + 160, 'turning drawn as sliding: angle = way, torque = force, inertia = mass', 32, GRY, False, 'c')
    cv2.imwrite(AS + 'A4_part2_G14_sea.png', c.arr()[..., ::-1])

# FIGURE A4_part2_G14_twist.png
#        A4, part 2, Go deeper A4.G14, joints that change their stiffness
if do('twist'):
    c = page(W, 560)
    c.line([(620, 40), (620, 520)], LINE, 4)
    for i, (nm, sub, P1, sw, col) in enumerate((('Both muscles at 3 bar', 'soft: 19.5 Nm per radian', 3, 30, SENSE), ('Both muscles at 6 bar', 'stiff: 38.9 Nm per radian', 6, 44, ACT))):
        x0 = 620 * i
        c.text(x0 + 30, 58, nm, 38, INK, True)
        c.text(x0 + 30, 102, sub, 34, col, True)
        o = (x0 + 390, 320)
        c.rrect(x0 + 40, 210, 20, 220, 4, fill=GRY)
        for sg in (-1, 1):
            yy = o[1] + sg * 74
            c.line([(x0 + 60, yy), (o[0], yy)], INK, 7)
            c.rrect(x0 + 96, yy - sw * 0.8, 170, sw * 1.6, sw * 0.6, fill=ACT if P1 == 6 else (0.94, 0.62, 0.48))
        c.circ(*o, 78, fill=SENSE)
        for d in (-0.32 if P1 == 3 else -0.16, 0.32 if P1 == 3 else 0.16):
            c.line([o, (o[0] + 190 * c_(d), o[1] + 190 * s_(d))], (0.70, 0.75, 0.79), 22)
        c.line([o, (o[0] + 190, o[1])], INK, 26)
        c.circ(*o, 14, fill=WHITE)
    c.text(620, 530, 'the same angle, and the same push moves the soft arm twice as far', 34, INK, False, 'c')
    cv2.imwrite(AS + 'A4_part2_G14_twist.png', c.arr()[..., ::-1])

# FIGURE A4_part2_G15_valve.png
#        A4, part 2, Go deeper A4.G15 "Oil and air in numbers" | book: Go deeper, A4.G15
if do('valve'):
    c = page(W, 500)
    c.rrect(60, 130, 180, 120, 12, fill=INK)
    c.text(150, 182, 'pump', 38, WHITE, True, 'c')
    c.text(150, 226, '200 bar', 36, AMB, True, 'c')
    c.line([(258, 190), (540, 190)], AMBD, 34)
    c.line([(700, 190), (960, 190)], (0.96, 0.74, 0.44), 34)
    poly(c, [(540, 130), (620, 190), (540, 250)], INK)
    poly(c, [(700, 130), (620, 190), (700, 250)], INK)
    c.text(620, 104, 'valve', 38, INK, True, 'c')
    c.text(620, 296, 'heats the oil', 36, ACT, True, 'c')
    c.rrect(960, 130, 210, 120, 12, fill=SENSE)
    c.text(1065, 182, 'joint', 38, WHITE, True, 'c')
    c.text(1065, 226, '50 bar', 36, WHITE, True, 'c')
    c.rrect(60, 366, 1110, 70, 8, fill=(0.96, 0.80, 0.74))
    c.rrect(60, 366, 1110 * 0.25, 70, 8, fill=SENSE)
    c.text(74, 412, 'useful: 25%', 36, WHITE, True)
    c.text(74 + 1110 * 0.25, 412, 'heat in the valve: 75%', 36, ACT, True)
    c.text(60, 344, 'power that leaves the pump', 32, GRY)
    cv2.imwrite(AS + 'A4_part2_G15_valve.png', c.arr()[..., ::-1])

# FIGURE A4_part2_G16_braid.png
#        A4, part 2, Go deeper A4.G16 "The braided muscle" | book: Go deeper, A4.G16
if do('braid'):
    c = page()
    c.line([(620, 40), (620, 560)], LINE, 4)
    for i, (nm, al, col) in enumerate((('At rest: 25°', 25.2, SENSE), ('Fully short: 55°', 54.7, ACT))):
        x0 = 620 * i
        a = math.radians(al)
        S = 400  # length of one thread in the drawing, the same in both
        Lz, wd = S * c_(a), S * s_(a)
        c.text(x0 + 30, 58, nm, 40, INK, True)
        xl, yt = x0 + 170, 100
        c.rrect(xl, yt, wd, Lz, 2, fill=WHITE, stroke=GRY, lw=4)
        c.line([(xl, yt + Lz), (xl + wd, yt)], col, 12)
        arc(c, (xl, yt + Lz), 100, pi / 2 - a, pi / 2, INK, 5)
        c.text(xl + 100 * c_(pi / 2 - a / 2) + 6, yt + Lz - 116 * s_(pi / 2 - a / 2), 'α', 42, INK, True, 'c')
        dim(c, (xl - 40, yt), (xl - 40, yt + Lz), 'length', INK, (-14, 12), 'r', 32)
        c.text(xl + wd / 2, yt + Lz + 44, 'once around the tube', 32, GRY, False, 'c')
        c.text(xl + (wd + 16 if wd < 250 else wd / 2 + 34), yt + Lz / 2 + 34, 'thread', 34, col, True)
    c.text(30, 574, 'the wall of the tube, cut open and laid flat. The thread keeps its length', 31, INK)
    cv2.imwrite(AS + 'A4_part2_G16_braid.png', c.arr()[..., ::-1])

# FIGURE A4_part2_G17_cups.png
#        A4, part 2, Go deeper A4.G17 "Friction and suction in detail" | book: Go deeper, A4.G17
if do('cups'):
    c = page(W, 520)
    c.line([(620, 40), (620, 480)], LINE, 4)

    def cupshape(X, Y, w=80):
        k = c.c
        k.new_path()
        k.move_to(X - 20, Y - 74)
        k.line_to(X + 20, Y - 74)
        k.curve_to(X + 28, Y - 36, X + w, Y - 28, X + w, Y)
        k.line_to(X - w, Y)
        k.curve_to(X - w, Y - 28, X - 28, Y - 36, X - 20, Y - 74)
        c.col(INK)
        k.fill()
        c.rrect(X - 14, Y - 128, 28, 60, 4, fill=GRY)

    c.text(30, 54, 'Lift straight up', 38, INK, True)
    c.text(650, 54, 'Move to the side', 38, INK, True)
    for X in (290, 900):
        c.rrect(X - 130, 240, 260, 130, 6, fill=AMB)
        cupshape(X, 240)
        c.arrow(X, 372, X, 470, INK, 12, 32)
        c.text(X + 22, 462, 'weight', 34, INK, True)
    c.arrow(450, 330, 450, 190, ACT, 12, 34)
    c.text(470, 270, 'a', 42, ACT, True)
    c.arrow(1060, 306, 1190, 306, ACT, 12, 34)
    c.text(1120, 284, 'a', 42, ACT, True, 'c')
    c.arrow(800, 226, 868, 226, SENSE, 9, 26)
    c.text(790, 200, 'friction', 34, SENSE, True, 'r')
    c.text(790, 238, 'at the lip', 34, SENSE, True, 'r')
    cv2.imwrite(AS + 'A4_part2_G17_cups.png', c.arr()[..., ::-1])

# FIGURE A4_part2_G19_finger.png
#        A4, part 2, Go deeper A4.G19 "Forces in a finger with one motor" | book: Go deeper, A4.G19
if do('finger'):
    c = page(W, 640)
    S = 5200.0  # pixels per metre
    J1 = np.array([330.0, 540.0])
    a1, a2 = math.radians(90), math.radians(30)
    u1, u2 = np.array([c_(a1), -s_(a1)]), np.array([c_(a2), -s_(a2)])
    J2 = J1 + 0.050 * S * u1
    E = J2 + 0.042 * S * u2
    n1, n2 = np.array([-u1[1], u1[0]]), np.array([-u2[1], u2[0]])
    c.line([(150, 590), (560, 590)], GRY, 12)
    c.line([tuple(J1), tuple(J2)], (0.55, 0.61, 0.66), 44)
    c.line([tuple(J2), tuple(E)], (0.55, 0.61, 0.66), 40)
    r1, r2 = 0.010 * S, 0.0045 * S
    c.circ(*J1, r1, fill=WHITE, stroke=INK, w=6)
    c.circ(*J2, r2 + 6, fill=WHITE, stroke=INK, w=6)
    # tendon on the side of the object
    T = [J1 + n1 * r1 + np.array([0, 70]), J1 + n1 * r1, J2 + n1 * (r2 + 6), J2 + n2 * (r2 + 6), J2 + u2 * 150 + n2 * (r2 + 6)]
    c.line([tuple(p) for p in T], ACT, 7)
    c.arrow(T[0][0], T[0][1] - 24, T[0][0], T[0][1] + 24, ACT, 7, 26)
    c.text(T[0][0] + 22, T[0][1] + 16, 'pull T of the string', 34, ACT, True)
    for p in (J1, J2):
        c.circ(*p, 8, fill=INK)
    # contact forces on the finger
    P1, P2 = J1 + 0.025 * S * u1, J2 + 0.020 * S * u2
    for P_, n_, t in ((P1, n1, 'F₁'), (P2, n2, 'F₂')):
        L_ = 170 if t == 'F₁' else 80
        c.arrow(*(P_ + n_ * (L_ + 30)), *(P_ + n_ * 34), SENSE, 11, 30)
        q = P_ + n_ * (L_ + 62) + (0 if t == 'F₁' else np.array([24, -14]))
        c.text(q[0], q[1] + (4 if t == 'F₂' else 14), t, 40, SENSE, True, 'c')
    dim(c, J1 - n1 * 60, P1 - n1 * 60, 'd₁', INK, (-18, 12), 'r', 38)
    dim(c, J1 - n1 * 160, J2 - n1 * 160, 'L₁', INK, (-18, 12), 'r', 38)
    dim(c, J2 - n2 * 54, P2 - n2 * 54, 'd₂', INK, (-6, -20), 'c', 38)
    c.text(J1[0] - r1 - 14, J1[1] + 34, 'r₁', 38, INK, True, 'r')
    c.text(J2[0] - 44, J2[1] + 12, 'r₂', 38, INK, True, 'r')
    for i, (t, v) in enumerate((('T', '40 N'), ('L₁', '50 mm'), ('d₁, d₂', '25 mm, 20 mm'), ('r₁', '10 mm'), ('r₂', '3 mm or 5 mm'), ('bend of joint 2', '60°'))):
        c.text(800, 130 + 62 * i, t, 36, INK, True)
        c.text(1200, 130 + 62 * i, v, 36, INK, False, 'r')
    cv2.imwrite(AS + 'A4_part2_G19_finger.png', c.arr()[..., ::-1])

# FIGURE A4_part2_G20_third.gif
#        A4, part 2, Go deeper A4.G20 "Counting movements, and when it fails" | book: Go deeper, A4.G20
if do('third'):
    fr = []
    N = 60
    for k in range(N):
        c = Cv(W, 540)
        for i, (nm, sub, sh, col) in enumerate((('Three equal parallel bars', 'it moves', 0, SENSE), ('One pin 10 cm beside', 'it is locked', 0.1, ACT))):
            x0 = 628 * i
            panel(c, x0, 612, 540, nm, '')
            c.text(x0 + 24, 92, sub, 36, col, True)
            th = pi / 2 + (0.42 * s_(2 * pi * k / N) if i == 0 else 0)  # the second frame cannot move
            S = 210  # 1 m
            off = 21 if i else 0  # 10 cm
            O = np.array([x0 + 116, 430.0])
            u = np.array([c_(th), -s_(th)]) * S
            for j in range(3):
                b = O + np.array([j * 190 + (off if j == 1 else 0), 0])
                t = O + np.array([j * 190, 0]) + u
                fixed(c, tuple(b))
                c.line([tuple(b), tuple(t)], ACT if (i and j == 1) else SENSE, 22)
            c.line([tuple(O + u), tuple(O + np.array([380, 0]) + u)], INK, 24)
            for j in range(3):
                pin(c, tuple(O + np.array([j * 190 + (off if j == 1 else 0), 0])))
                pin(c, tuple(O + np.array([j * 190, 0]) + u))
            c.text(x0 + 590, 516, 'formula: 0', 34, GRY, True, 'r')
        fr.append(c.arr())
    write_gif([fr[9]] * 8 + fr[9:] + fr[:9], GIF + 'A4_part2_G20_third.gif', 14, 64, dither='none')

A_, B_, C_, D_ = 78.0, 236.0, 196.0, 252.0


def four(th):
    A = np.array([A_ * c_(th), A_ * s_(th)])
    v = np.array([D_, 0]) - A
    q = np.hypot(*v)
    x = (B_ * B_ - C_ * C_ + q * q) / (2 * q)
    u = v / q
    return A, A + u * x + math.sqrt(B_ * B_ - x * x) * np.array([-u[1], u[0]])


# FIGURE A4_part2_G21_loop.png
#        A4, part 2, Go deeper A4.G21 "A closed loop of four bars, calculated" | book: Go deeper, A4.G21
if do('loop'):
    c = page()
    O = np.array([330.0, 480.0])
    X = lambda p: (O[0] + p[0] * 1.75, O[1] - p[1] * 1.75)
    A, B = four(math.radians(60))
    G = (D_, 0)
    c.line([X((0, 0)), X(G)], GRY, 16)
    fixed(c, X((0, 0)))
    fixed(c, X(G))
    c.line([X(A), X(B)], SENSE, 22)
    c.line([X(G), X(B)], THINK, 22)
    c.line([X((0, 0)), X(A)], ACT, 24)
    [pin(c, X(p), 15) for p in ((0, 0), G, A, B)]
    be = math.atan2(*(B - A)[::-1])
    ps = math.atan2(*(B - np.array(G))[::-1])
    for p, ang, r, t, col in (((0, 0), math.radians(60), 74, 'φ', ACT), (A, be, 120, 'β', SENSE), (G, ps, 74, 'ψ', THINK)):
        q = X(p)
        c.line([q, (q[0] + r + 50, q[1])], (0.62, 0.68, 0.73), 3, 1, [9, 9])
        arc(c, q, r, 0, ang, col, 6)
        c.text(q[0] + (r + 28) * c_(ang / 2), q[1] - (r + 28) * s_(ang / 2) + 14, t, 44, col, True, 'c')
    m = lambda p, q, dx, dy, t, col: c.text((X(p)[0] + X(q)[0]) / 2 + dx, (X(p)[1] + X(q)[1]) / 2 + dy, t, 44, col, True, 'c')
    m((0, 0), A, -46, 6, 'a', ACT)
    m(A, B, -20, -30, 'b', SENSE)
    m(G, B, 46, 0, 'c', THINK)
    m((0, 0), G, 0, 52, 'd', GRY)
    for i, (t, v, col) in enumerate((('a', '78', ACT), ('b', '236', SENSE), ('c', '196', THINK), ('d', '252', GRY))):
        c.text(1000, 180 + 60 * i, t, 42, col, True)
        c.text(1180, 180 + 60 * i, f'{v} mm', 38, INK, False, 'r')
    cv2.imwrite(AS + 'A4_part2_G21_loop.png', c.arr()[..., ::-1])

# FIGURE A4_part2_G21_dead.png
#        A4, part 2, Go deeper A4.G21, the two dead points | book: Go deeper, A4.G21
if do('dead'):
    c = page(W, 520)
    c.line([(620, 40), (620, 440)], LINE, 4)
    for i, (dg, nm) in enumerate((x, f'Crank at {x:.1f}°') for x in Q['dead']):
        x0 = 620 * i
        c.text(x0 + 30, 58, nm, 38, INK, True)
        O = np.array([x0 + 170.0, 350.0])
        X = lambda p: (O[0] + p[0] * 1.2, O[1] - p[1] * 1.2)
        A, B = four(math.radians(dg))
        G = (D_, 0)
        c.line([X((0, 0)), X(G)], GRY, 14)
        fixed(c, X((0, 0)))
        fixed(c, X(G))
        c.line([X(G), X(B)], THINK, 20)
        c.line([X(A), X(B)], SENSE, 20)
        c.line([X((0, 0)), X(A)], ACT, 22)
        [pin(c, X(p)) for p in ((0, 0), G, A, B)]
    c.text(620, 496, 'orange and green lie on one line: a push from the violet bar cannot turn the crank', 32, INK, False, 'c')
    cv2.imwrite(AS + 'A4_part2_G21_dead.png', c.arr()[..., ::-1])


def leg(q, n=240):
    a, b, l, d, ang, px, py, sg = q
    th = np.linspace(0, 2 * pi, n, endpoint=False)
    A = np.stack([a * np.cos(th), a * np.sin(th)], 1)
    G = d * np.array([math.cos(ang), math.sin(ang)])
    v = G - A
    D = np.hypot(*v.T)
    x = (b * b - l * l + D * D) / (2 * D)
    u = v / D[:, None]
    C = A + u * x[:, None] + sg * np.sqrt(b * b - x * x)[:, None] * np.stack([-u[:, 1], u[:, 0]], 1)
    w = (C - A) / b
    return A + w * px + np.stack([-w[:, 1], w[:, 0]], 1) * py, A, G, C


# FIGURE A4_part2_G22_legs.png
#        A4, part 2, Go deeper A4.G22 "Searching for a leg" | book: Go deeper, A4.G22
if do('legs'):
    c = Cv(1820, 700)
    for i, (n, q, sh) in enumerate(Q['legs']):
        x0 = i * 612
        c.rrect(x0 + 1, 1, 594, 698, 18, fill=LT)
        E, A, G, C = leg(q)
        st, lo = np.ptp(E[:, 0]), E[:, 1].max()
        allp = np.r_[E, A, C, G[None]]
        s = min(500 / np.ptp(allp[:, 0]), 440 / np.ptp(allp[:, 1]))
        mid = (allp[:, 0].min() + allp[:, 0].max()) / 2
        X = lambda p: (x0 + 298 + (p[0] - mid) * s, 600 - (lo - p[1]) * s)
        c.line([(x0 + 40, 606), (x0 + 556, 606)], GRY, 5)
        on = E[:, 1] > lo - 0.035 * st
        j0 = next(j for j in range(len(E)) if on[j] and not on[j - 1])  # start of the part on the ground
        P, n_on = np.roll(E, -j0, 0), int(on.sum())
        c.line([X(p) for p in np.r_[P[n_on - 1:], P[:1]]], ACT, 8, 1, [20, 15])
        c.line([X(p) for p in P[:n_on]], SENSE, 11)
        k = int(np.argmin(np.abs(E[:, 0] - (E[:, 0].min() + E[:, 0].max()) / 2) + (~on) * 9))
        poly(c, [X(A[k]), X(C[k]), X(E[k])], GRY, 0.18)
        c.line([X(A[k]), X(C[k]), X(E[k])], GRY, 7, 1, None, True)
        c.line([X(G), X(C[k])], THINK, 12)
        c.line([X((0, 0)), X(A[k])], INK, 14)
        [pin(c, X(p), 11) for p in ((0, 0), G, A[k], C[k])]
        c.circ(*X(E[k]), 15, fill=INK)
        c.text(x0 + 26, 54, ('Best of 60,000 at random', 'After 2,000 small changes', 'After 20,000 small changes')[i], 38, INK, True)
        c.text(x0 + 26, 660, f'on the ground {sh}% of the turn', 38, SENSE, True)
    cv2.imwrite(AS + 'A4_part2_G22_legs.png', c.arr()[..., ::-1])

# FIGURE A4_part2_G23_vectors.png
#        A4, part 2, Go deeper A4.G23 "Parallel robots and their dangerous positions" | book: Go deeper, A4.G23
if do('stew'):
    c = page()
    c.line([(150, 520), (720, 520)], GRY, 26)
    o, p = np.array([420.0, 508.0]), np.array([500.0, 190.0])
    a = np.array([230.0, 508.0])
    t = -0.16
    R_ = np.array([[c_(t), s_(t)], [-s_(t), c_(t)]])
    e1, e2 = p - 210 * np.array([c_(t), -s_(t)]) * -1, p + 210 * np.array([c_(t), -s_(t)]) * -1
    c.line([tuple(e1), tuple(e2)], SENSE, 26)
    b = p + 0.78 * (e2 - p)
    c.line([tuple(a), tuple(b)], ACT, 14)
    for q in (a, b):
        c.circ(*q, 15, fill=INK)
    c.arrow(*o, *(p + (o - p) * 0.03), THINK, 9, 30)
    c.text((o[0] + p[0]) / 2 + 26, (o[1] + p[1]) / 2 + 10, 'p', 48, THINK, True)
    c.arrow(*o, *(a + np.array([22, 0])), INK, 8, 26)
    c.text(330, 494, 'aᵢ', 44, INK, True, 'c')
    d = (b - p) / np.hypot(*(b - p))
    c.arrow(*(p + np.array([0, -26])), *(b + np.array([16, -26])), GRN, 8, 26)
    c.text((p[0] + b[0]) / 2, (p[1] + b[1]) / 2 - 48, 'R bᵢ', 44, GRN, True, 'c')
    m = (a + b) / 2
    c.text(m[0] - 28, m[1] + 4, 'Lᵢ', 48, ACT, True, 'r')
    c.circ(*o, 11, fill=INK)
    c.circ(*p, 11, fill=INK)
    for i, (t1, t2, col) in enumerate((('p, R', 'pose of the plate', THINK), ('aᵢ', 'lower ball, fixed', INK), ('bᵢ', 'upper ball, measured on the plate', GRN), ('Lᵢ', 'length of the leg', ACT))):
        c.text(800, 150 + 92 * i, t1, 42, col, True)
        c.text(800, 188 + 92 * i, t2, 31, GRY)
    cv2.imwrite(AS + 'A4_part2_G23_vectors.png', c.arr()[..., ::-1])

# FIGURE A4_part2_G23_toggle.png
#        A4, part 2, Go deeper A4.G23, two bars near one line | book: Go deeper, A4.G23
if do('toggle'):
    c = Cv(1820, 440)
    for i, (dg, f) in enumerate(((60, '5.8 N'), (30, '10 N'), (10, '29 N'), (2, '143 N'))):
        x0 = i * 458
        c.rrect(x0 + 1, 1, 444, 438, 18, fill=LT)
        a = math.radians(dg)
        L = 178
        t = np.array([x0 + 222.0, 330 - L * s_(a)])
        for sg in (-1, 1):
            g_ = (t[0] + sg * L * c_(a), 330)
            fixed(c, g_, 0.8)
            c.line([g_, tuple(t)], SENSE if dg > 20 else ACT, 18)
            pin(c, g_)
        pin(c, tuple(t))
        c.arrow(t[0], t[1] - 96, t[0], t[1] - 18, INK, 9, 26)
        c.text(t[0] + 16, t[1] - 66, '10 N', 32, INK, True)
        c.text(x0 + 24, 50, f'{dg}°', 40, INK, True)
        c.text(x0 + 420, 424, f'each bar: {f}', 38, SENSE if dg > 20 else ACT, True, 'r')
    cv2.imwrite(AS + 'A4_part2_G23_toggle.png', c.arr()[..., ::-1])
