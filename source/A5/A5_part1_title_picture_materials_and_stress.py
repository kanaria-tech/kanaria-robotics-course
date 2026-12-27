import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from room import *
import json

do = do_(sys.argv[1:])
JP = ROOT + '/A5/A5_part1_chart_data.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}


def wr(n, a, q=93):
    cv2.imwrite(AS + n, a[..., ::-1], [1, q] if n.endswith('jpg') else [])


# FIGURE A5_part1_title_picture.jpg
#        A5, part 1, title picture
#        only this one: python3 A5/A5_part1_title_picture_materials_and_stress.py hero
if do('hero'):
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([15, 23, 31.0])
    c1 = np.array([44, 60, 73.0])
    dd = np.clip(1 - np.hypot((xx - 1400) / 1050, (yy - 600) / 760), 0, 1)[..., None]
    bg = c0 + (c1 - c0) * dd
    sp = mujoco.MjSpec.from_file(MEN + 'boston_dynamics_spot/spot.xml')
    R0 = Robot(spec=sp, w=64, h=64, ss=1, key=0)
    m, d = R0.m, R0.d
    mujoco.mj_forward(m, d)
    fn = [mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_GEOM, i) for i in range(m.ngeom)]
    ft = [i for i, n in enumerate(fn) if n in ('FL', 'FR', 'HL', 'HR')]
    print(fn[-12:], ft, d.qpos[:3])
    R0.r.close()
    sp = mujoco.MjSpec.from_file(MEN + 'boston_dynamics_spot/spot.xml')
    R = Robot(spec=sp, w=64, h=64, ss=1, key=0)
    m, d = R.m, R.d
    mujoco.mj_forward(m, d)
    F = [d.geom_xpos[i].copy() for i in ft]
    q0 = d.qpos.copy()
    hz = [0.16, 0.03, 0.09, 0.22]
    tgt = [f + np.array([0, 0, h]) for f, h in zip(F, hz)]
    d.qpos[2] = q0[2] + 0.115
    d.qpos[3:7] = quat(ry(0.05) @ rx(-0.03))
    Jc = np.zeros((3, m.nv))
    for _ in range(60):
        mujoco.mj_forward(m, d)
        for gi, t in zip(ft, tgt):
            mujoco.mj_jacGeom(m, d, Jc, None, gi)
            b = m.geom_bodyid[gi]
            ch = [b, m.body_parentid[b], m.body_parentid[m.body_parentid[b]], m.body_parentid[m.body_parentid[m.body_parentid[b]]]]
            js = [j for j in range(1, m.njnt) if m.jnt_bodyid[j] in ch]
            ja = [m.jnt_dofadr[j] for j in js]
            dq = np.linalg.lstsq(Jc[:, ja], t - d.geom_xpos[gi], rcond=None)[0]
            d.qpos[[m.jnt_qposadr[j] for j in js]] += np.clip(dq, -0.2, 0.2)
    mujoco.mj_forward(m, d)
    print('foot err', [np.linalg.norm(d.geom_xpos[g_] - t).round(4) for g_, t in zip(ft, tgt)])
    q = d.qpos.copy()
    cm = d.subtree_com[1].copy()
    fr = float(m.geom_size[ft[0]][0])
    R.r.close()
    sp = mujoco.MjSpec.from_file(MEN + 'boston_dynamics_spot/spot.xml')
    b = sp.worldbody
    r = np.random.default_rng(6)
    cols = [(0.20, 0.27, 0.33, 1), (0.24, 0.32, 0.38, 1), (0.17, 0.24, 0.30, 1)]
    for t in tgt:
        z = t[2] - fr
        g(b, CY, [0.17, (z + 0.4) / 2, 0], (t[0], t[1], (z - 0.4) / 2), cols[1])
    for i in range(46):
        x, y = r.uniform(-1.6, 2.0), r.uniform(-1.3, 1.5)
        if min(np.hypot(x - t[0], y - t[1]) for t in tgt) < 0.36:
            continue
        z = r.uniform(-0.12, 0.10)
        g(b, CY, [r.uniform(0.12, 0.20), (z + 0.4) / 2, 0], (x, y, (z - 0.4) / 2), cols[i % 3])
    v = ([0.10, 0.0, 0.42], 3.0, 128, -14)
    fv = 30
    w, h = 1500, 1125
    R = Robot(spec=sp, w=w, h=h, ss=1, fovy=fv, amb=0.42, key=0)
    R.d.qpos[:] = q
    R.view(*v)
    f = R.frame().astype(np.float32)
    P = Cam(*v, fv, w, h)
    ox = 600
    al = f[..., 3:] / 255
    # fade the ground towards the left and the borders
    X = np.arange(w)[None, :, None]
    fade = np.clip((X - 60) / 420, 0, 1)
    im = bg.copy()
    sub = im[:, ox - 100 : ox - 100 + w][:, : W - ox + 100]
    a = (al * fade)[:, : sub.shape[1]]
    sub[:] = sub * (1 - a) + f[:, : sub.shape[1], :3] * a
    c = from_arr(np.clip(im, 0, 255).astype(np.uint8))
    off = ox - 100
    Q = lambda p: (P(p)[0] + off, P(p)[1])
    pg = [tgt[i] - np.array([0, 0, fr - 0.012]) for i in (0, 1, 3, 2)]
    pts = [Q(p) for p in pg]
    poly(c, pts, (0.27, 0.78, 0.80), 0.20)
    c.line(pts, (0.27, 0.78, 0.80), 5, 0.95, close=True)
    gz = np.mean([p[2] for p in pg])
    A = Q(cm)
    B = Q((cm[0], cm[1], gz))
    c.line([A, B], (0.95, 0.66, 0.23), 7, 0.95, [16, 13])
    [c.circ(*B, q_, fill=(0.95, 0.66, 0.23), a=a_) for q_, a_ in ((34, 0.16), (23, 0.25), (13, 1))]
    k = c.c
    c.circ(*A, 24, fill=WHITE)
    for i in range(2):
        k.move_to(*A)
        k.arc(A[0], A[1], 24, i * pi, i * pi + pi / 2)
        k.close_path()
        c.col(INK)
        k.fill()
    c.circ(*A, 24, stroke=INK, w=4)
    a = c.arr()
    wr('A5_part1_title_picture.jpg', a)
    cv2.imwrite('/tmp/robotics/A5/h.jpg', cv2.resize(a[..., ::-1], (1000, 562)))

