"""New pictures and animations of B1, part 2: topic B1.4 and Go deeper B1.G14, B1.G16, B1.G17.

    .venv/bin/python B1/B1_part2_pictures_air.py [air lean wings frames circle tube]
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from B1_part1_drawing_robots_from_above import *
from B1_part2_animations_quadrotor import quad_side as drone_side, top_view, PP, CCW
from B1_part2_quadrotor_simulation import fly
from B1_part2_numbers import hover_power

do = do_(sys.argv[1:] if __name__ == '__main__' else ['none'])
SKY = (0.86, 0.93, 0.95)


def save(c, name):
    cv2.imwrite(AS + name, c.arr()[..., ::-1])
    print(name)


# FIGURE B1_part2_topic4_air.gif | slide "It stays up by throwing air down" | B1.4
if do('air'):
    W, H = 1240, 660
    r = np.random.default_rng(4)
    N = 60
    fr = []
    L = [(0.254, 'Large propellers, 25 cm', GRN), (0.127, 'Small propellers, 13 cm', ACT)]
    for k in range(N):
        c = Cv(W, H)
        for i, (d, t, col) in enumerate(L):
            x0 = i * 630
            panel(c, x0, 610, H, t, 'the drone weighs 1 kg', col)
            clipbox(c, x0 + 3, 100, 604, H - 103)
            P, A = hover_power(1, d)
            w = 2 * math.sqrt(9.81 / (2 * 1.225 * A))
            cx, cy = x0 + 305, 210
            R = 100 if i == 0 else 50
            turns = 2 if i == 0 else 4  # whole number of passes: the loop closes. The ratio 2 is the ratio of the two air speeds
            rr = np.random.default_rng(7 + i)
            for s in (-1, 1):
                for q in range(30):
                    a, b = rr.uniform(-1, 1), rr.uniform(0, 1)
                    v = (b + turns * k / N) % 1
                    y = cy - 95 + v * 470
                    g_ = 1.0 if y < cy - 30 else 1 - 0.29 * min(1, (y - cy + 30) / 120)  # the stream becomes narrower
                    wide = 1 + 0.5 * max(0, (cy - 30 - y) / 65)
                    x = cx + s * 150 + a * R * g_ * wide
                    ln = 15 * (1 if y < cy - 30 else 1.8) * (1 if i == 0 else 2)
                    al = min(1, 4 * v, 4 * (1 - v))
                    if y < 545:
                        c.line([(x, y), (x, y + ln)], (0.35, 0.62, 0.70), 5, 0.75 * al)
            c.rrect(cx - 160, cy - 7, 320, 13, 6, fill=INK)
            c.rrect(cx - 34, cy - 24, 68, 46, 12, fill=INK)
            c.circ(cx + 18, cy, 7, fill=AMB)
            for s in (-1, 1):
                c.rrect(cx + s * 150 - 7, cy - 26, 14, 24, 4, fill=GRY)
                q = abs(math.cos(k * 1.7 + s))
                c.rrect(cx + s * 150 - R, cy - 34, 2 * R, 8, 4, fill=SENSE, a=0.3)
                c.rrect(cx + s * 150 - R * q, cy - 34, 2 * R * q, 8, 4, fill=SENSE)
            c.c.restore()
            c.rrect(x0 + 20, 556, 570, 86, 12, fill=WHITE)
            c.text(x0 + 40, 592, f'{9.81 / w:.1f} kg of air per second', 32, INK, True)
            c.text(x0 + 40, 628, f'thrown down at {w:.0f} m/s', 32, col, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part2_topic4_air.gif', 16, 64, dither='none')

# FIGURE B1_part2_topic4_lean.png | slide "How far must it lean?" | B1.4
if do('lean'):
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    a = math.radians(15)
    o = (330, 336)
    F = 250
    q = (o[0] + 30 * s_(a), o[1] - 30 * c_(a))
    e = (q[0] + F * s_(a), q[1] - F * c_(a))
    c.line([q, (q[0], e[1])], GRY, 5, 1, [4, 12])
    drone_side(c, o, a, 1.6, col=ACT)
    c.arrow(*q, *e, ACT, 12, 34)
    c.arrow(q[0], q[1], q[0], e[1], GRN, 9, 28)
    c.arrow(q[0], e[1], e[0], e[1], THINK, 9, 28)
    c.arrow(o[0], o[1] + 36, o[0], o[1] + 36 + F * c_(a), INK, 9, 28)
    arc(c, q, 120, pi / 2 - a, pi / 2, ACT, 5)
    c.text(q[0] + 66, q[1] - 96, '15°', 34, ACT, True)
    c.text(e[0] + 20, e[1] + 62, 'pull of the', 32, ACT, True)
    c.text(e[0] + 20, e[1] + 98, 'propellers', 32, ACT, True)
    c.text(q[0] - 26, 170, 'part upwards', 32, GRN, True, 'r')
    c.text(e[0] + 20, e[1] + 10, 'part to the side', 32, THINK, True)
    c.text(o[0] + 24, o[1] + 230, 'weight', 32, INK, True)
    x0 = 745
    c.rrect(x0, 30, 465, 580, 16, fill=WHITE)
    for i, (t, v, col) in enumerate((('It speeds up to the side with', '2.6 m/s²', THINK), ('To keep its height it must pull', '1.04 × its weight', ACT), ('At 45° it would be', '9.8 m/s² and 1.41 × its weight', INK))):
        y = 90 + i * 190
        c.text(x0 + 24, y, t, 32, GRY)
        c.text(x0 + 24, y + 54, v, 46 if i < 2 else 33, col, True)
    save(c, 'B1_part2_topic4_lean.png')


def plane(c, o, k=1.0, props=False):
    with At(c, o, 0.0, k):
        c.rrect(-130, -20, 260, 40, 20, fill=INK)
        poly(c, [(-130, -12), (-160, -70), (-126, -70), (-86, -14)], INK)
        c.rrect(-52, -26, 120, 16, 8, fill=SENSE)
        c.circ(96, -2, 9, fill=AMB)
        c.rrect(128, -48, 9, 96, 4, fill=GRY)
        if props:
            for x in (-90, 90):
                c.rrect(x - 5, -46, 10, 34, 4, fill=GRY)
                c.rrect(x - 50, -54, 100, 9, 4, fill=SENSE)


# FIGURE B1_part2_topic4_wings.png | slide "Propellers, wings, or both" | B1.4
if do('wings'):
    W, H = 2140, 640
    c = Cv(W, H)
    w = 697
    T = [('Multirotor', 'The propellers carry it, all the time', SENSE), ('Fixed wing', 'The wing carries it, as long as it moves', GRN), ('Both: VTOL', 'First the propellers, then the wing', THINK)]
    for i, (t, sub, col) in enumerate(T):
        x0 = i * (w + 24.5)
        c.rrect(x0 + 1, 1, w - 2, H - 2, 18, fill=LT)
        c.text(x0 + 28, 54, t, 42, col, True)
        c.text(x0 + 28, 100, sub, 34, GRY)
        clipbox(c, x0 + 3, 120, w - 6, H - 123)
        if i == 0:
            p = (x0 + w / 2, 340)
            drone_side(c, p, 0, 1.7)
            for x in (-156, 156):
                for q in (-55, 0, 55):
                    c.arrow(p[0] + x + q, 372, p[0] + x + q * 0.75, 560, (0.50, 0.74, 0.79), 8, 24)
            c.arrow(p[0], 292, p[0], 170, ACT, 12, 34)
        elif i == 1:
            p = (x0 + w / 2 - 20, 370)
            # the plane flies to the right, so the air comes from the right and leaves the wing downwards, to the left
            for y, d in ((290, 40), (330, 34), (440, 24), (480, 16)):
                down = lambda q: d * 0.8 * (1 - c_(min(1, max(0, (330 - q) / 170)) * pi))
                bump = lambda q: 22 * math.exp(-(((q - 360) / 90) ** 2)) if y < 340 else 0
                c.line([(x0 + 20 + q, y + down(q) - bump(q)) for q in range(0, 660, 12)], (0.50, 0.74, 0.79), 5)
            plane(c, p, 1.35)
            c.arrow(p[0] + 10, 320, p[0] + 10, 170, ACT, 12, 34)
            c.arrow(p[0] + 200, 370, p[0] + 300, 370, INK, 10, 30)
        else:
            p1, p2 = (x0 + 170, 470), (x0 + 500, 270)
            arc_pts = [(p1[0] + (p2[0] - p1[0]) * (1 - c_(u * pi / 2)), p1[1] + (p2[1] - p1[1]) * s_(u * pi / 2)) for u in np.linspace(0, 1, 30)]
            c.line(arc_pts, GRY, 5, 1, [4, 14])
            plane(c, p1, 0.78, True)
            for x in (-70, 70):
                c.arrow(p1[0] + x, 500, p1[0] + x, 585, (0.50, 0.74, 0.79), 8, 24)
            c.arrow(p1[0], 425, p1[0], 335, ACT, 10, 28)
            plane(c, p2, 0.95, True)
            c.arrow(p2[0], 222, p2[0], 135, ACT, 10, 28)
            c.arrow(p2[0] + 20, 330, p2[0] + 120, 330, INK, 10, 30)
        c.c.restore()
    save(c, 'B1_part2_topic4_wings.png')

# FIGURE B1_part2_G14_frames.png | slide "Two frames, two laws of Newton and Euler" | B1.G14
if do('frames'):
    W, H = 1240, 620
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    o = (330, 330)
    top_view(c, o, 0, 0.92, np.array([0.5, 1.1, 2.0, 0.2]), [False] * 4, 0)
    c.arrow(*o, o[0], 40, (0.85, 0.23, 0.17), 9, 28)
    c.arrow(*o, 50, o[1], (0.18, 0.62, 0.36), 9, 28)
    c.circ(*o, 17, fill=WHITE, stroke=(0.18, 0.44, 0.86), w=7)
    c.circ(*o, 6, fill=(0.18, 0.44, 0.86))
    c.text(o[0] + 18, 62, 'x', 40, (0.85, 0.23, 0.17), True)
    c.text(34, o[1] - 22, 'y', 40, (0.18, 0.62, 0.36), True)
    c.text(o[0] + 52, o[1] + 12, 'z', 40, (0.18, 0.44, 0.86), True)
    x0 = 700
    c.rrect(x0, 24, 516, 572, 16, fill=WHITE)
    T = [('1', 'front left', '(+ℓ, +ℓ)', 'left'), ('2', 'front right', '(+ℓ, −ℓ)', 'right'), ('3', 'rear left', '(−ℓ, +ℓ)', 'right'), ('4', 'rear right', '(−ℓ, −ℓ)', 'left')]
    c.text(x0 + 24, 74, 'Propeller', 30, GRY)
    c.text(x0 + 258, 74, '(x, y)', 30, GRY)
    c.text(x0 + 400, 74, 'turns to', 30, GRY)
    for i, (n, p, q, d) in enumerate(T):
        y = 146 + i * 84
        c.text(x0 + 24, y, n, 36, INK, True)
        c.text(x0 + 62, y, p, 32, INK)
        c.text(x0 + 250, y, q, 32, INK)
        c.text(x0 + 404, y, d, 32, THINK if d == 'left' else ACT, True)
    c.text(x0 + 24, 500, 'Seen from above. z points up,', 30, GRY)
    c.text(x0 + 24, 540, 'towards you. ℓ = 0.12 m.', 30, GRY)
    save(c, 'B1_part2_G14_frames.png')

# FIGURE B1_part2_G16_circle.png | slide "Know the path, tell the inner loops" | B1.G16
if do('circle'):
    w = 1.0  # radius 1 m, so the speed is 1 m/s
    ref = lambda t: ((c_(w * t), s_(w * t), 1), (-w * s_(w * t), w * c_(w * t), 0), (-w * w * c_(w * t), -w * w * s_(w * t), 0))
    L = [
        ('Position only', dict(goals=lambda t: ref(t)[0]), ACT),
        ('+ speed', dict(ref=lambda t: (ref(t)[0], ref(t)[1], (0, 0, 0))), THINK),
        ('+ speed, acceleration', dict(ref=ref), GRN),
    ]
    W, H = 1240, 560
    c = Cv(W, H)
    for i, (t, kw, col) in enumerate(L):
        x0 = i * 420
        lg, cr = fly(T=19, start=((1, 0, 1), (0, w, 0)), **kw)
        k = lg[lg[:, 0] > 12]
        l6 = lg[lg[:, 0] > 13]  # the last six seconds
        e = np.linalg.norm(l6[:, 1:4] - l6[:, 4:7], axis=1).mean()
        print(t, 'mean distance', e, 'radius', np.hypot(k[:, 4], k[:, 5]).mean())
        panel(c, x0, 400, H, t, '', col)
        o = (x0 + 200, 290)
        X = lambda p: (o[0] + p[0] * 145, o[1] - p[1] * 145)
        c.line([X((c_(a), s_(a))) for a in np.linspace(0, 2 * pi, 90)], GRY, 4, 1, [4, 12])
        c.line([X((q[4], q[5])) for q in k[:: 8] if q[0] < 12 + 2 * pi / w], col, 6)
        q = k[int(len(k) * 0.33)]
        a, b = X((q[1], q[2])), X((q[4], q[5]))
        c.line([a, b], AMB, 6)
        c.circ(*a, 13, stroke=INK, w=5)
        c.circ(*b, 14, fill=col, stroke=WHITE, w=3)
        c.text(x0 + 200, 530, f'mean distance {100 * e:.0f} cm', 34, col, True, 'c')
    save(c, 'B1_part2_G16_circle.png')

# FIGURE B1_part2_G17_tube.png | slide "Hover power from two laws" | B1.G17
if do('tube'):
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    cx = 360
    R = lambda y: 170 * (1 + 0.55 * ((250 - y) / 200) ** 1.4 if y < 250 else 1 - 0.293 * (1 - math.exp(-(y - 250) / 90)))
    ys = list(range(60, 600, 10))
    poly(c, [(cx - R(y), y) for y in ys] + [(cx + R(y), y) for y in reversed(ys)], (0.62, 0.82, 0.85), 0.45)
    for s in (-1, 1):
        c.line([(cx + s * R(y), y) for y in ys], SENSE, 5)
    c.rrect(cx - 172, 245, 344, 11, 5, fill=INK)
    c.rrect(cx - 12, 222, 24, 40, 6, fill=INK)
    for x in (-90, 0, 90):
        c.arrow(cx + x * 1.25, 80, cx + x * 1.22, 108, THINK, 7, 20)
        c.arrow(cx + x, 280, cx + x * 0.95, 350, THINK, 8, 24)
        c.arrow(cx + x * 0.72, 430, cx + x * 0.71, 570, THINK, 9, 28)
    c.arrow(cx - 240, 250, cx - 240, 130, ACT, 11, 32)
    c.text(cx - 300, 250, 'T', 42, ACT, True)
    for y, a, b in ((100, 'far above', 'air at rest'), (256, 'at the propeller', 'speed v, area A'), (520, 'far below', 'speed 2v, area A / 2')):
        c.text(650, y, a, 32, GRY)
        c.text(650, y + 44, b, 38, THINK, True)
    save(c, 'B1_part2_G17_tube.png')
