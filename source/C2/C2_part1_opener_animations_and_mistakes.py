import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.argv = [sys.argv[0]] + (sys.argv[1:] or ['all'])
from C2_part1_animations_3d import *

do = lambda n: 'all' in sys.argv or n in sys.argv
# opener 2: many worlds at once: carts that balance a pole, some gains are bad

# FIGURE C2_part1_slide16_topic2_opener.gif
#        C2, part 1, "Which one should I take?" | topic C2.2 Choosing a simulator
#        only this one: python3 C2/C2_part1_opener_animations_and_mistakes.py o2
if do('o2'):
    n = 7
    sp = mujoco.MjSpec()
    sp.option.timestep = 0.004
    w = sp.worldbody
    r = np.random.default_rng(5)
    for i in range(n):
        for j in range(n):
            f = w.add_body(name=f'u{i}_{j}', pos=((i - n / 2 + 0.5) * 0.62, (j - n / 2 + 0.5) * 0.34, 0))
            g(f, BX, [0.27, 0.012, 0.006], (0, 0, 0), (0.42, 0.50, 0.57, 1))
            q = f.add_body(name=f'c{i}_{j}', pos=(0, 0, 0.035))
            a = q.add_joint()
            a.type = mujoco.mjtJoint.mjJNT_SLIDE
            a.axis = [1, 0, 0]
            a.name = f'x{i}_{j}'
            x = g(q, BX, [0.045, 0.035, 0.025], (0, 0, 0), (0.05, 0.54, 0.56, 1))
            x.mass = 0.5
            h = q.add_body(name=f'p{i}_{j}', pos=(0, 0, 0.025))
            a = h.add_joint()
            a.type = mujoco.mjtJoint.mjJNT_HINGE
            a.axis = [0, 1, 0]
            a.name = f't{i}_{j}'
            a.damping = [0.0004, 0, 0]
            x = g(h, CAP, [0.011, 0.13, 0], (0, 0, 0.13), (0.95, 0.66, 0.23, 1))
            x.mass = 0.08
    R = Robot(spec=sp, w=760, h=760, ss=1, fovy=30, amb=0.55)
    R.view([0.0, 0, -0.05], 8.0, 60, -42)
    m, d = R.m, R.d
    ix = [m.jnt_qposadr[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_JOINT, f'x{i}_{j}')] for i in range(n) for j in range(n)]
    it = [k + 1 for k in ix]
    ix, it = np.array(ix), np.array(it)
    K = np.exp(r.uniform(-1.75, 0.3, n * n))
    d.qpos[it] = r.uniform(-0.16, 0.16, n * n)
    fr = []
    bad = np.zeros(n * n, bool)
    pg = [mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, f'p{i}_{j}') for i in range(n) for j in range(n)]
    for f in range(92):
        for _ in range(10):
            th = d.qpos[it]
            u = K * (22 * th + 3.4 * d.qvel[it]) + 2.2 * d.qpos[ix] + 2.6 * d.qvel[ix]
            u = np.where((np.abs(th) > 0.9) | bad, 0, u)
            d.qfrc_applied[ix] = np.clip(u, -9, 9) - np.where(np.abs(d.qpos[ix]) > 0.2, 60 * (d.qpos[ix] - np.sign(d.qpos[ix]) * 0.2) + 4 * d.qvel[ix], 0)
            big_ = np.abs(th) > 1.62
            d.qvel[it] = np.where(big_, -0.2 * d.qvel[it], d.qvel[it])
            d.qpos[it] = np.clip(th, -1.63, 1.63)
            mujoco.mj_step(m, d)
        bad |= np.abs(d.qpos[it]) > 1.0
        ok = ~bad
        for k, b in enumerate(pg):
            for q in range(m.ngeom):
                if m.geom_bodyid[q] == b:
                    m.geom_rgba[q] = (0.95, 0.66, 0.23, 1) if ok[k] else (0.40, 0.24, 0.20, 1)
        fr.append(dk(R))
    print('standing', ok.sum(), 'of', n * n)
    write_gif(fr, GIF + 'C2_part1_slide16_topic2_opener.gif', 16, 96, hold_last=16)


