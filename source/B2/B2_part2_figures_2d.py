"""New 2D pictures and animations of deck B2_2 (names: B2_part2_topicN_<name>, B2_part2_Gnn_<name>)

    .venv/bin/python B2/B2_part2_figures_2d.py [part ...]     PREV=1: four frames per animation in work/tmp/B2_2/
Numbers: B2_part2_numbers_all.json (run B2_part2_numbers_all.py first).
"""

import os, sys, json, math

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # noqa: F401
from B2_shared_arm_kinematics import *

ARGS, sys.argv = sys.argv[1:], sys.argv[:1] + ['nothing']
from B2_part2_numbers_all import ibvs, proj, RG, PT, force_loop  # functions only

do = do_(ARGS)
PV = os.environ.get('PREV')
J = json.load(open(ROOT + '/B2/B2_part2_numbers_all.json'))
TMP = os.path.join(os.path.dirname(ROOT), 'work/tmp/B2_2/')
O_, T_, V_, A_ = (0.894, 0.341, 0.18), (0.043, 0.541, 0.561), (0.357, 0.318, 0.722), (0.949, 0.663, 0.231)
WALL, BAR = (0.62, 0.67, 0.72), (0.86, 0.89, 0.91)
W, H = 1240, 620


def emit(name, n, frame, fps=12, col=64, hold=14, first=None):
    """first: number of the frame that is shown first and last (the still picture for print)"""
    if PV:
        ims = [frame(int(k * (n - 1))) for k in (0, 0.33, 0.66, 1)]
        cv2.imwrite(TMP + f'pv_{name}.jpg', cv2.resize(np.vstack([np.hstack(ims[:2]), np.hstack(ims[2:])]), None, fx=0.75, fy=0.75, interpolation=cv2.INTER_AREA)[..., ::-1])
        return
    write_gif([frame(k) for k in range(n)], GIF + 'B2_part2_' + name + '.gif', fps, col, hold_last=hold)
    print(name, n, 'frames')


def still(name, c):
    a = c.arr() if hasattr(c, 'arr') else c
    cv2.imwrite((TMP + 'pv_' if PV else AS + 'B2_part2_') + name + '.png', a[..., ::-1])


def spring(c, x0, x1, y, col=V_, n=9, h=13, w=4):
    L = x1 - x0
    c.line([(x0, y)] + [(x0 + L * (0.12 + 0.76 * (i + 0.5) / n), y + (h if i % 2 else -h)) for i in range(n)] + [(x1, y)], col, w)


def vspring(c, x, y0, y1, col=V_, n=9, h=13, w=4):
    L = y1 - y0
    c.line([(x, y0)] + [(x + (h if i % 2 else -h), y0 + L * (0.12 + 0.76 * (i + 0.5) / n)) for i in range(n)] + [(x, y1)], col, w)


def axes2(c, x, y, w, h, lo, hi, ticks, t1, xt, xticks=()):
    """small chart: returns a function (u in 0..1, value) -> pixel"""
    f = lambda u, v: (x + u * w, y + h - (v - lo) / (hi - lo) * h)
    for t in ticks:
        p = f(0, t)
        c.line([p, (x + w, p[1])], (0.80, 0.84, 0.87), 2)
        c.text(x - 12, p[1] + 9, mi(f'{t:g}'), 26, GRY, False, 'r')
    for u, t in xticks:
        c.text(x + u * w, y + h + 34, t, 26, GRY, False, 'c')
    c.text(x - 30, y - 26, t1, 28, INK, True)
    c.text(x + w, y + h + 68, xt, 26, GRY, False, 'r')
    return f


