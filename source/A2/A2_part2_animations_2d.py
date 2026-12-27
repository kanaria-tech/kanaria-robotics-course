import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from scene3d import *
from A2_part2_simulations import *

which = sys.argv[1:]
do = lambda n: not which or n in which
pi = math.pi
s_ = math.sin
c_ = math.cos
mi = lambda s: str(s).replace('-', '−')


def arc(c, o, r, a0, a1, col, w=4):
    k = c.c
    k.set_dash([])
    k.new_sub_path()
    (k.arc_negative if a1 > a0 else k.arc)(o[0], o[1], r, -a0, -a1)
    c.col(col)
    k.set_line_width(w)
    k.stroke()


def larm(c, o, L, deg, al=1.0, col=ACT, box=True):
    a = math.radians(deg)
    e = (o[0] + L * c_(a), o[1] - L * s_(a))
    c.line([o, e], col, L * 0.10, al)
    k = c.c
    k.save()
    k.translate(*e)
    k.rotate(-a)
    b = L * 0.24
    if box:
        c.rrect(-b * 0.5, -b * 0.5, b, b, b * 0.12, fill=AMB, a=al)
    k.restore()
    c.circ(*o, L * 0.085, fill=INK, a=al)
    c.circ(*o, L * 0.03, fill=WHITE, a=al)


def panel(c, x, w, H, t1, t2, col):
    c.rrect(x + 1, 1, w - 2, H - 2, 18, fill=LT)
    c.text(x + 24, 46, t1, 35, col, True)
    c.text(x + 24, 84, t2, 29, GRY)


def plot(c, x, y, w, h, t, q, k, T, lo=-90, hi=60, col=ACT, tgt=0, ref=None):
    Y = lambda v: y + h * (hi - max(lo, min(hi, v))) / (hi - lo)
    Xx = lambda s: x + w * s / T
    c.line([(x, Y(tgt)), (x + w, Y(tgt))], GRN, 3.5, 0.9, [4, 9]) if ref is None else None
    c.line([(x, y), (x, y + h), (x + w, y + h)], LINE, 3)
    if ref is not None:
        c.line([(Xx(a), Y(b)) for a, b in zip(t[: k + 1 : 8], ref[: k + 1 : 8])], GRN, 4, 0.9) if k > 8 else None
    if k > 4:
        c.line([(Xx(a), Y(b)) for a, b in zip(t[: k + 1 : 4], q[: k + 1 : 4])], col, 5)


def three(name, specs, T, labels, fmt, hold=34, rest=None):
    W, H = 1240, 690
    runs = [lift(T=T, **s) for s in specs]
    fr = []
    w = 400
    n = int(T * 20)
    for f in range(n + 1):
        k = min(int(f / 20 / 0.002), len(runs[0][0]) - 1)
        c = Cv(W, H)
        for i, ((t, q, u), (t1, t2, col)) in enumerate(zip(runs, labels)):
            x = i * 420
            panel(c, x, w, H, t1, t2, col)
            o = (x + 110, 262)
            c.line([o, (x + 372, 262)], GRN, 4, 0.9, [4, 9])
            larm(c, o, 190, q[k])
            plot(c, x + 28, 476, w - 56, 140, t, q, k, T)
            if rest:
                yr = 476 + 140 * (60 + rest[i]) / 150
                c.line([(x + 28, yr), (x + 372, yr)], THINK, 3, 0.9, [9, 7])
            c.text(x + 28, 662, f'comes to rest at −{rest[i]}°' if rest else fmt(q[k]), 33, THINK if rest else ACT if abs(q[k]) > 1.5 else GRN, True)
        fr.append(c.arr())
    write_gif(fr, GIF + name, 20, 96, dither='none', hold_first=6, hold_last=hold)


deg0 = lambda v: f'angle {v:.0f}°'.replace('-0°', '0°').replace('-', '−')

# FIGURE A2_part2_slide21_topic5_p.gif
#        A2, part 2, slide 33 "A stiffer spring sags less, and swings faster" | topic A2.5 Feedback and PID
#        only this one: python3 A2/A2_part2_animations_2d.py p
if do('p'):
    three(
        'A2_part2_slide21_topic5_p.gif',
        [dict(kp=20), dict(kp=40), dict(kp=100)],
        6.0,
        [('Kp = 20', 'a soft spring', INK), ('Kp = 40', 'twice as stiff', INK), ('Kp = 100', 'five times as stiff', INK)],
        deg0,
        rest=(10, 5, 2),
    )

# ---- inertia