# FIGURE A5_part1_slide03_opening_stretch.png
#        A5, part 1, slide 3 "Follow the weight down to the floor" | opening
#        only this one: python3 A5/A5_part1_title_picture_materials_and_stress.py path
if do('path'):
    sp = mujoco.MjSpec.from_file(MEN + 'hello_robot_stretch_3/stretch.xml')
    mesh(sp, 'cup', cup_mesh())
    bd = sp.worldbody.add_body(name='cup', pos=(0, 0, 0))
    g(bd, meshname='cup', rgba=(0.95, 0.66, 0.23, 1))
    R = Robot(spec=sp, w=1100, h=1200, ss=2, fovy=26, amb=0.72)
    m, d = R.m, R.d
    for i in range(m.ngeom):
        if m.geom_matid[i] < 0 and m.geom_rgba[i, :3].max() < 0.25:
            m.geom_rgba[i, :3] = (0.30, 0.36, 0.42)
    for i in range(m.nmat):
        if m.mat_rgba[i, :3].max() < 0.25:
            m.mat_rgba[i, :3] = (0.30, 0.36, 0.42)
    print([mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, i) for i in range(m.njnt)], m.nkey)
    for n, v_ in (('joint_lift', 0.72), ('joint_arm_l0', 0.10), ('joint_arm_l1', 0.10), ('joint_arm_l2', 0.10), ('joint_arm_l3', 0.10)):
        i = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, n)
        if i >= 0:
            d.qpos[m.jnt_qposadr[i]] = v_
    mujoco.mj_forward(m, d)
    for i in range(m.nbody):
        n = mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_BODY, i)
        if n and ('grip' in n or 'mast' in n or 'lift' in n):
            print(n, d.xpos[i].round(3))
    i = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, 'link_grasp_center')
    gp = d.xpos[i] if i >= 0 else None
    print('grasp', gp)
    if gp is not None:
        setb(R, 'cup', gp - np.array([0, 0, 0.05]))
    v = ([0.0, -0.32, 0.69], 3.6, 160, -6)
    R.view(*v)
    im = R.frame()
    P = Cam(*v, 26, 1100, 1200)
    ys, xs = np.where(im[..., 3] > 4)
    x0, y0 = xs.min() - 6, ys.min() - 6
    t = trim(im)
    save(t, AS + 'A5_part1_slide03_opening_stretch.png')
    q = lambda p: [round(float((P(p)[0] - x0) / t.shape[1]), 3), round(float((P(p)[1] - y0) / t.shape[0]), 3)]
    J['stretch'] = dict(size=t.shape[:2], cup=q(gp) if gp is not None else 0)
    print(J['stretch'])