# FIGURE B2_part2_topic3_wall_pos.gif, _imp.gif, _force.gif | topic B2.3: one controller each, with the force over time
# FIGURE B2_part2_topic3_wall_imp.gif: the same wall with impedance control
# FIGURE B2_part2_topic3_wall_force.gif: the same wall with force control
for m, title, sub, col, end in (
    ('pos', 'Position control', 'the goal is a point behind the wall', O_, 'grows until the arm stops'),
    ('imp', 'Virtual spring', 'the goal is the same point', V_, 'a small force'),
    ('force', 'Force control', 'the goal is 15 N, no point', T_, 'the wanted force'),
):
    if do('wall_' + m):
        q = J['wall'][m]
        n = len(q['F'])
        ks = [k for k in range(0, n, 4)]

        def frame(j, q=q, m=m, title=title, sub=sub, col=col):
            k = ks[j]
            c = Cv(W, H)
            panel(c, 0, 640, H, title, sub, col)
            panel(c, 652, 588, H, '', '')
            sc = 6.0
            wx = 470
            hx = wx + max(-60, q['x'][k]) * sc
            y = 300
            c.rrect(wx, 150, 110, 300, 4, fill=WALL)
            c.rrect(24, y - 11, max(2, hx - 90 - 24), 22, 4, fill=(0.74, 0.78, 0.82))
            c.rrect(hx - 90, y - 52, 90, 104, 12, fill=col)
            if m != 'force':
                g_ = wx + 10 * sc
                c.line([(g_ - 14, y - 124), (g_ + 14, y - 96)], INK, 6)
                c.line([(g_ - 14, y - 96), (g_ + 14, y - 124)], INK, 6)
                c.text(g_, y - 166, 'goal: 10 mm behind the surface', 27, INK, False, 'r')
                if m == 'imp':
                    spring(c, hx - 45, g_, y + 88, V_)
                    c.line([(g_, y + 70), (g_, y + 106)], V_, 5)
            F = max(q['F'][max(0, k - 3) : k + 1])  # the largest value since the last frame: no peak is lost
            top = max(q['F'][: k + 1])
            if F > 0.5:
                L = 30 + 0.45 * F
                c.arrow(wx + 4, y, wx + 4 + L, y, INK, 9, 26)
            c.text(26, 530, 'force of the hand on the wall', 29, GRY)
            c.text(26, 590, f'{F:.0f} N', 62, col, True)
            if top - F > 2:
                c.text(230, 586, f'at the first touch: {top:.0f} N', 30, INK, True)
            f = axes2(c, 740, 120, 450, 370, 0, 150, (0, 50, 100, 150), 'force on the wall (N)', 'time (s)', ((0, '0'), (0.5, '1.2'), (1, '2.4')))
            if m == 'force':
                a, b = f(0, 15), f(1, 15)
                c.line([a, b], T_, 3, 0.8, [8, 8])
                c.text(b[0], a[1] - 60, 'wanted: 15 N', 27, T_, True, 'r')
            pts = [f(i / (n - 1), v) for i, v in enumerate(q['F'][: k + 1])]
            if len(pts) > 1:
                c.line(pts, col, 6)
            c.circ(*pts[-1], 10, fill=col, stroke=WHITE, w=3)
            return c.arr()

        emit('topic3_wall_' + m, len(ks), frame, 14)

def fe(c, x, y, size, col):
    """the sign F with the index ext"""
    w = c.text(x, y, 'F', size, col, True)
    c.text(x + w + 2, y + size * 0.22, 'ext', size * 0.6, col, True)


