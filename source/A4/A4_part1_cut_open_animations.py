"""Three machines cut open, own geometry, rendered with MuJoCo: brushed motor, brushless motor, gear motor.

    .venv/bin/python A4/A4_part1_cut_open_animations.py brushed bldc gear
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from A4_shared_gear_shapes import *
import trimesh
from shapely.geometry import Polygon

do = do_(sys.argv[1:])
MM = 0.004  # drawing units per millimetre
IRON, DKH, ALU = (0.42, 0.48, 0.53), (0.20, 0.25, 0.30), (0.44, 0.49, 0.53)
SHAFT = (0.58, 0.63, 0.67)
RED_, BLU_ = (0.70, 0.22, 0.17), (0.18, 0.35, 0.64)
COPPER = ((0.87, 0.52, 0.24), (0.78, 0.44, 0.18))
PHC = [(0.93, 0.42, 0.22), (0.10, 0.62, 0.64), (0.47, 0.41, 0.84)]
W, H = 1240, 640
Q = ry(pi / 2)  # the axis of every machine lies along world x; angle 180 deg points up, 270 deg to the viewer
OPEN = (math.radians(172), math.radians(292))  # this sector is cut out


def sector(r0, r1, a0, a1, n=70):
    t = np.linspace(a0, a1, n)
    return np.r_[np.stack([r1 * np.cos(t), r1 * np.sin(t)], 1), np.stack([r0 * np.cos(t[::-1]), r0 * np.sin(t[::-1])], 1)]


def circle(r, n=80, o=(0, 0)):
    t = np.linspace(0, 2 * pi, n, endpoint=False)
    return np.stack([o[0] + r * np.cos(t), o[1] + r * np.sin(t)], 1)


class Machine:
    def __init__(s, look, dist, az, el, w=W, h=H):
        s.sp = mujoco.MjSpec()
        s.B, s.k, s.view_ = {}, 0, (look, dist, az, el)
        s.w, s.h = w, h

    def body(s, n):
        if n not in s.B:
            s.B[n] = s.sp.worldbody.add_body(name=n)
        return s.B[n]

    def add(s, n, m, col, a=1.0, name=None):
        s.k += 1
        nm = f'a4cut_{os.getpid()}_{s.k}'
        m.apply_scale(MM)
        mesh(s.sp, nm, m)
        x = g(s.body(n), meshname=nm, rgba=(*col, a))
        if name:
            x.name = name
        return x

    def ext(s, n, P, z0, h, col, holes=(), **k):
        m = trimesh.creation.extrude_polygon(Polygon(P, holes), h)
        m.apply_translation([0, 0, z0])
        return s.add(n, m, col, **k)

    def cyl(s, n, r, z0, h, col, **k):
        return s.ext(n, circle(r, 64), z0, h, col, **k)

    def box(s, n, size, at, a, col, **k):
        m = trimesh.creation.box(size)
        m.apply_translation(at)
        m.apply_transform(trimesh.transformations.rotation_matrix(a, [0, 0, 1]))
        return s.add(n, m, col, **k)

    def build(s):
        s.R = Robot(spec=s.sp, w=s.w, h=s.h, ss=2, fovy=26, amb=0.46)
        for f in os.listdir(OUT):
            if f.startswith(f'a4cut_{os.getpid()}_'):
                os.remove(OUT + f)
        s.view(*s.view_)
        return s

    def view(s, look, dist, az, el):
        s.look, s.dist, s.az, s.el = np.array(look, float), dist, math.radians(az), math.radians(el)
        s.R.view(look, dist, az, el)

    def pix(s, p):
        """world point (mm along the axis x, y, z) to pixels"""
        p = np.array(p, float) * MM
        f = np.array([c_(s.el) * c_(s.az), c_(s.el) * s_(s.az), s_(s.el)])
        r = np.array([s_(s.az), -c_(s.az), 0.0])
        u = np.cross(r, f)
        d = p - (s.look - s.dist * f)
        k = s.h / 2 / math.tan(math.radians(13)) / (d @ f)
        return s.w / 2 + (d @ r) * k, s.h / 2 - (d @ u) * k

    def put(s, n, ang=0.0, pos=(0, 0, 0)):
        setb(s.R, n, np.array(pos, float) * MM, Q @ rz(ang))

    def geom(s, name):
        return mujoco.mj_name2id(s.R.m, mujoco.mjtObj.mjOBJ_GEOM, name)

    def frame(s, bg=PB):
        return over(s.R.frame(), bg)


def label(c, t, x, y, p, al='c', col=INK, size=30, t2=None):
    """text with a line to the point p"""
    w = c.text(x, y, t, size, col, True, al)
    if t2:
        c.text(x, y + 28, t2, 25, GRY, False, al)
    x0 = x if al == 'c' else x + (w / 2 if al == 'l' else -w / 2)
    ya = y + (40 if t2 else 12) if p[1] > y else y - 30
    c.line([(x0, ya), p], INK, 2.5)
    c.circ(*p, 6, fill=INK)


def ease(u):
    u = min(1, max(0, u))
    return u * u * (3 - 2 * u)


def lid(k, n_open, n_move, n_shut):
    """1 = lid away, 0 = closed. The loop begins and ends open"""
    if k < n_open:
        return 1.0
    k -= n_open
    if k < n_move:
        return 1 - ease(k / n_move)
    k -= n_move
    if k < n_shut:
        return 0.0
    return ease((k - n_shut) / n_move)


def wound(M, body, r0, r1, wid, z0, h, ang, turns=7, col=None, name=None):
    """a coil on one tooth: slabs that look like turns of wire"""
    d = (r1 - r0) / turns
    for i in range(turns):
        x = M.box(body, (d * 0.88, wid, h), (r0 + d * (i + 0.5), 0, z0 + h / 2), ang, col or COPPER[i % 2], name=f'{name}_{i}' if name else None)


# FIGURE A4_part1_topic1_brushed_open.gif
#        A4, part 1, topic A4.1 | "Inside a brushed motor"
#        only this one:  .venv/bin/python A4/A4_part1_cut_open_animations.py brushed
if do('brushed'):
    M = Machine([0.012, 0, 0.0], 0.80, 62, -24)
    a0, a1 = OPEN[1], OPEN[0] + 2 * pi
    for part, (s0, s1), sh in (('house', (a0, a1), 0), ('lid', OPEN, 0)):
        M.ext(part, sector(22, 24.5, s0, s1), -26, 52, DKH)
        M.ext(part, sector(4, 24.5, s0, s1), -29, 3, DKH)
        M.ext(part, sector(4, 24.5, s0, s1), 40, 3, DKH)
        M.ext(part, sector(22, 24.5, s0, s1), 26, 14, DKH)
    # two magnets, below (0 deg) and above (180 deg)
    M.ext('house', sector(18.6, 22, math.radians(-62), math.radians(62)), -22, 42, BLU_)
    M.ext('house', sector(18.6, 22, math.radians(118), OPEN[0]), -22, 42, RED_)
    M.ext('lid', sector(18.6, 22, OPEN[0], math.radians(242)), -22, 42, RED_)
    M.cyl('rotor', 2.6, -40, 110, SHAFT)
    M.box('rotor', (2.4, 3.2, 14), (2.2, 0, 62), 0, ACT)
    n = 5
    for i in range(n):
        a = 2 * pi * i / n
        M.box('rotor', (13, 5.0, 38), (9.5, 0, -1), a, IRON)
        w = 0.50
        M.ext('rotor', sector(15.2, 17.8, a - w, a + w, 20), -20, 38, IRON)
        wound(M, 'rotor', 6.6, 14.8, 10.5, -23.5, 45, a, 6)
        q = pi / n * 0.88
        M.ext('rotor', sector(2.6, 6.6, a - q + pi / n, a + q + pi / n, 14), 24, 13, (0.90, 0.62, 0.32))
    for a, col in ((pi, RED_), (0, (0.10, 0.12, 0.15))):
        M.box('brush', (7.0, 5.5, 8), (10.3, 0, 31), a, (0.13, 0.15, 0.18))
        M.box('brush', (7.0, 2.0, 2.0), (17.0, 0, 31), a, col)
        M.box('brush', (6.0, 2.0, 2.0), (27.5, 0, 31), a, col)
    M.build()
    N_OPEN, N_MOVE, N_SHUT = 66, 12, 14
    N = N_OPEN + 2 * N_MOVE + N_SHUT
    fr = []
    for k in range(N):
        e = lid(k, N_OPEN, N_MOVE, N_SHUT)
        M.put('house')
        M.put('brush')
        M.put('rotor', 2 * pi * 3 / 5 * 5 * k / N / 1.0 * 1.0)
        M.put('lid', 0, (0, -70 * e, 60 * e) if e < 0.999 else (0, 0, -9999))
        c = from_arr(M.frame())
        c.text(28, 46, 'Brushed motor, cut open' if e > 0.5 else 'Brushed motor, closed', 34, INK, True)
        if e > 0.999:
            label(c, 'magnet', 560, 46, M.pix((-8, 1.5, 20.6)), t2='stands still')
            label(c, 'coils on iron', 250, 590, M.pix((-20, -13, -5)), t2='turn')
            label(c, 'brush', 960, 46, M.pix((33, -2.8, 11)), t2='carbon, presses on the ring')
            label(c, 'copper ring in pieces', 830, 590, M.pix((36, -6.0, -1)), t2='turns, changes the current')
            label(c, 'shaft', 1130, 350, M.pix((58, 0, -2.6)))
        fr.append(c.arr())
    write_gif(fr, GIF + 'A4_part1_topic1_brushed_open.gif', 14, 80, dither='none')
    cv2.imwrite('/tmp/robotics/A4/cut_b.png', np.hstack([fr[0], fr[N_OPEN + N_MOVE + 3]])[..., ::-1])
    M.R.r.close()

# FIGURE A4_part1_topic1_bldc_open.gif
#        A4, part 1, topic A4.1 | "Brushless: the magnets turn, the coils stand still"
#        only this one:  .venv/bin/python A4/A4_part1_cut_open_animations.py bldc
if do('bldc'):
    M = Machine([0.012, 0, 0.0], 0.86, 62, -24)
    a0, a1 = OPEN[1], OPEN[0] + 2 * pi
    for part, (s0, s1) in (('house', (a0, a1)), ('lid', OPEN)):
        M.ext(part, sector(28, 30.5, s0, s1), -26, 62, ALU)
        M.ext(part, sector(4, 30.5, s0, s1), -29, 3, ALU)
        M.ext(part, sector(4, 30.5, s0, s1), 36, 3, ALU)
        M.ext(part, sector(24.5, 28, s0, s1), -17, 34, IRON)
    # 12 teeth, 10 magnets: two neighbours belong to one phase and are wound in opposite directions (A a b B C c A a b B C c).
    # All coils of one phase are in series, so they carry the same current and have the same brightness.
    NS, PP = 12, 5
    PHASE = [0, 0, 1, 1, 2, 2] * 2
    WOUND = [1, -1, -1, 1, 1, -1, -1, 1, 1, -1, -1, 1]
    # this winding must give three back-EMFs of equal size, 120 degrees apart
    emf = [sum(q * np.exp(1j * PP * 2 * pi * i / NS) for i, (p, q) in enumerate(zip(PHASE, WOUND)) if p == f) for f in range(3)]
    assert all(abs(emf[f] / emf[0] - np.exp(2j * pi * f / 3)) < 1e-9 for f in range(3))
    coils = []
    for i in range(NS):
        a = 2 * pi * i / NS + 0.12
        ph = PHASE[i]
        inside = OPEN[0] - 0.12 < a % (2 * pi) < OPEN[1] + 0.12
        part = 'lid' if inside else 'house'
        M.box(part, (9.5, 3.4, 34), (19.8, 0, 0), a, IRON)
        M.ext(part, sector(14.3, 16.2, a - 0.215, a + 0.215, 14), -17, 34, IRON)
        wound(M, part, 16.6, 24.2, 6.6, -20.5, 41, a, 5, PHC[ph], name=f'co{i}')
        coils.append((i, ph))
    M.cyl('rotor', 2.8, -42, 108, SHAFT)
    M.box('rotor', (2.4, 3.2, 14), (2.4, 0, 57), 0, ACT)
    M.cyl('rotor', 10.6, -17, 34, IRON)
    for i in range(2 * PP):
        a = pi * i / PP
        w = pi / (2 * PP) * 0.94
        M.ext('rotor', sector(10.6, 13.6, a - w, a + w, 16), -17, 34, RED_ if i % 2 else BLU_)
    M.cyl('rotor', 5.0, 22.5, 3, (0.15, 0.17, 0.2))
    M.ext('house', sector(7.0, 27.5, a0, a1), 28, 1.8, (0.13, 0.45, 0.30))
    M.box('house', (6, 6, 2), (12, 0, 27), math.radians(310), (0.08, 0.09, 0.1))
    M.box('house', (4, 9, 2), (20, 0, 27), math.radians(345), (0.08, 0.09, 0.1))
    M.build()
    ids = [(np.array([M.geom(f'co{i}_{j}') for j in range(5)]), i, ph) for i, ph in coils]
    N_OPEN, N_MOVE, N_SHUT = 66, 12, 14
    N = N_OPEN + 2 * N_MOVE + N_SHUT
    fr = []
    for k in range(N):
        e = lid(k, N_OPEN, N_MOVE, N_SHUT)
        th = 2 * pi * k / N
        M.put('house')
        M.put('rotor', th)
        M.put('lid', 0, (0, -80 * e, 70 * e) if e < 0.999 else (0, 0, -9999))
        # each phase current follows the back-EMF of its phase: this gives the most torque for each ampere
        zero = np.angle(emf[0])
        current = [s_(PP * (0.12 - th) + zero + 2 * pi * f / 3) for f in range(3)]
        for idx, i, ph in ids:
            cur = current[ph]
            b = 0.22 + 0.62 * abs(cur)
            for q, j in enumerate(idx):
                M.R.m.geom_rgba[j][:3] = np.array(PHC[ph]) * b + np.array([0.33, 0.36, 0.39]) * (1 - b) * 0.8
        c = from_arr(M.frame())
        c.text(28, 46, 'Brushless motor, cut open' if e > 0.5 else 'Brushless motor, closed', 34, INK, True)
        if e > 0.999:
            label(c, 'magnets', 270, 590, M.pix((-8, -13.4, -3)), t2='turn')
            label(c, 'coils', 600, 46, M.pix((-16, 6, 22)), t2='stand still, brightness = current')
            label(c, 'angle sensor', 940, 46, M.pix((28.5, -1, 13)), t2='sees the rotor')
            label(c, 'a gap of air', 850, 590, M.pix((16, -10.5, -10.4)), t2='nothing touches, no brushes')
            label(c, 'shaft', 1130, 330, M.pix((56, 0, -2.8)))
        fr.append(c.arr())
    write_gif(fr, GIF + 'A4_part1_topic1_bldc_open.gif', 14, 96, dither='none')
    cv2.imwrite('/tmp/robotics/A4/cut_l.png', np.hstack([fr[0], fr[N_OPEN + N_MOVE + 3]])[..., ::-1])
    M.R.r.close()

# FIGURE A4_part1_topic3_gearmotor_open.gif
#        A4, part 1, topic A4.3 | "Inside a gear motor"
#        only this one:  .venv/bin/python A4/A4_part1_cut_open_animations.py gear
if do('gear'):
    M = Machine([0.02, 0, -0.002], 0.98, 116, -20)
    a0, a1 = OPEN[1], OPEN[0] + 2 * pi
    k_ = 1.02  # mm per module
    M.cyl('house', 31, -72, 62, DKH)
    M.cyl('house', 33, -12, 4, ALU)
    M.ext('house', sector(28.9, 33, a0, a1), -8, 34, ALU)
    M.ext('house', sector(9, 33, a0, a1), 26, 3, ALU)
    pl = Planet()
    hole = int_gear(54) * k_
    ph = ring_phase(0, planet_phase(0, 0, 18, 18), 18, 54)
    rg = Polygon(circle(28.9 + 0.2, 160), [rotp(hole, ph)])
    wedge = Polygon(np.r_[[[0, 0]], sector(60, 61, *OPEN)[:70]])
    m = trimesh.creation.extrude_polygon(rg.difference(wedge).buffer(0), 12)
    m.apply_translation([0, 0, 0])
    M.add('house', m, (0.30, 0.36, 0.42))
    M.ext('sun', inv_gear(18, bl=0.05) * k_, 0, 12, ACT)
    M.cyl('sun', 3.2, -10, 24, SHAFT)
    M.box('sun', (3.0, 2.2, 12.6), (6.0, 0, 6), 0, (0.92, 0.94, 0.95))
    for j in range(3):
        M.ext(f'p{j}', inv_gear(18, bl=0.05) * k_, 0.3, 11.4, (0.80, 0.54, 0.14), [circle(3.0, 40)])
    arm = Polygon(circle(9))
    for j in range(3):
        a = 2 * pi * j / 3
        x, y = 18 * k_ * c_(a), 18 * k_ * s_(a)
        arm = arm.union(Polygon(circle(5.0, 40, (x, y)))).union(Polygon(np.array([(0, 0), (x, y)])[[0, 1, 1, 0]] + np.array([(-s_(a), c_(a)), (-s_(a), c_(a)), (s_(a), -c_(a)), (s_(a), -c_(a))]) * 4.2))
        M.ext('carrier', circle(2.9, 40, (x, y)), 0, 16, SENSE)
    M.ext('carrier', np.array(arm.exterior.coords)[:-1], 14.5, 4, SENSE)
    M.cyl('carrier', 6.5, 18, 44, SENSE)
    M.box('carrier', (3.0, 3.6, 20), (6.0, 0, 50), 0, (0.92, 0.94, 0.95))
    M.build()
    N = 200
    fr = []
    for k in range(N):
        th = 2 * pi * 4 * k / N
        ca = th / 4
        M.put('house')
        M.put('sun', th)
        M.put('carrier', ca)
        for j in range(3):
            f = ca + 2 * pi * j / 3
            M.put(f'p{j}', planet_phase(f, th, 18, 18), Q @ np.array([18 * k_ * c_(f), 18 * k_ * s_(f), 0]))
        c = from_arr(M.frame())
        c.text(28, 46, 'Gear motor, cut open', 34, INK, True)
        c.text(300, 270, 'motor', 34, WHITE, True, 'c')
        c.text(300, 304, 'as before', 27, (0.80, 0.85, 0.89), False, 'c')
        label(c, 'sun', 520, 60, M.pix((9, -9.5, -2.5)), t2='on the motor shaft, fast', col=ACT)
        label(c, 'ring', 850, 60, M.pix((9, 3.9, 27.6)), t2='stands still')
        label(c, 'output shaft', 1100, 210, M.pix((52, -2, 6.4)), t2='slow and strong', col=SENSE)
        label(c, 'three planets', 330, 590, M.pix((12, -20 + 0, -8)), t2='roll between sun and ring', col=(0.72, 0.47, 0.05))
        c.rrect(850, 520, 360, 96, 14, fill=WHITE)
        c.text(870, 558, 'motor', 28, ACT, True)
        c.text(1190, 558, f'{4 * k / N:.2f} turns', 28, INK, True, 'r')
        c.text(870, 600, 'output', 28, SENSE, True)
        c.text(1190, 600, f'{k / N:.2f} turns', 28, INK, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A4_part1_topic3_gearmotor_open.gif', 18, 96, dither='none')
    cv2.imwrite('/tmp/robotics/A4/cut_g.png', np.hstack([fr[0], fr[61]])[..., ::-1])
    M.R.r.close()