# FIGURE A5_part1_topic7_kirsch.png
#        A5, part 1, slide 60 "At the edge of a hole the stress is three times as large" | A5.7 Vibration, fatigue, screws, cables
#        only this one: python3 A5/A5_part1_title_picture_materials_and_stress.py kirsch
if do('kirsch'):
    n = 560
    L = 3.2
    yy, xx = np.mgrid[0:n, 0 : int(n * 1.55)]
    x = (xx - n * 0.775) / (n / 2) * L / 1.0
    y = -(yy - n / 2) / (n / 2) * L
    r_ = np.hypot(x, y)
    t = np.arctan2(y, x)
    a = 1.0
    S = 1.0
    rr = np.maximum(r_, a)
    sr = S / 2 * (1 - a * a / rr**2) + S / 2 * (1 - 4 * a * a / rr**2 + 3 * a**4 / rr**4) * np.cos(2 * t)
    st = S / 2 * (1 + a * a / rr**2) - S / 2 * (1 + 3 * a**4 / rr**4) * np.cos(2 * t)
    tr = -S / 2 * (1 + 2 * a * a / rr**2 - 3 * a**4 / rr**4) * np.sin(2 * t)
    # the stress in the direction of the pull (x); zero at the left and right edge of the hole, 3 at the upper and lower edge
    vm = sr * np.cos(t) ** 2 + st * np.sin(t) ** 2 - 2 * tr * np.sin(t) * np.cos(t)
    print('max', vm[r_ >= 1].max(), 'min', vm[r_ >= 1].min())
    from matplotlib.colors import LinearSegmentedColormap as LC

    cm = LC.from_list('k', ['#0B8A8F', '#7FC4C6', '#F1F4F6', '#F2A93B', '#E4572E', '#8E1F0B'])
    im = cm(np.clip(vm / 3, 0, 1))[..., :3] * 255
    im[r_ < a] = 255
    W, H = 1240, 696
    c = Cv(W, H)
    A = c.arr()
    A[40 : 40 + n, 140 : 140 + im.shape[1]] = im.astype(np.uint8)
    c = from_arr(A)
    x1 = 140 + im.shape[1]
    for i in range(5):
        y_ = 90 + i * 115
        c.arrow(130, y_, 40, y_, INK, 6, 20)
        c.arrow(x1 + 10, y_, x1 + 100, y_, INK, 6, 20)
    cx = 140 + n * 0.775
    rp = n / 2 / L
    c.text(cx, 40 + n / 2 - rp - 52, '× 3', 52, INK, True, 'c')
    c.text(cx, 40 + n / 2 + rp + 88, '× 3', 52, INK, True, 'c')
    c.text(cx, 40 + n / 2 + 12, 'hole', 34, GRY, True, 'c')
    A = c.arr()
    bar = cm(np.linspace(0, 1, 460))[None, :, :3] * 255
    A[624:652, 380:840] = np.repeat(bar, 28, 0).astype(np.uint8)
    c = from_arr(A)
    c.text(366, 648, 'stress:', 30, INK, True, 'r')
    for v in (0, 1, 2, 3):
        c.text(380 + 460 * v / 3, 684, f'× {v}' if v else '0', 28, INK, v in (1, 3), 'c')
    c.text(x1 + 100, 648, 'plate pulled to', 28, GRY, False, 'r')
    c.text(x1 + 100, 680, 'both sides', 28, GRY, False, 'r')
    wr('A5_part1_topic7_kirsch.png', c.arr())