# FIGURE B2_part2_topic3_sign.png | topic B2.3: the direction of the force, convention of the course
if do('sign'):
    c = Cv(W, H)
    panel(c, 0, 614, H, 'The hand presses on a wall', 'at rest the ordered force arrives completely')
    panel(c, 626, 614, H, 'A person pushes the hand', 'the spring in the program pushes back')
    y = 300
    c.rrect(420, 160, 110, 280, 4, fill=WALL)
    c.rrect(24, y - 11, 290, 22, 4, fill=(0.74, 0.78, 0.82))
    c.rrect(310, y - 60, 110, 120, 12, fill=INK)
    c.text(365, y + 12, 'hand', 32, WHITE, True, 'c')
    c.arrow(424, y - 26, 580, y - 26, O_, 11, 32)
    c.text(584, y - 60, 'F', 44, O_, True, 'r')
    c.arrow(416, y + 100, 262, y + 100, GRY, 11, 32)
    fe(c, 176, y + 114, 44, GRY)
    c.text(24, 510, 'F', 34, O_, True)
    c.text(24, 556, 'F', 34, GRY, True)
    fe(c, 24, 556, 34, GRY)
    c.text(92, 510, 'force of the hand on the wall', 31, O_, True)
    c.text(92, 556, 'force of the wall on the hand', 31, GRY, True)
    x = 626
    c.rrect(x + 24, y - 11, 190, 22, 4, fill=(0.74, 0.78, 0.82))
    c.rrect(x + 210, y - 60, 110, 120, 12, fill=INK)
    c.text(x + 265, y + 12, 'hand', 32, WHITE, True, 'c')
    # a person: head, body, arm
    px = x + 520
    c.circ(px, 200, 34, fill=A_)
    c.rrect(px - 34, 244, 68, 170, 30, fill=A_)
    c.line([(px - 6, 276), (x + 338, y + 4)], A_, 26)
    c.arrow(x + 322, y - 86, x + 166, y - 86, GRY, 11, 32)
    fe(c, x + 82, y - 72, 44, GRY)
    c.arrow(x + 214, y + 100, x + 370, y + 100, O_, 11, 32)
    c.text(x + 384, y + 114, 'F', 44, O_, True)
    c.text(x + 24, 510, 'Opposite, and always equally large:', 31, INK, True)
    c.text(x + 24, 556, 'F', 34, O_, True)
    c.text(x + 54, 556, '= −', 34, INK, True)
    fe(c, x + 104, 556, 34, GRY)
    still('topic3_sign', c)

# FIGURE B2_part2_topic3_hammer.gif | topic B2.3: the same force loop with a delay of 20 ms on foam and on steel
if do('hammer'):

    def loop(k, G=0.002, tau=0.02, T=0.8, dt=1e-4):
        n = int(round(tau / dt))
        f, x, X, F = [0.0] * (n + 1), -0.0004, [], []
        for i in range(int(T / dt)):
            f.append(max(0.0, k * x))
            x += G * (15 - f[-1 - n]) * dt
            X.append(1000 * x), F.append(f[-1])
        return X[::80], F[::80]

    D = {k: loop(k) for k in (5000, 50000)}
    print('largest force', {k: round(max(v[1]), 1) for k, v in D.items()}, 'x mm', {k: (round(min(v[0]), 2), round(max(v[0]), 2)) for k, v in D.items()})
    n = len(D[5000][0])

    def frame(j):
        c = Cv(W, H)
        for i, (k, t, col, sc) in enumerate(((5000, 'Soft surface', T_, 14), (50000, 'Hard surface', O_, 70))):
            x0 = i * 626
            panel(c, x0, 614, H, t, 'the same program', col)
            X, F = D[k]
            y0 = 306
            z = X[j] * sc
            if k == 5000:
                c.rrect(x0 + 40, y0 + max(0, z), 200, 90 - max(0, z), 4, fill=(0.80, 0.86, 0.74))
                c.rrect(x0 + 24, y0, 70, 90, 4, fill=(0.80, 0.86, 0.74))
                c.rrect(x0 + 186, y0, 70, 90, 4, fill=(0.80, 0.86, 0.74))
            else:
                c.rrect(x0 + 24, y0 + max(0, z) * 0.12, 232, 90, 4, fill=(0.55, 0.60, 0.66))
                z = z if z < 0 else z * 0.12
            c.rrect(x0 + 122, y0 + z - 150, 36, 110, 4, fill=(0.74, 0.78, 0.82))
            c.rrect(x0 + 104, y0 + z - 70, 72, 70, 14, fill=INK)
            c.text(x0 + 300, 170, 'force', 28, GRY)
            c.text(x0 + 300, 236, f'{F[j]:.0f} N', 62, col, True)
            c.text(x0 + 300, 280, 'wanted: 15 N', 28, GRY)
            f = axes2(c, x0 + 78, 462, 500, 84, 0, 40, (0, 20, 40), '', 'time: 0.8 s, shown slowly')
            c.line([f(0, 15), f(1, 15)], INK, 2, 0.8, [6, 8])
            pts = [f(a / (n - 1), v) for a, v in enumerate(F[: j + 1])]
            if len(pts) > 1:
                c.line(pts, col, 5)
        return c.arr()

    emit('topic3_hammer', n, frame, 14)

