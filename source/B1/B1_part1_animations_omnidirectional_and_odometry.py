import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from B1_part1_drawing_robots_from_above import *
from B1_part1_odometry_simulation import cloud, square

do = do_(sys.argv[1:] if __name__ == "__main__" else ["none"])


def omni(c, o, a, ph, k=1.0, R=64):
    with At(c, o, a, k):
        c.circ(0, 0, R, fill=SENSE)
        for i in range(3):
            t = math.radians(90 + 120 * i) + 0
            tread(c, (R + 4) * c_(t), (R + 4) * s_(t), t + pi / 2, 52, 20, ph[i], 'omni')
        c.circ(R * 0.55, 0, 8, fill=AMB)


# FIGURE B1_part1_slide08_topic1_omni.gif
#        B1, part 1, slide 8 "Omni wheels: sideways is allowed" | topic B1.1 Wheeled bases
#        only this one: python3 B1/B1_part1_animations_omnidirectional_and_odometry.py omni
if do('omni'):
    W, H = 1240, 640
    N = 120
    sc = 230.0
    fr = []
    tr = []
    ph = np.zeros(3)
    hist = []
    d = 0.3
    th = [math.radians(90 + 120 * i) for i in range(3)]
    p = np.array([-0.55, -0.55])
    for k in range(N):
        s = k * 4 // N
        v = [(1, 0), (0, 1), (-1, 0), (0, -1)][s]
        w = 0.0
        vv = 1.1 / (N / 4)
        w_ = [-s_(t) * v[0] + c_(t) * v[1] for t in th]
        ph += np.array(w_) * vv * sc
        p = p + np.array(v) * vv
        tr.append(tuple(p))
        hist.append(w_)
        c = Cv(W, H)
        c.rrect(1, 1, 560, H - 2, 18, fill=LT)
        clipbox(c, 3, 3, 556, 634)
        grid(c, 3, 3, 556, 634, 60)
        X = lambda q: (280 + q[0] * sc, 330 - q[1] * sc)
        c.line([X(q) for q in tr], ACT, 7) if len(tr) > 1 else None
        omni(c, X(p), 0, ph)
        c.c.restore()
        c.text(24, 48, 'A square without turning', 34, INK, True)
        panel(c, 580, 660, H, 'Speeds of the three wheels', 'compared with the speed of the robot')
        for i, (col, nm) in enumerate(((ACT, 'front left'), (SENSE, 'rear'), (THINK, 'front right'))):
            pass
        for i, (col, nm) in enumerate(((ACT, 'wheel 1, left'), (SENSE, 'wheel 2, rear right'), (THINK, 'wheel 3, front right'))):
            y0 = 200 + i * 140
            c.line([(604, y0), (1216, y0)], LINE, 3)
            c.text(604, y0 - 62, nm, 28, col, True)
            pts = [(604 + 612 * j / N, y0 - 48 * h[i]) for j, h in enumerate(hist)]
            c.line(pts, col, 6) if len(pts) > 1 else None
            c.text(1216, y0 - 62, mi(f'{w_[i]:+.2f}'.replace('+0.00', '0.00').replace('-0.00', '0.00')), 30, INK, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part1_slide08_topic1_omni.gif', 18, 64, dither='none', hold_last=16)

# FIGURE B1_part1_slide09_topic1_mec.gif
#        B1, part 1, slide 9 "Mecanum: rollers at 45 degrees" | topic B1.1 Wheeled bases
#        only this one: python3 B1/B1_part1_animations_omnidirectional_and_odometry.py mec
if do('mec'):
    W, H = 1240, 640
    fr = []
    n = 34
    mv = [('forwards', (1, 0, 0)), ('to the left', (0, 1, 0)), ('diagonal', (1, 1, 0)), ('turning left', (0, 0, 1))]
    lx, ly = 0.2, 0.19
    sc = 150.0
    PL = [('FL', lx, ly, -1), ('FR', lx, -ly, 1), ('RL', -lx, ly, 1), ('RR', -lx, -ly, -1)]
    for t, (vx, vy, w) in mv:
        x = y = 0.0
        a = pi / 2
        ph = np.zeros(4)
        K = lx + ly
        sp = np.array([vx - vy - K * w / K, vx + vy + K * w / K, vx + vy - K * w / K, vx - vy + K * w / K])
        for k in range(n):
            dt = 0.021
            x += (vx * c_(a) - vy * s_(a)) * dt
            y += (vx * s_(a) + vy * c_(a)) * dt
            a += w * dt * 1.1
            ph += sp * dt * sc * 2
            c = Cv(W, H)
            c.rrect(1, 1, 700, H - 2, 18, fill=LT)
            clipbox(c, 3, 3, 696, 634)
            grid(c, 3, 3, 696, 634, 60)
            o = (390 - 120 * vy * 0 + 0, 400 - 0)
            o = (350 + 90 * vy, 430 - 60 * vx)
            q = (o[0] + x * sc, o[1] - y * sc)
            with At(c, q, a):
                c.rrect(-86, -64, 172, 128, 16, fill=SENSE)
                c.circ(66, 0, 9, fill=AMB)
                for i, (nm, wx, wy, dr) in enumerate(PL):
                    X_, Y_ = wx * 380, wy * 430
                    tread(c, X_, Y_, 0, 84, 34, ph[i], 'mec', dirn=dr)
                    if abs(sp[i]) > 0.01:
                        g_ = math.copysign(1, sp[i])
                        fx, fy = g_ * 0.7071, -dr * 0 + g_ * (-0.7071 if dr == -1 else 0.7071)
                        c.arrow(X_, -Y_, X_ + fx * 78, -(Y_ + fy * 78), ACT, 9, 24)
            c.c.restore()
            c.text(24, 48, t, 36, INK, True)
            c.text(24, 86, 'orange: the push of each wheel on the robot', 29, GRY)
            panel(c, 720, 520, H, 'Wheel speeds')
            for i, (nm, _, _, _) in enumerate(PL):
                xx = [820, 1080][i % 2]
                yy = [270, 520][i // 2]
                c.line([(xx - 60, yy), (xx + 60, yy)], GRY, 3)
                h = sp[i] * 42
                c.rrect(xx - 32, yy - max(h, 0), 64, abs(h), 6, fill=ACT if h > 0 else THINK) if abs(h) > 1 else None
                c.text(xx + 74, yy + 10, mi(f'{sp[i]:+.0f}').replace('+0', '0'), 40, INK, True)
                (
                    c.text(
                        xx,
                        yy + (128 if yy > 400 else 128) - 18,
                        {'FL': 'front left', 'FR': 'front right', 'RL': 'rear left', 'RR': 'rear right'}[nm],
                        28,
                        GRY,
                        False,
                        'c',
                    )
                    if 0
                    else c.text(
                        xx,
                        yy - 152 if 0 else yy - 110,
                        {'FL': 'front left', 'FR': 'front right', 'RL': 'rear left', 'RR': 'rear right'}[nm],
                        28,
                        GRY,
                        False,
                        'c',
                    )
                )
            fr.append(c.arr())
        fr += [fr[-1]] * 7
    j = 2 * (n + 7) - 1
    fr = fr[j - 6 :] + fr[: j - 6]
    write_gif(fr, GIF + 'B1_part1_slide09_topic1_mec.gif', 18, 64, dither='none')

# FIGURE B1_part1_slide15_topic2_euler.png
#        B1, part 1, slide 15 "The first error is our own" | topic B1.2 Odometry
#        only this one: python3 B1/B1_part1_animations_omnidirectional_and_odometry.py euler
if do('euler'):
    W, H = 1240, 560
    c = Cv(W, H)
    v, w = 0.5, 0.8
    T = 2 * pi / w
    R = v / w
    sc = 290.0
    for q, (hz, t) in enumerate(((2, '2 updates per second'), (10, '10 updates per second'))):
        x0 = q * 630
        c.rrect(x0 + 1, 1, 608, 558, 18, fill=LT)
        o = (x0 + 230, 470)
        X = lambda p: (o[0] + p[0] * sc, o[1] - p[1] * sc)
        c.circ(*X((0, R)), R * sc, stroke=SENSE, w=6)
        dt = 1 / hz
        x = y = a = 0.0
        pts = [(0, 0)]
        n = int(round(T / dt))
        for i in range(n):
            x += v * c_(a) * dt
            y += v * s_(a) * dt
            a += w * dt
            pts.append((x, y))
        xm = ym = am = 0.0
        for i in range(n):
            xm += v * c_(am + w * dt / 2) * dt
            ym += v * s_(am + w * dt / 2) * dt
            am += w * dt
        exact = (R * s_(n * dt * w), R * (1 - c_(n * dt * w)))
        e = 100 * math.hypot(x - exact[0], y - exact[1])
        em = 100 * math.hypot(xm - exact[0], ym - exact[1])
        mx = max(100 * abs(math.hypot(px, py - R) - R) for px, py in pts)
        print(hz, 'Hz euler end err cm', e, 'largest off circle', mx, 'midpoint', em)
        c.line([X(p) for p in pts], ACT, 5)
        [c.circ(*X(p), 8 if hz < 5 else 5, fill=ACT) for p in pts]
        c.text(x0 + 24, 46, t, 33, INK, True)
        c.text(x0 + 584, 528, f'up to {mx:.0f} cm off the circle' if mx > 5 else f'up to {mx:.1f} cm off the circle', 31, ACT, True, 'r')
    a = c.arr()
    cv2.imwrite(AS + 'B1_part1_slide15_topic2_euler.png', a[..., ::-1])


# FIGURE B1_part1_slide16_topic2_umb.gif
#        B1, part 1, slide 16 "Errors that are always the same" | topic B1.2 Odometry | book: Figure 10.5 (page 149)
#        only this one: python3 B1/B1_part1_animations_omnidirectional_and_odometry.py umb
if do('umb'):
    W, H = 1240, 640
    S = [('Right wheel 1% larger', dict(eR=1.01)), ('Wheels 3% farther apart', dict(eb=1.03))]
    tr = [[square(d, **kw) for d in (1, -1)] for _, kw in S]
    n = len(tr[0][0])
    fr = []
    sc = 104.0
    for i, (t, _) in enumerate(S):
        print(t, [(round(100 * np.hypot(*q[-1, :2]), 0), q[-1, :2].round(2)) for q in tr[i]])
    for f in list(range(1, n, 10)) + [n - 1]:
        c = Cv(W, H)
        for i, (t, _) in enumerate(S):
            x0 = i * 630
            panel(c, x0, 610, H, t, 'the program believes: two perfect squares')
            clipbox(c, x0 + 3, 100, 604, 536)
            o = (x0 + 290, 350)
            X = lambda p: (o[0] + p[0] * sc, o[1] - p[1] * sc)
            [c.line([X((0, 0)), X((2, 0)), X((2, d * 2)), X((0, d * 2)), X((0, 0))], LINE, 4) for d in (1, -1)]
            for q, col in zip(tr[i], (ACT, THINK)):
                c.line([X(p) for p in q[: f + 1 : 2, :2]], col, 6) if f > 4 else None
                diffbot(c, X(q[f, :2]), q[f, 2], 0, 0, 0.5, body=col)
            c.circ(*X((0, 0)), 9, fill=INK)
            c.c.restore()
            c.text(x0 + 24, 614, 'to the left', 28, ACT, True)
            c.text(x0 + 590, 614, 'to the right', 28, THINK, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part1_slide16_topic2_umb.gif', 18, 48, dither='none', hold_last=40)


# FIGURE B1_part1_slide17_topic2_cloud.gif
#        B1, part 1, slide 17 "Errors that are never the same" | topic B1.2 Odometry | book: Figure 10.6 (page 150)
#        only this one: python3 B1/B1_part1_animations_omnidirectional_and_odometry.py cloud
if do('cloud'):
    Q = cloud(400, 8.0)
    W, H = 1240, 560
    sc = 138.0
    fr = []
    e = Q[-1]
    print('cloud after 8 m: along std cm', 100 * e[:, 0].std(), 'side std cm', 100 * e[:, 1].std(), 'heading std deg', np.degrees(e[:, 2].std()))
    for i in list(range(0, 161, 2)):
        c = Cv(W, H)
        c.rrect(1, 1, 1238, 558, 18, fill=LT)
        clipbox(c, 3, 3, 1234, 554)
        X = lambda p: (60 + p[0] * sc, 300 - p[1] * sc)
        grid(c, 3, 3, 1234, 554, 138, 60 - 3, 300 - 3)
        c.line([X((0, 0)), X((i * 0.05, 0))], INK, 3, 0.5, [4, 10])
        for p in Q[i]:
            c.circ(*X(p), 4, fill=ACT, a=0.55)
        for d_ in (40, 80, 120):
            if i > d_:
                [c.circ(*X(p), 3, fill=THINK, a=0.35) for p in Q[d_][:160]]
        diffbot(c, X((i * 0.05, 0)), 0, 0, 0, 0.55)
        c.c.restore()
        c.text(24, 48, '400 robots get the same command: straight on', 34, INK, True)
        c.text(24, 532, f'after {i*.05:.1f} m', 34, INK, True)
        c.text(1085, 532, f'spread to the side: ±{100*Q[i,:,1].std():.0f} cm, along the way: ±{100*Q[i,:,0].std():.1f} cm', 30, ACT, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part1_slide17_topic2_cloud.gif', 16, 64, dither='none', hold_last=30)
