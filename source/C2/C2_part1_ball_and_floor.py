"""Animations of lecture C2, part 1: the falling ball (by hand, three step sizes, three floors) and the cart on three floors.
One of them:  .venv/bin/python C2/C2_part1_ball_and_floor.py by_hand | three_steps | three_floors | other_floor"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C2_part1_scenes import *

do = do_(sys.argv[1:])
W, H = 1240, 640


def ruler(c, x, y0, k, top=1.0, step=0.5, col=GRY):
    """height scale: y0 = floor, k = pixels per metre"""
    c.line([(x, y0), (x, y0 - k * top)], LINE, 3)
    for i in range(int(top / step + 1e-6) + 1):
        z = i * step
        c.line([(x - 8, y0 - k * z), (x + 8, y0 - k * z)], GRY, 3)
        c.text(x - 16, y0 - k * z + 9, f'{z:.1f}', 27, col, False, 'r')


# FIGURE C2_part1_topic1_by_hand.gif
#        C2, part 1, "A falling ball, step by step" | topic C2.1 | one step = 0.1 s, g = 10 m/s2
if do('by_hand'):
    rows = [(0.0, 0.0, 1.0)]
    for i in range(4):
        t, v, z = rows[-1]
        v = v - 10 * 0.1
        rows.append((t + 0.1, v, z + v * 0.1))
    print(rows)
    y0, k = 590, 420
    X = lambda i: 150 + i * 86
    Y = lambda z: y0 - k * (z + 0.1)
    fr = []
    for n in range(5):
        for f in range(16 if n else 10):
            c = Cv(W, H)
            panel(c, 0, 580, H, 'One step = 0.1 s')
            c.rrect(100, y0, 462, 34, 6, fill=(0.62, 0.68, 0.73))
            ruler(c, 76, y0, k)
            for i in range(n + 1):
                c.circ(X(i), Y(rows[i][2]), 0.1 * k, fill=ACT, a=1 if i == n else 0.30)
            if n and n < 4:
                c.arrow(X(n), Y(rows[n][2]) - 8, X(n), Y(rows[n][2]) + 60 + 12 * n, INK, 5, 17)
            panel(c, 600, 640, H, 'What the computer writes down')
            for x, t in ((690, 'time'), (880, 'speed'), (1110, 'height')):
                c.text(x, 112, t, 32, GRY, False, 'c')
            for i in range(n + 1):
                y = 176 + 62 * i
                if i == n:
                    c.rrect(620, y - 42, 600, 58, 10, fill=(0.99, 0.92, 0.89))
                for x, s in ((690, f'{rows[i][0]:.1f} s'), (880, mi(f'{rows[i][1]:.0f}') + ' m/s'), (1110, f'{abs(rows[i][2]):.1f} m')):
                    c.text(x, y, s, 38, INK, i == n, 'c')
            if n:
                a, b = rows[n - 1], rows[n]
                num = lambda q, d=0: mi(f'{q:.{d}f}')
                c.text(624, 524, 'speed', 33, GRY)
                c.text(745, 524, f'{num(a[1])} − 10 × 0.1 = {num(b[1])}', 36, THINK, True)
                c.text(624, 584, 'height', 33, GRY)
                c.text(745, 584, f'{a[2]:.1f} − {abs(b[1]):.0f} × 0.1 = {abs(b[2]):.1f}', 36, ACT, True)
            else:
                c.text(624, 554, 'start: at rest, 1 m above the floor', 33, GRY)
            fr.append(c.arr())
    write_gif(fr, GIF + 'C2_part1_topic1_by_hand.gif', 9, 64, dither='none', hold_last=14)

# FIGURE C2_part1_topic1_three_steps.gif
#        C2, part 1, "Small steps come closer to the real fall" | topic C2.1 | g = 10 m/s2, 0.4 s, about 14 times slower than real time
if do('three_steps'):
    y0, k = 560, 380
    dts = (0.1, 0.02, 0.004)
    N, T = 81, 0.4
    fr = []
    for f in range(N):
        t = T * f / (N - 1)
        c = Cv(W, H)
        for i, dt in enumerate(dts):
            x = i * 420
            n = int(t / dt + 1e-9)
            z = 1 - 10 * dt * dt * n * (n + 1) / 2                       # n steps: first the speed, then the place
            exact = 1 - 5 * t * t
            panel(c, x, 400, H, f'step {dt:g} s', f'{n} of {round(T / dt)} steps')
            c.rrect(x + 84, y0, 296, 30, 6, fill=(0.62, 0.68, 0.73))
            ruler(c, x + 66, y0, k)
            c.circ(x + 160, y0 - k * (exact + 0.1), 0.1 * k, fill=(0.50, 0.57, 0.63))
            c.circ(x + 290, y0 - k * (z + 0.1), 0.1 * k, fill=ACT)
            if f == N - 1:
                yr, yz = y0 - k * (exact + 0.1), y0 - k * (z + 0.1)
                c.line([(x + 160, yr), (x + 352, yr)], (0.50, 0.57, 0.63), 3, dash=[9, 8])
                gap = 100 * (exact - z)
                c.text(x + 226, 208, f'{gap:.0f} cm too low' if gap > 1 else f'{gap:.1f} cm too low', 38, ACT, True, 'c')
                print(dt, 'height', z, 'exact', exact, 'gap cm', gap)
            c.text(x + 160, 624, 'exact', 28, GRY, False, 'c')
            c.text(x + 290, 624, 'step by step', 28, ACT, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'C2_part1_topic1_three_steps.gif', 14, 64, dither='none', hold_last=34, hold_first=6)

# FIGURE C2_part1_topic1_three_floors.gif
#        C2, part 1, "The same ball on three floors" | topic C2.1 | the program of the exercise, step 4 ms, speed first
if do('three_floors'):
    dt, T = 0.004, 1.5
    Ks = (2e3, 2e4, 3e5)
    Z = []
    for K in Ks:
        z, v, out = 1.0, 0.0, [1.0]
        for _ in range(int(T / dt)):
            v += dt * (-9.81 + (K * -z if z < 0 else 0))
            z += dt * v
            out.append(z)
        Z.append(np.array(out))
        a = Z[-1]
        hit = np.argmax(a < 0)
        up = hit + np.argmax(a[hit:] > 0)
        dn = up + (np.argmax(a[up:] <= 0) if (a[up:] <= 0).any() else len(a) - up)
        print(K, 'deepest', 1000 * a.min(), 'mm, first jump', a[up:dn].max(), 'm (in the picture)')
    deep = [-100 * a.min() for a in Z]
    y0, k = 490, 330
    fr = []
    N = 126
    for f in range(N):
        j = f * 3
        c = Cv(W, H)
        for i, (K, name) in enumerate(zip(Ks, ('soft floor', 'hard floor', 'very hard floor'))):
            x = i * 420
            panel(c, x, 400, H, name, f'K = {K:,.0f} N/m')
            ruler(c, x + 66, y0, k)
            z = Z[i][j]
            touched = (Z[i][: j + 1] < 0).any()
            yc = y0 - k * (z + 0.1)
            if yc > 96:
                c.circ(x + 230, yc, 0.1 * k, fill=ACT)
            else:
                c.arrow(x + 230, 146, x + 230, 104, ACT, 9, 30)
                c.text(x + 256, 140, f'{Z[i][: j + 1].max():.1f} m', 34, ACT, True)   # highest point so far
            c.rrect(x + 84, y0, 296, 66, 6, fill=(0.62, 0.68, 0.73), a=0.72)
            if touched and z == z:
                s = ('sinks in 10 cm', 'sinks in 3 cm', 'thrown out')[i]
                c.text(x + 200, 610, s, 36, (GRN if i == 1 else ACT), True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'C2_part1_topic1_three_floors.gif', 14, 64, dither='none', hold_last=24, hold_first=4)

# FIGURE C2_part1_topic1_other_floor.gif
#        C2, part 1, "Same robot, same program, another floor" | topic C2.1 | MuJoCo, cart with four wheels, 1 m/s, brakes 0.40 m before the wall
if do('other_floor'):
    mus = (0.8, 0.2, 0.05)
    fc = ((0.42, 0.48, 0.54, 1), (0.60, 0.55, 0.47, 1), (0.45, 0.62, 0.74, 1))
    sp = mujoco.MjSpec()
    sp.option.timestep = 0.002
    sp.option.cone = mujoco.mjtCone.mjCONE_ELLIPTIC
    sp.option.integrator = mujoco.mjtIntegrator.mjINT_IMPLICITFAST
    sp.option.impratio = 10
    w = sp.worldbody
    y = lambda i: (1 - i) * 0.56
    Rw = 0.05
    for i, mu in enumerate(mus):
        solid(w, BX, [1.25, 0.25, 0.02], (-0.25, y(i), -0.02), fc[i], mu=mu)
        solid(w, BX, [0.025, 0.25, 0.11], (1.025, y(i), 0.11), (0.55, 0.27, 0.19, 1), mu=0.5)
        b = free(sp, f'c{i}', (-1.10, y(i), Rw))
        solid(b, BX, [0.15, 0.085, 0.03], (0, 0, 0.035), COL[0], mass=2.0)
        g(b, BX, [0.05, 0.05, 0.015], (-0.04, 0, 0.08), COL[3])
        g(b, BX, [0.012, 0.03, 0.014], (0.15, 0, 0.055), COL[2])
        for sx in (-1, 1):
            for sy in (-1, 1):
                q = b.add_body(name=f'w{i}{sx}{sy}', pos=(sx * 0.10, sy * 0.105, 0))
                h = q.add_joint()
                h.type, h.axis, h.name = mujoco.mjtJoint.mjJNT_HINGE, [0, 1, 0], f'j{i}{sx}{sy}'
                solid(q, CY, [Rw, 0.014, 0], rgba=DARK, quat_=quat(rx(pi / 2)), mu=0.01, mass=0.1)
                g(q, BX, [0.035, 0.0155, 0.006], (0, 0, 0), (0.95, 0.66, 0.23, 1))
                a = sp.add_actuator()
                a.trntype, a.target = mujoco.mjtTrn.mjTRN_JOINT, h.name
                a.gainprm[0], a.biastype, a.biasprm[2] = 0.3, mujoco.mjtBias.mjBIAS_AFFINE, -0.3
                a.forcelimited, a.forcerange = True, [-0.4, 0.4]                 # a brake with a limit, Nm
    R = Robot(spec=sp, w=800, h=640, ss=2, fovy=30, amb=0.5)
    R.view([0.0, -0.02, 0.0], 3.75, 108, -36)
    m, d = R.m, R.d
    bid = [mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, f'c{i}') for i in range(3)]
    qa = [m.jnt_qposadr[m.body_jntadr[q]] for q in bid]
    va = [m.jnt_dofadr[m.body_jntadr[q]] for q in bid]
    v = 1.0
    for i in range(3):
        d.qvel[va[i]] = v
    for j in range(m.njnt):
        if m.jnt_type[j] == mujoco.mjtJoint.mjJNT_HINGE:
            d.qvel[m.jnt_dofadr[j]] = v / Rw
    brake = [None] * 3
    fr, rest = [], [None] * 3
    N = 100
    gap = lambda i: 1.0 - (d.qpos[qa[i]] + 0.15)
    hit = [False] * 3
    vmax = [0] * 3
    for f in range(N):
        for _ in range(13):
            for i in range(3):
                if brake[i] is None and gap(i) <= 0.40:
                    brake[i] = d.time
                    print('lane', i, 'brakes at', round(gap(i), 3), 'speed', round(d.qvel[va[i]], 3))
                d.ctrl[4 * i : 4 * i + 4] = v / Rw if brake[i] is None else 0
                if gap(i) < 0.004 and not hit[i]:
                    hit[i] = d.qvel[va[i]]
            mujoco.mj_step(m, d)
        c = Cv(W, H)
        c.rrect(1, 1, 798, 638, 18, fill=LT)
        a = c.arr()
        im = over(R.frame(False), PB)
        a[14:626, 14:786] = im[14:626, 14:786]
        c = from_arr(a)
        c.rrect(821, 1, 418, 638, 18, fill=LT)
        c.text(844, 50, 'the floor', 32, GRY)
        for i in range(3):
            yy = 130 + i * 175
            c.rrect(844, yy - 26, 32, 32, 6, fill=fc[i][:3])
            c.text(892, yy + 2, f'friction {mus[i]:g}', 38, INK, True)
            if brake[i] is None:
                s, col = 'drives', GRY
            elif hit[i]:
                s, col = 'hits the wall', ACT
            elif abs(d.qvel[va[i]]) > 0.02:
                s, col = 'brakes', (0.72, 0.46, 0.05)
            else:
                s, col = f'{100 * gap(i):.0f} cm to the wall', GRN
            c.text(892, yy + 52, s, 35, col, True)
        fr.append(c.arr())
    print('gap at the end', [round(gap(i), 3) for i in range(3)], 'speed at the hit', hit, 'by hand', [round(0.4 - 1 / (2 * q * 9.81), 3) for q in mus], 'speed at the wall by hand', math.sqrt(max(0, 1 - 2 * 0.05 * 9.81 * 0.4)))
    write_gif(fr, GIF + 'C2_part1_topic1_other_floor.gif', 14, 96, hold_last=26)

# FIGURE C2_part1_opening_result.png
#        C2, part 1, "What is a simulator?" | opening | height of the ball of the exercise, bounce 0.6, step 4 ms
if do('result'):
    z, v, zz, dt = 1.0, 0.0, [1.0], 0.004
    for _ in range(int(2.0 / dt)):
        v -= dt * 9.81
        z += dt * v
        if z < 0:
            z, v = 0.0, -0.6 * v
        zz.append(z)
    print('height after the first bounce', max(zz[125:250]))
    c = Cv(760, 330, LT)
    X, Y = lambda t: 92 + t * 320, lambda q: 262 - q * 215
    for q in (0, 0.5, 1):
        c.line([(92, Y(q)), (735, Y(q))], LINE if q else GRY, 3)
        c.text(76, Y(q) + 9, f'{q:g} m' if q else '0', 26, GRY, False, 'r')
    c.line([(X(i * dt), Y(q)) for i, q in enumerate(zz)], ACT, 6)
    for i in range(0, 176, 25):
        c.circ(X(i * dt), Y(zz[i]), 10, fill=ACT)
    [c.text(X(t), 300, f'{t:g} s', 26, GRY, False, 'c') for t in (0, 0.5, 1, 1.5)]
    cv2.imwrite(AS + 'C2_part1_opening_result.png', c.arr()[..., ::-1])
