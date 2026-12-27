import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from A4_shared_gear_shapes import *
from A4_part1_motor_animations import stator, rotor, PH, AX
import trimesh
from shapely.geometry import Polygon

do = do_(sys.argv[1:])
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
GR = (0.55, 0.63, 0.70)
A_ = (0.95, 0.66, 0.23)


def glow(c, p, r, col):
    c.circ(*p, r * 2.1, fill=col, a=0.16)
    c.circ(*p, r * 1.5, fill=col, a=0.22)
    c.circ(*p, r, fill=col)


def ext(P, h, holes=()):
    return trimesh.creation.extrude_polygon(Polygon(P, holes), h)


def circ(r, n=80, o=(0, 0)):
    t = np.linspace(0, 2 * pi, n, endpoint=False)
    return np.stack([o[0] + r * np.cos(t), o[1] + r * np.sin(t)], 1)


U = 0.004  # metres per module


def actuator(sp, explode=True):
    """own actuator: stator with coils, rotor cup with magnets, one planetary stage, output flange. axis = z"""
    B = {}
    add = lambda n: B.setdefault(n, sp.worldbody.add_body(name=n))
    Zs, Zp = 18, 18
    Zr = 54
    pl = Planet()

    def m(name, mesh_, body, col, **k):
        mesh_.apply_translation([0, 0, 0])
        mesh(sp, name, mesh_)
        g(body, meshname=name, rgba=(*col, 1), **k)

    b = add('stator')
    T = 12
    prof = []
    R0, R1, R2 = 11, 14, 23.5
    for i in range(T):
        a = 2 * pi * i / T
        for r, w in ((R1, 0.10), (R2 - 3, 0.10), (R2 - 3, 0.225), (R2, 0.225)):
            prof.append((r * c_(a - w * (1 if r > R2 - 3.1 else R1 / r)), r * s_(a - w * (1 if r > R2 - 3.1 else R1 / r))))
        for r, w in ((R2, 0.225), (R2 - 3, 0.225), (R2 - 3, 0.10), (R1, 0.10)):
            prof.append((r * c_(a + w * (1 if r > R2 - 3.1 else R1 / r)), r * s_(a + w * (1 if r > R2 - 3.1 else R1 / r))))
    st = ext(np.array(prof) * U, 6 * U, [circ(R0 * U)])
    m('a4_stat', st, b, (0.55, 0.61, 0.67))
    for i in range(T):
        a = 2 * pi * i / T
        co = trimesh.creation.box((6.0 * U, 4.6 * U, 8.0 * U))
        co.apply_translation([17.4 * U, 0, 3 * U])
        co.apply_transform(trimesh.transformations.rotation_matrix(a, [0, 0, 1]))
        cc = [(0.93, 0.42, 0.22), (0.20, 0.66, 0.68), (0.52, 0.47, 0.90)][i % 3]
        m(f'a4_co{i}', co, b, cc)
    b = add('rotor')
    ro = ext(circ(29 * U), 7 * U, [circ(26.4 * U)])
    m('a4_ro', ro, b, (0.16, 0.20, 0.25))
    cap = ext(circ(29 * U), 1.2 * U, [circ(6 * U)])
    m('a4_cap', cap, b, (0.16, 0.20, 0.25), pos=(0, 0, -1.2 * U))
    for i in range(14):
        a0 = 2 * pi * i / 14 + 0.02
        a1 = 2 * pi * (i + 1) / 14 - 0.02
        t = np.linspace(a0, a1, 6)
        P = np.r_[np.stack([26.3 * np.cos(t), 26.3 * np.sin(t)], 1), np.stack([24.3 * np.cos(t[::-1]), 24.3 * np.sin(t[::-1])], 1)] * U
        m(f'a4_mg{i}', ext(P, 6.4 * U), b, (0.80, 0.30, 0.24) if i % 2 else (0.30, 0.42, 0.66), pos=(0, 0, 0.3 * U))
    sc = 0.42
    b = add('ring')
    m('a4_rg', ext(circ(31 * sc * U, 120), 5 * U, [int_gear(54) * sc * U]), b, (0.36, 0.42, 0.48))
    b = add('sun')
    m('a4_sun', ext(inv_gear(18, bl=0.05) * sc * U, 5 * U), b, (0.90, 0.36, 0.20))
    m('a4_shaft', trimesh.creation.cylinder(radius=2.6 * U, height=16 * U), b, (0.75, 0.79, 0.83), pos=(0, 0, -6 * U))
    for j in range(3):
        b = add(f'p{j}')
        m(f'a4_p{j}', ext(inv_gear(18, bl=0.05) * sc * U, 4.6 * U, [circ(3.0 * sc * U)]), b, (0.95, 0.66, 0.23), pos=(0, 0, 0.2 * U))
    b = add('carrier')
    fl = ext(
        circ(24 * sc * U * 1.05),
        2.2 * U,
        [circ(4.0 * sc * U)] + [circ(1.6 * sc * U, 30, (19 * sc * U * c_(q), 19 * sc * U * s_(q))) for q in np.arange(6) * pi / 3 + 0.5],
    )
    m('a4_fl', fl, b, (0.06, 0.60, 0.62))
    for j in range(3):
        m(
            f'a4_pin{j}',
            trimesh.creation.cylinder(radius=2.6 * sc * U, height=6 * U),
            b,
            (0.06, 0.60, 0.62),
            pos=(18 * sc * U * c_(2 * pi * j / 3), 18 * sc * U * s_(2 * pi * j / 3), -3 * U),
        )
    return B, sc