# FIGURE A2_part2_slide06_topic4_inertia.gif
#        A2, part 2, slide 9 "Inertia: the same push, a different answer" | topic A2.4 Dynamics, the intuition
#        only this one: python3 A2/A2_part2_animations_2d.py inertia
if do('inertia'):
    W, H = 1240, 620
    tl = Two()
    fr = []
    tau = 1.5
    for f in range(100):
        t = min(f / 60, 1.5)
        c = Cv(W, H)
        for i, (b, t1, t2) in enumerate(((0, 'Arm stretched', 'inertia 0.87 kg m²'), (150, 'Arm folded', 'inertia 0.24 kg m²'))):
            I = tl.M(math.radians(b))[0][0, 0]
            a = 0.5 * tau / I * t * t
            x = i * 630
            panel(c, x, 610, H, t1, t2, INK)
            o = (x + 305, 345)
            S = 330
            c.circ(*o, 0.36 * 0 + S * 0.70 if b == 0 else S * 0.21, stroke=LINE, w=3)
            e = (o[0] + S * 0.4 * c_(a), o[1] - S * 0.4 * s_(a))
            h = (e[0] + S * 0.3 * c_(a + math.radians(b)), e[1] - S * 0.3 * s_(a + math.radians(b)))
            c.line([o, e], INK, 30)
            c.line([e, h], SENSE, 25)
            c.circ(*o, 19, fill=ACT)
            c.circ(*e, 16, fill=ACT)
            c.circ(*h, 20, fill=AMB)
            arc(c, o, 62, a + 0.3, a + 2.0, ACT, 7)
            p = (o[0] + 62 * c_(a + 2.0), o[1] - 62 * s_(a + 2.0))
            d = a + 2.0 + pi / 2
            c.arrow(p[0] - 6 * c_(d), p[1] + 6 * s_(d), p[0] + 22 * c_(d), p[1] - 22 * s_(d), ACT, 7, 24)
            c.text(x + 586, 586, f'turned {math.degrees(a):.0f}°', 42, ACT, True, 'r')
        c.text(24, 586, f'{t:.1f} s', 42, INK, True)
        fr.append(c.arr())
    print('inertia angles after 1.5s', [round(math.degrees(0.5 * tau / tl.M(math.radians(b))[0][0, 0] * 2.25)) for b in (0, 150)])
    write_gif(fr, GIF + 'A2_part2_slide06_topic4_inertia.gif', 20, 96, dither='none', hold_first=8, hold_last=40)
# ---- coupling