# opener 3: a robot is assembled
def cart(parts=9, lift=0.0, name='', spec=None):
    pass


# FIGURE C2_part1_slide23_topic4_opener.gif
#        C2, part 1, "How do I build a world and a robot?" | topic C2.4 Building a world and a robot
#        only this one: python3 C2/C2_part1_opener_animations_and_mistakes.py o3
if do('o3'):
    sp = mujoco.MjSpec()
    w = sp.worldbody
    P = [
        ('base', BX, [0.17, 0.12, 0.035], (0, 0, 0.085), (0.05, 0.54, 0.56, 1)),
        ('w1', CY, [0.055, 0.016, 0], (0.085, 0.138, 0.055), (0.13, 0.19, 0.24, 1)),
        ('w2', CY, [0.055, 0.016, 0], (0.085, -0.138, 0.055), (0.13, 0.19, 0.24, 1)),
        ('ball', SP, [0.026, 0, 0], (-0.125, 0, 0.026), (0.62, 0.68, 0.74, 1)),
        ('batt', BX, [0.06, 0.045, 0.022], (-0.06, 0, 0.142), (0.95, 0.66, 0.23, 1)),
        ('pc', BX, [0.05, 0.05, 0.012], (0.06, 0, 0.132), (0.36, 0.32, 0.72, 1)),
        ('mast', BX, [0.012, 0.012, 0.085], (-0.0, 0, 0.205), (0.62, 0.68, 0.74, 1)),
        ('lid', CY, [0.042, 0.022, 0], (0, 0, 0.312), (0.05, 0.54, 0.56, 1)),
        ('cam', BX, [0.012, 0.03, 0.014], (0.178, 0, 0.125), (0.89, 0.34, 0.18, 1)),
    ]
    ids = []
    for n_, t, sz, p, c in P:
        b = w.add_body(name=n_, pos=p)
        g(b, t, sz, (0, 0, 0), c, quat(rx(pi / 2)) if n_[0] == 'w' else (1, 0, 0, 0))
    R = Robot(spec=sp, w=760, h=760, ss=2, fovy=28, amb=0.55)
    fr = []
    N = 100
    idb = [mujoco.mj_name2id(R.m, mujoco.mjtObj.mjOBJ_BODY, q[0]) for q in P]
    far = [(0, 0, -0.2), (0.1, 0.4, 0), (0.1, -0.4, 0), (-0.4, 0, 0), (-0.1, 0, 0.42), (0.12, 0, 0.42), (0, 0, 0.40), (0, 0, 0.42), (0.42, 0, 0.05)]
    for k in range(N):
        u = k / N
        for i, (q, p, fa_) in enumerate(zip(idb, P, far)):
            z = ease((u - 0.04 - i * 0.062) / 0.10)
            z2 = ease((u - 0.90) / 0.10)
            z = z * (1 - z2)
            R.m.body_pos[q] = np.array(p[3]) + np.array(fa_) * (1 - z) * 1.0
            vis = z > 0.02
            gi = R.m.body_geomadr[q]
            R.m.geom_rgba[gi, 3] = 1 if vis else 0
        R.view([0, 0, 0.16], 1.35, 140 + 20 * s_(2 * pi * u), -20)
        fr.append(over(R.frame(), DKB))
    j = int(N * 0.70)
    write_gif(fr[j:] + fr[:j], GIF + 'C2_part1_slide23_topic4_opener.gif', 14, 96, hold_first=14)
# three classic mistakes