# FIGURE B2_part2_topic5_wish.png | topic B2.5: record the leader, not only the follower
if do('wish'):
    c = Cv(W, H)
    panel(c, 0, 614, H, 'Leader', 'the person moves it 10 mm too deep', T_)
    panel(c, 626, 614, H, 'Follower', 'the table stops it, the spring pulls on', O_)
    y0, dz = 400, 90
    for x0, col, dy in ((0, T_, dz), (626, O_, 0)):
        c.line([(x0 + 190, y0 + dy - 60), (x0 + 190, 180)], (0.74, 0.78, 0.82), 26)
        c.rrect(x0 + 140, y0 + dy - 84, 100, 84, 14, fill=col)
    c.line([(24, y0), (590, y0)], INK, 3, 0.8, [9, 9])
    c.text(590, y0 - 16, 'height of the table', 28, GRY, False, 'r')
    c.line([(290, y0), (290, y0 + dz)], INK, 4)
    [c.line([(278, y), (302, y)], INK, 4) for y in (y0, y0 + dz)]
    c.text(316, y0 + 58, '10 mm', 40, INK, True)
    c.text(24, 580, 'recorded: the wish', 34, T_, True)
    c.rrect(626 + 14, y0, 586, 74, 4, fill=WALL)
    c.line([(626 + 14, y0 + dz), (626 + 380, y0 + dz)], T_, 3, 0.9, [9, 9])
    c.text(626 + 590, y0 + dz + 12, 'goal of the spring', 28, T_, True, 'r')
    vspring(c, 626 + 300, y0 - 42, y0 + dz, V_)
    c.line([(626 + 240, y0 - 42), (626 + 300, y0 - 42)], V_, 5)
    c.text(626 + 336, y0 - 62, '1,000 N/m × 10 mm', 29, V_, True)
    c.text(626 + 340, y0 - 20, '= 10 N', 40, V_, True)
    c.text(626 + 24, 580, 'recorded: only the contact', 34, O_, True)
    still('topic5_wish', c)