# FIGURE A5_part1_topic2_topo.gif
#        A5, part 1, slide 50 "A program can look for the best shape" | A5.2 Materials and processes
#        only this one: python3 A5/A5_part1_title_picture_materials_and_stress.py topo
if do('topo'):
    import scipy.sparse as Sp
    from scipy.sparse.linalg import spsolve
    from scipy.ndimage import convolve

    nx, ny, vf, pn, rm = 120, 45, 0.40, 3.0, 2.2
    E0, Em, nu = 1.0, 1e-6, 0.3
    A11 = np.array([[12, 3, -6, -3], [3, 12, 3, 0], [-6, 3, 12, -3], [-3, 0, -3, 12]])
    A12 = np.array([[-6, -3, 0, 3], [-3, -6, -3, -6], [0, -3, -6, 3], [3, -6, 3, -6]])
    B11 = np.array([[-4, 3, -2, 9], [3, -4, -9, 4], [-2, -9, -4, -3], [9, 4, -3, -4]])
    B12 = np.array([[2, -3, 4, -9], [-3, 2, 9, -2], [4, 9, 2, 3], [-9, -2, 3, 2]])
    KE = 1 / (1 - nu**2) / 24 * (np.block([[A11, A12], [A12.T, A11]]) + nu * np.block([[B11, B12], [B12.T, B11]]))
    nn = np.arange((nx + 1) * (ny + 1)).reshape(nx + 1, ny + 1).T
    ed = (2 * nn[:-1, :-1] + 2).T.reshape(-1)
    eD = ed[:, None] + np.array([0, 1, 2 * ny + 2, 2 * ny + 3, 2 * ny, 2 * ny + 1, -2, -1])
    iK = np.kron(eD, np.ones((8, 1), int)).ravel()
    jK = np.kron(eD, np.ones((1, 8), int)).ravel()
    nd = 2 * (nx + 1) * (ny + 1)
    Fv = np.zeros(nd)
    Fv[2 * (nx * (ny + 1) + ny // 2) + 1] = -1
    fix = np.arange(2 * (ny + 1))
    fr_ = np.setdiff1d(np.arange(nd), fix)
    x = np.full((ny, nx), vf)
    yy, xx = np.mgrid[-2:3, -2:3]
    w = np.maximum(0, rm - np.hypot(xx, yy))
    Hs = convolve(np.ones((ny, nx)), w, mode='constant')

    def compliance(E):
        sK = (KE.ravel()[None] * E.T.reshape(-1)[:, None]).ravel()
        K = Sp.csc_matrix((sK, (iK, jK)), shape=(nd, nd))
        U = np.zeros(nd)
        U[fr_] = spsolve(K[fr_][:, fr_], Fv[fr_])
        return float(Fv @ U)

    bar = np.full((ny, nx), Em)
    bar[(ny - 18) // 2 : (ny - 18) // 2 + 18] = E0  # a solid straight bar with the same material: 18 of 45 rows
    Cbar = compliance(bar)
    print('solid bar of the same weight', Cbar, 'thin plate (40 percent thickness)', compliance(np.full((ny, nx), 0.4)), 'full block', compliance(np.full((ny, nx), 1.0)))
    snap = []
    phys = lambda q: convolve(q, w, mode='constant') / Hs  # the density that is drawn and used for the stiffness
    C = []
    for it in range(56):
        xp = phys(x)
        E = Em + xp.T.reshape(-1) ** pn * (E0 - Em)
        sK = (KE.ravel()[None] * E[:, None]).ravel()
        K = Sp.csc_matrix((sK, (iK, jK)), shape=(nd, nd))
        U = np.zeros(nd)
        U[fr_] = spsolve(K[fr_][:, fr_], Fv[fr_])
        ce = (U[eD] @ KE * U[eD]).sum(1).reshape(nx, ny).T
        c_t = float((E.reshape(nx, ny).T * ce).sum())
        C.append(c_t)
        snap.append((xp, c_t))  # shape and stiffness belong to the same round
        dc = convolve(-pn * (E0 - Em) * xp ** (pn - 1) * ce / Hs, w, mode='constant')
        dv = convolve(np.ones_like(x) / Hs, w, mode='constant')
        l1, l2 = 0, 1e9
        while (l2 - l1) / (l1 + l2 + 1e-9) > 1e-3:
            lm = (l1 + l2) / 2
            xn = np.clip(x * np.sqrt(-dc / dv / lm), np.maximum(0, x - 0.2), np.minimum(1, x + 0.2))
            l1, l2 = (lm, l2) if phys(xn).mean() > vf else (l1, lm)
        change = float(np.abs(xn - x).max())
        x = xn
    xp = phys(x)
    C.append(compliance(Em + xp**pn * (E0 - Em)))
    snap.append((xp, C[-1]))
    print('area', xp.mean(), 'last change of a density', change, 'gain in the last 10 rounds', C[-11] / C[-1] - 1, 'rounds 2, 6, 14:', [round(Cbar / C[k], 2) for k in (2, 6, 14)])
    print('compliance first,last', C[0], C[-1], C[0] / C[-1], 'stiffer than the solid bar', Cbar / C[-1])
    black = compliance(np.where(xp > 0.5, 1.0, Em))
    print('all grey removed:', Cbar / black, 'area', float((xp > 0.5).mean()), 'grey share', float(np.mean((x > 0.1) & (x < 0.9))))
    # the finished shape with another load at the same point: a pull along the arm
    down = Fv.copy()
    Fv[:] = 0
    Fv[2 * (nx * (ny + 1) + ny // 2)] = 1
    print('pulled along the arm: stiffness compared with the solid bar', compliance(bar) / compliance(Em + xp**pn * (E0 - Em)))
    Fv[:] = down
    J['topo'] = dict(c=[round(v / C[0], 3) for v in C], k=[round(Cbar / v, 3) for v in C], bar=Cbar)
    fr = []
    for it, (d_, cc) in enumerate(snap):
        W_, H_ = 1240, 560
        im = cv2.resize(d_.astype(np.float32), (1080, 405), interpolation=cv2.INTER_CUBIC)
        im = np.clip((im - 0.5) * (1 + it / 9) + 0.5, 0, 1)[..., None]
        a = np.full((H_, W_, 3), 255, np.uint8)
        a[20:425, 90:1170] = (np.array(PB) * (1 - im) + np.array([11, 138, 143]) * im).astype(np.uint8)
        c = from_arr(a)
        c.rrect(50, 10, 40, 425, 6, fill=INK)
        c.arrow(1172, 218, 1172, 330, ACT, 10, 30)
        c.text(50, 480, f'round {it}', 36, INK, True)
        kk = Cbar / cc
        c.text(1190, 480, f'stiffness × {kk:.1f}', 40, ACT if kk >= 1 else GRY, True, 'r')
        c.text(1190, 526, 'compared with a solid bar of the same weight', 29, GRY, False, 'r')
        c.text(50, 526, 'always 40% of the area filled', 29, GRY)
        fr.append(c.arr())
    from gif import write_gif

    write_gif(
        [fr[-1]] * 22 + [f for f in fr for _ in range(1 if fr.index(f) > 14 else 2)] if 0 else [fr[-1]] * 22 + fr[:14] * 1 + fr[14:],
        GIF + 'A5_part1_topic2_topo.gif',
        8,
        64,
        dither='none',
    )

# FIGURE A5_part1_topic2_matmap.png
#        A5, part 1, slide 43 "Three metals lie on one line" | A5.2 Materials and processes
#        only this one: python3 A5/A5_part1_title_picture_materials_and_stress.py mat
if do('mat'):
    W, H = 1240, 760
    c = Cv(W, H)
    c.rrect(1, 1, 1238, 758, 18, fill=LT)
    M = [
        ('Steel', 7.85, 210, GRY, 1),
        ('Titanium', 4.43, 114, THINK, 1),
        ('Aluminium', 2.70, 69, SENSE, 1),
        ('Carbon fibre, along', 1.6, 126, INK, 1),
        ('Carbon fibre, across', 1.6, 11, INK, 1),
        ('Glass fibre composite', 1.9, 22, INK, 1),
        ('Nylon + short fibres', 1.2, 5, ACT, 1),
        ('PLA (printing)', 1.24, 3.6, ACT, -1),
        ('Birch plywood', 0.68, 10, AMB, -1),
        ('Hard foam', 0.10, 0.07, AMB, 1),
        ('Rubber', 1.1, 0.01, GRY, 1),
    ]
    lx = lambda r_: 130 + 1040 * (math.log10(r_) - math.log10(0.08)) / (math.log10(10) - math.log10(0.08))
    ly = lambda e: 660 - 590 * (math.log10(e) + 2.3) / (2.6 + 2.3)
    for v, t in ((0.1, '0.1'), (1, '1'), (10, '10')):
        c.line([(lx(v), 70), (lx(v), 660)], LINE, 2)
        c.text(lx(v), 694, t, 27, GRY, False, 'c')
    for v, t in ((0.01, '0.01'), (0.1, '0.1'), (1, '1'), (10, '10'), (100, '100')):
        c.line([(130, ly(v)), (1170, ly(v))], LINE, 2)
        c.text(118, ly(v) + 9, t, 27, GRY, False, 'r')
    kc = c.c
    kc.save()
    kc.rectangle(130, 70, 1040, 590)
    kc.clip()
    c.line([(lx(0.08), ly(0.08 * 25.6)), (lx(10), ly(256))], GRN, 5, 0.8, [14, 12])
    kc.restore()
    c.text(lx(0.105), ly(0.52), 'on this line: the same stiffness per kilogram', 28, GRN, True)
    OF = {
        'Steel': (-26, -14, 'r'),
        'Titanium': (24, 34, 'l'),
        'Aluminium': (24, 34, 'l'),
        'Magnesium': (24, 36, 'l'),
        'Glass fibre composite': (26, 14, 'l'),
        'Birch plywood': (-14, 48, 'r'),
        'Carbon fibre, along': (-26, -6, 'r'),
        'Carbon fibre, across': (26, 10, 'l'),
        'Nylon + short fibres': (26, 4, 'l'),
        'PLA (printing)': (22, 44, 'l'),
        'ABS': (26, 30, 'l'),
    }
    c.line([(lx(1.6), ly(126)), (lx(1.6), ly(11))], INK, 5, 1, [4, 12])
    for n, rh, e, col, sd in M:
        x, y = lx(rh), ly(e)
        dx, dy, al = OF.get(n, (26, 10, 'l'))
        w = c.text(-9999, 0, n, 28, col, True)
        c.rrect(x + dx - 4 if al == 'l' else x + dx - w - 4, y + dy - 25, w + 8, 32, 4, fill=LT)
        c.text(x + dx, y + dy, n, 28, col if col != AMB else (0.72, 0.46, 0.05), True, al)
    for n, rh, e, col, sd in M:
        c.circ(lx(rh), ly(e), 15, fill=col)
    c.text(130, 46, 'stiffness of the material in GPa', 30, INK, True)
    c.text(1170, 738, 'density in kg per litre', 30, INK, True, 'r')
    wr('A5_part1_topic2_matmap.png', c.arr())

# FIGURE A5_part1_slide19_topic2_sheet.png
#        A5, part 1, slide 42 "Fold a sheet, and it becomes 60 times stiffer" | A5.2 Materials and processes
#        only this one: python3 A5/A5_part1_title_picture_materials_and_stress.py sheet
if do('sheet'):
    b, t, h = 164.0, 2.0, 20.0  # the same sheet of 200 mm: 164 mm stay flat, 18 mm of each edge point down
    I0 = 200 * t**3 / 12
    A1 = b * t
    A2 = t * (h - t)
    yb = (A1 * t / 2 + 2 * A2 * (t + (h - t) / 2)) / (A1 + 2 * A2)
    I1 = b * t**3 / 12 + A1 * (yb - t / 2) ** 2 + 2 * (t * (h - t) ** 3 / 12 + A2 * (t + (h - t) / 2 - yb) ** 2)
    F, L = 20.0, 500.0
    d0, d1 = [F * L**3 / (48 * 69000 * i) for i in (I0, I1)]
    m = (A1 + 2 * A2) / (200 * t)
    print('I flat', I0, 'bent', I1, 'ratio', I1 / I0, 'defl', d0, d1, 'mass ratio', m)
    W, H = 1240, 620
    c = Cv(W, H)
    for i, (tt, d, col) in enumerate((('Flat sheet, 2 mm', d0, ACT), ('Edges folded down, 2 cm', d1, SENSE))):
        y0 = i * 314
        c.rrect(1, y0 + 1, 1238, 304, 18, fill=LT)
        c.text(24, y0 + 46, tt, 35, INK, True)
        X0, X1 = 110, 820
        ys = y0 + 140
        xs = np.linspace(0, 1, 50)
        sc = 9
        w = [(X0 + q * (X1 - X0), ys + d * sc * (3 * q - 4 * q**3 if q <= 0.5 else 3 * (1 - q) - 4 * (1 - q) ** 3)) for q in xs]
        [c.line([(x, ys + (14 if i == 0 else 46)), (x - 26, y0 + 262), (x + 26, y0 + 262)], GRY, 5, close=True, fill=LINE) for x in (X0 + 6, X1 - 6)]
        if i:
            poly(c, w + [(p[0], p[1] + 36) for p in w[::-1]], SENSE, 0.55)
        c.line(w, col, 9)
        mx = (X0 + X1) / 2
        my = w[25][1]
        c.rrect(mx - 30, my - 62, 60, 56, 8, fill=AMB)
        c.text(mx, my - 24, '2 kg', 25, INK, True, 'c')
        # cross section
        x = 960
        y = y0 + 120
        c.line([(x, y), (x + (164 if i else 200), y)], col, 8)
        if i:
            c.line([(x, y), (x, y + 36)], col, 8)
            c.line([(x + 164, y), (x + 164, y + 36)], col, 8)
        c.text(x + 100, y0 + 84, 'cross-section', 26, GRY, False, 'c')
        c.text(1216, y0 + 262, f'{d:.1f} mm' if d > 1 else f'{d:.2f} mm', 52, col, True, 'r')
    wr('A5_part1_slide19_topic2_sheet.png', c.arr())
json.dump(J, open(JP, 'w'), default=float)
