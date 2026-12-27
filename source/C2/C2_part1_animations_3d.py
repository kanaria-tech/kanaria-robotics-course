import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from C2_part1_scenes import *

do = do_(sys.argv[1:])


def dk(r):
    return over(r.frame(False), DKB)


# opener 1: a pile

# FIGURE C2_part1_slide04_topic1_opener.gif
#        C2, part 1, "What does a simulator do all day?" | topic C2.1 Inside a simulator
#        only this one: python3 C2/C2_part1_animations_3d.py o1
if do('o1'):
    sp = bowl_spec()
    R = Robot(spec=sp, w=760, h=760, ss=1, fovy=30, amb=0.55)
    R.view([0, 0, 0.36], 2.75, 35, -27)
    fr = []
    for f in range(72):
        for _ in range(23):
            mujoco.mj_step(R.m, R.d)
        fr.append(dk(R))
    print('contacts at the end', R.d.ncon, 'max z', max(R.d.xpos[1:, 2]))
    write_gif(fr, GIF + 'C2_part1_slide04_topic1_opener.gif', 13, 80, dither='bayer:bayer_scale=5', hold_last=16)
# the memory of a rigid body

# FIGURE C2_part1_slide06_topic1_state.gif
#        C2, part 1, "What the simulator remembers: 13 numbers" | topic C2.1 Inside a simulator
#        only this one: python3 C2/C2_part1_animations_3d.py state
if do('state'):
    sp = mujoco.MjSpec()
    sp.option.gravity = [0, 0, -3.2]
    mesh(sp, 'cup', cup_mesh())
    b = free(sp, 'c', (-0.26, 0, 0.06))
    x = g(b, meshname='cup', rgba=(0.95, 0.66, 0.23, 1))
    x.mass = 0.3
    axes(sp, b, 0.13, r=0.0035)
    R = Robot(spec=sp, w=760, h=640, ss=2, fovy=30, amb=0.5)
    R.view([0, 0, 0.16], 0.86, 90, -6)
    R.d.qvel[:] = [0.52, 0, 1.0, 2.2, 4.1, 1.3]
    fr = []
    N = 100
    dt = R.m.opt.timestep
    for f in range(N):
        for _ in range(3):
            mujoco.mj_step(R.m, R.d)
        c = Cv(1240, 640)
        c.rrect(1, 1, 758, 638, 18, fill=LT)
        a = c.arr()
        im = over(R.frame(False), PB)
        a[14:626, 14:746] = im[14:626, 14:746]
        c = from_arr(a)
        q = R.d.qpos
        v = R.d.qvel
        c.rrect(781, 1, 458, 638, 18, fill=LT)
        y = 48
        for t, vals, col, n in (
            ('position (m)', q[:3], SENSE, 3),
            ('direction (four numbers)', q[3:7], THINK, 4),
            ('speed (m/s)', v[:3], ACT, 3),
            ('turning speed (rad/s)', v[3:6], (0.72, 0.46, 0.05), 3),
        ):
            c.text(804, y, t, 29, GRY)
            s = '  '.join(mi(f'{z:.2f}') for z in vals)
            c.text(804, y + 48, s, 33, col, True)
            y += 128
        c.text(804, y + 20, '13 numbers: this is all', 33, INK, True)
        c.text(804, y + 58, 'that is remembered.', 33, INK, True)
        fr.append(c.arr())
    j = N // 3
    write_gif(fr[j:] + fr[:j], GIF + 'C2_part1_slide06_topic1_state.gif', 18, 96)
# friction on a slope that is slowly tilted

