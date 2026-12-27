"""New 3D animations of lecture A1 (revision of December 2026), made with MuJoCo and the published robot models.

    python3 A1/A1_new_figures_3d.py            all
    python3 A1/A1_new_figures_3d.py repeat     only this one
Before 'tb3x': python3 A1/A1_turtlebot_split_into_parts.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from mjr import *
from gif import write_gif
from cv import from_arr, INK, ACT, GRY, SENSE, GRN

G = ROOT + '/animations/'
which = sys.argv[1:]
do = lambda n: not which or n in which
PB = [241, 244, 246]
ease = lambda x: x * x * (3 - 2 * x)

# FIGURE A1_topic1_teach_and_repeat.gif
#        A1, "The first factory robots repeated a stored movement" | topic A1.1 | book: Figure teach and repeat
if do('repeat'):
    PART = 0.022  # half the edge of the part, m

    def scene(dx):
        sp = mujoco.MjSpec.from_file(MEN + 'franka_emika_panda/panda.xml')
        w = sp.worldbody
        for n, size, pos, col in (
            ('table', [0.24, 0.42, 0.02], [0.52, 0.0, 0.10], [0.23, 0.28, 0.33, 1]),
            ('tray', [0.07, 0.07, 0.006], [0.50, 0.24, 0.126], [0.043, 0.541, 0.561, 1]),
            ('mark', [0.036, 0.036, 0.0015], [0.50, -0.20, 0.1215], [0.75, 0.80, 0.84, 1]),
        ):
            g = w.add_geom(name=n, type=mujoco.mjtGeom.mjGEOM_BOX, size=size, pos=pos, rgba=col)
            g.contype = g.conaffinity = 0
            g.group = 0
        b = w.add_body(name='part', pos=[0.50 + dx, -0.20, 0.12 + PART], mocap=True)
        g = b.add_geom(type=mujoco.mjtGeom.mjGEOM_BOX, size=[PART] * 3, rgba=[0.95, 0.66, 0.23, 1])
        g.contype = g.conaffinity = 0
        g.group = 0
        r = Robot(spec=sp, w=610, h=560, ss=2, fovy=27, amb=0.5)
        r.view([0.38, 0.03, 0.37], 2.12, 152, -20)
        return r

    TIP = 0.1034  # from the hand to the middle between the finger tips

    def ik(r, target, q):
        """joint angles that bring the middle of the finger tips to the target, fingers pointing down"""
        m, d = r.m, r.d
        h = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, 'hand')
        want = np.array([[1, 0, 0], [0, -1, 0], [0, 0, -1.0]])
        Jp, Jr = np.zeros((3, m.nv)), np.zeros((3, m.nv))
        d.qpos[:7] = q
        for _ in range(200):
            mujoco.mj_forward(m, d)
            Rh = d.xmat[h].reshape(3, 3)
            p = d.xpos[h] + Rh[:, 2] * TIP
            e = np.r_[target - p, 0.5 * sum(np.cross(Rh[:, i], want[:, i]) for i in range(3))]
            if np.linalg.norm(e) < 1e-5:
                break
            mujoco.mj_jac(m, d, Jp, Jr, p, h)
            J = np.vstack([Jp, Jr])[:, :7]
            d.qpos[:7] += J.T @ np.linalg.solve(J @ J.T + 1e-4 * np.eye(6), e)
        return d.qpos[:7].copy()

    # the stored movement: points (x, y, z, opening of one finger), taught once with the part in its place
    z0, up = 0.12 + PART, 0.30
    pts = [
        ((0.50, -0.02, 0.42), 0.04, 0),
        ((0.50, -0.20, up), 0.04, 16),
        ((0.50, -0.20, z0), 0.04, 12),
        ((0.50, -0.20, z0), PART, 8),
        ((0.50, -0.20, up), PART, 12),
        ((0.50, 0.24, up), PART, 22),
        ((0.50, 0.24, z0 + 0.012), PART, 12),
        ((0.50, 0.24, z0 + 0.012), 0.04, 8),
        ((0.50, 0.24, up), 0.04, 10),
        ((0.50, -0.02, 0.42), 0.04, 14),
    ]
    out = []
    DX = 0.06
    for dx in (0, DX):
        r = scene(dx)
        q = np.array([0, 0.2, 0, -2.1, 0, 2.3, 0.785])
        q = ik(r, np.array(pts[0][0]), q)
        pose, fr = [], []
        for (a, fa, _), (b, fb, n) in zip(pts, pts[1:]):
            for i in range(1, n + 1):
                t = ease(i / n)
                pose.append((np.array(a) * (1 - t) + np.array(b) * t, fa * (1 - t) + fb * t))
        held = False
        place = np.array([0.50 + dx, -0.20, z0])
        for k, (p, f) in enumerate(pose):
            q = ik(r, p, q)
            r.d.qpos[7:9] = f
            if dx == 0 and f <= PART + 1e-6 and not held and abs(p[1] + 0.20) < 1e-6:
                held = True
            if held and f > PART + 1e-6:
                held = False
            if held:
                place = p.copy()
            r.d.mocap_pos[0] = place
            fr.append(over(r.frame(), PB))
        r.r.close()
        out.append(fr)
    fr = []
    for k, (a, b) in enumerate(zip(*out)):
        im = np.full((650, 1240, 3), 255, np.uint8)
        im[:, :610] = im[:, 630:] = PB  # a strip for the words, then the pictures
        im[90:, :610], im[90:, 630:] = a, b
        c = from_arr(im)
        for ox, t1, t2, col in ((0, 'The part lies in its place', 'the hand takes it', GRN), (630, 'The part lies 6 cm away', 'same movement, empty hand', ACT)):
            c.text(ox + 24, 48, t1, 38, INK, True)
            c.text(ox + 24, 90, t2, 33, col, True)
        fr.append(c.arr())
    k0 = 62  # the still for print: one hand full, one empty
    write_gif(fr[k0:] + fr[:k0], G + 'A1_topic1_teach_and_repeat.gif', 16, 128, dither='none', hold_first=8)

# FIGURE A1_topic2_tb3_explode.gif
#        A1, "One kilogram, with every kind of part" | topic A1.2     (older version: 7.6 MB, too large)
if do('tb3x'):
    import A1_turtlebot_model as tb3

    r = tb3.robot(620, 740, 2, 24)
    fr = []
    N = 24
    seq = [1] * 14 + [1 - ease(i / N) for i in range(N)] + [0] * 8 + [ease(i / N) for i in range(N)]
    for i, t in enumerate(seq):
        tb3.explode(r, t)
        r.view([0, 0, 0.09 + 0.105 * t], 0.70 + 0.40 * t, 215 + 40 * np.sin(2 * np.pi * i / len(seq)), -16)
        fr.append(over(r.frame(), [255] * 3))
    r.r.close()
    write_gif(fr, G + 'A1_topic2_tb3_explode.gif', fps=14, colors=96, dither='none')

# FIGURE A1_topic5_vac_explode.gif
#        A1, "Worked example: a robot vacuum" | topic A1.5     (older version: 4.8 MB, too large)
#        before: python3 A1/A1_robot_vacuum_model.py makes the parts
if do('vacx'):
    import A1_robot_vacuum_model as vac

    r = vac.robot(820, 784, 2, 22)
    fr = []
    N = 26
    seq = [1] * 18 + [1 - ease(i / N) for i in range(N)] + [0] * 10 + [ease(i / N) for i in range(N)]
    for i, t in enumerate(seq):
        vac.explode(r, t)
        r.view([0.0, 0, 0.045 + 0.105 * t], 1.12 + 0.62 * t, 145 + 25 * np.sin(2 * np.pi * i / len(seq)), -22)
        fr.append(over(r.frame(), [255] * 3))
    r.r.close()
    write_gif(fr, G + 'A1_topic5_vac_explode.gif', fps=14, colors=112, dither='none')
