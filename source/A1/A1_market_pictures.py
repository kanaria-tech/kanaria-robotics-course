"""Pictures of robots at work for lecture A1: five own 3D scenes and one photograph by NASA/JPL.

    python3 A1/A1_market_pictures.py               all
    python3 A1/A1_market_pictures.py farm home     only these

The scenes are built from boxes, cylinders and other simple shapes, and rendered with MuJoCo. All robots in them are own designs,
no real products. One exception: the arm in 'factory' is the UR5e of the MuJoCo Menagerie (Universal Robots; BSD licence), with an own welding tool.
The picture of the hospital, which belongs to the same family, comes from A1_surgical_robot_model.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from scene3d import *
from shapely.geometry import LineString, Point, box as rect

which = sys.argv[1:]
do = lambda n: not which or n in which
pi = math.pi
W, H = 1110, 673  # the size of the hospital picture
BX, CY, SP, EL, CA = GT.mjGEOM_BOX, GT.mjGEOM_CYLINDER, GT.mjGEOM_SPHERE, GT.mjGEOM_ELLIPSOID, GT.mjGEOM_CAPSULE
WHITE, STEEL, SLATE, DARK = (0.93, 0.94, 0.95, 1), (0.62, 0.67, 0.72, 1), (0.23, 0.28, 0.33, 1), (0.13, 0.15, 0.18, 1)
TEAL, BLUE, AMBER, ORANGE = (0.05, 0.56, 0.58, 1), (0.35, 0.62, 0.75, 1), (0.95, 0.66, 0.23, 1), (0.90, 0.35, 0.17, 1)
FLOOR, WOOD, SOIL = (0.80, 0.83, 0.86, 1), (0.76, 0.56, 0.36, 1), (0.46, 0.35, 0.27, 1)
Y90, X90 = (0.70710678, 0, 0.70710678, 0), (0.70710678, 0.70710678, 0, 0)  # a cylinder along x, along y


def solid(sp, body, name, m, rgba, pos=(0, 0, 0), quat=(1, 0, 0, 0)):
    """a trimesh shape as a part of the scene; MuJoCo gets the points directly, without a file"""
    if not any(x.name == name for x in sp.meshes):
        m = m.copy()
        m.unmerge_vertices()  # flat faces, sharp edges
        sp.add_mesh(name=name, uservert=m.vertices.ravel(), userface=m.faces.ravel(), inertia=mujoco.mjtMeshInertia.mjMESH_INERTIA_SHELL)
    return g(body, pos=pos, rgba=rgba, quat=quat, meshname=name)


def slab(x, y, h, r):
    """a flat block with round corners, x by y by h, its middle at the origin"""
    m = TC.extrude_polygon(rect(-x / 2 + r, -y / 2 + r, x / 2 - r, y / 2 - r).buffer(r, 12), h)
    m.apply_translation([0, 0, -h / 2])
    return m


def bar(body, a, b, r, rgba, type=CA):
    """a round bar from the point a to the point b"""
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    n = np.linalg.norm(d)
    q = Rot.align_vectors([d / n], [[0, 0, 1]])[0].as_quat()
    return g(body, type, [r, n / 2, 0], tuple((a + b) / 2), rgba, (q[3], q[0], q[1], q[2]))


def shoot(sp, view, pose=None, fovy=30, sun=(-0.45, 0.60, -1.0), n=72, spread=0.15):
    """The picture with soft shadows: the mean of n pictures, each with the lamp at a slightly different place. Transparent background"""
    r = Robot(spec=sp, w=W, h=H, ss=2, fovy=fovy, amb=0.42)
    if pose:
        pose(r)
    r.view(*view)
    r.m.light_castshadow[0] = 1  # the first of the two lamps of lib/mjr.py
    r.m.light_diffuse[0] = 0.48
    sun = np.array(sun) / np.linalg.norm(sun)
    rnd = np.random.default_rng(3)
    acc = 0
    for _ in range(n):
        d = sun + rnd.normal(0, spread, 3)
        r.m.light_dir[0] = d / np.linalg.norm(d)
        r.m.light_pos[0] = np.array(view[0]) - 6 * r.m.light_dir[0]
        acc = acc + r.frame().astype(np.float32)
    r.r.close()
    return np.clip(acc / n + 0.5, 0, 255).astype(np.uint8)


def write(rgba, name):
    im = over(rgba, PB) if rgba.shape[2] == 4 else rgba
    cv2.imwrite(AS + name, im[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 93])
    print(name, im.shape[1], 'x', im.shape[0])


# FIGURE A1_topic1_sojourner_photo.jpg
#        A1, "From 1997: robots leave the prepared world" | topic A1.1
#        only this one: python3 A1/A1_market_pictures.py photo
#        a part of the photograph PIA01551 "Newly Deployed Sojourner Rover", credit: NASA/JPL (needs the internet once)
#        page: https://science.nasa.gov/photojournal/newly-deployed-sojourner-rover/     (nothing changed except the cut and the size)
if do('photo'):
    import urllib.request

    f = '/tmp/robotics/A1/PIA01551.tif'
    if not os.path.exists(f):
        u = 'https://assets.science.nasa.gov/content/dam/science/psd/photojournal/pia/pia01/pia01551/PIA01551.tif'
        data = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'python'}), timeout=60).read()
        assert data[:4] in (b'II*\0', b'MM\0*'), 'this is not a TIFF picture'
        open(f, 'wb').write(data)
    a = cv2.imread(f)
    assert a is not None and a.shape == (572, 1099, 3), 'not the picture that we expect'
    x, y, w, h = 268, 57, 684, 456  # the rover, without the black corners of the mosaic
    write(cv2.resize(a[y : y + h, x : x + w], (2 * w, 2 * h), interpolation=cv2.INTER_CUBIC)[..., ::-1], 'A1_topic1_sojourner_photo.jpg')

# FIGURE A1_topic4_factory.jpg
#        A1, "Who uses robots, and for what?" and "Where the world is prepared for the robot" | topic A1.4
#        only this one: python3 A1/A1_market_pictures.py factory
if do('factory'):
    sp = mujoco.MjSpec()
    b = sp.worldbody
    solid(sp, b, 'floor', slab(3.6, 2.9, 0.06, 0.05), FLOOR, (0.35, 0.1, -0.03))
    # the arm on its foot
    g(b, CY, [0.17, 0.02, 0], (0, 0, 0.02), SLATE)
    g(b, CY, [0.11, 0.20, 0], (0, 0, 0.22), STEEL)
    g(b, CY, [0.13, 0.012, 0], (0, 0, 0.432), SLATE)
    arm = mujoco.MjSpec.from_file(MEN + 'universal_robots_ur5e/ur5e.xml')
    for k in list(arm.keys):
        arm.delete(k)
    b.add_frame(pos=[0, 0, 0.444]).attach_body(arm.body('base'), 'u_', '')
    # own welding tool: a dark handle and a bent copper nozzle; tool = its tip, seen from the flange (z out of the flange)
    fl = sp.body('u_wrist_3_link')
    s0, Rf = np.array([0, 0.1, 0]), Rot.from_quat([1, 0, 0, -1]).as_matrix()  # the flange of the model (attachment_site)
    at = lambda p: s0 + Rf @ np.array(p, float)
    TOOL = np.array([0.0, 0.075, 0.235])
    bar(fl, at([0, 0, 0.0]), at([0, 0, 0.035]), 0.036, SLATE, CY)
    bar(fl, at([0, 0, 0.03]), at([0, 0, 0.15]), 0.021, DARK)
    bar(fl, at([0, 0, 0.15]), at(TOOL * [1, 0.72, 1] - [0, 0, 0.028]), 0.014, (0.78, 0.48, 0.30, 1))
    bar(fl, at(TOOL * [1, 0.72, 1] - [0, 0, 0.028]), at(TOOL), 0.007, (0.78, 0.48, 0.30, 1))
    # the table and the frame of square steel tubes
    T = np.array([0.74, 0.0, 0.0])
    solid(sp, b, 'table', slab(0.74, 1.10, 0.05, 0.02), SLATE, tuple(T + [0, 0, 0.44]))
    for sx in (-1, 1):
        for sy in (-1, 1):
            g(b, BX, [0.03, 0.03, 0.21], tuple(T + [sx * 0.31, sy * 0.48, 0.21]), STEEL)
    t, X, Y, Z0, Z1 = 0.024, 0.24, 0.42, 0.465, 0.74
    TUBE = (0.55, 0.70, 0.80, 1)
    for z in (Z0 + t, Z1):
        for s in (-1, 1):
            g(b, BX, [X + t, t, t], tuple(T + [0, s * Y, z]), TUBE)
            g(b, BX, [t, Y - t, t], tuple(T + [s * X, 0, z]), TUBE)
    for sx in (-1, 1):
        for sy in (-1, 0, 1):
            g(b, BX, [t, t, (Z1 - Z0) / 2 - t], tuple(T + [sx * X, sy * Y, (Z0 + Z1) / 2 + t / 2]), TUBE)
    g(b, BX, [X - t, t, t], tuple(T + [0, 0, Z1]), TUBE)
    # the fence behind
    for p, q in (((-1.30, 1.40), (0.10, 1.40)), ((0.10, 1.40), (1.50, 1.40)), ((-1.30, -0.10), (-1.30, 1.40))):
        p, q = np.array([*p, 0.0]), np.array([*q, 0.0])
        for e in (p, q):
            bar(b, e, e + [0, 0, 1.45], 0.022, AMBER, CY)
        for z in np.linspace(0.18, 1.40, 8):
            bar(b, p + [0, 0, z], q + [0, 0, z], 0.0035 if 0.2 < z < 1.39 else 0.010, STEEL)
        for u in np.linspace(0, 1, 10)[1:-1]:
            bar(b, p + (q - p) * u + [0, 0, 0.18], p + (q - p) * u + [0, 0, 1.40], 0.0035, STEEL)
    HIT = T + [-X, -0.0, Z1 + t + 0.004]  # the joint in the middle of the frame

    def pose(r):
        """joint angles that bring the tip of the tool to the joint, the tool leaning a little"""
        i = mujoco.mj_name2id(r.m, mujoco.mjtObj.mjOBJ_BODY, 'u_wrist_3_link')
        want = rz(-0.5) @ ry(0.35) @ np.array([[1, 0, 0], [0, -1, 0], [0, 0, -1.0]])
        r.d.qpos[:6] = [pi, -1.6, 2.0, -1.9, -pi / 2, 0]
        Jp, Jr = np.zeros((3, r.m.nv)), np.zeros((3, r.m.nv))
        for _ in range(500):
            mujoco.mj_forward(r.m, r.d)
            B = r.d.xmat[i].reshape(3, 3)
            p, F = r.d.xpos[i] + B @ at(TOOL), B @ Rf
            e = np.r_[HIT - p, 0.5 * sum(np.cross(F[:, k], want[:, k]) for k in range(3))]
            if np.linalg.norm(e) < 1e-5:
                break
            mujoco.mj_jac(r.m, r.d, Jp, Jr, p, i)
            J = np.vstack([Jp, Jr])
            r.d.qpos[:6] += J.T @ np.linalg.solve(J @ J.T + 1e-3 * np.eye(6), e)
        print('tip of the tool: %.4f m from the joint' % np.linalg.norm(HIT - p), np.round(r.d.qpos[:6], 2))

    view = ([0.36, 0.0, 0.70], 2.55, 122, -14)
    im = over(shoot(sp, view, pose), PB).astype(np.float32)
    # the light of the weld and some sparks, drawn on the picture
    cam = Cam(*view, 30, W, H)
    x0, y0 = cam(HIT)
    yy, xx = np.mgrid[0:H, 0:W]
    r2 = (xx - x0) ** 2 + (yy - y0) ** 2
    for s, a in ((52, 0.32), (17, 0.70), (7, 1.0)):
        k = (a * np.exp(-r2 / (2 * s * s)))[..., None]
        im = im * (1 - k) + np.array([255, 236, 170] if s > 10 else [255, 255, 250]) * k
    im = np.clip(im, 0, 255).astype(np.uint8).copy()
    rnd = np.random.default_rng(11)
    for _ in range(60):
        v = np.array([rnd.normal(0, 0.55), rnd.normal(0, 0.55), rnd.uniform(-0.3, 1.5)])
        t0 = rnd.uniform(0.03, 0.27)
        path = [cam(HIT + v * q - np.array([0, 0, 4.9]) * q * q) for q in (t0, t0 + 0.007, t0 + 0.014)]
        cv2.polylines(im, [np.array([[round(8 * c) for c in p] for p in path], np.int32)], False, (246, 150, 40), 2, cv2.LINE_AA, 3)
    write(im, 'A1_topic4_factory.jpg')

# FIGURE A1_topic4_warehouse.jpg
#        A1, "Where the world is prepared for the robot" | topic A1.4
#        only this one: python3 A1/A1_market_pictures.py warehouse
if do('warehouse'):
    sp = mujoco.MjSpec()
    b = sp.worldbody
    solid(sp, b, 'floor', slab(5.2, 3.4, 0.06, 0.05), FLOOR, (-0.2, 0.2, -0.03))
    CARD = [(0.80, 0.62, 0.43, 1), (0.74, 0.55, 0.36, 1), (0.85, 0.69, 0.50, 1)]
    rnd = np.random.default_rng(5)

    def shelf(x, y, lift=0.0):
        """four posts, two boards, parcels"""
        LX, LY = 0.62, 0.46
        for sx in (-1, 1):
            for sy in (-1, 1):
                g(b, BX, [0.025, 0.025, 0.51], (x + sx * LX, y + sy * LY, 0.51 + lift), BLUE)
        for z in (0.42, 0.90):
            solid(sp, b, 'board', slab(2 * LX + 0.10, 2 * LY + 0.10, 0.035, 0.02), BLUE, (x, y, z + lift))
            for y1 in (-0.24, 0.24):  # two rows of parcels on every board
                u = -LX + 0.05
                while True:
                    w, d, h = rnd.uniform(0.11, 0.20), rnd.uniform(0.13, 0.20), rnd.uniform(0.09, 0.165)
                    if u + 2 * w > LX - 0.03:
                        break
                    c = CARD[rnd.integers(3)]
                    p = np.array([x + u + w, y + y1, z + lift + 0.0175 + h])
                    q = quat(rz(rnd.normal(0, 0.04)))
                    g(b, BX, [w, d, h], tuple(p), c, q)
                    g(b, BX, [w + 0.001, 0.022, h + 0.001], tuple(p), (0.93, 0.86, 0.72, 1), q)  # tape
                    u += 2 * w + rnd.uniform(0.02, 0.06)

    def carrier(x, y, a=0.0, up=0.0):
        """own design: a flat box on wheels with a plate that lifts"""
        q = quat(rz(a))
        P = lambda p: tuple(np.array([x, y, 0]) + rz(a) @ np.array(p, float))
        solid(sp, b, 'body', slab(1.06, 0.72, 0.19, 0.09), TEAL, P([0, 0, 0.165]), q)
        solid(sp, b, 'skirt', slab(1.09, 0.75, 0.05, 0.10), DARK, P([0, 0, 0.095]), q)
        solid(sp, b, 'top', slab(0.98, 0.64, 0.02, 0.07), WHITE, P([0, 0, 0.268]), q)
        g(b, CY, [0.20, 0.03, 0], P([0, 0, 0.29 + up / 2]), STEEL)
        solid(sp, b, 'plate', slab(0.60, 0.50, 0.03, 0.05), SLATE, P([0, 0, 0.315 + up]), q)
        for sx in (-1, 1):
            for sy in (-1, 1):
                g(b, CY, [0.065, 0.025, 0], P([sx * 0.36, sy * 0.33, 0.065]), DARK, quat(rz(a) @ rx(pi / 2)))
        for s in (-1, 1):  # two lamps and the window of the scanner
            g(b, SP, [0.032, 0, 0], P([0.528, s * 0.21, 0.185]), (1.0, 0.93, 0.70, 1), q)
            g(b, BX, [0.004, 0.13, 0.014], P([0.529, 0, 0.215]), DARK, q)

    carrier(-0.45, 0.0, 0.0, 0.045)
    shelf(-0.45, 0.0, 0.028)
    shelf(-0.45, 1.45)
    shelf(1.20, 1.45)
    carrier(1.12, -0.05, -2.75)
    write(shoot(sp, ([0.14, 0.10, 0.44], 4.15, 124, -21), sun=(-0.5, 0.35, -1.0)), 'A1_topic4_warehouse.jpg')

# FIGURE A1_topic4_farm.jpg
#        A1, "Where nothing is prepared" | topic A1.4
#        only this one: python3 A1/A1_market_pictures.py farm
if do('farm'):
    sp = mujoco.MjSpec()
    b = sp.worldbody
    solid(sp, b, 'ground', slab(5.6, 3.9, 0.10, 0.06), (0.52, 0.41, 0.32, 1), (0, 0, -0.05))
    rnd = np.random.default_rng(8)
    GREEN = [(0.33, 0.60, 0.32, 1), (0.42, 0.68, 0.36, 1), (0.27, 0.53, 0.30, 1)]
    ROWS = (-1.40, -0.70, 0.0, 0.70, 1.40)
    for y in ROWS:
        m = TC.extrude_polygon(LineString([(-0.20, 0), (0.20, 0)]).buffer(0.05).intersection(rect(-1, 0, 1, 1)).union(rect(-0.25, -0.02, 0.25, 0.01)), 5.5)
        m.apply_transform(trimesh.transformations.euler_matrix(pi / 2, 0, pi / 2, 'sxyz'))
        m.apply_translation([-2.75, 0, 0])
        solid(sp, b, 'bed', m, SOIL, (0, y, 0))
        for x in np.arange(-2.55, 2.6, 0.40):
            x1, y1, s = x + rnd.normal(0, 0.02), y + rnd.normal(0, 0.015), rnd.uniform(0.85, 1.12)
            a0 = rnd.uniform(0, 6)
            for ring, (n, tilt, L, z) in enumerate(((7, 0.35, 0.115, 0.085), (5, 0.85, 0.095, 0.12), (3, 1.25, 0.07, 0.14))):
                for k in range(n):
                    a = a0 + ring * 0.4 + 2 * pi * k / n
                    d = s * L * math.cos(tilt) * 0.85
                    g(b, EL, [s * L, s * L * 0.55, 0.012], (x1 + d * math.cos(a), y1 + d * math.sin(a), z * s + s * L * 0.6 * math.sin(tilt)), GREEN[(ring + k) % 3], quat(rz(a) @ ry(-tilt)))
    # own design: a carrier on four legs that drives over one row; the wheels run beside the row
    for sy in (-1, 1):
        for sx in (-1, 1):
            p = np.array([sx * 0.62, sy * 0.35, 0.0])
            g(b, CY, [0.21, 0.055, 0], tuple(p + [0, 0, 0.21]), DARK, X90)
            g(b, CY, [0.12, 0.060, 0], tuple(p + [0, 0, 0.21]), AMBER, X90)
            g(b, CY, [0.035, 0.066, 0], tuple(p + [0, 0, 0.21]), STEEL, X90)
            for k in range(14):  # the profile of the tyre
                a = 2 * pi * k / 14
                g(b, BX, [0.012, 0.057, 0.022], tuple(p + [0.208 * math.cos(a), 0, 0.21 + 0.208 * math.sin(a)]), DARK, quat(ry(-a)))
            q = p + [0, sy * 0.085, 0]
            bar(b, q + [0, 0, 0.21], q + [0, 0, 0.80], 0.030, STEEL)
            bar(b, q + [0, 0, 0.80], q + [0, -sy * 0.14, 0.86], 0.030, STEEL)
    solid(sp, b, 'body', slab(1.62, 0.74, 0.17, 0.08), WHITE, (0, 0, 0.93))
    solid(sp, b, 'band', slab(1.64, 0.76, 0.045, 0.09), AMBER, (0, 0, 0.90))
    g(b, BX, [0.70, 0.34, 0.012], (0, 0, 1.055), SLATE, quat(ry(0.0)))  # solar cells
    for i in range(6):
        for j in range(3):
            g(b, BX, [0.106, 0.102, 0.004], (-0.575 + 0.23 * i, -0.22 + 0.22 * j, 1.069), (0.16, 0.27, 0.44, 1))
    # camera, hoe
    bar(b, (0.42, 0, 0.86), (0.42, 0, 0.66), 0.022, SLATE)
    g(b, BX, [0.06, 0.07, 0.045], (0.42, 0, 0.63), TEAL)
    g(b, CY, [0.030, 0.014, 0], (0.42, 0, 0.576), DARK)
    bar(b, (-0.18, 0, 0.86), (-0.18, 0, 0.40), 0.030, STEEL)
    for s in (-1, 1):
        bar(b, (-0.18, 0, 0.42), (-0.18, s * 0.15, 0.36), 0.016, STEEL)
        bar(b, (-0.18, s * 0.15, 0.36), (-0.22, s * 0.15, 0.10), 0.013, STEEL)
        g(b, BX, [0.05, 0.045, 0.006], (-0.20, s * 0.15, 0.075), ORANGE, quat(ry(0.35)))
    for s in (-1, 1):
        g(b, SP, [0.030, 0, 0], (0.815, s * 0.25, 0.955), (1.0, 0.93, 0.70, 1))
    write(shoot(sp, ([0.10, 0.0, 0.50], 3.95, 143, -24)), 'A1_topic4_farm.jpg')

# FIGURE A1_topic4_home.jpg
#        A1, "Where nothing is prepared" | topic A1.4
#        only this one: python3 A1/A1_market_pictures.py home
if do('home'):
    import A1_robot_vacuum_model as vac  # the robot of topic A1.5, not taken apart

    sp = mujoco.MjSpec()
    b = sp.worldbody
    rnd = np.random.default_rng(2)
    for j in range(15):  # the wooden floor: boards of different length and colour
        x = -1.3 - rnd.uniform(0, 0.5)
        while x < 1.2:
            l = rnd.uniform(0.5, 0.95)
            x0, x1 = max(x, -1.3), min(x + l, 1.2)
            k = rnd.uniform(0.92, 1.06)
            if x1 - x0 > 0.02:
                g(b, BX, [(x1 - x0) / 2 - 0.0015, 0.0585, 0.012], ((x0 + x1) / 2, -0.70 + 0.12 * j, -0.012), (0.74 * k, 0.62 * k, 0.49 * k, 1))
            x += l
    g(b, BX, [1.25, 0.90, 0.010], (-0.05, 0.14, -0.018), (0.45, 0.33, 0.22, 1))
    # a carpet, a sofa, a plant
    solid(sp, b, 'carpet', slab(0.95, 0.62, 0.008, 0.03), (0.60, 0.72, 0.78, 1), (-0.72, -0.34, 0.004))
    solid(sp, b, 'carpet2', slab(0.83, 0.50, 0.009, 0.02), (0.72, 0.81, 0.85, 1), (-0.72, -0.34, 0.0045))
    SOFA, SEAT = (0.33, 0.42, 0.52, 1), (0.42, 0.52, 0.62, 1)
    solid(sp, b, 'sofa', slab(1.50, 0.62, 0.14, 0.04), SOFA, (-0.42, 0.74, 0.17))
    for i in (-1, 1):
        solid(sp, b, 'seat', slab(0.60, 0.50, 0.11, 0.05), SEAT, (-0.42 + i * 0.31, 0.68, 0.295))
        solid(sp, b, 'side', slab(0.14, 0.65, 0.35, 0.04), SOFA, (-0.42 + i * 0.69, 0.735, 0.27))
        for y in (0.47, 0.98):
            g(b, CY, [0.018, 0.05, 0], (-0.42 + i * 0.66, y, 0.05), WOOD)
    solid(sp, b, 'back', slab(1.50, 0.16, 0.50, 0.04), SOFA, (-0.42, 1.00, 0.36))
    g(b, CY, [0.105, 0.10, 0], (0.60, 0.74, 0.10), WHITE)
    g(b, CY, [0.092, 0.004, 0], (0.60, 0.74, 0.199), SOIL)
    for k in range(11):
        a, tl, L = 2.4 * k, 0.95 + 0.05 * (k % 5), 0.17 + 0.012 * (k % 4)
        p = np.array([0.60, 0.74, 0.20])
        g(b, EL, [L, 0.042, 0.007], tuple(p + rz(a) @ np.array([math.cos(tl), 0, math.sin(tl)]) * L), ((0.33, 0.60, 0.32, 1), (0.27, 0.53, 0.30, 1))[k % 2], quat(rz(a) @ ry(-tl)))
    # the robot, and crumbs that it has not reached yet
    RP, RA = np.array([0.12, -0.16, 0.016]), -0.55
    r0 = b.add_body(name='vac', pos=RP, quat=quat(rz(RA)))
    for _, n, m, c in vac.P:
        if n not in ('cover', 'turret'):
            solid(sp, r0, 'v_' + n, m, c, (0, 0, -0.004 if n == 'bumper' else 0))  # a small gap under the cover
    for n, i in (('cover', 0), ('turret', 3)):  # the round parts keep their smooth look
        m = vac.P[i][2]
        sp.add_mesh(name='v_' + n, uservert=m.vertices.ravel(), userface=m.faces.ravel(), inertia=mujoco.mjtMeshInertia.mjMESH_INERTIA_SHELL)
        g(r0, meshname='v_' + n, rgba=vac.P[i][3])
    for _ in range(46):
        d, s = rnd.uniform(0.24, 0.66), rnd.normal(0, 0.10)
        p = RP + rz(RA) @ np.array([d, s, 0])
        r = rnd.uniform(0.004, 0.0085)
        g(b, EL, [r, r * 0.8, r * 0.7], (p[0], p[1], r * 0.6), ((0.42, 0.28, 0.17, 1), (0.33, 0.25, 0.20, 1))[rnd.integers(2)])
    write(shoot(sp, ([0.02, 0.12, 0.13], 1.85, 116, -24)), 'A1_topic4_home.jpg')

# FIGURE A1_topic4_rescue.jpg
#        A1, "Where nothing is prepared" | topic A1.4
#        only this one: python3 A1/A1_market_pictures.py rescue
if do('rescue'):
    sp = mujoco.MjSpec()
    b = sp.worldbody
    rnd = np.random.default_rng(21)
    solid(sp, b, 'ground', slab(3.6, 2.7, 0.10, 0.06), (0.66, 0.64, 0.61, 1), (0, 0.1, -0.05))
    CONC = [(0.70, 0.70, 0.69, 1), (0.62, 0.62, 0.62, 1), (0.76, 0.75, 0.72, 1), (0.66, 0.50, 0.43, 1)]

    def stone(i, p, s, col, a):
        m = trimesh.convex.convex_hull(rnd.normal(0, 1, (14, 3)) * s)
        m.apply_translation(-m.bounds.mean(0))
        solid(sp, b, f'stone{i}', m, col, p, quat(rz(a)))

    PITCH = -0.20
    for i in range(95):  # rubble around the robot, less in front of the camera
        x, y = rnd.uniform(-1.65, 1.65), rnd.uniform(-1.05, 1.35)
        if abs(y) < 0.48 and abs(x) < 0.75:
            continue
        s = rnd.uniform(0.025, 0.055) if y < -0.3 else rnd.uniform(0.04, 0.10) if x > -0.8 else rnd.uniform(0.03, 0.07)
        stone(i, (x, y, s * 0.5), s * np.array([1, 1, 0.7]), CONC[rnd.integers(4)], rnd.uniform(0, 6))
    # broken plates of concrete, bars of steel
    for p, e, R3 in (
        ((0.55, 0.02, 0.123), (0.60, 0.50, 0.05), ry(PITCH)),
        ((-1.15, 0.80, 0.20), (0.50, 0.36, 0.06), rz(0.5) @ ry(0.40) @ rx(0.15)),
        ((0.40, 1.15, 0.20), (0.50, 0.36, 0.06), rz(-0.4) @ rx(-0.45)),
        ((1.35, 0.72, 0.22), (0.30, 0.40, 0.05), rz(0.9) @ ry(-0.45)),
    ):
        g(b, BX, list(e), p, CONC[0], quat(R3))
        for k in (-0.6, 0.0, 0.55):
            c = np.array(p) + R3 @ np.array([e[0], e[1] * k, 0])
            bar(b, c, c + R3 @ np.array([0.13, 0.02, 0.03 + 0.04 * k]), 0.009, (0.50, 0.32, 0.24, 1))
    # own design: a low body between two tracks, two short tracks in front, a mast with a camera and a lamp
    r0 = b.add_body(name='robot', pos=(0, 0, 0.185), quat=quat(ry(PITCH)))
    belt = lambda L, r0_, r1_: LineString([(-L / 2, 0), (-L / 2 + 0.001, 0)]).buffer(r0_, 24).union(LineString([(L / 2, 0), (L / 2 + 0.001, 0)]).buffer(r1_, 24)).convex_hull

    def track(name, L, ra, rb, wide, at_, R3):
        P = lambda p: tuple(np.array(at_) + R3 @ np.array(p, float))
        q = quat(R3 @ rx(pi / 2))
        o = belt(L, ra, rb)
        m = TC.extrude_polygon(o.difference(o.buffer(-0.018)), wide)
        m.apply_translation([0, 0, -wide / 2])
        solid(sp, r0, name, m, DARK, P([0, 0, 0]), q)
        m = TC.extrude_polygon(o.buffer(-0.018), wide * 0.55)
        m.apply_translation([0, 0, -wide * 0.275])
        solid(sp, r0, name + 'in', m, SLATE, P([0, 0, 0]), q)
        for x, r in ((-L / 2, ra - 0.022), (L / 2, rb - 0.022)):
            g(r0, CY, [r, wide * 0.42, 0], P([x, 0, 0]), STEEL, q)
            g(r0, CY, [r * 0.35, wide * 0.46, 0], P([x, 0, 0]), DARK, q)
        if L > 0.4:
            for x in np.linspace(-L / 2, L / 2, 5)[1:-1]:
                g(r0, CY, [0.036, wide * 0.42, 0], P([x, 0, -ra + 0.056]), STEEL, q)
        e = np.array(o.exterior.coords)
        ln = LineString(e)
        n = int(ln.length / 0.042)
        for k in range(n):  # the bars across the track
            p0, p1 = np.array(ln.interpolate(k / n, normalized=True).coords[0]), np.array(ln.interpolate((k / n + 0.002) % 1, normalized=True).coords[0])
            a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
            g(r0, BX, [0.008, wide / 2, 0.007], P([p0[0], 0, p0[1]]), DARK, quat(R3 @ ry(-a)))

    for s in (-1, 1):
        track('main', 0.66, 0.115, 0.115, 0.115, (0, s * 0.255, 0), np.eye(3))
        track('front', 0.27, 0.050, 0.085, 0.060, (0.40 + 0.03, s * 0.355, 0.075), ry(-0.55) @ rz(pi))
    solid(sp, r0, 'body', slab(0.70, 0.40, 0.13, 0.05), ORANGE, (0, 0, 0.055))
    solid(sp, r0, 'deck', slab(0.60, 0.34, 0.03, 0.04), SLATE, (0, 0, 0.130))
    solid(sp, r0, 'box', slab(0.22, 0.24, 0.08, 0.03), WHITE, (0.10, 0, 0.180))
    g(r0, CY, [0.045, 0.030, 0], (0.10, 0, 0.245), DARK)
    g(r0, CY, [0.047, 0.008, 0], (0.10, 0, 0.245), TEAL)
    bar(r0, (-0.16, 0, 0.14), (-0.16, 0, 0.54), 0.017, STEEL)
    g(r0, CY, [0.034, 0.02, 0], (-0.16, 0, 0.155), DARK)
    solid(sp, r0, 'head', slab(0.13, 0.20, 0.10, 0.025), TEAL, (-0.14, 0, 0.590))
    for y, rr, c in ((-0.045, 0.030, DARK), (0.050, 0.024, (1.0, 0.93, 0.70, 1))):
        g(r0, CY, [rr, 0.012, 0], (-0.070, y, 0.590), c, Y90)
    g(r0, CY, [0.014, 0.004, 0], (-0.057, -0.045, 0.590), BLUE, Y90)
    bar(r0, (-0.30, 0.13, 0.14), (-0.33, 0.13, 0.58), 0.005, DARK)
    for s in (-1, 1):
        g(r0, SP, [0.024, 0, 0], (0.348, s * 0.12, 0.065), (1.0, 0.93, 0.70, 1))
    write(shoot(sp, ([0.06, 0.05, 0.27], 2.25, 128, -20)), 'A1_topic4_rescue.jpg')