def pose(R, th, e, sc):
    """th motor angle, e 0..1 exploded. axis along world x for a side view"""
    q = ry(pi / 2)
    ax = np.array([1.0, 0, 0])
    pl = Planet()
    ca = th / 4
    z = {'rotor': -34 * e - 1.6, 'stator': -14 * e, 'sun': 16 * e + 7.5, 'ring': 20 * e + 7.5, 'p': 31 * e + 7.5, 'carrier': 50 * e + 13.5}
    P = lambda k: ax * z[k] * U
    setb(R, 'stator', P('stator'), q)
    setb(R, 'rotor', P('rotor'), q @ rz(th))
    setb(R, 'sun', P('sun'), q @ rz(th))
    setb(R, 'ring', P('ring'), q @ rz(ring_phase(0, planet_phase(0, 0, 18, 18), 18, 54)))
    for j in range(3):
        f = ca + 2 * pi * j / 3
        setb(R, f'p{j}', P('p') + q @ np.array([18 * sc * U * c_(f), 18 * sc * U * s_(f), 0]), q @ rz(planet_phase(f, th, 18, 18)))
    setb(R, 'carrier', P('carrier'), q @ rz(ca))


# FIGURE A4_part1_title_picture.jpg
#        A4, part 1, slide 1 "Where is the muscle?" | Title picture
# FIGURE A4_part1_slide04_topic1_opener.gif
#        A4, part 1, slide 7 "What makes the force?" | A4.1 Motors
# FIGURE A4_part1_slide23_topic3_opener.gif
#        A4, part 1, slide 30 "Why does almost every robot need gears?" | A4.3 Gears
# FIGURE A4_part1_slide14_topic2_opener.gif
#        A4, part 1, slide 21 "What does the driver do?" | A4.2 Drivers
# FIGURE A4_part1_slide32_topic4_opener.gif
#        A4, part 1, slide 43 "Which motor and which gear do I need?" | A4.4 Choosing a motor
if __name__ == '__main__':
    if do('hero'):
        W, H = 2000, 1125
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        c0 = np.array([15, 23, 31.0])
        c1 = np.array([44, 60, 74.0])
        dd = np.clip(1 - np.hypot((xx - 1430) / 1050, (yy - 600) / 720), 0, 1)[..., None]
        bg = c0 + (c1 - c0) * dd
        sp = mujoco.MjSpec()
        B, sc = actuator(sp)
        R = Robot(spec=sp, w=1255, h=1125, ss=2, fovy=26, amb=0.42)
        pose(R, 0.35, 1.0, sc)
        R.view([0.030, 0, -0.005], 1.10, 58, -20)
        f = R.frame().astype(np.float32)
        al = f[..., 3:] / 255
        ox = 745
        sub = bg[:, ox:]
        sub[:] = sub * (1 - al) + f[..., :3] * al
        a = np.clip(bg, 0, 255).astype(np.uint8)
        cv2.imwrite(AS + 'A4_part1_title_picture.jpg', a[..., ::-1], [1, 93])
        cv2.imwrite('/tmp/robotics/A4/h1.jpg', cv2.resize(a[..., ::-1], (1000, 562)))
    if do('o1'):
        sp = mujoco.MjSpec()
        B, sc = actuator(sp)
        R = Robot(spec=sp, w=900, h=900, ss=2, fovy=26, amb=0.45)
        N = 84
        fr = []
        for k in range(N):
            u = 2 * pi * k / N
            pose(R, 2 * pi * 2 * k / N / 1.0 * 2 / 7 * 3.5, 0.0, sc)
            q = ry(pi / 2)
            ex = 0.5 - 0.5 * c_(u)
            for n, z in (('stator', 0), ('rotor', -1.6 - 26 * ex)):
                setb(R, n, np.array([z * U, 0, 0]), q @ rz(2 * pi * 2 * k / N if n == 'rotor' else 0))
            for n in ('sun', 'ring', 'carrier', 'p0', 'p1', 'p2'):
                setb(R, n, (0, 0, -5), np.eye(3))
            R.view([-0.028, 0, 0], 0.92, 146 + 10 * s_(u), -14)
            fr.append(over(R.frame(), DKB))
        write_gif(fr, GIF + 'A4_part1_slide04_topic1_opener.gif', 18, 128)
        R.r.close()
    if do('o3'):
        sp = mujoco.MjSpec()
        B, sc = actuator(sp)
        R = Robot(spec=sp, w=900, h=900, ss=2, fovy=26, amb=0.45)
        N = 90
        fr = []
        for k in range(N):
            u = 2 * pi * k / N
            th = 2 * pi * 4 * k / N / 3
            pose(R, th, 0.0, sc)
            for n in ('stator', 'rotor'):
                setb(R, n, (0, 0, -5), np.eye(3))
            q = ry(pi / 2)
            setb(R, 'carrier', np.array([-1.6 * U, 0, 0]) + np.array([13.5 * U - 6 * U, 0, 0]) * 0 + np.array([4.2 * U, 0, 0]), q @ rz(th / 4)) if 0 else None
            R.view([0.045, 0, 0], 0.42, 24 + 6 * s_(u), -16) if 0 else R.view([0.038, 0, 0], 0.47, 38 + 10 * s_(u), -16)
            fr.append(over(R.frame(), DKB))
        write_gif(fr, GIF + 'A4_part1_slide23_topic3_opener.gif', 18, 128)
        R.r.close()
    if do('o2'):
        S = 900
        N = 90
        fr = []
        cols = [O_, T_, (0.60, 0.55, 0.92)]
        for k in range(N):
            c = Cv(S, S, DK)
            f = 2 * pi * k / N
            o = (235, 450)
            R0 = 170
            c.circ(*o, R0, stroke=GR, w=2, a=0.5)
            v = (o[0] + R0 * c_(f), o[1] - R0 * s_(f))
            for i, cl in enumerate(cols):
                a = 2 * pi * i / 3 + pi / 2
                p = (o[0] + R0 * 1.18 * c_(a), o[1] - R0 * 1.18 * s_(a))
                c.line([o, p], cl, 4, 0.35)
                d = c_(f - a)
                q = (o[0] + R0 * d * c_(a), o[1] - R0 * d * s_(a))
                c.line([o, q], cl, 12, 0.9)
                pts = [(470 + 400 * j / 120, 170 + i * 280 - 95 * c_(f - 2 * pi * j / 120 * 1.4 - a)) for j in range(121)]
                c.line([(470, 170 + i * 280), (870, 170 + i * 280)], GR, 2, 0.4)
                [c.line(pts[m : m + 9], cl, 8, 1 - 0.75 * m / 120) for m in range(0, 112, 8)]
                glow(c, pts[0], 11, cl)
            c.line([o, v], WHITE, 9)
            glow(c, v, 15, A_)
            c.circ(*o, 12, fill=WHITE)
            fr.append(c.arr())
        write_gif(fr, GIF + 'A4_part1_slide14_topic2_opener.gif', 18, 96, dither='none')
    if do('o4'):
        S = 900
        N = 110
        fr = []
        al = math.radians(17)
        for k in range(N):
            u = k / N
            c = Cv(S, S, DK)
            A = (120, 690)
            L = 640
            e = lambda s, h: (A[0] + s * c_(al) - h * s_(al) * 1.0, A[1] - s * s_(al) - h * c_(al))
            poly(c, [(20, 690), A, e(L, 0), (900, e(L, 0)[1]), (900, 760), (20, 760)], (0.20, 0.27, 0.34))
            c.line([(20, 690), A, e(L, 0), (900, e(L, 0)[1])], GR, 4)
            s = 60 + 430 * ease(min(1, u / 0.62)) if u < 0.62 else 60 + 430 * (1 - ease((u - 0.70) / 0.26)) if u > 0.70 else 490
            hot = ease(min(1, u / 0.62)) if u < 0.70 else 1 - 0.9 * ease((u - 0.70) / 0.3)
            col = tuple(np.array(T_) * (1 - hot) + np.array((0.98, 0.30, 0.15)) * hot)
            W_ = [e(s, 34), e(s + 150, 34)]
            b = [e(s - 45, 52), e(s + 195, 52), e(s + 195, 128), e(s - 45, 128)]
            poly(c, b, (0.90, 0.93, 0.95))
            poly(c, [e(s - 10, 132), e(s + 150, 132), e(s + 150, 215), e(s - 10, 215)], (0.75, 0.45, 0.20))
            m = e(s + 20, 86)
            glow(c, m, 26, col)
            for w in W_:
                c.circ(*w, 36, fill=(0.10, 0.14, 0.18))
                c.circ(*w, 24, fill=GR)
                a = -s / 36
                c.line([w, (w[0] + 22 * c_(a), w[1] - 22 * s_(a))], DK, 6)
            c.rrect(640, 110, 60, 330, 30, fill=(0.19, 0.26, 0.32), stroke=GR, lw=4)
            h = 290 * (0.08 + 0.92 * hot)
            c.rrect(652, 428 - h, 36, h, 18, fill=col)
            [c.line([(712, 428 - 290 * q), (738, 428 - 290 * q)], GR, 4) for q in (0.1, 0.4, 0.7, 1)]
            fr.append(c.arr())
        write_gif(fr[60:] + fr[:60], GIF + 'A4_part1_slide32_topic4_opener.gif', 18, 96, dither='none')