# FIGURE A2_part2_slide07_topic4_couple.gif
#        A2, part 2, slide 11 "Move one joint, and the others feel it" | topic A2.4 Dynamics, the intuition
#        only this one: python3 A2/A2_part2_animations_2d.py couple
if do('couple'):
    W, H = 1240, 640
    tl = Two()
    T = 6.0
    dt = 0.001
    n = int(T / dt)
    w0 = 2 * pi * 0.5
    A0 = math.radians(38)
    ref = lambda t: (-A0 * c_(w0 * t), A0 * w0 * s_(w0 * t), A0 * w0 * w0 * c_(w0 * t))

    def sim(free):
        q = np.array([-A0, 0.0])
        w = np.zeros(2)
        Q = []
        U = []
        for k in range(n):
            r = ref(k * dt)
            if free:
                M, h = tl.M(q[1])
                a1 = r[2] + 400 * (r[0] - q[0]) + 40 * (r[1] - w[0])
                sb = s_(q[1])
                a2 = (-0.06 * w[1] - h * sb * w[0] ** 2 - M[1, 0] * a1) / M[1, 1]
                a = np.array([a1, a2])
                t2 = 0
            else:
                M, h = tl.M(0.0)
                a = np.array([r[2], 0])
                t2 = M[1, 0] * a[0]
                q = np.array([r[0], 0.0])
                w = np.array([r[1], 0.0])
            Q.append(q.copy())
            U.append(t2)
            if free:
                w = w + dt * a
                q = q + dt * w
        return np.array(Q), np.array(U)

    A_, B__ = sim(True), sim(False)
    print('elbow torque to stay still', abs(B__[1]).max().round(2), 'free elbow swings to', np.degrees(abs(A_[0][:, 1]).max()).round(0))
    fr = []
    for f in range(int(T * 20)):
        k = int(f / 20 / dt)
        c = Cv(W, H)
        for i, ((Q, U), t1, t2) in enumerate(((A_, 'Elbow motor off', 'it swings by itself'), (B__, 'Elbow motor on', 'it works hard to stand still'))):
            x = i * 630
            panel(c, x, 610, H, t1, t2, INK)
            o = (x + 110, 300)
            S = 560
            a, b = Q[k]
            e = (o[0] + S * 0.4 * c_(a), o[1] - S * 0.4 * s_(a))
            h = (e[0] + S * 0.3 * c_(a + b), e[1] - S * 0.3 * s_(a + b))
            tr = [(o[0] + S * (0.4 * c_(p) + 0.3 * c_(p + r)), o[1] - S * (0.4 * s_(p) + 0.3 * s_(p + r))) for p, r in Q[max(0, k - 900) : k + 1 : 30]]
            if len(tr) > 1:
                c.line(tr, AMB, 6, 0.6)
            c.line([o, e], INK, 34)
            c.line([e, h], SENSE, 28)
            c.circ(*o, 21, fill=ACT)
            c.circ(*e, 18, fill=ACT if i else GRY)
            c.circ(*h, 22, fill=AMB)
            if i:
                v = U[k]
                c.text(x + 24, 612, f'elbow torque {abs(v):.1f} Nm', 36, ACT, True)
                c.rrect(x + 400, 584, 190, 28, 8, fill=LINE)
                c.rrect(x + 400, 584, max(14, 190 * abs(v) / 2.0), 28, 8, fill=ACT)
            else:
                c.text(x + 24, 612, 'elbow torque 0 Nm', 36, GRY, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part2_slide07_topic4_couple.gif', 20, 96, dither='none')
# ---- integrators

# FIGURE A2_part2_slide11_topic4_euler.gif
#        A2, part 2, slide 17 "A careless simulator makes energy out of nothing" | topic A2.4 Dynamics, the intuition
#        only this one: python3 A2/A2_part2_animations_2d.py euler
if do('euler'):
    W, H = 1240, 640
    h = 0.03
    T = 12.0
    n = int(T / h)
    L = 1.0
    fr = []

    def go(kind):
        q, w = math.radians(50), 0.0
        o = []
        for k in range(n + 1):
            o.append((q, w, 0.5 * L * L * w * w + G * L * (1 - c_(q))))
            a = -G / L * s_(q)
            if kind:
                w += h * a
                q += h * w
            else:
                q, w = q + h * w, w + h * a
        return np.array(o)

    E, Sx = go(0), go(1)
    e0 = E[0, 2]
    print(
        'energy ratio Euler',
        {t: round(float(E[int(t / h), 2] / e0), 2) for t in (2, 4, 6, 8, 10, 12)},
        'semi',
        round(float(Sx[:, 2].min() / e0), 2),
        round(float(Sx[:, 2].max() / e0), 2),
    )
    over = np.where(abs(E[:, 0]) > pi)[0]
    print('goes over the top at', over[0] * h if len(over) else None)
    for f in range(0, int(T * 20) + 1, 1):
        k = min(round(f / 20 / h), n)
        c = Cv(W, H)
        for i, (O, t1, t2, col) in enumerate(
            ((E, 'Simple step', 'position first, then speed', ACT), (Sx, 'Swapped step', 'speed first, then position', SENSE))
        ):
            x = i * 630
            panel(c, x, 610, H, t1, t2, col)
            o = (x + 190, 300)
            S = 165
            q = O[k, 0]
            b = (o[0] + S * s_(q), o[1] + S * c_(q))
            tr = [(o[0] + S * s_(a), o[1] + S * c_(a)) for a in O[max(0, k - 30) : k + 1, 0]]
            if len(tr) > 1:
                c.line(tr, AMB, 6, 0.6)
            c.circ(*o, S, stroke=LINE, w=2)
            c.line([o, b], INK, 9)
            c.circ(*b, 24, fill=col)
            c.circ(*o, 10, fill=INK)
            px, py, pw, ph = x + 400, 140, 185, 350
            c.text(px, 124, 'energy', 29, GRY)
            c.line([(px, py), (px, py + ph), (px + pw, py + ph)], LINE, 3)
            yy = lambda v: py + ph * (1 - min(v / e0, 8) / 8)
            c.line([(px, yy(e0)), (px + pw, yy(e0))], GRN, 3.5, 1, [4, 9])
            if k > 1:
                c.line([(px + pw * j / n, yy(v)) for j, v in enumerate(O[: k + 1, 2])], col, 5)
            c.text(x + 24, 608, f'energy: {O[k,2]/e0*100:.0f}% of the start', 36, col, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part2_slide11_topic4_euler.gif', 20, 80, dither='none', hold_last=30)
# ---- hanging load

# FIGURE A2_part2_slide14_topic10_swing.gif
#        A2, part 2, slide 21 "Same way, same time, different swing" | topic A2.10 Trajectories
#        only this one: python3 A2/A2_part2_animations_2d.py swing
if do('swing'):
    W, H = 1240, 690
    T = 2.5
    L = 0.5
    dt = 0.0005
    Te = 6.0
    ta = 0.3
    v = 1 / (T - ta)
    g_, _ = trap(1.0, v, v / ta)
    f_ = mj(1.0, T)
    fs = [lambda t: (min(t, T) / T, 1 / T if 0 < t < T else 0), g_, f_]
    R = []
    for F in fs:
        th, w, vp = 0.0, 0.0, 0.0
        o = []
        for k in range(int(Te / dt)):
            t = k * dt
            q = F(t)
            w += -(q[1] - vp) / L * c_(th)
            vp = q[1]
            w += dt * (-G / L * s_(th) - 0.02 * w)
            th += dt * w
            o.append((q[0], th, q[1]))
        R.append(np.array(o))
    rs = [math.degrees(abs(o[int(T / dt) + 20 :, 1]).max()) for o in R]
    print('residual swing', rs)
    fr = []
    for f in range(int(Te * 20)):
        k = int(f / 20 / dt)
        c = Cv(W, H)
        for i, (o, t1, t2, col) in enumerate(
            zip(
                R,
                ('Start and stop at once', 'Trapezoid, short ramps', 'Minimum jerk'),
                ('constant speed', 'ramps of 0.3 s', 'smooth from start to end'),
                (INK, THINK, SENSE),
            )
        ):
            y = i * 232
            c.rrect(1, y + 1, 1238, 222, 18, fill=LT)
            c.text(24, y + 44, t1, 34, col, True)
            c.text(24, y + 78, t2, 28, GRY)
            px, py = 34, y + 192
            c.line([(px, py), (px + 250, py)], LINE, 3)
            c.line([(px + 250 * j / len(o), py - 88 * o[j, 2] / 0.78) for j in range(0, k + 1, 40)] if k > 40 else [(px, py), (px, py)], col, 5)
            X = lambda p: 400 + p * 560
            yy = y + 44
            c.line([(370, yy), (990, yy)], GRY, 5)
            c.line([(X(1), yy - 20), (X(1), yy + 20)], GRN, 5)
            p, th = o[k, 0], o[k, 1]
            S = 140
            b = (X(p) + S * s_(th), yy + S * c_(th))
            c.line([(X(p), yy), b], INK, 4)
            c.rrect(X(p) - 34, yy - 16, 68, 32, 8, fill=INK)
            c.rrect(b[0] - 21, b[1] - 8, 42, 40, 6, fill=AMB)
            if k * dt > T + 0.1:
                c.text(1218, y + 120, f'{rs[i]:.0f}°', 64, ACT if rs[i] > 5 else GRN, True, 'r')
                c.text(1218, y + 158, 'swing left over', 27, GRY, False, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part2_slide14_topic10_swing.gif', 20, 96, dither='none', hold_last=16)
# ---- joint space versus straight line

# FIGURE A2_part1_slide09_topic1_rot2d.gif
#        A2, part 1, slide 9 "Turn the frame, and the numbers follow" | topic A2.1 Frames and transforms | book: Figure 2.2 (page 20)
# FIGURE A2_part1_slide27_topic2_fk.gif
#        A2, part 1, slide 27 "Put the links tip to tail" | topic A2.2 Forward kinematics | book: Figure 2.6 (page 25)
# FIGURE A2_part1_slide28_topic2_work.gif
#        A2, part 1, slide 28 "Where can the hand go at all?" | topic A2.2 Forward kinematics | book: Figure 2.7 (page 26)
# FIGURE A2_part1_slide33_topic3_elbow.gif
#        A2, part 1, slide 33 "Backwards, there are two answers, or none" | topic A2.3 Inverse kinematics | book: Figure 2.8 (page 27)
# FIGURE A2_part1_slide36_topic3_numik.gif
#        A2, part 1, slide 36 "No formula? Walk towards the target" | topic A2.3 Inverse kinematics | book: Figure 2.10 (page 28)
# FIGURE A2_part1_slide38_topic3_singular.gif
#        A2, part 1, slide 38 "Near a singularity, slow hands need fast joints" | topic A2.3 Inverse kinematics | book: Figure 2.12 (page 29)
# FIGURE A2_part1_slide41_topic8_jac.gif
#        A2, part 1, slide 41 "Each joint pushes the hand in its own direction" | topic A2.8 The Jacobian | book: Figure 2.13 (page 30)
# FIGURE A2_part1_slide44_topic8_ellipse.gif
#        A2, part 1, slide 44 "Easy directions and hard directions" | topic A2.8 The Jacobian
# FIGURE A2_part1_slide48_topic8_duality.png
#        A2, part 1, slide 48 "Fast in one direction means weak in the same direction" | topic A2.8 The Jacobian | book: Figure 2.14 (page 31)
# FIGURE A2_part1_slide47_topic8_torque.gif
#        A2, part 1, slide 47 "Turn the matrix over, and it speaks about forces" | topic A2.8 The Jacobian
# FIGURE A2_part2_slide17_topic10_jc.gif
#        A2, part 2, slide 25 "Even in the joints, or straight in the room?" | topic A2.10 Trajectories
#        only this one: python3 A2/A2_part2_animations_2d.py jc
if do('jc'):
    from A2_part1_animations_2d import ik, fk, arm

    W, H = 1240, 640
    A_ = (0.60, 0.05)
    B_ = (-0.22, 0.46)
    q0, q1 = np.array(ik(*A_)), np.array(ik(*B_))
    f_ = mj(1.0, 2.5)
    N = int(2.5 / 0.005) + 1
    PJ = []
    PC = []
    for k in range(N):
        s = f_(k * 0.005)[0]
        PJ.append(q0 + (q1 - q0) * s)
        PC.append(np.array(ik(A_[0] + (B_[0] - A_[0]) * s, A_[1] + (B_[1] - A_[1]) * s)))
    PJ, PC = np.array(PJ), np.array(PC)
    sp = lambda P: np.degrees(abs(np.diff(P, axis=0) / 0.005).max(0)).round(0)
    hp = lambda P: np.array([fk(*q)[1] for q in P])
    ln = lambda h: np.hypot(*np.diff(h, axis=0).T).sum().round(2)
    HJ, HC = hp(PJ), hp(PC)
    print('joint path len', ln(HJ), 'max joint speed', sp(PJ), 'cart len', ln(HC), sp(PC))
    fr = []
    for f in list(range(52)):
        k = min(int(f / 20 / 0.005), N - 1)
        c = Cv(W, H)
        for i, (P, Hh, t1, t2, col) in enumerate(
            ((PJ, HJ, 'Move the joints evenly', 'the hand takes a curve', THINK), (PC, HC, 'Move the hand on a line', 'the joints do something odd', SENSE))
        ):
            x = i * 630
            panel(c, x, 610, H, t1, t2, col)
            X = lambda p: (x + 250 + p[0] * 510, 545 - p[1] * 510)
            c.line([X(p) for p in Hh[::6]], LINE, 5)
            if k > 3:
                c.line([X(p) for p in Hh[: k + 1 : 3]], col, 7)
            c.circ(*X(A_), 15, stroke=INK, w=5)
            c.circ(*X(B_), 15, fill=GRN)
            arm(c, X, *P[k], 30)
            c.text(x + 24, 134, f'path of the hand: {ln(Hh):.2f} m', 34, col, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A2_part2_slide17_topic10_jc.gif', 20, 96, dither='none', hold_first=10, hold_last=30)
# ---- tracking

# FIGURE A2_part2_slide33_topic6_track.gif
#        A2, part 2, slide 48 "Feedback alone arrives late" and slide 49 "Use what you know in advance" | topic A2.6 Feedforward and cascades
#        only this one: python3 A2/A2_part2_animations_2d.py track
if do('track'):
    W, H = 1240, 690
    w = 1.0
    am = math.radians(40)
    O = 2 * pi * w
    ref = lambda t: (am * s_(O * t), am * O * c_(O * t), -am * O * O * s_(O * t))
    T = 5.0
    rs = [lift(kp=20, kd=3.0, T=6.0, q0=0.0, ref=ref, **k) for k in (dict(), dict(ff=True), dict(ff=True, full=True))]
    rms = [round(float(np.sqrt(np.mean((q - np.degrees([ref(a)[0] for a in t]))[t > 2] ** 2))), 1) for t, q, u in rs]  # second 2 to 6
    print('average error', rms)
    fr = []
    for f in range(20, int(T * 20)):
        k = int(f / 20 / 0.002)
        c = Cv(W, H)
        for i, ((t, q, u), t1, t2, rm) in enumerate(
            zip(
                rs,
                ('Feedback only', 'plus gravity', 'plus acceleration'),
                ('P and D wait for an error', 'the weight is known', 'and the joint friction'),
                rms,
            )
        ):
            x = i * 420
            r = np.degrees([ref(a)[0] for a in t])
            panel(c, x, 400, H, t1, t2, (INK, THINK, SENSE)[i])
            o = (x + 110, 280)
            larm(c, o, 190, r[k], 0.30, GRN, False)
            larm(c, o, 190, q[k])
            j = max(0, k - 1000)
            plot(c, x + 28, 470, 344, 120, t[:1001], q[j : j + 1001], min(k, 1000), 2.0, -62, 62, ACT, ref=r[j : j + 1001])
            c.text(x + 28, 650, f'average error {rm}°', 36, ACT if rm > 2 else GRN, True)
        fr.append(c.arr())
    fr = fr[40:] + fr[:40]
    write_gif(fr, GIF + 'A2_part2_slide33_topic6_track.gif', 20, 96, dither='none')
# ---- phase portrait

# FIGURE A2_part2_slide39_topic9_phase.gif
#        not used in A2 any more, handed over to A6 (work/handover_A6.md)
#        only this one: python3 A2/A2_part2_animations_2d.py phase
if do('phase'):
    W, H = 1240, 640
    fr = []
    P0 = [(2.6, 0.0), (-2.9, 1.2), (1.2, 5.2)]
    cols = (ACT, SENSE, THINK)
    dt = 0.005
    T = 9.0
    f = lambda x: np.array([x[1], -9.81 / 0.8 * s_(x[0]) - 0.45 * x[1]])
    X_ = []
    for p in P0:
        x = np.array(p)
        o = [x]
        for _ in range(int(T / dt)):
            x = rk(f, x, dt)
            o.append(x)
        X_.append(np.array(o))
    ax = lambda q, w: (860 + q * 100, 330 - w * 32)
    fld = [(a, b) for a in np.linspace(-3.3, 3.3, 16) for b in np.linspace(-8, 8, 12)]
    for fi in range(int(T * 20)):
        k = int(fi / 20 / dt)
        c = Cv(W, H)
        panel(c, 0, 440, H, 'The pendulum', 'what you see', INK)
        panel(c, 460, 780, H, 'Its state', 'angle across, speed up', INK)
        o = (220, 330)
        for a, b in fld:
            if b > 5 and a < -0.3:
                continue
            d = f((a, b))
            n = math.hypot(d[0] * 100, d[1] * 32)
            u = (d[0] * 100 / n * 13, -d[1] * 32 / n * 13)
            p = ax(a, b)
            c.line([(p[0] - u[0], p[1] - u[1]), (p[0] + u[0], p[1] + u[1])], LINE, 3)
            c.circ(p[0] + u[0], p[1] + u[1], 3.5, fill=LINE)
        c.line([ax(-3.4, 0), ax(3.4, 0)], GRY, 2.5)
        c.line([ax(0, -8.2), ax(0, 7.0)], GRY, 2.5)
        c.text(1216, 322, 'angle', 28, GRY, False, 'r')
        c.text(874, 122, 'speed', 28, GRY)
        c.circ(*o, 190, stroke=LINE, w=2)
        for Xi, col in zip(X_, cols):
            q = Xi[k, 0]
            b = (o[0] + 190 * s_(q), o[1] + 190 * c_(q))
            c.line([o, b], col, 8, 0.85)
            c.circ(*b, 22, fill=col)
            pts = []
            seg = []
            for a, v in Xi[max(0, k - 700) : k + 1 : 5]:
                seg.append(ax(a, v))
            if len(seg) > 1:
                c.line(seg, col, 5, 0.85)
            c.circ(*ax(*Xi[k]), 13, fill=col, stroke=WHITE, w=3)
        c.circ(*o, 11, fill=INK)
        c.circ(*ax(0, 0), 8, fill=INK)
        fr.append(c.arr())
    fr = fr[52:] + [fr[-1]] * 10 + fr[:52]
    write_gif(fr, GIF + 'A2_part2_slide39_topic9_phase.gif', 20, 96, dither='none')


# ---- LQR
def cart(c, x0, yg, S, p, th, w=1.0, rod=INK):
    px = x0 + p * S
    c.rrect(px - 46 * w, yg - 52 * w, 92 * w, 36 * w, 8, fill=INK)
    [c.circ(px + d * 26 * w, yg - 9 * w, 10 * w, fill=GRY) for d in (-1, 1)]
    b = (px + S * 0.5 * s_(th), yg - 52 * w - S * 0.5 * c_(th))
    c.line([(px, yg - 52 * w), b], ACT, 11 * w)
    c.circ(*b, 20 * w, fill=AMB)
    return b


# FIGURE A2_part2_slide41_topic9_lqr.gif
#        A2, part 2, slide 58 "Name the prices, and let the computer find the gains" | topic A2.9 State space, LQR, MPC
#        only this one: python3 A2/A2_part2_animations_2d.py lqr
if do('lqr'):
    W, H = 1240, 700
    fr = []
    R = [cpsim(lqr(Q, r), (0, math.radians(12), 0, 0), T=6.0) for Q, r in (((1, 10, 1, 1), 10.0), ((100, 10, 1, 1), 0.1))]
    for f in range(121):
        k = min(int(f / 20 / 0.002), len(R[0][1]) - 1)
        c = Cv(W, H)
        for i, ((X, U), t1, t2, col) in enumerate(
            zip(R, ('Effort is expensive', 'Being off centre is expensive'), ('gentle pushes, long way', 'hard pushes, back at once'), (SENSE, ACT))
        ):
            y = i * 354
            c.rrect(1, y + 1, 1238, 342, 18, fill=LT)
            c.text(24, y + 46, t1, 35, col, True)
            c.text(24, y + 84, t2, 29, GRY)
            g_ = y + 262
            c.line([(24, g_), (1216, g_)], GRY, 4)
            x0 = 560
            c.line([(x0, g_ - 8), (x0, g_ + 16)], GRN, 6)
            cart(c, x0, g_, 300, X[k, 0], X[k, 1])
            u = U[k]
            px = x0 + X[k, 0] * 300
            if abs(u) > 0.25:
                s = 1 if u > 0 else -1
                L = min(200, abs(u) * 10) + 14
                c.arrow(px - s * (54 + L), g_ - 34, px - s * 54, g_ - 34, col, 9, 28)
            c.text(24, y + 322, f'push now {abs(u):.1f} N', 33, col, True)
            c.text(330, y + 322, f'largest push {abs(U[:k+1]).max():.0f} N', 33, GRY)
            c.text(1216, y + 322, f'distance from centre {abs(X[k,0]):.2f} m', 33, INK, True, 'r')
        fr.append(c.arr())
    fr = fr[9:] + [fr[-1]] * 24 + [fr[0]] * 10 + fr[:9]
    write_gif(fr, GIF + 'A2_part2_slide41_topic9_lqr.gif', 20, 96, dither='none')
# ---- MPPI : sampling based model predictive control

# FIGURE A2_part2_slide43_topic9_mpc.gif
#        A2, part 2, slide 59 "Plan ahead, take one step, plan again" | topic A2.9 State space, LQR, MPC
#        only this one: python3 A2/A2_part2_animations_2d.py mpc
if do('mpc'):
    W, H = 1240, 680
    r = np.random.default_rng(4)
    goal = np.array([5.6, 1.5])
    obs = lambda t: [(1.75, 1.25, 0.48), (3.25, 2.35, 0.42), (3.6, 0.42, 0.36), (4.45, 2.9 - 0.30 * t if t < 4.6 else 1.52, 0.32)]
    x = np.array([0.35, 1.5, 0.0])
    dt = 0.1
    Hh = 28
    Nn = 700
    u = np.tile([0.8, 0.0], (Hh, 1))
    tr = [x.copy()]
    fr = []
    S = 195
    P = lambda p: (30 + p[0] * S, 650 - p[1] * S)
    mind = 9
    apart = []  # end of the mean of all paths against the end of the path that the mean commands give
    for st in range(170):
        t = st * dt
        O = obs(t)
        du = r.normal(size=(Nn, Hh, 2)) * [0.35, 1.1]
        du = (du + np.roll(du, 1, 1) + np.roll(du, 2, 1)) / 1.73
        V = np.clip(u + du, [0, -2.2], [1.0, 2.2])
        q = np.tile(x, (Nn, 1))
        J = np.zeros(Nn)
        path = np.zeros((Nn, Hh + 1, 2))
        path[:, 0] = x[:2]
        for k in range(Hh):
            q[:, 2] += V[:, k, 1] * dt
            q[:, 0] += V[:, k, 0] * np.cos(q[:, 2]) * dt
            q[:, 1] += V[:, k, 0] * np.sin(q[:, 2]) * dt
            path[:, k + 1] = q[:, :2]
            for ox, oy, R in obs(t + (k + 1) * dt):
                d = np.hypot(q[:, 0] - ox, q[:, 1] - oy) - R - 0.17
                J += np.where(d < 0.03, 300, 0) + 2 * np.exp(-np.maximum(d, 0) * 14)
            J += np.where((q[:, 1] < 0.2) | (q[:, 1] > 2.75), 200, 0) + 0.6 * np.hypot(*(q[:, :2] - goal).T)
        J += 16 * np.hypot(*(q[:, :2] - goal).T)
        w = np.exp(-(J - J.min()) / 1.6)
        w /= w.sum()
        u = (w[:, None, None] * V).sum(0)
        c = Cv(W, H)
        c.rrect(1, 1, 1238, 678, 18, fill=LT)
        order = np.argsort(-J)
        for i in order[::9]:
            c.line([P(p) for p in path[i, ::2]], THINK if J[i] < J.min() + 60 else GRY, 2.2, 0.28)
        for ox, oy, R in O:
            c.circ(*P((ox, oy)), R * S, fill=INK if (ox, oy) != (O[3][0], O[3][1]) else ACT)
        c.circ(*P(goal), 24, stroke=GRN, w=7)
        c.circ(*P(goal), 8, fill=GRN)
        b = x.copy()
        pl = [P(b)]
        for k in range(Hh):
            b[2] += u[k, 1] * dt
            b[0] += u[k, 0] * c_(b[2]) * dt
            b[1] += u[k, 0] * s_(b[2]) * dt
            pl.append(P(b))
        apart.append(float(np.hypot(*((w[:, None] * path[:, -1]).sum(0) - b[:2]))))
        c.line([P(p) for p in tr], AMB, 8, 0.9)
        c.line(pl, THINK, 8)
        c.bot(*P(x), -x[2], 34)
        c.text(26, 612, 'Thin lines: some of 700 tested plans', 31, GRY, True)
        c.text(26, 650, 'Thick line: path of the mixed commands', 31, THINK, True)
        fr.append(c.arr())
        a = u[0].copy()
        x[2] += a[1] * dt
        x[0] += a[0] * c_(x[2]) * dt
        x[1] += a[0] * s_(x[2]) * dt
        tr.append(x.copy())
        u = np.vstack([u[1:], u[-1:] * [1, 0.5]])
        mind = min(mind, min(math.hypot(x[0] - a_, x[1] - b_) - R_ - 0.17 for a_, b_, R_ in obs(t + dt)))
        if math.hypot(*(x[:2] - goal)) < 0.12:
            break
    print('mppi steps', st, 'closest gap', round(mind, 3), 'm; mean of the paths and path of the mean commands end', round(apart[0], 3), 'm apart in the first step, at most', round(max(apart), 3), 'm')
    m_ = int(len(fr) * 0.5)
    fr = fr[m_:] + [fr[-1]] * 18 + [fr[0]] * 8 + fr[:m_]
    write_gif(fr, GIF + 'A2_part2_slide43_topic9_mpc.gif', 14, 128, dither='none')
# ---- openers on dark
DK = tuple(v / 255 for v in DKB)

# FIGURE A2_part2_slide04_topic4_opener.gif
#        A2, part 2, slide 6 "What does it take to move a mass?" | topic A2.4 Dynamics, the intuition
#        only this one: python3 A2/A2_part2_animations_2d.py d1
if do('d1'):
    W = H = 900
    dt = 0.001
    x = np.array([2.1, 2.5, 0, 0])
    L = 1.0

    def f(x):
        a, b, w, v = x
        d = a - b
        den = 2 - c_(2 * d) + 1
        aa = (-G * (3) * s_(a) - G * s_(a - 2 * b) - 2 * s_(d) * (v * v * L + w * w * L * c_(d))) / (L * den)
        bb = (2 * s_(d) * (w * w * L * 2 + 2 * G * c_(a) + v * v * L * c_(d))) / (L * den)
        return np.array([w, v, aa, bb])

    P = []
    for k in range(9000):
        x = rk(f, x, dt)
        P.append(x.copy())
    P = np.array(P)
    o = (450, 420)
    S = 195
    fr = []
    for f_ in range(0, 160):
        k = 700 + int(f_ * 50)
        c = Cv(W, H, DK)
        a, b = P[k, :2]
        e = lambda a, b: ((o[0] + S * s_(a), o[1] + S * c_(a)), (o[0] + S * (s_(a) + s_(b)), o[1] + S * (c_(a) + c_(b))))
        tr = [e(*q[:2])[1] for q in P[max(0, k - 1500) : k + 1 : 12]]
        for j in range(0, len(tr) - 6, 5):
            c.line(tr[j : j + 7], AMB, 6, 0.05 + 0.85 * j / len(tr))
        p, q = e(a, b)
        c.line([o, p], WHITE, 16)
        c.line([p, q], SENSE, 16)
        c.circ(*o, 16, fill=GRY)
        c.circ(*p, 30, fill=ACT)
        c.circ(*q, 34, fill=AMB)
        fr.append(c.arr())
    fr = fr[95:] + fr[:95]
    write_gif(fr, GIF + 'A2_part2_slide04_topic4_opener.gif', 20, 64, dither='none')

# FIGURE A2_part2_slide38_topic9_opener.gif
#        A2, part 2, slide 56 "What if one motor has two jobs?" | topic A2.9 State space, LQR, MPC
#        only this one: python3 A2/A2_part2_animations_2d.py d5
if do('d5'):
    x = np.array([0.0, pi, 0.0, 0.0])
    dt = 0.002
    X = []
    K = lqr((30, 10, 1, 1), 0.3)
    caught = False
    for k in range(int(9 / dt)):
        th = (x[1] + pi) % (2 * pi) - pi
        y = np.array([x[0], th, x[2], x[3]])
        E = 0.5 * PL * PL * x[3] ** 2 + G * PL * (c_(x[1]) - 1)
        if abs(th) < 0.35 and abs(x[3]) < 3:
            caught = True
        if caught:
            u = float(np.clip(-K @ y, -25, 25))
        else:
            a = np.clip(1.55 * E * x[3] * c_(x[1]) + (0.02 if k < 5 else 0) + (0.6 if k < 60 else 0), -9, 9) - 3.0 * x[0] - 1.4 * x[2]
            s, c0 = s_(x[1]), c_(x[1])
            u = (CM + PM * s * s) * a - PM * PL * x[3] ** 2 * s + PM * G * s * c0
        x = rk(lambda z: cp(z, u), x, dt)
        X.append(x.copy())
    X = np.array(X)
    print('swing-up: end', X[-1].round(3), 'max travel', abs(X[:, 0]).max().round(2), 'upright at', np.where(np.cos(X[:, 1]) < 0.98)[0][-1] * dt)
    W = H = 900
    fr = []

    def dr(k):
        c = Cv(W, H, DK)
        p, th = X[k, :2]
        S = 230
        px = 450 + p * S
        g_ = 600
        tr = [(450 + q[0] * S + S * s_(q[1]), g_ - 60 - S * c_(q[1])) for q in X[max(0, k - 500) : k + 1 : 10]]
        for j in range(0, len(tr) - 4, 3):
            c.line(tr[j : j + 5], AMB, 6, 0.05 + 0.8 * j / len(tr))
        c.line([(60, g_), (840, g_)], GRY, 5)
        c.rrect(px - 62, g_ - 78, 124, 52, 12, fill=WHITE)
        [c.circ(px + d * 36, g_ - 15, 14, fill=GRY) for d in (-1, 1)]
        b = (px + S * s_(th), g_ - 60 - S * c_(th))
        c.line([(px, g_ - 60), b], SENSE, 17)
        c.circ(*b, 30, fill=AMB)
        return c.arr()

    n = int(9 * 20)
    ks = [min(int(f / 20 / dt), len(X) - 1) for f in range(n)]
    fr = [dr(ks[-1])] * 20 + [dr(k) for k in ks]
    write_gif(fr, GIF + 'A2_part2_slide38_topic9_opener.gif', 20, 64, dither='none')

# FIGURE A2_part2_exercise_first_second.gif
#        A2, part 2, slide 62 "This week in simulation: hold an arm against gravity" | Exercise and wrap-up
#        only this one: python3 A2/A2_part2_animations_2d.py first
if do('first'):  # the first second of the recording. The whole recording shows where the arm comes to rest, and the student has to guess this
    from PIL import Image

    im = Image.open(GIF + 'A2_part2_slide47_simulation_lift.gif')
    fr = []
    for k in range(30, 51):  # frames 0 to 29 hold the end of the run
        im.seek(k)
        fr.append(np.array(im.convert('RGB')))
    write_gif(fr, GIF + 'A2_part2_exercise_first_second.gif', 20, 160, dither='none', hold_first=16)
