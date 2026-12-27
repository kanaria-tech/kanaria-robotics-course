import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

exec(open((ROOT + '/E1/E1_part1_animations_2d.py')).read().split('# ------------------------------------------------------------ film or flock')[0])
S = 760
MUT = (0.36, 0.45, 0.53)
DW = (0.80, 0.86, 0.90)
TEAL = (0.35, 0.85, 0.82)
GOLD = (1, 0.86, 0.55)


def glow(c, x, y, r, col, k=3):
    [c.circ(x, y, r * (1 + 0.55 * i), fill=col, a=0.13) for i in range(k, 0, -1)]
    c.circ(x, y, r, fill=col)


g = np.random.default_rng(8)

# FIGURE E1_part1_slide05_topic1_opener.gif
#        E1, part 1, slide 5 "Does a team need a boss?" | topic E1.1 With or without a boss
#        only this one: python3 E1/E1_part1_opener_animations.py o1
if do('o1'):  # a star; the centre goes dark; the net of neighbours lights up and goes on
    P = [(S / 2 + 280 * c_(2 * pi * i / 12 + 0.13), S / 2 + 280 * s_(2 * pi * i / 12 + 0.13)) for i in range(12)]
    N = 112
    fr = []
    for k in range(N):
        c = Cv(S, S, DK)
        t = k / N
        star = 1 - ease((t - 0.36) / 0.05) if t < 0.9 else ease((t - 0.93) / 0.06)
        ring = ease((t - 0.46) / 0.08) * (1 - ease((t - 0.90) / 0.06))
        for i, p in enumerate(P):
            c.line([(S / 2, S / 2), p], THINK, 5, 0.15 + 0.75 * star)
            q = P[(i + 1) % 12]
            q2 = P[(i + 2) % 12]
            c.line([p, q], TEAL, 6, 0.10 + 0.85 * ring)
            c.line([p, q2], TEAL, 3, 0.06 + 0.55 * ring)
            for v in (0, 0.5):
                u = (t * 7 + v + i * 0.02) % 1
                if star > 0.6:
                    glow(c, S / 2 + (p[0] - S / 2) * u, S / 2 + (p[1] - S / 2) * u, 7, GOLD, 2)
                if ring > 0.6:
                    glow(c, p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u, 7, GOLD, 2)
        on = max(star, ring)
        for i, p in enumerate(P):
            c.bot(*p, 2 * pi * i / 12 + 0.13 + pi / 2 + (0.5 * s_(2 * pi * t * 4 + i) if on > 0.5 else 0), 30, body=mix(MUT, DW, on))
        glow(c, S / 2, S / 2, 44, mix((0.22, 0.27, 0.33), (0.62, 0.55, 1.0), star), 3 if star > 0.3 else 0)
        if star < 0.3 and ring > 0:
            cross(c, S / 2, S / 2, 20, MUT, 8)
        fr.append(c.arr())
    k0 = 80
    fr = fr[k0:] + fr[:k0]
    write_gif(fr, GIF + 'E1_part1_slide05_topic1_opener.gif', 16, 96, dither='none')

# FIGURE E1_part1_slide15_topic2_opener.gif
#        E1, part 1, slide 15 "How do a hundred robots agree?" | topic E1.2 Swarms
#        only this one: python3 E1/E1_part1_opener_animations.py o2
if do('o2'):
    N = 110
    B = boids(95, N * 2, (10, 10), seed=11, space=0.6, v=1.35)
    fr = []
    for k in range(N):
        c = Cv(S, S, DK)
        for b, al in ((6, 0.10), (4, 0.18), (2, 0.32), (0, 1)):
            P, V = B[max(0, k * 2 - b)]
            for i, (p, v) in enumerate(zip(P, V)):
                dart(c, p[0] * 76, S - p[1] * 76, math.atan2(-v[1], v[0]), 11 if b == 0 else 7, mix(TEAL, GOLD, (i % 9 == 0) * 1.0), al)
        fr.append(c.arr())
    f2 = []
    n = 14  # soft loop: blend the end into the start
    for k in range(N - n):
        f2.append(fr[k] if k >= n else (fr[k].astype(float) * (k / n) + fr[N - n + k].astype(float) * (1 - k / n)).astype(np.uint8))
    k0 = min(range(len(f2)), key=lambda k: np.linalg.norm(B[(k if k >= n else N - n + k) * 2][0].mean(0) - 5))
    print('start', k0)
    f2 = f2[k0:] + f2[:k0]
    write_gif(f2, GIF + 'E1_part1_slide15_topic2_opener.gif', 18, 96, dither='none')

