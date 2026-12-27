"""More figures of lecture A4, part 1: door, chain, lever, push, FOC axes, load cycle.

    .venv/bin/python A4/A4_part1_more_figures.py door chain lever push axes points
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from A4_shared_gear_shapes import *
import json

do = do_(sys.argv[1:])
W, H = 1240, 640
AMBD = (0.72, 0.47, 0.05)
WOODC = (0.72, 0.50, 0.30)


def ease(u):
    u = min(1, max(0, u))
    return u * u * (3 - 2 * u)


def test(fr, n):
    cv2.imwrite(f'/tmp/robotics/A4/more_{n}.png', np.hstack([fr[int(len(fr) * u)] for u in (0, 0.4, 0.75)])[..., ::-1])


# FIGURE A4_part1_intro_torque_door.gif
#        A4, part 1, opening | "Force and torque: open a door"
#        only this one:  .venv/bin/python A4/A4_part1_more_figures.py door
if do('door'):
    cases = [(0.8, 10, 'at the handle'), (0.4, 20, 'in the middle'), (0.2, 40, 'near the hinge')]
    n1 = 52
    fr = []
    k0 = 26
    o, S = (110, 560), 560  # hinge, pixels per metre
    for kk in range(3 * n1):
        kk = (kk + k0) % (3 * n1)
        i, k = divmod(kk, n1)
        d, F, nm = cases[i]
        u = k / n1
        a = math.radians(8 + 50 * ease((u - 0.12) / 0.62)) * (1 - ease((u - 0.88) / 0.12)) + math.radians(8) * ease((u - 0.88) / 0.12)
        c = Cv(W, H, tuple(v / 255 for v in W255))
        panel(c, 0, 720, H, 'A door, seen from above', nm)
        # wall and floor plan
        c.line([(20, o[1]), (o[0] - 14, o[1])], (0.62, 0.68, 0.73), 26)
        c.line([(o[0] + 0.94 * S, o[1]), (706, o[1])], (0.62, 0.68, 0.73), 26)
        arc(c, o, 0.92 * S, 0, math.radians(62), (0.80, 0.84, 0.87), 3)
        e = (c_(a), s_(a))
        nrm = (s_(a), -c_(a))  # on the screen: from below towards the door
        P = lambda r, q=0: (o[0] + r * S * e[0] + q * s_(a), o[1] - r * S * e[1] + q * c_(a))
        c.line([P(0), P(0.92)], WOODC, 22)
        c.circ(*P(0.86, 18), 9, fill=INK)
        c.circ(*o, 17, fill=INK)
        c.circ(*o, 6, fill=WHITE)
        # distance
        c.line([P(0, -30), P(d, -30)], SENSE, 5)
        for q in (0, d):
            c.line([P(q, -20), P(q, -40)], SENSE, 5)
        m = P(d / 2, -46)
        c.text(m[0], m[1] + 4, f'{d:.1f} m', 34, SENSE, True, 'r')
        # force: the length of the arrow shows the size
        L = 34 + 3.6 * F
        t, f0 = P(d, 14), P(d, 14 + L)
        c.arrow(*f0, *t, ACT, 13, 34)
        c.text(f0[0] + 18, f0[1] - 4 + (0 if f0[1] < 600 else -20), f'{F} N', 38, ACT, True)
        panel(c, 740, 500, H, 'Same door, same turning', '')
        y = 150
        for j, (dd, FF, _) in enumerate(cases):
            on = j == i
            c.rrect(764, y - 44, 452, 104, 14, fill=WHITE if on else (0.93, 0.945, 0.955), stroke=INK if on else None, lw=3)
            al = 1 if on else 0.45
            c.text(784, y + 18, f'{dd:.1f} m', 36, SENSE, True, a=al)
            c.text(892, y + 18, '×', 34, INK, True, a=al)
            c.text(926, y + 18, f'{FF} N', 36, ACT, True, a=al)
            c.text(1030, y + 18, '=', 34, INK, True, a=al)
            c.text(1066, y + 18, '8 Nm', 36, INK, True, a=al)
            y += 122
        c.text(764, 520, 'torque = force × distance', 35, INK, True)
        c.text(764, 562, 'measured from the hinge,', 29, GRY)
        c.text(764, 596, 'at a right angle to the force', 29, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A4_part1_intro_torque_door.gif', 16, 64, dither='none')
    test(fr, 'door')

# FIGURE A4_part1_topic1_loop.png
#        A4, part 1, topic A4.1 | "From a push to a turn"
#        only this one:  .venv/bin/python A4/A4_part1_more_figures.py loop
if do('loop'):
    c = Cv(1240, 600, tuple(v / 255 for v in W255))
    c.rrect(1, 1, 1238, 598, 18, fill=LT)
    c.rrect(40, 130, 190, 330, 10, fill=(0.80, 0.27, 0.21))
    c.rrect(1010, 130, 190, 330, 10, fill=(0.22, 0.42, 0.74))
    c.text(135, 318, 'N', 80, WHITE, True, 'c')
    c.text(1105, 318, 'S', 80, WHITE, True, 'c')
    for y in (170, 295, 420):
        for x0, x1 in ((244, 370), (870, 996)):
            c.arrow(x0, y, x1, y, (0.62, 0.68, 0.73), 4, 16)
    o = (620, 295)
    a = math.radians(14)
    P = lambda r: (o[0] + r * c_(a), o[1] - r * s_(a))
    c.line([P(-190), P(190)], (0.42, 0.48, 0.53), 26)
    c.circ(*o, 24, fill=INK)
    c.circ(*o, 9, fill=WHITE)
    for sg in (1, -1):
        q = P(190 * sg)
        c.circ(*q, 34, fill=AMB, stroke=INK, w=5)
        if sg > 0:
            c.circ(*q, 10, fill=INK)
        else:
            c.line([(q[0] - 17, q[1] - 17), (q[0] + 17, q[1] + 17)], INK, 7)
            c.line([(q[0] - 17, q[1] + 17), (q[0] + 17, q[1] - 17)], INK, 7)
        c.arrow(q[0], q[1] - 40 * sg, q[0], q[1] - 175 * sg, ACT, 15, 38)
        c.text(q[0] + (24 if sg > 0 else -24), q[1] - 120 * sg, 'force', 36, ACT, True, 'l' if sg > 0 else 'r')
    arc(c, o, 88, math.radians(35), math.radians(150), SENSE, 9)
    e = (o[0] + 88 * c_(math.radians(150)), o[1] - 88 * s_(math.radians(150)))
    c.arrow(e[0] + 12, e[1] - 20, e[0] - 9, e[1] + 22, SENSE, 9, 30)
    c.text(o[0], o[1] - 112, 'turns', 36, SENSE, True, 'c')
    c.text(24, 48, 'One loop of wire, seen from its end', 34, INK, True)
    c.text(24, 578, 'dot: current towards you    cross: current away from you', 31, GRY)
    cv2.imwrite(AS + 'A4_part1_topic1_loop.png', c.arr()[..., ::-1])

# FIGURE A4_part1_intro_chain.gif
#        A4, part 1, opening | "From the battery to the floor"
#        only this one:  .venv/bin/python A4/A4_part1_more_figures.py chain
if do('chain'):
    CW, CH = 1820, 560
    xs = [150, 520, 890, 1290, 1650]
    y0 = 250
    names = [('Battery', 'has the energy'), ('Driver', 'switches the current'), ('Motor', 'makes torque'), ('Gear', 'slower and stronger'), ('Wheel', 'pushes the robot')]
    N = 120
    fr = []
    S1, S2 = inv_gear(12, bl=0.06), inv_gear(36, bl=0.06)
    for k in range(N):
        th = 2 * pi * 3 * k / N
        c = Cv(CW, CH, tuple(v / 255 for v in W255))
        c.rrect(1, 1, CW - 2, CH - 2, 18, fill=LT)
        # wires
        for q in (-26, 26):
            c.line([(xs[0] + 80, y0 + q), (xs[1] - 100, y0 + q)], (0.75, 0.62, 0.35), 8)
        for q in (-40, 0, 40):
            c.line([(xs[1] + 100, y0 + q), (xs[2] - 90, y0 + q)], (0.75, 0.62, 0.35), 8)
        for j in range(6):
            u = ((k * 3 / N + j / 6) % 1)
            c.circ(xs[0] + 80 + u * (xs[1] - xs[0] - 180), y0 - 26, 9, fill=AMB)
            c.circ(xs[1] - 100 - u * (xs[1] - xs[0] - 180), y0 + 26, 9, fill=AMB)
        for q in range(3):
            v = c_(th - 2 * pi * q / 3)
            c.circ((xs[1] + xs[2] + 10) / 2 + 60 * v, y0 - 40 + 40 * q, 11, fill=[ACT, SENSE, THINK][q])
        # battery
        x = xs[0]
        c.rrect(x - 82, y0 - 92, 164, 190, 16, fill=INK)
        c.rrect(x - 52, y0 - 112, 36, 24, 5, fill=GRY)
        c.rrect(x + 16, y0 - 112, 36, 24, 5, fill=GRY)
        c.text(x - 34, y0 - 48, '+', 48, WHITE, True, 'c')
        c.text(x + 34, y0 - 48, '−', 48, WHITE, True, 'c')
        c.text(x, y0 + 40, '24 V', 46, AMB, True, 'c')
        # driver board with six switches
        x = xs[1]
        c.rrect(x - 104, y0 - 96, 208, 192, 14, fill=(0.10, 0.42, 0.30))
        for q in range(6):
            on = ((k // 5) + q * 2) % 6 < 3
            c.rrect(x - 88 + 62 * (q % 3), y0 - 80 + 66 * (q // 3), 50, 52, 6, fill=(0.95, 0.66, 0.23) if on else (0.12, 0.15, 0.18))
        c.rrect(x - 44, y0 + 50, 88, 36, 5, fill=(0.12, 0.15, 0.18))
        # motor from the side
        x = xs[2]
        c.rrect(x - 96, y0 - 82, 180, 164, 18, fill=(0.25, 0.31, 0.37))
        for q in range(5):
            c.line([(x - 70 + q * 30, y0 - 64), (x - 70 + q * 30, y0 + 64)], (0.36, 0.43, 0.49), 6)
        c.rrect(x + 84, y0 - 15, 78, 30, 3, fill=(0.72, 0.77, 0.81))
        ym = y0 + 12 * c_(th)
        c.line([(x + 90, ym), (x + 156, ym)], ACT if s_(th) > -0.1 else (0.72, 0.77, 0.81), 5)
        # gear pair
        x = xs[3]
        sc = 5.2
        g1, g2 = (x - 84, y0), (x - 84 + 24 * sc, y0)
        dr(c, rotp(S1, th), g1, sc, ACT)
        dr(c, rotp(S2, pi + pi / 36 - th / 3), g2, sc, SENSE)
        c.circ(*g1, 11, fill=WHITE)
        c.circ(*g2, 20, fill=WHITE)
        m = rot((13.0, 0), -th / 3)
        c.circ(g2[0] + m[0] * sc, g2[1] - m[1] * sc, 10, fill=WHITE)
        # wheel on the floor
        x = xs[4]
        c.line([(x - 130, y0 + 106), (x + 150, y0 + 106)], GRY, 7)
        c.circ(x, y0, 100, fill=INK)
        c.circ(x, y0, 66, fill=(0.80, 0.84, 0.87))
        for q in range(5):
            aa = th / 3 + 2 * pi * q / 5
            c.line([(x, y0), (x + 62 * c_(aa), y0 + 62 * s_(aa))], INK, 9)
        c.circ(x, y0, 16, fill=SENSE)
        c.line([(g2[0] + 19 * sc + 10, y0 - 130), (x, y0 - 130)], (0.8, 0.84, 0.87), 0.1)
        c.arrow(x + 20, y0 - 130, x + 130, y0 - 130, SENSE, 10, 28)
        c.arrow(g2[0] + 19 * sc + 14, y0, x - 108, y0, (0.72, 0.77, 0.81), 12, 26)
        for (nm, t), xx in zip(names, xs):
            c.text(xx, 440, nm, 44, INK, True, 'c')
            c.text(xx, 484, t, 32, GRY, False, 'c')
        c.text((xs[0] + xs[1]) / 2 - 8, 528, 'electricity', 32, AMBD, True, 'c')
        c.line([(60, 518), (190, 518)], AMB, 5)
        c.line([(420, 518), (700, 518)], AMB, 5)
        c.text((xs[3] + xs[4]) / 2 - 220, 528, 'movement', 32, SENSE, True, 'c')
        c.line([(790, 518), (1150, 518)], SENSE, 5)
        c.line([(1335, 518), (1770, 518)], SENSE, 5)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A4_part1_intro_chain.gif', 16, 64, dither='none')
    cv2.imwrite('/tmp/robotics/A4/more_chain.png', fr[0][..., ::-1])

# FIGURE A4_part1_topic3_gear_lever.gif
#        A4, part 1, topic A4.3 | "A gear is a lever that turns"
#        only this one:  .venv/bin/python A4/A4_part1_more_figures.py lever
if do('lever'):
    Z1, Z2 = 12, 36
    S1, S2 = inv_gear(Z1, bl=0.06), inv_gear(Z2, bl=0.06)
    sc = 13.2
    o1 = (150, 330)
    o2 = (o1[0] + (Z1 + Z2) / 2 * sc, 330)
    N = 144
    fr = []
    for k in range(N):
        th = 2 * pi * 3 * k / N
        c = Cv(W, H, tuple(v / 255 for v in W255))
        panel(c, 0, 760, H, 'Two gears touch at one point')
        dr(c, rotp(S1, th), o1, sc, ACT)
        dr(c, rotp(S2, pi + pi / Z2 - th / 3), o2, sc, (0.42, 0.72, 0.73))
        pt = (o1[0] + Z1 / 2 * sc, 330)
        # the two levers, from each centre to the contact
        c.line([o1, pt], WHITE, 13)
        c.line([o2, pt], WHITE, 13)
        c.line([o1, pt], INK, 6)
        c.line([o2, pt], INK, 6)
        for q, r in ((o1, 15), (o2, 17)):
            c.circ(*q, r, fill=INK)
            c.circ(*q, r * 0.4, fill=WHITE)
        for q, r, an in ((o1, 4.1, th + 0.9), (o2, 14.0, -th / 3 + 0.9)):
            m = (q[0] + r * sc * c_(an), q[1] - r * sc * s_(an))
            c.circ(*m, 11, fill=WHITE)
        c.arrow(pt[0], pt[1] + 4, pt[0], pt[1] - 128, AMB, 15, 36)
        c.text(pt[0] + 26, pt[1] - 98, 'same force', 34, INK, True)
        c.text(o1[0], 462, '1 × the lever', 32, INK, True, 'c')
        c.text((o2[0] + pt[0]) / 2 + 8, 382, '3 × the lever', 36, INK, True, 'c')
        c.text(24, 612, 'motor', 38, ACT, True)
        c.text(736, 612, 'output', 38, SENSE, True, 'r')
        panel(c, 780, 460, H, 'What changes?')
        for j, (t, col, a_, b_) in enumerate((('12 teeth', ACT, f'{3 * k / N:.2f} turns', 'torque 1'), ('36 teeth', SENSE, f'{k / N:.2f} turns', 'torque 3'))):
            y = 92 + j * 178
            c.rrect(804, y, 412, 156, 14, fill=WHITE)
            c.text(826, y + 44, t, 35, col, True)
            c.text(826, y + 88, a_, 35, INK, True)
            c.text(826, y + 132, b_, 35, INK, True)
        c.text(804, 494, 'torque × 3', 42, SENSE, True)
        c.text(804, 546, 'speed ÷ 3', 42, ACT, True)
        c.text(804, 598, 'gear ratio 3 : 1', 38, INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A4_part1_topic3_gear_lever.gif', 16, 64, dither='none')
    test(fr, 'lever')

# FIGURE A4_part1_topic3_push.gif and A4_part1_topic3_push_start.png
#        A4, part 1, topic A4.3 | "How heavy does the rotor feel?"
#        only this one:  .venv/bin/python A4/A4_part1_more_figures.py push
if do('push'):
    J, r, F = 5e-5, 0.1, 20.0
    rob = [(10, ACT), (30, SENSE), (100, THINK)]
    M = [40 + 2 * G * G * J / r**2 for G, _ in rob]
    T, HOLD, fps = 3.0, 1.6, 16
    px = 470  # pixels per metre
    fr = []
    n, h = int(T * fps), int(HOLD * fps)
    seq = [T] * h + [i / fps for i in range(n + 1)]

    def draw(t, start=False):
        c = Cv(W, H, tuple(v / 255 for v in W255))
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        c.text(24, 46, 'The same robot of 40 kg, the same push of 20 N for 2 s', 35, INK, True)
        c.text(1216, 46, '' if start else f'{t:.1f} s', 35, INK, True, 'r')
        for j, ((G, col), m) in enumerate(zip(rob, M)):
            y = 222 + j * 186
            c.line([(24, y), (1216, y)], (0.70, 0.75, 0.79), 5)
            s = 0.5 * F / m * min(t, 2.0) ** 2 + (F / m * 2.0 * (t - 2.0) if t > 2 else 0)
            s = 0.5 * F / m * t * t if t <= 2 else 0.5 * F / m * 4 + F / m * 2 * (t - 2)
            x = 250 + s * px * 0.62
            c.line([(250 - 74, y + 12), (250 - 74, y - 130)], GRY, 2, dash=[7, 7])
            c.rrect(x - 74, y - 92, 148, 58, 10, fill=col)
            c.rrect(x - 50, y - 130, 100, 40, 6, fill=(0.75, 0.55, 0.35))
            for q in (-46, 46):
                c.circ(x + q, y - 22, 22, fill=INK)
                an = s / 0.1 * 0.62
                c.line([(x + q, y - 22), (x + q + 17 * c_(an), y - 22 + 17 * s_(an))], WHITE, 4)
            c.text(x, y - 53, f'gear {G}', 30, WHITE, True, 'c')
            if t <= 2 or start:
                c.arrow(x - 158, y - 62, x - 80, y - 62, AMB, 12, 28)
            if not start:
                c.text(x + 92, y - 74, f'{s:.2f} m', 34, INK, True)
                c.text(x + 92, y - 36, f'feels like {m:.0f} kg', 30, col, True)
        return c.arr()

    fr = [draw(t) for t in seq]
    print('push: felt mass', M, 'way after 3 s', [0.5 * F / m * 4 + F / m * 2 for m in M])
    write_gif(fr, GIF + 'A4_part1_topic3_push.gif', fps, 64, dither='none')
    cv2.imwrite(AS + 'A4_part1_topic3_push_start.png', draw(0, True)[..., ::-1])
    test(fr, 'push')

# FIGURE A4_part1_G5_axes.png
#        A4, part 1, A4.G5 | "From three currents to two"
#        only this one:  .venv/bin/python A4/A4_part1_more_figures.py axes
if do('axes'):
    PHC = [ACT, SENSE, THINK]
    c = Cv(1240, 560, tuple(v / 255 for v in W255))
    al = math.radians(40)
    I = [4 * c_(al - 2 * pi * k / 3) for k in range(3)]
    s = 46
    o = (215, 330)
    panel(c, 0, 400, 560, 'Three coils', 'add the three arrows')
    for k in range(3):
        a = 2 * pi * k / 3
        c.line([(o[0] - 60 * c_(a), o[1] + 60 * s_(a)), (o[0] + 170 * c_(a), o[1] - 170 * s_(a))], (0.75, 0.80, 0.84), 3)
        c.text(o[0] + 192 * c_(a) - (6 if k else 26), o[1] - 192 * s_(a) + 12 + (6 if k else -14), 'abc'[k], 36, PHC[k], True, 'c')
    p = (o[0], o[1])
    sc = s * 2 / 3
    q = p
    for k in range(3):
        a = 2 * pi * k / 3
        e = (q[0] + I[k] * sc * c_(a), q[1] - I[k] * sc * s_(a))
        c.arrow(*q, *e, PHC[k], 9, 24)
        q = e
    c.arrow(*p, *q, AMB, 13, 32)
    panel(c, 420, 400, 560, 'Two axes at rest', 'α and β still change')
    o = (560, 440)
    c.arrow(o[0] - 40, o[1], o[0] + 230, o[1], GRY, 4, 18)
    c.arrow(o[0], o[1] + 40, o[0], o[1] - 250, GRY, 4, 18)
    c.text(o[0] + 238, o[1] + 34, 'α', 36, GRY, True, 'c')
    c.text(o[0] - 26, o[1] - 236, 'β', 36, GRY, True, 'c')
    q = (o[0] + 4 * s * c_(al), o[1] - 4 * s * s_(al))
    c.line([q, (q[0], o[1])], GRY, 3, dash=[8, 7])
    c.line([q, (o[0], q[1])], GRY, 3, dash=[8, 7])
    c.line([(o[0], o[1]), (q[0], o[1])], INK, 9)
    c.line([(o[0], o[1]), (o[0], q[1])], INK, 9)
    c.arrow(*o, *q, AMB, 13, 32)
    c.text((o[0] + q[0]) / 2, o[1] + 40, '3.1 A', 32, INK, True, 'c')
    c.text(o[0] - 14, (o[1] + q[1]) / 2 + 40, '2.6 A', 32, INK, True, 'r')
    panel(c, 840, 400, 560, 'Two axes that turn', 'd and q stay constant')
    o = (985, 330)
    th = al - pi / 2
    k_ = c.c
    k_.save()
    k_.translate(*o)
    k_.rotate(-th)
    c.rrect(0, -30, 92, 60, 8, fill=(0.80, 0.27, 0.21))
    c.rrect(-92, -30, 92, 60, 8, fill=(0.22, 0.42, 0.74))
    c.text(48, 14, 'N', 36, WHITE, True, 'c')
    c.text(-48, 14, 'S', 36, WHITE, True, 'c')
    k_.restore()
    d = (o[0] + 205 * c_(th), o[1] - 205 * s_(th))
    c.arrow(*o, *d, GRY, 4, 18)
    c.text(d[0] + 22, d[1] + 8, 'd', 38, GRY, True, 'c')
    q = (o[0] + 4 * s * c_(al), o[1] - 4 * s * s_(al))
    c.line([o, (o[0] + 232 * c_(al), o[1] - 232 * s_(al))], GRY, 4)
    c.arrow(*o, *q, AMB, 13, 32)
    c.text(o[0] + 252 * c_(al), o[1] - 252 * s_(al) + 8, 'q', 38, GRY, True, 'c')
    c.text(866, 482, 'd = 0 A', 34, INK, True)
    c.text(866, 526, 'q = 4 A makes torque', 32, INK, True)
    cv2.imwrite(AS + 'A4_part1_G5_axes.png', c.arr()[..., ::-1])

# FIGURE A4_part1_G10_points.png
#        A4, part 1, A4.G10 | "The cycle in the map of the motor"
#        only this one:  .venv/bin/python A4/A4_part1_more_figures.py points
if do('points'):
    D = json.load(open(ROOT + '/A4/A4_part1_numbers.json'))['g10']
    c = Cv(1240, 720, tuple(v / 255 for v in W255))
    c.rrect(1, 1, 1238, 718, 18, fill=LT)
    X = lambda n: 110 + n * 1080 / 4800
    Y = lambda t: 520 - t * 440 / 0.6
    poly(c, [(X(0), Y(0)), (X(0), Y(0.2)), (X(3667), Y(0.2)), (X(4584), Y(0))], SENSE, 0.16)
    for t in (0, 0.2, 0.4, 0.6):
        c.line([(X(0), Y(t)), (X(4800), Y(t))], (0.82, 0.86, 0.89), 2)
        c.text(X(0) - 14, Y(t) + 11, f'{t:.1f}', 30, GRY, False, 'r')
    for n in range(0, 5000, 1000):
        c.text(X(n), Y(-0.17) + 34, f'{n:,}', 30, GRY, False, 'c')
        c.line([(X(n), Y(-0.15)), (X(n), Y(-0.17))], GRY, 2)
    line = lambda V: [(X(n), Y(0.05 * (V - 0.05 * n * 2 * pi / 60) / 1.2)) for n in ((V - 0.6 * 1.2 / 0.05) / 0.05 * 60 / 2 / pi, V / 0.05 * 60 / 2 / pi)]
    c.line([(X(0), Y(0)), (X(4800), Y(0))], INK, 3)
    c.line(line(24), ACT, 7)
    c.line(line(21), ACT, 5, dash=[14, 10])
    c.line([(X(0), Y(0.2)), (X(3667), Y(0.2))], SENSE, 6)
    c.text(X(120), Y(0.2) - 16, 'continuous: 0.2 Nm', 33, SENSE, True)
    c.text(X(2250), Y(0.55), '24 V, full battery', 33, ACT, True)
    c.text(X(480), Y(0.36), '21 V, almost empty', 33, ACT, True)
    for nm, t, F, Tq, I, n in D:
        x, y = X(n), Y(Tq)
        if nm in ('start', 'brake'):  # the speed changes during these phases: a line, not a point
            c.line([(X(0), y), (x, y)], INK, 7)
            c.text(X(700), y + (-14 if nm == 'start' else 36), nm + ', 1 s', 32, INK, True)
        elif nm == 'wait':
            c.circ(X(0), Y(0), 14, fill=INK)
            c.text(X(100), Y(0) - 12, 'wait, 14 s', 32, INK, True)
        else:
            c.circ(x, y, 16, fill=INK)
            ramp = nm == 'ramp'
            c.text(x + (-26 if ramp else 28), y + (14 if ramp else -4), 'ramp, 10 s' if ramp else 'flat, 34 s', 32, INK, True, 'r' if ramp else 'l')
    te, ne = json.load(open(ROOT + '/A4/A4_part1_numbers.json'))['g10eff']
    c.circ(X(ne), Y(te), 15, fill=WHITE, stroke=AMB, w=8)
    c.text(X(ne) - 28, Y(te) + 12, 'effective: 1.5 A', 32, INK, True, 'r')
    c.text(24, 46, 'Torque of one motor (Nm), gear 30', 34, INK, True)
    c.text(1216, 706, 'speed of the motor (turns per minute)', 30, GRY, False, 'r')
    cv2.imwrite(AS + 'A4_part1_G10_points.png', c.arr()[..., ::-1])

# FIGURE A4_part1_simulation_start.png
#        A4, part 1, exercise | "This week in simulation: climb the ramp"
#        only this one:  .venv/bin/python A4/A4_part1_more_figures.py startpicture     (needs A4_part1_slide38_simulation_ex1.gif)
if do('startpicture'):
    from PIL import Image

    im = Image.open(ROOT + '/animations/A4_part1_slide38_simulation_ex1.gif')
    im.seek(15)  # behind the held result picture: both robots before the ramp, no result yet
    im.convert('RGB').save(AS + 'A4_part1_simulation_start.png')
