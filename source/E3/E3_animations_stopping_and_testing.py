import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import json

do = do_(sys.argv[1:] if __name__ == "__main__" else ["-"])
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
V_ = (0.60, 0.55, 0.92)
Y_ = (0.95, 0.72, 0.25)
GN = (0.40, 0.76, 0.50)
GR = (0.55, 0.63, 0.70)
SC = 1


def cart(c, x, y, s=1, col=SENSE):
    """top view, front at x"""
    for a in (-1, 1):
        for b in (-48, -12):
            c.rrect(x + b * s - 9 * s, y + a * 22 * s - 4 * s, 18 * s, 8 * s, 3 * s, fill=INK)
    c.rrect(x - 60 * s, y - 20 * s, 60 * s, 40 * s, 7 * s, fill=col)
    c.rrect(x - 50 * s, y - 13 * s, 34 * s, 26 * s, 4 * s, fill=(0.80, 0.62, 0.40))
    c.rrect(x - 7 * s, y - 9 * s, 6 * s, 18 * s, 2 * s, fill=AMB)


def pers(c, x, y, r=17, col=AMB, a=1):
    c.circ(x, y, r, fill=col, a=a)
    c.circ(x, y, r * 0.55, fill=INK, a=a)


# FIGURE E3_slide08_topic1_stop.gif
#        E3, slide 8 "Three times faster, six times farther" | topic E3.1 Risk and standards | book: Figure 37.2 (page 563)
#        only this one: python3 E3/E3_animations_stopping_and_testing.py stop
if do('stop'):
    W, H = 1240, 760
    V = [0.5, 1, 1.5]
    T, A = 0.25, 1.0
    X0 = 330
    M = 500
    N = 74
    fr = []
    for k in range(N):
        t = k * 0.03
        c = Cv(W, H, DK if 0 else WHITE)
        panel(c, 0, W, H, 'Something appears at the dashed line of time zero', 'The cart notices it 0.25 s later and brakes with 1 m/s²')
        for i in range(4):
            x = X0 + i * 0.5 * M
            c.line([(x, 120), (x, H - 62)], LINE, 2)
            c.text(x, H - 24, f'{i*.5:.1f} m', 30, GRY, al='c')
        c.line([(X0, 120), (X0, H - 62)], INK, 4, dash=[12, 10])
        for i, v in enumerate(V):
            y = 205 + i * 180
            xr = v * min(t, T)
            tb = min(max(0, t - T), v / A)
            xb = v * tb - A * tb * tb / 2
            q = max(0, v - A * max(0, t - T))
            c.text(40, y + 10, f'{v:.1f} m/s', 38, INK, True)
            c.rrect(X0, y + 34, max(2, xr * M), 30, 3, fill=THINK)
            c.rrect(X0 + xr * M, y + 34, max(1, xb * M), 30, 3, fill=ACT) if xb > 0 else 0
            cart(c, X0 + (xr + xb) * M, y, 1.25)
            c.text(X0 + (xr + xb) * M + 18, y + 8, f'{q:.1f} m/s' if q > 0 else f'{xr+xb:.2f} m', 34, INK if q > 0 else ACT, True)
        c.rrect(700, 150, 26, 26, 4, fill=THINK)
        c.text(738, 174, 'reaction', 30, THINK, True)
        c.rrect(870, 150, 26, 26, 4, fill=ACT)
        c.text(908, 174, 'braking', 30, ACT, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E3_slide08_topic1_stop.gif', 18, 64, dither='none', hold_last=22)

# FIGURE E3_slide09_topic1_walk.gif
#        E3, slide 9 "And the person does not stand still" | topic E3.1 Risk and standards
#        only this one: python3 E3/E3_animations_stopping_and_testing.py walk
if do('walk'):
    W, H = 1240, 760
    M = 205
    X0 = 95
    T, A, K = 0.25, 1.0, 1.6
    N = 118
    fr = []
    XP = 5.2

    def run(g0):
        x, v, p = 0, 1.5, None
        L = []
        hit = 0
        dt = 0.04
        tb = None
        pp = XP
        for k in range(N):
            for _ in range(4):
                h = dt / 4
                g = pp - x
                if tb is None and g <= g0:
                    tb = k * dt
                if tb is not None and k * dt - tb >= T:
                    v = max(0, v - A * h)
                if g > 0.02:
                    pp -= K * h
                    x += v * h
                elif not hit:
                    hit = v if v > 0.03 else -1
                if hit:
                    v = 0 if hit < 0 else max(0, v - 3 * h) if 0 else 0
            L.append((x, pp, v, hit, tb))
        return L

    R = [run(1.65), run(4.45)]
    print('contact speed', [r[-1][3] for r in R], 'x', [r[-1][0] for r in R])
    for k in range(N):
        c = Cv(W, H)
        for i, (r, g0, t1, t2) in enumerate(
            zip(
                R,
                (1.65, 4.45),
                ('Rule 1: as if people stand still', 'Rule 2: the walking is counted'),
                ('It brakes at 1.65 m. Without the walking this would be enough.', 'It brakes at 4.45 m: room for both, the cart and the person.'),
            )
        ):
            y = i * 385
            c.rrect(1, y + 1, W - 2, 368, 18, fill=LT)
            c.text(26, y + 48, t1, 35, (ACT, SENSE)[i], True)
            c.text(26, y + 86, t2, 29, GRY)
            yy = y + 225
            x, pp, v, hit, tb = r[k]
            c.line([(30, yy + 62), (W - 30, yy + 62)], LINE, 3)
            if tb is not None or 1:
                c.rrect(X0 + x * M, yy - 46, g0 * M, 92, 10, fill=(AMB if tb is None else ACT), a=0.22)
            cart(c, X0 + x * M, yy, 1.5)
            pers(c, X0 + pp * M + 26, yy, 24)
            c.arrow(X0 + pp * M + 110, yy, X0 + pp * M + 62, yy, AMB, 6, 18) if pp - x > 0.05 else 0
            if hit > 0:
                c.text(X0 + x * M, yy + 122, f'contact, the cart still drives {hit:.1f} m/s', 36, ACT, True, 'c')
            elif hit < 0:
                c.text(X0 + x * M + 60, yy + 122, 'the cart stands before they meet', 36, GRN, True, 'c')
            else:
                c.text(X0 + x * M - 40, yy + 122, f'{v:.1f} m/s', 34, INK, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E3_slide09_topic1_walk.gif', 22, 64, dither='none', hold_last=30)

# FIGURE E3_slide17_topic2_scen.gif
#        E3, slide 17 "A scenario is a situation with knobs" | topic E3.2 Testing | book: Figure 37.3 (page 566)
#        only this one: python3 E3/E3_animations_stopping_and_testing.py scen
if do('scen'):
    from E3_scenario_test import sim

    W, H = 1240, 700
    n = 50
    D, Wk = np.meshgrid(np.linspace(0.4, 5, n), np.linspace(0.3, 2.8, n))
    S = [sim(D, Wk, v)[0] for v in (0, 1, 2)]
    P = 352
    X = [70 + i * 398 for i in range(3)]
    Y0 = 190
    rng = np.random.default_rng(4)
    o = rng.permutation(n * n)
    fr = []
    NF = 56

    def img(h, m):
        a = np.full((n, n, 3), 245, np.uint8)
        g = np.array([0.78, 0.90, 0.82])
        for j in range(n):
            for i in range(n):
                if m[j, i]:
                    z = h[j, i] / 1.5
                    a[n - 1 - j, i] = 255 * (g if h[j, i] == 0 else np.array([0.99, 0.80, 0.62]) * (1 - z) + np.array([0.80, 0.20, 0.10]) * z)
        return cv2.resize(a, (P, P), interpolation=0)

    for k in range(NF):
        m = np.zeros(n * n, bool)
        q = int(n * n * min(1, ((k + 1) / (NF - 6)) ** 1.6))
        m[o[:q]] = 1
        m = m.reshape(n, n)
        c = Cv(W, H)
        panel(
            c,
            0,
            W,
            H,
            '2,500 crossings for each of three programs',
            'Each square is one crossing. Green: no contact. Red: contact, darker is faster.',
        )
        a = c.arr()
        for x, h in zip(X, S):
            a[Y0 : Y0 + P, x : x + P] = img(h, m)
        c = from_arr(a)
        for x, h, t in zip(X, S, ('No protection', 'Braking rule', 'Rule + slow at doors')):
            c.rrect(x, Y0, P, P, 2, stroke=GRY, lw=2)
            c.text(x, Y0 - 24, t, 33, INK, True)
            f = 100 * (h[m] > 0).mean()
            c.text(x + P, Y0 + P + 88, f'{f:.0f}%' if f > 10 else f'{f:.1f}%', 46, ACT, True, 'r')
            c.text(x, Y0 + P + 84, 'contacts', 32, GRY)
            c.text(x, Y0 + P + 34, '0.4 m', 30, GRY)
            c.text(x + P, Y0 + P + 34, '5 m', 30, GRY, al='r')
            c.text(x + P / 2, Y0 + P + 34, 'way to the door', 30, GRY, al='c')
        k_ = c.c
        k_.save()
        k_.translate(44, Y0 + P / 2 + 140)
        k_.rotate(-pi / 2)
        c.text(0, 0, 'walking speed 0.3 to 2.8 m/s', 30, GRY)
        k_.restore()
        fr.append(c.arr())
    print([100 * (h > 0).mean() for h in S])
    write_gif(fr, GIF + 'E3_slide17_topic2_scen.gif', 14, 128, dither='none', hold_last=24)

# FIGURE E3_slide20_topic2_tempe.gif
#        E3, slide 20 "Seen, but never understood" | topic E3.2 Testing | book: Figure 37.4 (page 567)
#        only this one: python3 E3/E3_animations_stopping_and_testing.py tempe
if do('tempe'):
    J = json.load(open((ROOT + '/E3/E3_chart_data.json')))['tempe']
    tt = np.array(J['t'])
    dd = np.array(J['d'])
    nd = np.array(J['need'])
    EV = [
        (5.6, 'vehicle', 'radar'),
        (5.2, 'other', 'laser: "does not move"'),
        (4.2, 'vehicle', '"does not move"'),
        (3.9, 'vehicle', 'moves, next lane'),
        (3.8, 'vehicle / other', 'changes several times'),
        (2.6, 'bicycle', '"does not move"'),
        (2.5, 'bicycle', 'moves, next lane'),
        (1.5, 'other', 'partly in the way'),
        (1.2, 'bicycle', 'in the way: emergency'),
        (0.2, 'bicycle', 'warning sound, slowdown planned'),  # NTSB, table 1, note e: not clear whether the slowdown began
    ]
    W, H = 1240, 820
    fr = []
    F = [5.6 - 0.06 * i for i in range(94)]
    XC = lambda t: 120 + (5.6 - t) / 5.6 * 1050
    YC = lambda d: 772 - d / 115 * 250
    for k, t in enumerate(F):
        t = max(0, t)
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        d = np.interp(t, tt, dd)
        e = [q for q in EV if q[0] >= t - 1e-9]
        # road
        y = 175
        c.rrect(30, y - 60, W - 60, 120, 6, fill=(0.36, 0.42, 0.47))
        [c.line([(60 + j * 92, y), (110 + j * 92, y)], WHITE, 5) for j in range(13)]
        X = lambda m: 1120 - m / 110 * 960
        xs = X(max(0, d))
        c.rrect(xs - 92, y + 8, 92, 44, 12, fill=SENSE)
        c.rrect(xs - 38, y + 14, 16, 32, 4, fill=(0.75, 0.90, 0.92))
        c.line([(1120, y - 60), (1120, y + 60)], AMB, 6, dash=[10, 9])
        c.text(30, 62, f'{max(0,t):.1f} s before', 46, INK, True)
        c.text(330, 62, f'{d:.0f} m to go', 46, SENSE, True)
        c.text(620, 62, f'{np.interp(t,[0,.2,1.2,1.5,2.5,5.2,5.6],[39,40.5,43.2,43.8,44.6,44.6,44.3])*1.609:.0f} km/h', 46, GRY, True)
        n_, s_1 = (e[-1][1], e[-1][2]) if e else ('nothing yet', '')
        c.rrect(30, 268, W - 60, 92, 12, fill=WHITE, stroke=THINK, lw=4)
        c.text(54, 326, 'Class in the software:', 34, GRY)
        c.text(385, 327, n_, 42, THINK, True)
        c.text(690, 326, s_1, 34, INK)
        # dots of changes
        for q in EV:
            x = XC(q[0])
            on = q[0] >= t - 1e-9
            c.circ(x, 412, 13, fill=THINK if on else LINE)
        c.line([(XC(5.6), 412), (XC(0), 412)], LINE, 3)
        c.text(120, 466, 'Each dot: a new class or a new prediction. A new class: the old positions are not used.', 30, GRY)
        c.line([(120, 772), (1170, 772)], GRY, 3)
        I = tt >= t - 1e-9
        c.line([(XC(a), YC(b)) for a, b in zip(tt, nd)], ACT, 5)
        if I.sum() > 1:
            c.line([(XC(a), YC(b)) for a, b in zip(tt[I], dd[I])], SENSE, 7)
            c.circ(XC(t), YC(d), 11, fill=SENSE)
        c.text(700, 530, 'way that is left', 32, SENSE, True)
        c.text(130, YC(38) - 14, 'way needed to stop (our estimate)', 32, ACT, True)
        [c.text(XC(q), 808, f'{q} s', 30, GRY, al='c') for q in (5, 4, 3, 2, 1)]
        c.line([(XC(2.0), 772), (XC(2.0), 560)], INK, 3, dash=[8, 8]) if t <= 2.0 else 0
        c.text(XC(2.0) + 12, 590, 'our estimate: too late to stop', 30, INK, True) if t <= 2.0 else 0
        fr.append(c.arr())
    write_gif(fr, GIF + 'E3_slide20_topic2_tempe.gif', 10, 64, dither='none', hold_last=30)

# FIGURE E3_slide21_topic2_cheese.gif
#        E3, slide 21 "Many walls, and each one has holes" | topic E3.2 Testing
#        only this one: python3 E3/E3_animations_stopping_and_testing.py cheese
if do('cheese'):
    W, H = 1240, 760
    NAM = ['Design', 'Software', 'Automatic', 'Trained', 'Rules and']
    N2 = ['', '', 'brake', 'operator', 'inspection']
    rng = np.random.default_rng(5)
    L = 5
    XW = [250 + i * 185 for i in range(5)]
    Y0, Y1 = 150, 600
    ph = rng.uniform(0, 2 * pi, (L, 4))
    ce = np.array([[230, 330, 440, 545]] * L) + rng.uniform(-22, 22, (L, 4))
    hw = rng.uniform(13, 24, (L, 4))
    hw[:, 0] *= 1
    NF = 150
    dots = []
    fr = []
    st = dict(n=0, p=0)
    fl = []

    def holes(i, k):
        return [(ce[i, j] + 34 * s_(2 * pi * k / NF * (1 + (i + j) % 2) + ph[i, j]), hw[i, j]) for j in range(4)]

    op = np.mean([2 * hw[i].sum() / (Y1 - Y0) for i in range(L)])

    def go(k, draw):
        for _ in range(2):
            dots.append([20.0, rng.uniform(Y0 + 6, Y1 - 6)])
        for d in dots[:]:
            x0 = d[0]
            d[0] += 19
            for i, xw in enumerate(XW):
                if x0 < xw <= d[0]:
                    if not any(abs(d[1] - y) < r for y, r in holes(i, k)):
                        fl.append([xw - 8, d[1], 0])
                        dots.remove(d)
                        break
            else:
                if d[0] > W - 20:
                    dots.remove(d)
                    st['p'] += 1

    for k in range(NF):
        go(k, 0)
    fl = []
    st['p'] = 0
    tot = 0
    pk = []
    for k in range(NF):
        p0 = st['p']
        go(k, 1)
        tot += 2
        pk += [k] if any(d[0] > XW[-1] + 60 for d in dots) else []
        c = Cv(W, H)
        panel(c, 0, W, H, 'Many layers, and each one has holes', 'A mistake becomes an accident only if it finds a way through all of them')
        for i, xw in enumerate(XW):
            c.rrect(xw - 15, Y0, 30, Y1 - Y0, 8, fill=AMB if i != 3 else AMB)
            for y, r in holes(i, k):
                c.rrect(xw - 17, y - r, 34, 2 * r, 4, fill=LT)
            c.text(xw, 648, NAM[i], 31, INK, True, 'c')
            c.text(xw, 682, N2[i], 31, INK, True, 'c')
        for d in dots:
            c.circ(*d, 8 if d[0] < XW[-1] else 13, fill=ACT)
        for f in fl[:]:
            c.circ(f[0] - 6, f[1], 8 + 3 * f[2], stroke=GRY, w=3, a=max(0, 1 - f[2] / 5))
            f[2] += 1
            if f[2] > 5:
                fl.remove(f)
        c.text(30, 738, f'open part of each wall in this drawing: about {100*op:.0f}%', 30, GRY)
        fr.append(c.arr())
    print('open', op, 'passed', st['p'], 'of', tot)
    j = pk[0]
    write_gif(fr[j:] + fr[:j], GIF + 'E3_slide21_topic2_cheese.gif', 16, 64, dither='none')
