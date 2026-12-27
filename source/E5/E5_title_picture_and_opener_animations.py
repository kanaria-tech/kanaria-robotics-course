import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import E5_make_webots_world as M, trimesh, random

do = do_(sys.argv[1:])
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
V_ = (0.60, 0.55, 0.92)
Y_ = (0.95, 0.72, 0.25)
BX = GT.mjGEOM_BOX
CY = GT.mjGEOM_CYLINDER


def tm(VF):
    V, Fc = VF
    V = np.array(V)
    T = []
    for a, b, c, d in Fc:
        T += [(a, b, c), (a, c, d), (c, b, a), (d, c, a)]
    return trimesh.Trimesh(V, np.array(T), process=False)


def robot_body(b, al=1.0):
    te = (0.04, 0.54, 0.56, al)
    dk = (0.20, 0.27, 0.33, al)
    og = (0.89, 0.34, 0.18, al)

    def bx(x, y, z, a, b_, c_, col):
        g(b, BX, [a / 2, b_ / 2, c_ / 2], (x, y, z), col)

    for y in (-0.86, 0.86):
        bx(0, y, 0.62, 1.30, 0.08, 0.10, dk)
        for x in (-0.52, 0.52):
            g(b, CY, [0.20, 0.05, 0], (x, y, 0.20), (0.12, 0.14, 0.16, al), (0.7071, 0.7071, 0, 0))
            g(b, CY, [0.10, 0.058, 0], (x, y, 0.20), og, (0.7071, 0.7071, 0, 0))
            bx(x, y, 0.42, 0.07, 0.05, 0.36, dk)
    bx(-0.05, 0, 1.16, 0.96, 1.80, 0.10, te)
    bx(-0.05, 0, 1.22, 0.86, 1.56, 0.02, (0.12, 0.19, 0.36, al))
    for y in (-0.52, 0, 0.52):
        bx(-0.05, y, 1.232, 0.86, 0.012, 0.006, (0.75, 0.8, 0.84, al))
    for x in (-0.45, 0.35):
        for y in (-0.86, 0.86):
            bx(x, y, 0.90, 0.06, 0.06, 0.50, dk)
    bx(0.45, 0, 1.13, 0.12, 0.18, 0.12, (0.95, 0.66, 0.23, al))
    bx(-0.45, 0, 0.36, 0.05, 1.24, 0.04, dk)
    for i in range(12):
        g(b, CY, [0.012, 0.03, 0], (-0.45, -0.55 + 0.1 * i, 0.32), og)
    for y in (-0.45, 0.45):
        bx(-0.45, y, 0.74, 0.04, 0.04, 0.76, dk)
    g(b, CY, [0.13, 0.10, 0], (-0.30, 0, 1.33), (0.93, 0.94, 0.95, al))


def scene(rows, xs, weeds, w, h, ss, fovy, plants_move=True):
    sp = mujoco.MjSpec()
    sp.compiler.inertiafromgeom = mujoco.mjtInertiaFromGeom.mjINERTIAFROMGEOM_TRUE
    for i in range(3):
        mesh(sp, f'L{i}', tm(M.lettuce(i)))
        mesh(sp, f'W{i}', tm(M.weed(i, i + 7)))
    rb = sp.worldbody.add_body(name='rob', pos=(0, 0, 0.0001))
    robot_body(rb)
    R_ = random.Random(4)
    pl = sp.worldbody.add_body(name='field', pos=(0, 0, 0.0001))
    k = 0
    ms = {}
    for y in rows:
        for x in xs:
            r = R_.uniform(0.09, 0.115)
            n = f'l{k}'
            ms[n] = sp.add_mesh(name=n, file=OUT + f'L{k%3}.stl', scale=[r] * 3, inertia=mujoco.mjtMeshInertia.mjMESH_INERTIA_SHELL)
            q = R_.uniform(0.9, 1.1)
            a = R_.uniform(0, 6.28)
            g(pl, pos=(x, y, r * 0.32), rgba=(0.42 * q, 0.66 * q, 0.25 * q, 1), quat=(c_(a / 2), 0, 0, s_(a / 2)), meshname=n)
            k += 1
    for i, (x, y, r) in enumerate(weeds):
        n = f'w{i}'
        sp.add_mesh(name=n, file=OUT + f'W{i%3}.stl', scale=[r] * 3, inertia=mujoco.mjtMeshInertia.mjMESH_INERTIA_SHELL)
        b = sp.worldbody.add_body(name=f'wb{i}', pos=(x, y, 0.0001))
        g(b, pos=(0, 0, r * 0.35), rgba=(0.96, 0.45, 0.20, 1), meshname=n)
    return Robot(spec=sp, w=w, h=h, ss=ss, fovy=fovy)


ROWS = (-0.36, 0, 0.36)


