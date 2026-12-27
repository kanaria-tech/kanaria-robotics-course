"""Pictures of "Go deeper" of lecture C2, part 1.  .venv/bin/python C2/C2_part1_deeper_pictures.py cones | sweep | cup | two_ways"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C2_part1_scenes import *
import json

do = do_(sys.argv[1:])
save_png = lambda c, n: (cv2.imwrite(AS + n, c.arr()[..., ::-1]), print(n))

# FIGURE C2_part1_G3_cones.png
#        C2, part 1, "Friction cone, pyramid and box" | C2.G3 | friction force seen from above, and measured braking distances
if do('cones'):
    c = Cv(1240, 640)
    data = (('Cone', 'exact Coulomb friction', GRN, '0.678 m', '0.678 m'), ('Pyramid inside', 'MuJoCo, "pyramidal"', ACT, '0.678 m', '0.959 m'), ('Square outside', 'Webots (ODE): each axis alone', THINK, '', ''))
    for i, (t1, t2, col, a, b) in enumerate(data):
        x = i * 420
        panel(c, x, 400, 640, t1, t2, col)
        o, q = (x + 200, 300), 128
        c.line([(o[0] - 165, o[1]), (o[0] + 165, o[1])], LINE, 3)
        c.line([(o[0], o[1] - 165), (o[0], o[1] + 165)], LINE, 3)
        if i == 0:
            c.circ(*o, q, fill=col, a=0.25)
        if i == 1:
            poly(c, [(o[0] + q, o[1]), (o[0], o[1] + q), (o[0] - q, o[1]), (o[0], o[1] - q)], col, 0.25)
        if i == 2:
            poly(c, [(o[0] + sx * q, o[1] + sy * q) for sx, sy in ((1, 1), (1, -1), (-1, -1), (-1, 1))], col, 0.25)
        c.circ(*o, q, stroke=INK, w=4)
        e = (q * 0.7071, q / 2, q)[i]
        c.arrow(*o, o[0] + (q if i != 9 else 0), o[1], INK, 6, 20)
        c.arrow(*o, o[0] + e, o[1] - e, col, 7, 22)
        c.text(x + 24, 520, 'largest force', 28, GRY)
        c.text(x + 24, 566, 'straight 1.00', 32, INK, True)
        c.text(x + 210, 566, ('diagonal 1.00', 'diagonal 0.71', 'diagonal 1.41')[i], 32, col, True)
        c.text(x + 24, 612, '1.00 = μ × normal force', 28, GRY)
    save_png(c, 'C2_part1_G3_cones.png')

# FIGURE C2_part1_G4_sweep.png
#        C2, part 1, "Sort first, then compare neighbours" | C2.G4
if do('sweep'):
    c = Cv(1240, 640)
    c.rrect(1, 1, 1238, 638, 18, fill=LT)
    bx = [('A', 70, 120, 150, 110), ('B', 180, 270, 170, 100), ('C', 420, 90, 140, 120), ('D', 500, 260, 190, 110), ('E', 760, 120, 150, 90), ('F', 860, 180, 160, 120), ('G', 1080, 290, 110, 90)]
    pr = lambda a, b: a[1] < b[1] + b[3] and b[1] < a[1] + a[3]
    pry = lambda a, b: a[2] < b[2] + b[4] and b[2] < a[2] + a[4]
    n1 = [(a[0], b[0]) for i, a in enumerate(bx) for b in bx[i + 1 :] if pr(a, b)]
    n2 = [(a[0], b[0]) for i, a in enumerate(bx) for b in bx[i + 1 :] if pr(a, b) and pry(a, b)]
    print('all pairs', len(bx) * (len(bx) - 1) // 2, 'overlap on x', n1, 'overlap on both', n2)
    hot = {q for p in n2 for q in p}
    warm = {q for p in n1 for q in p}
    for i, (n, x, y, w_, h_) in enumerate(bx):
        col = ACT if n in hot else AMB if n in warm else (0.55, 0.62, 0.68)
        c.rrect(x, y, w_, h_, 6, fill=col, a=0.85)
        c.text(x + w_ / 2, y + h_ / 2 + 14, n, 40, WHITE if col != AMB else INK, True, 'c')
        yy = 470 + (i % 2) * 40
        [c.line([(q, y + h_), (q, yy)], LINE, 2, dash=[6, 7]) for q in (x, x + w_)]
        c.line([(x, yy), (x + w_, yy)], col, 14)
    c.arrow(50, 560, 1200, 560, GRY, 4, 18)
    c.text(1196, 604, 'x', 36, GRY, True, 'r')
    c.text(50, 604, 'the shadows of the boxes on one axis, sorted', 32, GRY)
    c.text(50, 58, f'21 pairs. Shadows overlap: {len(n1)}. Boxes overlap: {len(n2)}', 36, INK, True)
    save_png(c, 'C2_part1_G4_sweep.png')

# FIGURE C2_part1_G4_cup.png
#        C2, part 1, "A cup needs more than one convex shape" | C2.G4 | two states of the test in C2_part1_deeper_numbers.py
if do('cup'):
    from C2_part1_deeper_numbers import cup_xml

    c = Cv(1240, 640)
    panel(c, 0, 610, 640, 'One convex shape', 'the ball stays on top')
    panel(c, 630, 610, 640, 'A floor and 16 walls', 'the ball falls in')
    a = c.arr()
    for i, p in enumerate((False, True)):
        sp = mujoco.MjSpec.from_string(cup_xml(p))
        for q in sp.geoms:
            q.rgba = (0.89, 0.34, 0.18, 1) if q.type == SP else ((0.36, 0.32, 0.72, 0.30) if not p else (0.05, 0.54, 0.56, 0.22))
            q.group = 0
        if not p:                                                   # show the hull that is used, not the mesh
            m0 = sp.compile()
            v = m0.mesh_vert.reshape(-1, 3)
            hull = trimesh.convex.convex_hull(v)
            b0 = sp.worldbody.add_body(pos=list(m0.geom_pos[0]), quat=list(m0.geom_quat[0]))
            mesh(sp, 'hull_of_cup', hull)
            g(b0, meshname='hull_of_cup', rgba=(0.36, 0.32, 0.72, 0.55))
        R = Robot(spec=sp, w=590, h=510, ss=2, fovy=30, amb=0.55)
        for _ in range(2000):
            mujoco.mj_step(R.m, R.d)
        print('height of the ball', R.d.qpos[2])
        R.view([0, 0, 0.065], 0.44, 60, -28)
        im = over(R.frame(False), PB)
        a[112:622, 10 + 630 * i : 600 + 630 * i] = im
    save_png(from_arr(a), 'C2_part1_G4_cup.png')

# FIGURE C2_part1_G5_two_ways.png
#        C2, part 1, "Two ways to describe the same arm" | C2.G5
if do('two_ways'):
    c = Cv(1240, 640)
    panel(c, 0, 610, 640, 'Joint coordinates', 'three angles, no extra equations')
    panel(c, 630, 610, 640, 'Separate bodies', 'three places and angles, six equations')
    L, q = 150, np.radians([62, -38, -44])
    col = [SENSE, THINK, ACT]
    p, th, P = np.array([90.0, 520.0]), 0.0, []
    for i in range(3):
        th0, th = th, th + q[i]
        e = p + L * np.array([c_(th), -s_(th)])
        P.append((p, e, th0, th))
        p = e
    for i, (p, e, t0, t1) in enumerate(P):
        c.line([p, p + 82 * np.array([c_(t0), -s_(t0)])], (0.60, 0.66, 0.71), 3, dash=[8, 8])
        arc(c, p, 62, min(t0, t1), max(t0, t1), col[i], 6)
        c.line([p, e], col[i], 24)
        c.circ(*p, 15, fill=INK)
        m = (t0 + t1) / 2
        c.text(p[0] + 102 * c_(m), p[1] - 102 * s_(m) + 12, 'q' + '₁₂₃'[i], 38, col[i], True, 'c') if i != 9 else None
    off = [np.array(v) for v in ((0, 0), (10, -20), (28, 12))]
    prev = np.array([720.0, 520.0])
    for i, (p, e, t0, t1) in enumerate(P):
        a, b = p + [630, 0] + off[i], e + [630, 0] + off[i]
        c.line([a, b], col[i], 24)
        m = (a + b) / 2
        c.line([prev, a], INK, 4, dash=[3, 8]) if i else None
        c.circ(*a, 11, fill=WHITE, stroke=INK, w=4)
        c.circ(*b, 11, fill=WHITE, stroke=INK, w=4) if i < 2 else None
        n = np.array([s_(t1), c_(t1)])
        c.text(*(m + (62 if i else 95) * n * (1 if i else 1) + [0, 12]), '(x, y, θ)' + '₁₂₃'[i], 32, col[i], True, 'c')
        prev = b
    c.circ(720, 520, 15, fill=INK)
    c.text(24, 608, '3 numbers = 3 free movements', 32, INK, True)
    c.text(654, 608, '9 numbers − 6 equations = 3', 32, INK, True)
    save_png(c, 'C2_part1_G5_two_ways.png')


def plot(c, box, xr, yr, series, xt, yt, xs, ys, xf='{:g}', yf='{:g}', lw=6):
    """box: left, top, width, height in pixels; series: (x, y, colour)"""
    x0, y0, w_, h_ = box
    X = lambda v: x0 + (v - xr[0]) / (xr[1] - xr[0]) * w_
    Y = lambda v: y0 + h_ - (v - yr[0]) / (yr[1] - yr[0]) * h_
    for v in ys:
        c.line([(x0, Y(v)), (x0 + w_, Y(v))], LINE, 2)
        c.text(x0 - 14, Y(v) + 9, mi(yf.format(v)) if isinstance(yf, str) else yf(v), 27, GRY, False, 'r')
    for v in xs:
        c.text(X(v), y0 + h_ + 38, xf.format(v), 27, GRY, False, 'c')
    c.line([(x0, Y(max(0, yr[0]))), (x0 + w_, Y(max(0, yr[0])))], GRY, 3)
    c.text(x0 + w_ / 2, y0 + h_ + 80, xt, 30, GRY, False, 'c')
    c.text(x0 - 60, y0 - 26, yt, 30, GRY)
    for a, b, col in series:
        c.line([(X(p), Y(q)) for p, q in zip(a, b)], col, lw)
    return X, Y


# FIGURE C2_part1_G2_loops.png
#        C2, part 1, "Spring and damper" | C2.G2 | force over depth during one impact, from C2_part1_deeper_numbers.py g2
if do('loops'):
    q = json.load(open(ROOT + '/C2/C2_part1_chart_data.json'))['loop']
    c = Cv(1240, 640)
    c.rrect(1, 1, 1238, 638, 18, fill=LT)
    X, Y = plot(c, (150, 110, 1010, 420), (0, 26), (-150, 650), [(q['xl'], q['fl'], ACT), (q['xh'], q['fh'], SENSE)], 'depth (mm)', 'force on the ball (N)', (0, 5, 10, 15, 20, 25), (0, 200, 400, 600))
    c.circ(X(0), Y(q['fl'][0]), 11, fill=ACT)
    c.text(X(0.3), Y(330), '213 N', 30, ACT, True)
    c.text(X(3.2), Y(-118), 'pulls at the end: −124 N', 30, ACT, True)
    c.text(X(1.2), Y(560), 'spring + damper', 34, ACT, True)
    c.text(X(1.2), Y(480), 'Hunt and Crossley', 34, SENSE, True)
    save_png(c, 'C2_part1_G2_loops.png')

# FIGURE C2_part1_G10_chaos.png
#        C2, part 1, "One nanometre changes the result" | C2.G10 | from C2_part1_deeper_numbers.py g10
if do('chaos'):
    q = json.load(open(ROOT + '/C2/C2_part1_chart_data.json'))['chaos']
    c = Cv(1240, 640)
    c.rrect(1, 1, 1238, 638, 18, fill=LT)
    lg = lambda a: [math.log10(v) for v in a]                  # one object of 70 is moved by 1 nm, so the mean starts at 1/70 nm
    name = {-12: '0.001 nm', -9: '1 nm', -6: '1 µm', -3: '1 mm', 0: '1 m'}
    X, Y = plot(c, (150, 110, 1010, 420), (0, 8), (-12.4, 1.4), [(q['t'], lg(q['max']), ACT), (q['t'], lg(q['mean']), SENSE)], 'time (s)', 'distance between the same objects in two runs', (0, 2, 4, 6, 8), (-12, -9, -6, -3, 0), yf=lambda v: name[v])
    c.text(X(4.2), Y(0.35), 'largest', 34, ACT, True)
    c.text(X(4.2), Y(-1.3) + 44, 'mean of the 70 objects', 34, SENSE, True)
    save_png(c, 'C2_part1_G10_chaos.png')