# FIGURE C2_part1_slide12_topic1_slope.gif
#        C2, part 1, "Friction: one number, many surprises" | topic C2.1 Inside a simulator
#        only this one: python3 C2/C2_part1_animations_3d.py slope
if do('slope'):
    sp = mujoco.MjSpec()
    w = sp.worldbody
    b = w.add_body(name='ramp', pos=(0, 0, 0))
    mus = (0.25, 0.5, 0.75)
    cols = (COL[2], COL[3], COL[0])
    for i in range(3):
        solid(b, BX, [0.75, 0.115, 0.015], (0, (i - 1) * 0.26, -0.015), (0.42, 0.48, 0.54, 1), mu=mus[i], mass=1)
    solid(b, BX, [0.012, 0.38, 0.05], (-0.74, 0, 0.035), (0.30, 0.36, 0.42, 1), mass=1)
    j = b.add_joint()
    j.type = mujoco.mjtJoint.mjJNT_HINGE
    j.axis = [0, 1, 0]
    j.pos = [-0.75, 0, 0]
    for i in range(3):
        q = free(sp, f'b{i}', (0.25 - 0.0, (i - 1) * 0.26, 0.07))
        solid(q, BX, [0.07, 0.07, 0.07], rgba=cols[i], mu=mus[i], mass=1)
    sp.option.cone = mujoco.mjtCone.mjCONE_ELLIPTIC
    sp.option.impratio = 10
    W, H = 800, 640
    R = Robot(spec=sp, w=W, h=H, ss=2, fovy=30, amb=0.5)
    R.view([-0.10, 0, 0.36], 3.0, 62, -14)
    m, d = R.m, R.d
    ja = m.jnt_qposadr[0]
    va = m.jnt_dofadr[0]
    fr = []
    N = 140
    T = 21.0
    rate = math.radians(42) / T                                       # 2 degrees per second
    went = [None] * 3
    last = [0] * 3
    dt = m.opt.timestep
    x0 = [d.qpos[m.jnt_qposadr[i + 1]] for i in range(3)]
    # drive the ramp kinematically: rotate up around its left lower end
    for f in range(N):
        for _ in range(int(T / N / dt)):
            d.qpos[ja] = -rate * d.time
            d.qvel[va] = -rate
            mujoco.mj_step(m, d)
            ang = rate * d.time
            for i in range(3):
                a = m.jnt_qposadr[i + 1]
                p = d.qpos[a : a + 3]
                s = (p[0] + 0.75) * c_(ang) + p[2] * s_(ang)
                if f == 2 and _ == 0:
                    x0[i] = s
                vs = (s - last[i]) / dt
                last[i] = s
                if went[i] is None and f > 4 and vs < -0.02:
                    went[i] = math.degrees(ang)
        c = Cv(1240, 640)
        c.rrect(1, 1, 798, 638, 18, fill=LT)
        a = c.arr()
        im = over(R.frame(False), PB)
        a[14:626, 14:786] = im[14:626, 14:786]
        c = from_arr(a)
        c.rrect(821, 1, 418, 638, 18, fill=LT)
        c.text(844, 50, 'angle of the ramp', 30, GRY)
        c.text(844, 126, f'{math.degrees(ang):.0f}°', 72, INK, True)
        for i in range(3):
            y = 210 + i * 140
            c.rrect(844, y - 24, 30, 30, 6, fill=cols[i][:3])
            c.text(890, y + 4, f'μ = {mus[i]:.2f}', 36, INK, True)
            c.text(890, y + 50, f'slides at {went[i]:.0f}°' if went[i] else 'holds', 34, ACT if went[i] else GRN, True)
        c.text(844, 606, 'by hand: 14°, 27°, 37°', 29, GRY)
        fr.append(c.arr())
    print('slides at', went, [math.degrees(math.atan(q)) for q in mus])
    write_gif(fr, GIF + 'C2_part1_slide12_topic1_slope.gif', 18, 96, hold_last=30)
# time step: a tower

# FIGURE C2_part1_slide08_topic1_tower.gif
#        C2, part 1, "The same effect in a tower of boxes" | topic C2.1 Inside a simulator
#        only this one: python3 C2/C2_part1_animations_3d.py tower
if do('tower'):

    def make(dt, n=7):
        sp = mujoco.MjSpec()
        sp.option.timestep = dt
        w = sp.worldbody
        solid(w, BX, [0.5, 0.5, 0.03], (0, 0, -0.03), (0.42, 0.48, 0.54, 1), solref=[0.004, 1.0])
        r = np.random.default_rng(2)
        for i in range(n):
            b = free(sp, f'b{i}', (r.uniform(-0.004, 0.004), r.uniform(-0.004, 0.004), 0.0705 + 0.1405 * i))
            solid(b, BX, [0.15, 0.15, 0.07], rgba=COL[i % 4], density=400, solref=[-90000.0, -60.0], mu=0.7)
        return sp

    dts = (0.001, 0.004, 0.008)
    W = 400
    Rs = [Robot(spec=make(q), w=W, h=520, ss=1, fovy=30, amb=0.5) for q in dts]
    [R.view([0, 0, 0.48], 2.75, 40, -10) for R in Rs]
    fr = []
    N = 110
    first = {}                                                 # when a tower first leaves its place
    for f in range(N):
        c = Cv(1240, 640)
        [panel(c, i * 420, 400, 640, f'time step {q*1000:.0f} ms') for i, q in enumerate(dts)]
        a = c.arr()
        for i, (R, q) in enumerate(zip(Rs, dts)):
            for _ in range(int(round(0.04 / q))):
                if max(R.d.xpos[1:, 2]) < 1.42 and min(R.d.xpos[1:, 2]) > 0:      # stop the picture while the boxes are in the air
                    mujoco.mj_step(R.m, R.d)
                    X = R.d.qpos.reshape(-1, 7)[:, :3]          # the places at this time; xpos is one step older after mj_step
                    if i not in first and (max(np.hypot(X[:, 0], X[:, 1])) > 0.12 or max(X[:, 2]) > 1.2):
                        first[i] = R.d.time
            im = over(R.frame(False), PB)
            a[60:556, i * 420 + 3 : i * 420 + 397] = im[:496, 3:397]
        c = from_arr(a)
        for i, (R, q) in enumerate(zip(Rs, dts)):
            apart = i in first
            if apart or i == 0:
                c.text(i * 420 + 24, 606, f'flies apart after {first[i]:.1f} s' if apart else 'the tower stands', 32, ACT if apart else GRN, True)
        fr.append(c.arr())
    print('tower flies apart at', first)
    write_gif(fr, GIF + 'C2_part1_slide08_topic1_tower.gif', 20, 96, hold_last=30)