def cone(c, P, x, al=0.16):
    q = [P((x + 0.45 + a * 0.49, b * 0.62, 0.01)) for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
    tp = P((x + 0.45, 0, 1.08))
    poly(c, q, T_, al * 1.3)
    for i in range(4):
        poly(c, [tp, q[i], q[(i + 1) % 4]], T_, al * 0.45)
    c.line(q + [q[0]], T_, 4, 0.9)


# FIGURE E5_title_picture.jpg
#        E5, slide 1 "Where do robots work?" | Title picture
#        only this one: python3 E5/E5_title_picture_and_opener_animations.py hero
if do('hero'):
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([15, 23, 31.0])
    c1 = np.array([40, 54, 64.0])
    dd = np.clip(1 - np.hypot((xx - 1450) / 1100, (yy - 640) / 760), 0, 1)[..., None]
    bg = np.clip(c0 + (c1 - c0) * dd, 0, 255).astype(np.uint8)
    c = from_arr(bg)
    rn = random.Random(3)
    we = []
    while len(we) < 34:
        x, y, r = rn.uniform(-1.6, 3.2), rn.uniform(-0.55, 0.55), rn.uniform(0.05, 0.085)
        if min(abs(((x - 0.05 + 0.15) % 0.3) - 0.15) + min(abs(y - q) for q in ROWS) for _ in (0,)) > 0.13:
            we.append((x, y, r))
    we = [q for q in we if q[0] > -0.40]
    R = scene([a + b for b in (0, 1.72) for a in ROWS], np.arange(-1.75, 3.6, 0.30), we, W, H, 2, 26)
    v = ([0.18, -1.22, 0.50], 6.4, 152, -22)
    P = Cam(*v, 26, W, H)
    R.view(*v)
    for y0 in (0, 1.72):
        poly(c, [P((-2.0, y0 - 0.65, 0)), P((3.8, y0 - 0.65, 0)), P((3.8, y0 + 0.65, 0)), P((-2.0, y0 + 0.65, 0))], (0.30, 0.25, 0.22), 0.55)
    cone(c, P, 0, 0.14)
    im = over(R.frame(), c.arr())
    cv2.imwrite(AS + 'E5_title_picture.jpg', im[..., ::-1], [1, 92])
    R.r.close()

# FIGURE E5_slide47_simulation_robot.png
#        E5, slide 47 "One robot, the whole course" | Look back at the course | book: Figure 39.10 (page 606)
#        only this one: python3 E5/E5_title_picture_and_opener_animations.py still
if do('still'):
    R = scene([], [], [], 1100, 900, 2, 26)
    R.view([0, 0, 0.62], 5.0, 152, -16)
    save(trim(R.frame()), AS + 'E5_slide47_simulation_robot.png')
    R.r.close()

# FIGURE E5_slide05_topic1_opener.gif
#        E5, slide 5 "In the field" | topic E5.1 Agriculture
#        only this one: python3 E5/E5_title_picture_and_opener_animations.py o1
if do('o1'):
    S = 720
    N = 60
    rn = random.Random(5)
    base_w = [(0.20, 0.17, 0.07), (0.52, -0.20, 0.06), (0.80, 0.20, 0.08), (1.10, -0.52, 0.065), (1.38, 0.52, 0.06)]
    L = 1.5
    we = [(x + L * i, y, r) for i in range(-2, 3) for x, y, r in base_w]
    R = scene(ROWS, np.arange(-3.3, 3.4, 0.30), we, S, S, 2, 30)
    v = ([0.10, 0, 0.42], 4.9, 146, -26)
    P = Cam(*v, 30, S, S)
    R.view(*v)
    fr = []
    for k in range(N):
        sh = L * k / N
        c = Cv(S, S, DK)
        setb(R, 'field', (-(sh % 0.3), 0, 0.0001))
        for i, (x, y, r) in enumerate(we):
            X = x - sh
            ok = -0.45 < X < 2.2
            setb(R, f'wb{i}', (X, y, 0.0001) if ok else (0, 0, -9))
            gi = R.m.body_geomadr[R.m.body(f'wb{i}').id]
            f = ease((1.25 - X) / 0.35)
            R.m.geom_rgba[gi, :3] = np.array([0.22, 0.50, 0.22]) * (1 - f) + np.array([0.98, 0.42, 0.16]) * f
        poly(c, [P((-2.0, -0.65, 0)), P((2.6, -0.65, 0)), P((2.6, 0.65, 0)), P((-2.0, 0.65, 0))], (0.36, 0.29, 0.25), 0.55)
        cone(c, P, 0, 0.17)
        im = over(R.frame(), c.arr())
        c = from_arr(im)
        for x, y, r in we:
            X = x - sh
            if -0.50 < X < -0.40:
                c.line([P((-0.45, y, 0.30)), P((X, y, 0.02))], (0.40, 0.65, 0.95), 9, 0.9)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E5_slide05_topic1_opener.gif', 13, 144)
    R.r.close()

# FIGURE E5_slide14_topic2_opener.gif
#        E5, slide 14 "In the factory" | topic E5.2 Factories and warehouses
#        only this one: python3 E5/E5_title_picture_and_opener_animations.py o2
if do('o2'):
    S = 720
    N = 66
    sp = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda.xml')
    sp.compiler.fusestatic = False
    for i in range(7):
        b = sp.worldbody.add_body(name=f'p{i}', pos=(9, 9, 9))
        g(b, BX, [0.035, 0.035, 0.035], (0, 0, 0), ((0.96, 0.62, 0.22, 1), (0.27, 0.70, 0.74, 1), (0.60, 0.55, 0.92, 1))[i % 3])
    b = sp.worldbody.add_body(name='be', pos=(0.45, -0.35, 0.0001))
    g(b, BX, [0.95, 0.10, 0.03], (0, 0, 0.12), (0.33, 0.41, 0.48, 1))
    b = sp.worldbody.add_body(name='be2', pos=(0.0, 0.45, 0.0001))
    g(b, BX, [0.95, 0.13, 0.03], (0.4, 0, 0.12), (0.33, 0.41, 0.48, 1))
    for x in (-0.35, 1.15):
        for y in (-0.35, 0.45):
            b = sp.worldbody.add_body(name=f'q{x}{y}', pos=(x, y, 0.0001))
            g(b, BX, [0.03, 0.08, 0.05], (0, 0, 0.045), (0.25, 0.32, 0.38, 1))
    R = Robot(spec=sp, w=S, h=S, ss=2, fovy=30)
    v = ([0.32, 0.03, 0.32], 3.0, 222, -24)
    P = Cam(*v, 30, S, S)
    R.view(*v)
    hb = R.m.body('hand').id
    R.d.qpos[:7] = [-0.6, 0.2, 0, -2.0, 0, 2.2, 0.4]
    fr = []
    A = np.array([0.50, -0.35, 0.185])
    B0 = np.array([0.50, 0.45, 0.185])
    up = np.array([0, 0, 0.20])
    sm = lambda a, b, u: a + (b - a) * ease(u)

    def tgt(u):
        if u < 0.12:
            return sm(A + up, A, u / 0.12), 0
        if u < 0.18:
            return A, 1
        if u < 0.30:
            return sm(A, A + up, (u - 0.18) / 0.12), 1
        if u < 0.50:
            return sm(A + up, B0 + up, (u - 0.30) / 0.2), 1
        if u < 0.62:
            return sm(B0 + up, B0, (u - 0.50) / 0.12), 1
        if u < 0.68:
            return B0, 0
        if u < 0.78:
            return sm(B0, B0 + up, (u - 0.68) / 0.10), 0
        return sm(B0 + up, A + up, (u - 0.78) / 0.22), 0

    q0 = np.array([0, 0.3, 0, -1.9, 0, 2.2, 0.785])
    for k in range(-30, N):
        u = (k % N) / N
        t, hold = tgt(u)
        for _ in range(14):
            mujoco.mj_forward(R.m, R.d)
            X = R.d.xmat[hb].reshape(3, 3)
            p = R.d.xpos[hb] + X[:, 2] * 0.105
            J_ = np.zeros((3, R.m.nv))
            Jr = np.zeros((3, R.m.nv))
            mujoco.mj_jac(R.m, R.d, J_, Jr, p, hb)
            e = np.r_[t - p, 0.6 * np.cross(X[:, 2], [0, 0, -1.0])]
            Jq = np.vstack([J_[:, :7], 0.6 * Jr[:, :7]])
            Ji = Jq.T @ np.linalg.inv(Jq @ Jq.T + 0.002 * np.eye(6))
            R.d.qpos[:7] += np.clip(Ji @ e + (np.eye(7) - Ji @ Jq) @ (0.05 * (q0 - R.d.qpos[:7])), -0.12, 0.12)
        R.d.qpos[7:9] = 0.034 if (hold or 0.10 < u < 0.7) else 0.04
        if k < 0:
            continue
        for i in range(2):
            x = 0
            setb(R, f'p{i}', (x + 0.45 * (u if u > 0.18 else u) - 0 if 0 else 0.50 - 0.45 * (i + 1) + 0.45 * min(1, max(0, (u - 0.3) / 0.55)), -0.35, 0.185))
        mujoco.mj_forward(R.m, R.d)
        pt = t if 0.15 < u < 0.65 else None
        setb(R, 'p3', tuple(A) if u <= 0.15 else tuple(t) if u < 0.65 else (0.50 + 0.45 * ease((u - 0.68) / 0.3), 0.45, 0.185))
        for i in range(2):
            setb(R, f'p{4+i}', (0.95 + 0.45 * i + (0.45 * ease((u - 0.68) / 0.3) if u > 0.68 else 0), 0.45, 0.185) if i == 0 else (9, 9, 9))
        for i, cc in enumerate(range(3)):
            pass
        c = Cv(S, S, DK)
        [c.line([P((x, -1, 0)), P((x, 1.1, 0))], (0.55, 0.63, 0.70), 1.4, 0.20) for x in np.arange(-1, 1.7, 0.3)]
        [c.line([P((-1, y, 0)), P((1.6, y, 0))], (0.55, 0.63, 0.70), 1.4, 0.20) for y in np.arange(-1, 1.2, 0.3)]
        fr.append(over(R.frame(), c.arr()))
    write_gif(fr, GIF + 'E5_slide14_topic2_opener.gif', 14, 144)
    R.r.close()