# FIGURE B2_part2_topic7_look.gif | topic B2.7: look once or all the time, with the numbers of the chart (15% per picture)
if do('look'):
    A = 1.05 * rz(math.radians(5))[:2, :2]
    sc = 1000.0
    s0, g0, g1 = np.array([-0.21, -0.10]), np.array([0.13, 0.02]), np.array([0.06, 0.13])
    n = 66
    tgt = lambda k: g0 + (g1 - g0) * ease((k - 26) / 12)
    a, goal, b = s0.copy(), s0 + A @ (g0 - s0), s0.copy()
    La, Lb = [], []
    for k in range(n):
        La.append(s0 + (goal - s0) * ease(k / 34)), Lb.append(b.copy())
        b = b + 0.15 * A @ (tgt(k) - b)
    print('look: missed', round(1000 * np.linalg.norm(tgt(n) - La[-1])), 'mm, with the loop', round(1000 * np.linalg.norm(tgt(n - 1) - Lb[-1]), 1), 'mm, box moved', round(100 * np.linalg.norm(g1 - g0), 1), 'cm')

    def frame(k):
        c = Cv(W, H)
        for i, (t, s1, L, col) in enumerate((('Look once, then move', 'the camera is wrong by 5° and 5%', La, O_), ('Look while you move', 'the same camera, 30 pictures per second', Lb, T_))):
            x0 = i * 626
            panel(c, x0, 614, H, t, s1, col)
            o = (x0 + 300, 372)
            f = lambda p: (o[0] + p[0] * sc, o[1] - p[1] * sc)
            q = f(tgt(k))
            c.rrect(q[0] - 30, q[1] - 30, 60, 60, 8, fill=A_)
            c.circ(*q, 6, fill=WHITE)
            pts = [f(p) for p in L[: k + 1]]
            if len(pts) > 1:
                c.line(pts, col, 4, 0.7, [4, 9])
            h = f(L[k])
            c.circ(h[0], h[1], 26, stroke=col, w=7)
            c.line([(h[0] - 38, h[1]), (h[0] + 38, h[1])], col, 4)
            c.line([(h[0], h[1] - 38), (h[0], h[1] + 38)], col, 4)
            if i == 0 and k < 10:
                c.circ(*f(s0), 46, stroke=V_, w=4, a=1 - k / 10)
            if i == 1 and k % 4 < 2 and k < n - 6:
                c.circ(h[0], h[1], 46, stroke=V_, w=4, a=0.6)
            e = 1000 * np.linalg.norm(tgt(k) - L[k])
            c.text(x0 + 580, H - 32, f'{e:.0f} mm', 46, col, True, 'r')
            t = 'the box is moved' if 26 <= k < 40 else ('beside the box' if i == 0 and k >= 50 else 'on the box' if i == 1 and k >= 56 else '')
            c.text(x0 + 30, H - 34, t, 32, INK if 26 <= k < 40 else col, True)
        return c.arr()

    emit('topic7_look', n, frame, 12)


