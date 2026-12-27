import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from A4_shared_gear_shapes import *
import A4_part2_title_picture_and_opener_animations as PD

do = do_(sys.argv[1:])
ease = PD.ease
SP, CY, CA = PD.SP, PD.CY, PD.CA
BX = mujoco.mjtGeom.mjGEOM_BOX
LTi = [241, 244, 246]

# FIGURE A4_part2_slide21_topic7_gr.gif
#        A4, part 2, slide 21 "Two fingers do most of the work" | topic A4.7 Grippers and hands | book: Figure 7.8 (page 104)
#        only this one: python3 A4/A4_part2_animations_3d_and_recording.py gr
if do('gr'):
    sp = mujoco.MjSpec.from_file(MEN + 'robotiq_2f85/2f85.xml')
    root = [b for b in sp.bodies if b.name == 'base_mount'][0] if any(b.name == 'base_mount' for b in sp.bodies) else sp.worldbody.first_body()
    root.quat = quat(rx(pi))
    root.pos = [0, 0, 0.26]
    b = sp.worldbody.add_body(name='obj', pos=[0, 0, 0.098])
    gg = b.add_geom(name='obj', type=BX, size=[0.021, 0.021, 0.034], rgba=[0.95, 0.66, 0.23, 1], mass=0.2)
    gg.group = 0
    sp.option.gravity = [0, 0, 0]
    R = Robot(spec=sp, w=700, h=720, ss=2, fovy=26, amb=0.5)
    m, d = R.m, R.d
    print('nu', m.nu, 'nq', m.nq, [mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_BODY, i) for i in range(m.nbody)])
    R.view([0, 0, 0.170], 0.50, 110, -8)
    for i in range(m.nmat):
        if m.mat_rgba[i, :3].max() < 0.3:
            m.mat_rgba[i, :3] = (0.30, 0.36, 0.42)
    fr = []
    N = 64
    sub = int(0.03 / m.opt.timestep)
    w = []
    pads = [i for i in range(m.nbody) if 'pad' in (mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_BODY, i) or '')]
    for k in range(N):
        u = k / N
        tgt = 230 * ease((u - 0.10) / 0.45) * (1 - ease((u - 0.80) / 0.17))
        for _ in range(sub):
            d.ctrl[0] = tgt
            mujoco.mj_step(m, d)
        w.append(np.linalg.norm(d.xpos[pads[0]] - d.xpos[pads[1]]) if len(pads) > 1 else 0)
        fr.append(over(R.frame(False), LTi))
    print('pad distance', np.round(w[::8], 4))
    k0 = int(0.7 * N)
    write_gif([fr[k0]] * 12 + fr[k0:] + fr[:k0], GIF + 'A4_part2_slide21_topic7_gr.gif', 14, 96)
    cv2.imwrite('/tmp/robotics/A4/b.jpg', np.hstack([fr[i] for i in (0, 20, 30, 44)])[..., ::-1][::2, ::2])
    R.r.close()

# FIGURE A4_part2_slide24_topic7_hand.png
#        A4, part 2, slide 24 "Hands like ours" | topic A4.7 Grippers and hands | book: Figure 7.8 (page 104)
#        only this one: python3 A4/A4_part2_animations_3d_and_recording.py shp
if do('shp'):
    sp = PD.shspec()
    fb = [b for b in sp.bodies if b.name == 'rh_forearm'][0]
    q = np.array(fb.quat)
    q /= np.linalg.norm(q)
    M = np.zeros(9)
    mujoco.mju_quat2Mat(M, q)
    fb.quat = quat(ry(-pi / 2) @ M.reshape(3, 3))
    R = Robot(spec=sp, w=700, h=1100, ss=2, fovy=22, amb=0.55)
    m, d = R.m, R.d
    PD.light(m)
    PD.pads(m)
    d.qpos[:24] = PD.keys()['pre grasp'] * 0.25
    R.view([0, 0, 0.22], 1.35, 205, -6)
    im = trim(R.frame())
    save(im, AS + 'A4_part2_slide24_topic7_hand.png')
    print(im.shape)
    cv2.imwrite('/tmp/robotics/A4/b.jpg', over(im, LTi)[..., ::-1][::2, ::2])