# inertia: same mass, same size, different inside

# FIGURE C2_part1_slide26_topic4_roll.gif
#        C2, part 1, "Steps 1 and 2: shape, mass and inertia" | topic C2.4 Building a world and a robot
#        only this one: python3 C2/C2_part1_animations_3d.py roll
if do('roll'):
    L = 1.5
    ang = math.radians(12)
    dt = 0.002
    sp = mujoco.MjSpec()
    sp.option.timestep = dt
    w = sp.worldbody
    rb = w.add_body(name='r', quat=quat(ry(ang)))
    for i in (0, 1):
        solid(rb, BX, [0.95, 0.16, 0.015], (0, (i - 0.5) * 0.42, -0.015), (0.42, 0.48, 0.54, 1), mu=1.0)
    [g(rb, BX, [0.006, 0.16, 0.002], (-0.78 + L, (i - 0.5) * 0.42, 0), (0.18, 0.62, 0.36, 1)) for i in (0, 1)]
    [solid(rb, BX, [0.008, 0.16, 0.03], (0.90, (i - 0.5) * 0.42, 0.03), (0.42, 0.48, 0.54, 1), mu=0.1) for i in (0, 1)]      # behind the finish: a small wall
    P = lambda x, y, z: tuple(ry(ang) @ np.array([x, y, z]))
    for i, k in enumerate((0.5, 0.95)):
        b = free(sp, f'c{i}', P(-0.78, (i - 0.5) * 0.42, 0.0805), quat(rx(pi / 2)))
        I = k * 1.0 * 0.08**2
        b.mass = 1.0
        b.inertia = [I / 2 + 0.0008, I / 2 + 0.0008, I]
        b.explicitinertial = 1
        b.ipos = [0, 0, 0]
        x = solid(b, CY, [0.08, 0.11, 0], rgba=COL[2] if i == 0 else COL[0], mu=1.0, density=0)
        [g(b, CY, [0.016, 0.112, 0], (0.045 * c_(q), 0.045 * s_(q), 0), (1, 1, 1, 1)) for q in (0, pi)]
        if i:
            g(b, CY, [0.062, 0.1115, 0], (0, 0, 0), (0.16, 0.20, 0.25, 1))
    R = Robot(spec=sp, w=800, h=640, ss=2, fovy=30, amb=0.5)
    R.view([0.08, 0, -0.04], 2.75, 62, -24)
    m, d = R.m, R.d
    fr = []
    arr = [None, None]
    N = 100
    for f in range(N):
        for _ in range(int(0.03 / dt)):
            if d.time < 1.72:
                mujoco.mj_step(m, d)
            for i in (0, 1):
                if arr[i] is None and (d.qpos[7 * i : 7 * i + 3] @ np.array([c_(ang), 0, -s_(ang)])) >= -0.78 + L:      # qpos: xpos is one step older
                    arr[i] = d.time
        c = Cv(1240, 640)
        c.rrect(1, 1, 798, 638, 18, fill=LT)
        a = c.arr()
        im = over(R.frame(False), PB)
        a[14:626, 14:786] = im[14:626, 14:786]
        c = from_arr(a)
        c.rrect(821, 1, 418, 638, 18, fill=LT)
        c.text(844, 50, 'both: 1 kg, 16 cm', 30, GRY)
        for i, (t, q, col) in enumerate((('solid', 'mass everywhere', ACT), ('hollow', 'mass at the edge', SENSE))):
            y = 130 + i * 210
            c.text(844, y, t, 42, col, True)
            c.text(844, y + 40, q, 29, GRY)
            c.text(844, y + 110, f'{arr[i]:.2f} s' if arr[i] else '…', 60, INK, True)
        c.text(844, 580, 'time for 1.5 m', 30, GRY)
        c.text(844, 616, f'ramp of 12°', 30, GRY)
        fr.append(c.arr())
    f_ = lambda k: math.sqrt(2 * L * (1 + k) / (9.81 * s_(ang)))
    print('times', arr, 'formula', f_(0.5), f_(0.95))
    write_gif(fr, GIF + 'C2_part1_slide26_topic4_roll.gif', 20, 96, hold_last=30)