def scene(c, cam, R, t, cl, trail=None, hw=0.62, z=0.13):
    poly(c, [cam(p) for p in ((-0.16, -0.16, 0), (0.16, -0.16, 0), (0.16, 0.16, 0), (-0.16, 0.16, 0))], (0.80, 0.84, 0.87))
    [c.circ(*cam(p), 9, fill=cl[i]) for i, p in enumerate(PT)]
    q = [t + R @ (np.array([a * hw, b * hw, 1.0]) * z) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    [c.line([cam(t), cam(p)], cl[i], 2, 0.55, [3, 7]) for i, p in enumerate(PT)]
    if trail is not None and len(trail) > 1:
        c.line([cam(x) for x in trail], INK, 4, 0.6)
    c.line([cam(x) for x in q], INK, 4, 1, None, True, (0.86, 0.90, 0.93))
    [c.line([cam(t), cam(x)], INK, 4) for x in q]
    c.circ(*cam(t), 12, fill=INK)


# FIGURE B2_part2_topic7_retreat.gif | topic B2.7: the camera is only turned by 150 degrees and flies away first
if do('retreat'):
    R = RG @ Rot.from_euler('z', 150, degrees=True).as_matrix()
    dt = 0.005
    S, TT, _, err, tend = ibvs(R, [0, 0, 0.5], T=9, dt=dt)
    # the turn is recovered from the picture: angle of the first point pair
    ang = np.unwrap([math.atan2(*(s[1] - s[0])[::-1]) for s in S])
    sg, _ = proj(RG, np.array([0, 0, 0.5]))
    ag = math.atan2(*(sg[1] - sg[0])[::-1])
    print('retreat: highest', round(100 * TT[:, 2].max(), 1), 'cm; turn at start', round(math.degrees(ang[0] - ag)), 'at end', round(math.degrees(ang[-1] - ag), 1))
    ks = [int(k) for k in np.r_[np.arange(0, 700, 18), np.arange(700, len(S), 45), len(S) - 1]]
    cam = Cam([0, 0, 1.0], 6.0, 215, -8, 27, 640, H)
    cl = [O_, A_, T_, V_]

    def frame(j):
        k = ks[j]
        c = Cv(W, H)
        panel(c, 0, 640, H, 'The camera on the hand', 'at the start it is only turned, by 150°')
        panel(c, 652, 588, H, 'What it sees', 'crosses: where the points should be')
        turn = ang[k] - ag
        scene(c, cam, RG @ Rot.from_euler('z', turn).as_matrix(), TT[k], cl, TT[: k + 1], z=0.26)
        c.text(610, 560, 'distance', 28, GRY, False, 'r')
        c.text(610, 604, f'{100 * TT[k][2]:.0f} cm', 46, INK, True, 'r')
        I, sc = (946, 356), 560
        c.rrect(I[0] - 240, I[1] - 236, 480, 472, 6, fill=WHITE, stroke=(0.75, 0.79, 0.83), lw=2)
        G = lambda s: (I[0] + s[0] * sc, I[1] + s[1] * sc)
        for i in range(4):
            a = G(sg[i])
            c.line([(a[0] - 14, a[1]), (a[0] + 14, a[1])], cl[i], 4)
            c.line([(a[0], a[1] - 14), (a[0], a[1] + 14)], cl[i], 4)
            L = [G(x) for x in S[: k + 1 : 5, i]]
            c.line(L, cl[i], 3, 0.6) if len(L) > 1 else None
            c.circ(*G(S[k, i]), 12, fill=cl[i], stroke=WHITE, w=3)
        return c.arr()

    if not PV:  # the still picture shows the farthest point
        far = min(range(len(ks)), key=lambda j: -TT[ks[j]][2])
        still('topic7_retreat_far', frame(far))
    emit('topic7_retreat', len(ks), frame, 12)

# FIGURE B2_part2_topic7_handover.gif | topic B2.7: the camera leads, then the force leads
if do('handover'):
    # calculated: the camera loop closes the error sideways and moves down; below 30 mm the hand goes down with 20 mm/s; at contact 5 N
    dt, x, z, T = 0.05, 120.0, 220.0, []
    F, phase, hold = 0.0, 0, 0
    while hold < 30:
        if phase == 0:
            x += -1.6 * x * dt
            z += max(-1.2 * (z - 28), -140) * dt
            if z < 31 and abs(x) < 1.5:
                phase = 1
        elif phase == 1:
            z -= 20 * dt
            if z <= 0:
                z, phase = 0.0, 2
        else:
            F += (5 - F) * 0.25
            hold += 1
        T.append((x, z, F, phase))
    print('handover', len(T), 'steps, camera until z =', round([q for q in T if q[3] == 0][-1][1]), 'mm')
    N_ = ('The camera leads', 'The hand hides the goal', 'The force leads')
    S1 = ('fast, far away, no contact', 'slowly, 2 cm per second', 'press until 5 N are felt')
    C_ = (T_, GRY, O_)

    def frame(j):
        x, z, F, ph = T[j]
        c = Cv(W, H)
        panel(c, 0, 760, H, N_[ph], S1[ph], C_[ph])
        panel(c, 772, 468, H, '', '')
        y0, cx = 520, 380
        px, py = cx + x * 1.9, y0 - 34 - z * 1.2
        c.rrect(30, y0, 700, 60, 6, fill=WALL)
        c.rrect(cx - 34, y0 - 12, 68, 14, 4, fill=A_)  # a button
        c.text(cx + 60, y0 + 40, 'button', 28, WHITE, True)
        if ph == 0:
            poly(c, [(px + 76, py - 50), (cx - 60, y0 - 8), (cx + 60, y0 - 8)], T_, 0.16)
        c.line([(px, py - 74), (px, 122)], (0.74, 0.78, 0.82), 26) if py > 180 else None
        c.rrect(px - 46, py - 84, 92, 62, 12, fill=INK)
        c.rrect(px - 12, py - 26, 24, 48, 8, fill=(0.45, 0.50, 0.55))
        c.rrect(px + 50, py - 74, 40, 34, 7, fill=T_ if ph == 0 else (0.75, 0.79, 0.83))
        if F > 0.3:
            c.arrow(px, y0 + 4, px, y0 + 4 + 12 * F, O_, 9, 24)
        c.text(800, 70, 'distance to the button', 29, GRY)
        c.text(800, 130, f'{z:.0f} mm', 54, INK, True)
        c.text(800, 230, 'error sideways, from the camera', 29, GRY)
        c.text(800, 290, f'{abs(x):.0f} mm' if ph == 0 else 'not visible', 54 if ph == 0 else 40, T_ if ph == 0 else GRY, True)
        c.text(800, 390, 'force on the button', 29, GRY)
        c.text(800, 450, f'{F:.0f} N', 54, O_ if ph == 2 else GRY, True)
        c.rrect(800, 480, 400, 22, 8, fill=BAR)
        c.rrect(800, 480, max(3, 80 * F), 22, 8, fill=O_)
        return c.arr()

    ks = list(range(0, len(T), 1))
    emit('topic7_handover', len(ks), frame, 14)

# FIGURE B2_part2_topic8_internal.png | topic B2.8: unequal pushes move the box, equal ones only squeeze it (1.5 kg, friction 0.5)
if do('internal'):
    c = Cv(W, 520)
    for i, (t, s1, l, r_, tx) in enumerate((
        ('The left hand pushes more', 'the box moves, and it is squeezed', '21.5 N', '18.5 N', '21.5 N − 18.5 N = 3 N to the right'),
        ('Both push equally', 'the box is squeezed and stays', '20 N', '20 N', '20 N − 20 N = 0'),
    )):
        x0 = i * 626
        panel(c, x0, 614, 520, t, s1, (T_, O_)[i])
        y = 235
        c.rrect(x0 + 212, y - 80, 190, 160, 8, fill=A_)
        for sx, n in ((-1, l), (1, r_)):
            hx = x0 + 307 + sx * 95
            c.rrect(hx - 34 if sx < 0 else hx, y - 55, 34, 110, 8, fill=INK)
            x1 = hx + sx * 64
            c.arrow(x1 + sx * 84, y, x1 - sx * 22, y, O_, 11, 32)
            c.text(x1 + sx * 38, y - 34, n, 32, O_, True, 'c')
            c.arrow(hx - sx * 26, y + 62, hx - sx * 26, y - 30, O_, 7, 22)  # friction: carries half of the weight
        c.text(x0 + 307, y - 44, 'friction', 27, INK, True, 'c')
        c.text(x0 + 307, y - 14, '7.4 N each', 25, INK, False, 'c')
        c.arrow(x0 + 307, y + 14, x0 + 307, y + 128, GRY, 9, 26)
        c.text(x0 + 330, y + 122, 'weight 14.7 N', 27, GRY, True)
        c.text(x0 + 307, 476, tx, 32, INK, True, 'c')
    still('topic8_internal', c)

# FIGURE B2_part2_topic8_attempts.png | topic B2.8: what 7 of 10 tells
if do('attempts'):
    c = Cv(W, 560)
    panel(c, 0, W, 560, 'Measured: 70% success', 'the bar shows which true rates still fit to the measurement (95% interval)')
    x0, w = 330, 800
    f = lambda p: x0 + w * p / 100
    for p in (0, 25, 50, 75, 100):
        c.line([(f(p), 140), (f(p), 470)], (0.80, 0.84, 0.87), 2)
        c.text(f(p), 508, f'{p}%', 28, GRY, False, 'c')
    for i, (k, n, col) in enumerate(((7, 10, O_), (70, 100, A_), (700, 1000, T_))):
        lo, hi = J['rate'][f'{k}/{n}']['wilson']
        y = 190 + i * 105
        c.text(300, y + 12, f'{k} of {n:,}', 36, INK, True, 'r')
        c.rrect(f(lo), y - 22, f(hi) - f(lo), 44, 10, fill=col, a=0.45)
        c.circ(f(70), y, 13, fill=INK)
        c.text(f(lo) - 12, y + 11, f'{lo:.0f}%', 30, INK, False, 'r')
        c.text(f(hi) + 12, y + 11, f'{hi:.0f}%', 30, INK)
    still('topic8_attempts', c)