# FIGURE A4_part2_slide33_topic8_stew.gif
#        A4, part 2, slide 33 "Six legs instead of one long arm" | topic A4.8 Linkages
#        only this one: python3 A4/A4_part2_animations_3d_and_recording.py stew
if do('stew'):
    sp = mujoco.MjSpec()
    rb, rt = 0.30, 0.17
    ab = [a + o for a in (0, 2 * pi / 3, 4 * pi / 3) for o in (-0.22, 0.22)]
    at = [a + o for a in (0, 2 * pi / 3, 4 * pi / 3) for o in (-0.80, 0.80)]
    at = [pi / 3 * 0 + x for x in at]
    b = sp.worldbody.add_body(name='base')
    g(b, CY, (0.35, 0.018, 0), (0, 0, -0.03), (0.36, 0.42, 0.48, 1))
    t = sp.worldbody.add_body(name='top')
    g(t, CY, (0.21, 0.016, 0), (0, 0, 0.02), (0.06, 0.60, 0.62, 1))
    g(t, BX, (0.075, 0.055, 0.05), (0, 0, 0.09), (0.95, 0.66, 0.23, 1))
    PB = [np.array([rb * c_(a), rb * s_(a), 0]) for a in ab]
    PT = [np.array([rt * c_(a), rt * s_(a), 0]) for a in at]
    for i in range(6):
        l = sp.worldbody.add_body(name=f'lo{i}')
        g(l, CY, (0.019, 0.12, 0), (0, 0, 0.12), (0.89, 0.34, 0.18, 1))  # cylinder 240 mm and rod 270 mm: together 510 mm
        g(l, SP, (0.026, 0, 0), (0, 0, 0), (0.09, 0.13, 0.17, 1))
        u = sp.worldbody.add_body(name=f'up{i}')
        g(u, CY, (0.0105, 0.135, 0), (0, 0, -0.135), (0.78, 0.82, 0.86, 1))
        g(u, SP, (0.022, 0, 0), (0, 0, 0), (0.09, 0.13, 0.17, 1))
    R = Robot(spec=sp, w=900, h=760, ss=2, fovy=26, amb=0.5)
    R.view([0, 0, 0.20], 1.72, 30, -16)
    fr = []
    N = 84
    LL = []
    for k in range(N):
        u = 2 * pi * k / N
        p = np.array([0.07 * s_(u), 0.07 * s_(2 * u) * 0.6, 0.335 + 0.045 * s_(u + 1.2)])
        Rm = rx(0.22 * s_(2 * u)) @ ry(0.20 * s_(u + 0.5)) @ rz(0.30 * s_(u))
        setb(R, 'top', p, Rm)
        L_ = []
        for i in range(6):
            a = PB[i]
            q = p + Rm @ PT[i]
            v = q - a
            L_.append(np.linalg.norm(v))
            z = v / L_[-1]
            x = np.cross([0, 1.0, 0.01], z)
            x /= np.linalg.norm(x)
            M = np.stack([x, np.cross(z, x), z], 1)
            setb(R, f'lo{i}', a, M)
            setb(R, f'up{i}', q, M)
        LL.append(L_)
        f = over(R.frame(), LTi)
        fr.append(f)
    LL = np.array(LL)
    print('leg lengths', LL.min().round(3), LL.max().round(3), 'smallest overlap of rod and cylinder', (0.51 - LL.max()).round(3))
    assert 0.27 < LL.min() and LL.max() < 0.51 - 0.02, 'a leg would come apart or push through the plate'
    out = []
    for f, l in zip(fr, LL):
        c = Cv(1240, 760, tuple(v / 255 for v in LTi))
        a = c.arr()
        a[:, :900] = f
        c = from_arr(a)
        c.text(960, 120, 'six lengths', 34, INK, True)
        for i in range(6):
            y = 160 + i * 82
            c.rrect(960, y, 240, 40, 6, fill=WHITE)
            c.rrect(960, y, 240 * (l[i] - 0.30) / 0.18, 40, 6, fill=ACT)
            c.text(930, y + 31, str(i + 1), 32, INK, True, 'c')
        c.text(960, 690, 'one position', 34, SENSE, True)
        out.append(c.arr()[34:726])
    write_gif(out, GIF + 'A4_part2_slide33_topic8_stew.gif', 16, 96)
    cv2.imwrite('/tmp/robotics/A4/b.jpg', np.vstack([np.hstack([out[i] for i in (0, 20)]), np.hstack([out[i] for i in (42, 63)])])[..., ::-1][::2, ::2])
    R.r.close()

# FIGURE A4_part2_slide36_simulation_ex2.gif
#        A4, part 2, slide 36 "This week in simulation: the gentle grip" | Exercise and wrap-up
#        only this one: python3 A4/A4_part2_animations_3d_and_recording.py ex
if do('ex'):
    fr = []
    n = len(__import__('glob').glob((ROOT + '/A4/rec2/*.jpg')))
    print(n)
    for k in range(0, n):
        a = cv2.imread(f'{ROOT}/A4/rec2/{k:03d}.jpg')[..., ::-1]
        top = cv2.resize(a[232:781], (1000, 343), interpolation=cv2.INTER_AREA)
        b = cv2.resize(a[4:216, 4:842], (1000, 253), interpolation=cv2.INTER_CUBIC)
        fr.append(np.ascontiguousarray(np.vstack([top, np.full((8, 1000, 3), 255, np.uint8), b])))
    write_gif([fr[-1]] * 18 + fr, GIF + 'A4_part2_slide36_simulation_ex2.gif', 8, 160)
    cv2.imwrite('/tmp/robotics/A4/b.jpg', np.hstack([fr[60], fr[-1]])[..., ::-1])
