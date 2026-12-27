"""Pictures of "Go deeper" of lecture C2, part 2.   .venv/bin/python C2/C2_part2_deeper_pictures.py clouds | movements | residuals | brake | ranges | mass | intervals | alarm
Before: C2/C2_part2_deeper_numbers.py (writes the curves to C2/intermediate)"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
import json

do = do_(sys.argv[1:])
_argv, sys.argv = sys.argv, [sys.argv[0], 'none']  # take only the functions of the number script, no calculation
from C2_part2_deeper_numbers import speed, fit, jac, TRUE, SIG, T

sys.argv = _argv
KEEP = ROOT + '/C2/intermediate/C2_part2_deeper_'
J = json.load(open(ROOT + '/C2/C2_part2_deeper_numbers.json'))
save_png = lambda c, n: (cv2.imwrite(AS + n, c.arr()[..., ::-1]), print(n))


def axes2(c, box, xr, yr, xs, ys, xt='', yt='', xf='{:g}', yf='{:g}'):
    """box: left, top, width, height in pixels. Returns the two functions value -> pixel"""
    x0, y0, w_, h_ = box
    X = lambda v: x0 + (v - xr[0]) / (xr[1] - xr[0]) * w_
    Y = lambda v: y0 + h_ - (v - yr[0]) / (yr[1] - yr[0]) * h_
    for v in ys:
        c.line([(x0, Y(v)), (x0 + w_, Y(v))], LINE, 2)
        c.text(x0 - 12, Y(v) + 9, mi(yf.format(v)), 26, GRY, False, 'r')
    for v in xs:
        c.text(X(v), y0 + h_ + 36, mi(xf.format(v)), 26, GRY, False, 'c')
    c.text(x0 + w_, y0 + h_ + 74, xt, 28, GRY, False, 'r') if xt else None
    c.text(x0 - 56, y0 - 18, yt, 28, GRY) if yt else None
    return X, Y


# FIGURE C2_part2_G11_clouds.png
#        C2, part 2, "How sure is the result?" | C2.G11 | 400 repeated measurements with one push
if do('clouds'):
    Q = np.load(KEEP + 'ident.npz')
    c = Cv(1240, 640)
    u = Q['PUSH']
    r = np.random.default_rng(6)
    P = np.array([fit(u, speed(u, *TRUE) + r.normal(0, SIG, T))[0] for _ in range(400)])
    panel(c, 0, 1240, 640, 'The same push, measured and fitted 400 times', '')
    X, Y = axes2(c, (130, 110, 1060, 420), (1.95, 2.05), (0.835, 0.865), (1.96, 1.98, 2.0, 2.02, 2.04), (0.84, 0.85, 0.86), 'friction in N', 'strength of the motor', '{:.2f}', '{:.0%}')
    [c.circ(X(a), Y(b), 6, fill=SENSE, a=0.45) for a, _, b in P]
    J_ = jac(u, TRUE)
    C = np.linalg.inv(J_.T @ J_)[np.ix_((0, 2), (0, 2))] * SIG**2
    w, V = np.linalg.eigh(C)
    E = [TRUE[[0, 2]] + V @ (np.sqrt(w * 5.99) * np.array([c_(a), s_(a)])) for a in np.linspace(0, 2 * pi, 121)]
    c.line([(X(a), Y(b)) for a, b in E], ACT, 5)
    c.circ(X(2.0), Y(0.85), 10, fill=INK)
    e = P[:, [0, 2]] - TRUE[[0, 2]]
    print('inside the 95% line', np.mean(np.einsum('ij,jk,ik->i', e, np.linalg.inv(C), e) < 5.99), 'correlation', np.corrcoef(P[:, 0], P[:, 2])[0, 1])
    c.circ(780, 38, 8, fill=SENSE, a=0.6)
    c.text(798, 48, 'one fit', 28, INK)
    c.circ(910, 38, 9, fill=INK)
    c.text(928, 48, 'true', 28, INK)
    c.line([(1000, 38), (1040, 38)], ACT, 5)
    c.text(1050, 48, 'formula, 95%', 28, ACT, True)  # drawn around the true values
    save_png(c, 'C2_part2_G11_clouds.png')

# FIGURE C2_part2_G12_movements.png
#        C2, part 2, "Three movements of equal length" | C2.G12
if do('movements'):
    Q = np.load(KEEP + 'ident.npz')
    c = Cv(1240, 640)
    for i, (n, t1, col) in enumerate((('SOFT', 'Slow and gentle', GRY), ('PUSH', 'One push', THINK), ('BEST', 'Designed', SENSE))):
        x = i * 417
        panel(c, x, 406, 640, t1, '', col)
        u = Q[n]
        v = speed(u, *TRUE)
        X, Y = axes2(c, (x + 66, 110, 320, 170), (0, 220), (-17, 17), (), (-15, 0, 15), '', 'force in N')
        c.line([q for k in range(T) for q in ((X(k), Y(u[k])), (X(k + 1), Y(u[k])))], col, 5)
        X, Y = axes2(c, (x + 66, 350, 320, 210), (0, 220), (-2.6, 2.6), (0, 100, 200), (-2, 0, 2), '', 'speed in m/s')
        c.line([(X(k), Y(v[k])) for k in range(T)], INK, 5)
        c.text(x + 386, 632, 'hundredths of a second' if i == 1 else '', 24, GRY, False, 'r')
    save_png(c, 'C2_part2_G12_movements.png')

# FIGURE C2_part2_G14_residuals.png
#        C2, part 2, "Look at what is left over" | C2.G14
if do('residuals'):
    d = np.load(KEEP + 'residual.npz')
    c = Cv(1240, 640)
    for i, (n, t1, t2, col) in enumerate((('right form', 'The model has the right form', 'the rest looks like noise', SENSE), ('friction of another form', 'The friction has another form', 'the rest has waves', ACT))):
        x = 630 * i
        panel(c, x, 610, 640, t1, t2, col)
        e = d[n + ' y'] - d[n + ' fit']
        X, Y = axes2(c, (x + 96, 150, 490, 380), (0, 220), (-0.15, 0.15), (0, 100, 200), (-0.1, 0, 0.1), 'hundredths of a second')
        c.line([(X(k), Y(e[k])) for k in range(T)], col, 2, 0.5)
        [c.circ(X(k), Y(e[k]), 4.5, fill=col, a=0.8) for k in range(T)]
        s = np.convolve(np.pad(e, 10, 'edge'), np.ones(21) / 21, 'valid')
        c.line([(X(k), Y(s[k])) for k in range(T)], INK, 5)
    save_png(c, 'C2_part2_G14_residuals.png')

# FIGURE C2_part2_G15_late_brake.png
#        C2, part 2, "Why the delay wins" | C2.G15
if do('brake'):
    c = Cv(1240, 640)
    per = 2 * pi / 23.3 * 1000  # one swing at 23.3 rad/s in ms
    for i, (dl, t1, col) in enumerate(((0, 'Brake in time', GRN), (50, 'The same brake, 50 ms late', ACT))):
        y = 324 * i
        c.rrect(1, y + 1, 1238, 314, 18, fill=LT)
        c.text(24, y + 46, t1, 34, col, True)
        X = lambda t: 60 + t / 560 * 1120
        Y = lambda v: y + 186 - v * 86
        c.line([(X(0), Y(0)), (X(560), Y(0))], GRY, 3)
        t = np.linspace(0, 560, 561)
        v = np.sin(2 * pi * t / per)
        b = -np.sin(2 * pi * (t - dl) / per)
        for k in range(0, 560, 4):  # power of the brake: force times speed. Above zero it pushes
            if v[k] * b[k] > 0:
                c.line([(X(t[k]), Y(0)), (X(t[k]), Y(b[k]))], ACT, 5, 0.35)
        c.line([(X(a), Y(q)) for a, q in zip(t, v)], INK, 6)
        c.line([(X(a), Y(q)) for a, q in zip(t, b)], col, 6, 1, [14, 9])
        c.text(1216, y + 46, 'orange area: the "brake" pushes' if i else 'speed (line) and braking force (dashed)', 28, ACT if i else INK, bool(i), 'r')
        c.text(1216, y + 302, 'ms' if i else '', 24, GRY, False, 'r')
        [c.text(X(q), y + 302, str(q), 24, GRY, False, 'c') for q in (0, 100, 200, 300, 400, 500)]
    print('one swing', per, 'ms; share of the time in which the late brake pushes', np.mean(v * b > 0), '50 ms =', 50 / per * 360, 'degrees')
    save_png(c, 'C2_part2_G15_late_brake.png')

# FIGURE C2_part2_G17_ranges.png
#        C2, part 2, "From one push to ranges" | C2.G17
if do('ranges'):
    d = np.load(KEEP + 'ranges.npz')
    c = Cv(1240, 640)
    for i, (k, xt, xr, xs, f) in enumerate(((0, 'friction in N', (0, 5), (0, 1, 2, 3, 4, 5), 1), (1, 'delay in ms', (0, 120), (0, 40, 80, 120), 1000))):
        x = 630 * i
        c.rrect(x + 1, 1, 608, 638, 18, fill=LT)
        X, Y = axes2(c, (x + 96, 110, 480, 430), xr, (0.6, 1.1), xs, (0.6, 0.7, 0.8, 0.9, 1.0, 1.1), xt, '', '{:g}', '{:.0%}')
        c.text(x + 24, 50, 'strength of the motor', 30, INK, True)
        [c.circ(X(q[k] * f), Y(q[2]), 3.5, fill=GRY, a=0.35) for q in d['prior'][:1500]]
        [c.circ(X(q[k] * f), Y(q[2]), 4, fill=SENSE, a=0.6) for q in d['post'][:1200]]
        c.circ(X(TRUE[k] * f), Y(TRUE[2]), 11, fill=ACT, stroke=WHITE, w=3)
    c.circ(400, 40, 8, fill=GRY, a=0.6)
    c.text(416, 50, 'before', 28, GRY, True)
    c.circ(980, 40, 8, fill=SENSE)
    c.text(996, 50, 'after', 28, SENSE, True)
    c.circ(1100, 40, 10, fill=ACT)
    c.text(1118, 50, 'true', 28, ACT, True)
    save_png(c, 'C2_part2_G17_ranges.png')

# FIGURE C2_part2_G18_mass.png
#        C2, part 2, "The estimate becomes better while the cart moves" | C2.G18
if do('mass'):
    c = Cv(1240, 640)
    panel(c, 0, 1240, 640, 'Estimated mass of cart and parcel in kg', '')
    X, Y = axes2(c, (90, 90, 1080, 450), (0, 600), (0, 12), (0, 100, 200, 300, 400, 500, 600), (0, 2, 4, 6, 8, 10, 12), 'time since the start of the push in ms')
    for m, col in ((8, ACT), (5, THINK), (2, SENSE)):
        d = np.load(KEEP + f'adapt_{m}.npy')
        t = (np.arange(60) + 1) * 10
        k0 = 8 if m > 2 else 7
        lo, hi = np.clip(d[:, 8], 0, 12), np.clip(d[:, 9], 0, 12)  # 2.5% and 97.5% of the tries; what is above 12 kg is cut
        poly(c, [(X(a), Y(b)) for a, b in zip(t[k0:], hi[k0:])] + [(X(a), Y(b)) for a, b in zip(t[k0:][::-1], lo[k0:][::-1])], col, 0.18)
        c.line([(X(0), Y(m)), (X(600), Y(m))], col, 3, 0.8, [10, 8])
        for j in range(3):
            c.line([(X(a), Y(min(12, b))) for a, b in zip(t[k0:], d[k0:, j])], col, 4, 0.9)
        c.text(X(600) + 8, Y(m) + 10, str(m), 32, col, True)
    c.text(X(330), Y(11), 'area: the middle 95% of 400 tries (cut at 12 kg)', 28, GRY)
    save_png(c, 'C2_part2_G18_mass.png')

# FIGURE C2_part2_G19_intervals.png
#        C2, part 2, "Five of six is little evidence" | C2.G19
if do('intervals'):
    c = Cv(1240, 640)
    panel(c, 0, 1240, 640, 'How often would it work in the long run? 95% intervals', '')
    q = J['trials']['intervals']
    X = lambda v: 260 + v / 100 * 900
    for v in (0, 25, 50, 75, 100):
        c.line([(X(v), 84), (X(v), 580)], LINE, 2)
        c.text(X(v), 618, f'{v}%', 28, GRY, False, 'c')
    for i, (n, col) in enumerate((('0 of 6', ACT), ('5 of 6', THINK), ('6 of 6', THINK), ('20 of 20', SENSE), ('100 of 100', SENSE), ('300 of 300', GRN))):
        y = 122 + i * 84
        a, b = q[n]
        k, m = (int(z) for z in n.split(' of '))
        c.text(226, y + 12, n, 34, INK, True, 'r')
        c.line([(X(a), y), (X(b), y)], col, 16, 0.55)
        c.circ(X(k / m * 100), y, 13, fill=col)
        c.text(X(a) - 14 if a > 12 else X(b) + 14, y + 11, f'{a:.0f}% to {b:.0f}%' if a < 90 else f'{a:.1f}% to 100%', 28, col, True, 'r' if a > 12 else 'l')
    save_png(c, 'C2_part2_G19_intervals.png')

# FIGURE C2_part2_G21_alarm.png
#        C2, part 2, "Add up the small differences" | C2.G21
if do('alarm'):
    c = Cv(1240, 640)
    r = np.random.default_rng(6)
    n = 40
    w0 = 15
    z = r.normal(0, 1, n) + np.where(np.arange(n) > w0, 1.55 * ((np.arange(n) - w0) / 26) ** 2 / 0.07, 0)
    g = []
    a = 0.0
    for v in z:
        a = max(0, a + v - 0.5)
        g.append(a)
    al = next(k for k in range(n) if g[k] > 4)
    a3 = next(k for k in range(n) if z[k] > 3)
    print('CUSUM alarm in week', al, 'first value above 3 sigma in week', a3, 'largest before the damage', max(g[: w0 + 1]))
    for i, (t1, v, lim, col, hi, ys) in enumerate((('One value: difference to the expected friction, in σ', z, 3, THINK, 8, (0, 3, 6)), ('Sum of the differences (CUSUM)', g, 4, SENSE, 16, (0, 4, 8, 12, 16)))):
        y = 324 * i
        c.rrect(1, y + 1, 1238, 314, 18, fill=LT)
        c.text(24, y + 44, t1, 32, col, True)
        X, Y = axes2(c, (70, y + 76, 1120, 190), (0, n), (-2 if not i else 0, hi), (0, 10, 20, 30), ys)
        c.line([(X(0), Y(lim)), (X(n), Y(lim))], ACT, 4, 1, [12, 8])
        c.line([(X(w0), Y(hi)), (X(w0), Y(ys[0]))], GRY, 3, 1, [5, 7])
        c.text(X(w0) + 10, y + 100, 'the wear begins', 26, GRY) if not i else None
        out_ = next((k for k in range(n) if v[k] > hi), n)  # the curve is drawn until it leaves the chart
        c.line([(X(k), Y(v[k])) for k in range(out_)] + ([(X(out_ - 1 + (hi - v[out_ - 1]) / (v[out_] - v[out_ - 1])), Y(hi))] if out_ < n else []), col, 4)
        [c.circ(X(k), Y(v[k]), 7, fill=col) for k in range(out_)]
        c.text(X(out_) + 10, y + 100, 'continues above the chart', 26, GRY) if out_ < n else None
        k = a3 if not i else al
        c.circ(X(k), Y(min(hi, v[k])), 16, stroke=ACT, w=5)
        c.text(1216, y + 44, f'alarm in week {k}', 32, ACT, True, 'r')
        c.text(1216, y + 302, 'week', 24, GRY, False, 'r')
    save_png(c, 'C2_part2_G21_alarm.png')