# FIGURE E1_part1_slide28_topic5_opener.gif
#        E1, part 1, slide 28 "How do four maps become one?" | topic E1.5 One map for all
#        only this one: python3 E1/E1_part1_opener_animations.py o3
if do('o3'):  # four pieces of a map come together
    import E1_part1_exploration_simulation as ex

    pl = ex.plan()
    s = 10.6
    N = 84
    fr = []
    cols = [TEAL, (1, 0.55, 0.40), (0.68, 0.60, 1.0), (1, 0.78, 0.35)]
    offs = [(-150, -150, -0.5), (140, -165, 0.42), (-135, 160, 0.38), (150, 150, -0.46)]
    lay = []
    for q in range(4):
        x0, x1 = (0, 33) if q % 2 == 0 else (32, 64)
        y0, y1 = (0, 19) if q < 2 else (18, 38)
        sf = C.ImageSurface(C.FORMAT_ARGB32, int(64 * s), int(38 * s))
        k = C.Context(sf)
        for y in range(y0, y1):
            for x in range(x0, x1):
                k.rectangle(x * s, y * s, s + 0.6, s + 0.6)
                k.set_source_rgba(*(cols[q] if pl[y, x] else mix(DK, cols[q], 0.22)), 1)
                k.fill()
        lay.append((sf, ((x0 + x1) / 2 * s, (y0 + y1) / 2 * s)))
    for k in range(N):
        t = k / N
        u = ease(t / 0.36) if t < 0.72 else 1 - ease((t - 0.72) / 0.26)
        c = Cv(S, S, DK)
        X0, Y0 = (S - 64 * s) / 2, (S - 38 * s) / 2
        for q, (sf, m) in enumerate(lay):
            o = offs[q]
            c.c.save()
            c.c.translate(X0 + m[0] + o[0] * (1 - u), Y0 + m[1] + o[1] * (1 - u))
            c.c.rotate(o[2] * (1 - u))
            c.c.translate(-m[0], -m[1])
            c.c.set_source_surface(sf, 0, 0)
            c.c.paint_with_alpha(1)
            c.c.restore()
        fr.append(c.arr())
    k0 = 44
    fr = fr[k0:] + fr[:k0]
    write_gif(fr, GIF + 'E1_part1_slide28_topic5_opener.gif', 16, 96, dither='none')

# FIGURE E1_part1_slide36_topic7_opener.gif
#        E1, part 1, slide 36 "What if all of them learn at once?" | topic E1.7 Learning together
#        only this one: python3 E1/E1_part1_opener_animations.py o4
if do('o4'):  # two lights on one ring road learn to pass: first bumps, then a smooth dance
    N = 120
    fr = []
    cx = S / 2
    R = 265
    lane = lambda a, s: (cx + (R + s * 46) * c_(a), cx + (R + s * 46) * s_(a))
    for k in range(N):
        c = Cv(S, S, DK)
        c.circ(cx, cx, R, stroke=(0.22, 0.30, 0.36), w=150)
        c.circ(cx, cx, R, stroke=MUT, w=3, a=0.5)
        t = k / N
        for z, col in ((1, TEAL), (-1, (1, 0.55, 0.40))):
            for j in range(26, -1, -1):
                tt = t - j * 0.0045
                a = z * 2 * pi * tt - pi / 2
                m = abs(s_(2 * pi * tt))
                near = math.exp(-(((s_(2 * pi * tt)) / 0.42) ** 2))
                p = lane(a, z * near)
                c.circ(*p, 20 * (1 - j / 30), fill=col, a=0.10 + 0.0 * j) if j else glow(c, *p, 24, col)
        fr.append(c.arr())
    k0 = 2
    fr = fr[k0:] + fr[:k0]
    write_gif(fr, GIF + 'E1_part1_slide36_topic7_opener.gif', 18, 96, dither='none')