# FIGURE C2_part1_slide30_topic4_mist.gif
#        C2, part 1, "Three accidents that everybody has once" | topic C2.4 Building a world and a robot
#        only this one: python3 C2/C2_part1_opener_animations_and_mistakes.py mist
if do('mist'):
    W = 400
    Rs = []

    def base(sp):
        solid(sp.worldbody, BX, [1.2, 1.2, 0.05], (0, 0, -0.05), (0.42, 0.48, 0.54, 1), solref=[-60000.0, -200.0])

    # 1 two parts overlap at the start
    sp = mujoco.MjSpec()
    sp.option.timestep = 0.002
    base(sp)
    b = free(sp, 'a', (0, 0, 0.131))
    solid(b, BX, [0.16, 0.12, 0.05], rgba=COL[0], mass=1)
    q = free(sp, 'b', (0.06, 0.02, 0.215))
    solid(q, BX, [0.08, 0.07, 0.09], rgba=COL[3], mass=0.6, solref=[-26000.0, -20.0])
    [solid(b, SP, [0.045, 0, 0], (sx * 0.12, sy * 0.10, -0.085), COL[4], mass=0.1) for sx in (-1, 1) for sy in (-1, 1)]
    Rs.append(sp)
    # 2 no collision shape
    sp = mujoco.MjSpec()
    base(sp)
    b = free(sp, 'a', (0, 0, 0.40))
    x = g(b, BX, [0.16, 0.12, 0.05], (0, 0, 0), COL[0])
    x.mass = 1
    [g(b, SP, [0.045, 0, 0], (sx * 0.12, sy * 0.10, -0.085), COL[4]) for sx in (-1, 1) for sy in (-1, 1)]
    Rs.append(sp)
    # 3 heavy mast
    sp = mujoco.MjSpec()
    base(sp)
    b = free(sp, 'a', (0, 0, 0.131))
    solid(b, BX, [0.16, 0.12, 0.05], rgba=COL[0], mass=1, mu=1.0)
    [solid(b, SP, [0.045, 0, 0], (sx * 0.12, sy * 0.10, -0.085), COL[4], mass=0.1, mu=1.2) for sx in (-1, 1) for sy in (-1, 1)]
    solid(b, BX, [0.015, 0.015, 0.17], (0, 0, 0.22), COL[4], mass=0.1)
    solid(b, BX, [0.05, 0.05, 0.04], (0, 0, 0.43), COL[2], mass=9.0)
    Rs.append(sp)
    R_ = [Robot(spec=q, w=W, h=470, ss=1, fovy=30, amb=0.5) for q in Rs]
    [R.view(q, 1.95, 50, -16) for R, q in zip(R_, ([0, 0, 0.26], [0, 0, 0.20], [-0.12, 0.05, 0.24]))]
    fr = []
    T = [
        ('Parts overlap', 'the box is shot upwards', ACT),
        ('No collision shape', 'it falls through the floor', ACT),
        ('Weight too high', 'braking tips it over', ACT),
    ]
    N = 84
    R_[2].d.qvel[0] = 1.9
    R_[2].d.qpos[0] = -0.55
    mujoco.mj_forward(R_[2].m, R_[2].d)
    for f in range(N):
        c = Cv(1240, 640)
        [panel(c, i * 420, 400, 640, t[0]) for i, t in enumerate(T)]
        a = c.arr()
        for i, R in enumerate(R_):
            while R.d.time < (f - 16) * (0.0036, 0.024, 0.023)[i] - 1e-9:        # slow motion, three different speeds
                mujoco.mj_step(R.m, R.d)
            im = over(R.frame(False), PB)
            a[66:536, i * 420 + 3 : i * 420 + 397] = im[:, 3:397]
        c = from_arr(a)
        [c.text(i * 420 + 24, 604, t[1], 31, t[2], True) for i, t in enumerate(T)]
        fr.append(c.arr())
    j = 28                                                             # first frame: all three accidents can be seen
    write_gif(fr[j:] + fr[:j], GIF + 'C2_part1_slide30_topic4_mist.gif', 14, 96, hold_first=10)
