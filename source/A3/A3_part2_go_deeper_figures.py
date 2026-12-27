"""A3, part 2: figures of the Go deeper part, A3.G11 to A3.G19. All curves are calculated or simulated in this file."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json

from scipy import signal
from canvas2d import *
from A3_part1_plot import Plot, save_png
from A3_part2_model import *

do = do_(sys.argv[1:])
JP = ROOT + '/A3/A3_part2_go_deeper.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}


def two(W, H, t1, t2):
    c = Cv(W, H)
    c.rrect(1, 1, W / 2 - 11, H - 2, 18, fill=LT)
    c.rrect(W / 2 + 10, 1, W / 2 - 11, H - 2, 18, fill=LT)
    c.text(24, 48, t1, 33, INK, True)
    c.text(W / 2 + 34, 48, t2, 33, INK, True)
    return c


# FIGURE A3_part2_G11_folding.png
#        A3.G11 "Every frequency is folded back below half the rate" and "How strong must the filter be?"
#        only this one: python3 A3/A3_part2_go_deeper_figures.py fold
if do('fold'):
    fs = 200
    c = two(1240, 700, 'Seen after sampling, 200 per second', 'What the filter lets through')
    P = Plot(c, (92, 120, 500, 420), (0, 500), (0, 110))
    P.axes((0, 100, 200, 300, 400, 500), (0, 50, 100), 'real frequency (Hz)', 'seen (Hz)')
    P.curve([0, 100, 200, 300, 400, 500], [0, 100, 0, 100, 0, 100], SENSE, 6)
    for f, dx, dy in ((190, -140, -30), (330, 16, -26)):
        g_ = abs(f - fs * round(f / fs))
        c.line([(P.X(f), P.Y(0)), (P.X(f), P.Y(g_))], ACT, 4, 1, [10, 8])
        c.circ(P.X(f), P.Y(g_), 12, fill=ACT)
        c.text(P.X(f) + dx, P.Y(g_) + dy, f'{f} → {g_}', 31, ACT, True)
    c.text(24, 676, 'The axis is folded at 100, 200, 300 …', 31, INK, True)
    Q = Plot(c, (740, 120, 470, 420), (4, 400), (0.001, 1.5), xlog=True, ylog=True)
    Q.axes((10, 40, 100, 400), (0.001, 0.01, 0.1, 1), 'frequency (Hz)', 'share', fx=str, fy=lambda v: {1: '1', 0.1: '1/10', 0.01: '1/100', 0.001: '1/1,000'}[v])
    f = np.logspace(math.log10(4), math.log10(400), 300)
    res = {}
    for n, col in ((1, AMB), (4, THINK)):
        h = 1 / np.sqrt(1 + (f / 40) ** (2 * n))
        Q.curve(f, h, col, 6)
        res[n] = 1 / math.sqrt(1 + (190 / 40) ** (2 * n))
        c.circ(Q.X(190), Q.Y(res[n]), 11, fill=col)
    print('filter 40 Hz at 190 Hz:', {n: round(v, 4) for n, v in res.items()}, 'one of', {n: round(1 / v) for n, v in res.items()})
    c.line([(Q.X(190), Q.Y(0.001)), (Q.X(190), Q.Y(1.5))], ACT, 4, 1, [10, 8])
    c.text(Q.X(5), Q.Y(0.10), 'order 1', 32, INK, True)
    c.text(Q.X(5), Q.Y(0.05), f'leaves 1/{1/res[1]:.0f}', 30, INK)
    c.text(Q.X(5), Q.Y(0.012), 'order 4', 32, THINK, True)
    c.text(Q.X(5), Q.Y(0.006), f'leaves 1/{1/res[4]:.0f}', 30, THINK)
    c.text(654, 676, 'The vibration at 190 Hz', 31, ACT, True)
    save_png(c, AS + 'A3_part2_G11_folding.png')

# FIGURE A3_part2_G12_dither.png
#        A3.G12 "A little noise lets the mean see between two steps"
#        only this one: python3 A3/A3_part2_go_deeper_figures.py dither
if do('dither'):
    r = np.random.default_rng(1)
    x = np.linspace(0, 3, 241)
    c = two(1240, 700, 'Mean of 1,000 readings', 'Largest error of this mean')
    P = Plot(c, (80, 110, 510, 440), (0, 3), (0, 3))
    P.axes((0, 1, 2, 3), (0, 1, 2, 3), 'true value (steps)', 'steps')
    P.curve([0, 3], [0, 3], GRY, 3, dash=[12, 9])
    for s, col in ((0, INK), (0.2, AMB), (0.5, THINK)):
        m = np.array([np.round(v + s * r.normal(size=1000)).mean() for v in x])
        P.curve(x, m, col, 5)
    c.text(110, 160, 'no noise', 31, INK, True)
    c.text(110, 200, 'noise 0.2 steps', 31, (0.72, 0.46, 0.05), True)
    c.text(110, 240, 'noise 0.5 steps', 31, THINK, True)
    S = np.linspace(0, 0.8, 33)
    from scipy.stats import norm

    def bias(s):
        v = np.linspace(0, 0.5, 101)
        if s < 1e-3:
            return 0.5
        k = np.arange(-8, 9)
        e = [(k * (norm.cdf((k + 0.5 - q) / s) - norm.cdf((k - 0.5 - q) / s))).sum() - q for q in v]
        return max(abs(np.array(e)))

    B = [bias(s) for s in S]
    print('largest error of the mean, steps:', {s: round(bias(s), 4) for s in (0.001, 0.2, 0.3, 0.5, 0.7)})
    Q = Plot(c, (740, 110, 470, 440), (0, 0.8), (0, 0.55))
    Q.axes((0, 0.2, 0.4, 0.6, 0.8), (0, 0.1, 0.2, 0.3, 0.4, 0.5), 'noise (steps)', 'steps', fx=lambda v: f'{v:g}', fy=lambda v: f'{v:g}')
    Q.curve(S, B, ACT, 6)
    for s, col in ((0, INK), (0.2, AMB), (0.5, THINK)):
        c.circ(Q.X(s), Q.Y(bias(s)), 13, fill=col)
    c.text(24, 676, 'violet: almost a straight line', 30, GRY)
    c.text(654, 676, 'With half a step of noise it is gone.', 31, INK, True)
    save_png(c, AS + 'A3_part2_G12_dither.png')


def ema(a):
    return lambda x: signal.lfilter([a], [1, -(1 - a)], x)


# FIGURE A3_part2_G13_noise_and_delay.png
#        A3.G13 "Noise against delay: three filters on one map"
#        white noise of size 1, and a ramp for the delay
#        only this one: python3 A3/A3_part2_go_deeper_figures.py trade
if do('trade'):
    r = np.random.default_rng(7)
    z = r.normal(size=300000)
    n5 = z.copy()
    hit = r.random(len(z)) < 0.03
    n5[hit] -= r.uniform(10, 33, hit.sum())  # dust: 3% of the values 150 to 500 mm too short, noise 15 mm
    from scipy.ndimage import median_filter

    Ns = (3, 5, 9, 15, 25, 41)
    out = {}
    for name, f in (('mean', lambda N: (lambda x: signal.lfilter(np.ones(N) / N, 1, x))), ('median', lambda N: (lambda x: median_filter(x, N))), ('low-pass', lambda N: ema(2 / (N + 1)))):
        out[name] = [(round((N - 1) / 2, 1), round(float(f(N)(z)[200:].std()), 3), round(float(np.sqrt(np.mean(f(N)(n5)[200:] ** 2))), 3)) for N in Ns]
        print(name, out[name])
    J['trade'] = out
    c = two(1240, 710, 'Noise only', 'Noise and 3% dust')
    for x0, k, ymax in ((80, 1, 1), (700, 2, 4)):
        P = Plot(c, (x0 + 10, 110, 500, 450), (0, 21), (0, ymax * 0.7 if k == 1 else 4))
        P.axes((0, 4, 10, 20), (0, 0.2, 0.4, 0.6) if k == 1 else (0, 1, 2, 3, 4), 'delay (measurements)', 'error that is left', fy=lambda v: f'{v:g}')
        for name, col in (('low-pass', ACT), ('mean', ACT), ('median', THINK)):
            pts = [(o[0], o[k]) for o in out[name]]
            P.curve(*zip(*pts), col, 5)
            [c.circ(P.X(a), P.Y(b), 9, fill=col) for a, b in pts]
    c.text(300, 170, 'median', 32, THINK, True)
    c.text(300, 212, 'mean, and low-pass', 32, ACT, True)
    c.text(24, 686, '1 = the noise of one measurement', 30, GRY)
    c.text(654, 686, 'Dust reaches the mean, not the median.', 31, INK, True)
    save_png(c, AS + 'A3_part2_G13_noise_and_delay.png')

# FIGURE A3_part2_G13_phase.png
#        A3.G13 "A delay is an angle"
#        only this one: python3 A3/A3_part2_go_deeper_figures.py phase
if do('phase'):
    f = np.arange(1, 501) * 0.05
    dt = 0.01
    w = 2 * pi * f * dt
    H9 = np.array([np.mean(np.exp(-1j * q * np.arange(9))) for q in w])
    a = 0.2
    He = a / (1 - (1 - a) * np.exp(-1j * w))
    c = two(1240, 700, 'How much passes', 'How far it lags behind')
    P = Plot(c, (90, 110, 500, 440), (0, 25), (0, 1.05))
    P.axes((0, 5, 10, 15, 20, 25), (0, 0.5, 1), 'frequency (Hz)', 'share', fy=lambda v: f'{v:g}')
    Q = Plot(c, (740, 110, 470, 440), (0, 12), (0, 270))
    Q.axes((0, 2, 4, 6, 8, 10, 12), (0, 45, 90, 180, 270), 'frequency (Hz)', 'degrees')
    for h, col in ((H9, ACT), (He, THINK)):
        P.curve(f, abs(h), col, 6)
        Q.curve(f[f < 11], -np.degrees(np.unwrap(np.angle(h)))[f < 11], col, 6)
    tot = 360 * f * 0.1
    Q.curve(f, tot, INK, 5, dash=[14, 9])
    for q in (1, 2, 5):
        i = int(np.argmin(abs(f - q)))
        assert abs(f[i] - q) < 1e-9
        print(q, 'Hz: mean of 9', round(abs(H9[i]), 2), round(-np.degrees(np.angle(H9[i])), 1), ' low-pass', round(abs(He[i]), 2), round(-np.degrees(np.angle(He[i])), 1), ' with 60 ms more', round(360 * f[i] * 0.1, 1))
    c.text(330, 170, 'mean of 9', 32, ACT, True)
    c.text(330, 212, 'low-pass, α = 0.2', 32, THINK, True)
    c.text(Q.X(0.4), 165, 'filter and sensor,', 31, INK, True)
    c.text(Q.X(0.4), 201, '100 ms', 31, INK, True)
    c.text(24, 676, '100 measurements per second', 30, GRY)
    c.text(654, 676, 'Lag = 360° × frequency × delay', 31, INK, True)
    save_png(c, AS + 'A3_part2_G13_phase.png')

# FIGURE A3_part2_G13_correlated.png
#        A3.G13 "When the square root of N fails"
#        only this one: python3 A3/A3_part2_go_deeper_figures.py corr
if do('corr'):
    r = np.random.default_rng(11)
    N = np.array([1, 2, 4, 9, 16, 25, 41, 64, 100, 160, 250, 400])
    M = 400 * 3000
    z = r.normal(size=M)
    rho = 0.95
    cor = signal.lfilter([math.sqrt(1 - rho**2)], [1, -rho], z)
    std = lambda x, n: x[: M // n * n].reshape(-1, n).mean(1).std()
    ind = [15 * std(z, n) for n in N]
    co = [15 * std(cor, n) for n in N]
    teff = (1 + rho) / (1 - rho)
    print('independent', dict(zip(N.tolist(), np.round(ind, 2))), '\ncorrelated', dict(zip(N.tolist(), np.round(co, 2))), 'one independent value every', round(teff))
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(24, 48, 'Noise of a mean of N values. One value: 15 mm', 33, INK, True)
    P = Plot(c, (100, 110, 1080, 420), (1, 400), (0.5, 20), xlog=True, ylog=True)
    P.axes((1, 4, 9, 25, 100, 400), (1, 2, 5, 10, 15), 'N, how many values', 'mm')
    P.curve(N, ind, SENSE, 6)
    P.curve(N, co, ACT, 6)
    [c.circ(P.X(a), P.Y(b), 9, fill=SENSE) for a, b in zip(N, ind)]
    [c.circ(P.X(a), P.Y(b), 9, fill=ACT) for a, b in zip(N, co)]
    c.text(P.X(9), P.Y(2.4), 'independent values: 15 / √N', 33, SENSE, True, 'r')
    c.text(P.X(380), P.Y(2.6), 'each value resembles', 33, ACT, True, 'r')
    c.text(P.X(380), P.Y(2.6) + 40, 'the one before it', 33, ACT, True, 'r')
    save_png(c, AS + 'A3_part2_G13_correlated.png')

# FIGURE A3_part2_G14_frame.png
#        A3.G14 "The longest frame has at most 135 bits"
#        only this one: python3 A3/A3_part2_go_deeper_figures.py frame
if do('frame'):
    W, H = 1240, 470
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(24, 48, 'A frame with 8 bytes of data and an 11-bit number', 33, INK, True)
    k = 8.75
    x = 30
    for n, w, col, tc in (('19', 19, INK, WHITE), ('64', 64, SENSE, WHITE), ('15', 15, INK, WHITE), ('24', 24, ACT, WHITE), ('13', 13, GRY, WHITE)):
        c.rrect(x, 110, w * k - 5, 110, 6, fill=col)
        c.text(x + w * k / 2 - 2, 180, n, 50, tc, True, 'c')
        x += w * k
    for cx, l in ((30 + 9.5 * k, ('number,', 'control')), (30 + 51 * k, ('data', '8 × 8 bits')), (30 + 90 * k, ('checksum', '')), (30 + 110 * k, ('stuff bits', 'at most, spread', 'over the front')), (30 + 129.4 * k, ('end,', 'pause'))):
        for i, t in enumerate(l):
            c.text(cx, 266 + i * 36, t, 30, INK, i == 0, 'c')
    c.line([(30, 356), (30, 376), (x - 5, 376), (x - 5, 356)], INK, 4)
    c.text((30 + x) / 2, 430, 'at most 19 + 64 + 15 + 24 + 13 = 135 bits: 135 µs at 1 Mbit/s', 40, INK, True, 'c')
    assert 19 + 15 == 34 and 34 + 64 + (34 + 64 - 1) // 4 + 13 == can_bits(8) == 135
    save_png(c, AS + 'A3_part2_G14_frame.png')

# FIGURE A3_part2_G14_worst_case.png
#        A3.G14 "The longest wait, step by step"
#        only this one: python3 A3/A3_part2_go_deeper_figures.py worst
if do('worst'):
    M = [('emergency stop', 1, 10000)] + [(f'motor {i+1}', 8, 2000) for i in range(6)] + [('battery', 8, 100000)]
    R = can_response(M)
    J['can'] = [dict(name=n, wait=w, latest=q, period=T) for n, B, w, q, T in R]
    S = can_simulate(M, seconds=60)
    J['can_seen'] = S
    W, H = 1240, 470
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(24, 48, 'The longest wait of motor 3', 33, INK, True)
    X = lambda us: 40 + us * 1.9
    t = 0
    for n, w, col in (('battery', 135, GRY), ('stop', 65, ACT), ('motor 1', 135, THINK), ('motor 2', 135, THINK), ('motor 3', 135, SENSE)):
        c.rrect(X(t), 150, w * 1.9 - 4, 100, 6, fill=col)
        c.text(X(t + w / 2), 212, n, 32, WHITE, True, 'c')
        t += w
    assert t == R[3][3]
    for us in (0, 135, 200, 335, 470, 605):
        c.line([(X(us) - 2, 254), (X(us) - 2, 276)], GRY, 3)
        c.text(X(us), 308, str(us), 30, GRY, False, 'c')
    c.arrow(X(4), 92, X(4), 142, INK, 5, 18)
    c.text(X(12), 116, 'all others become ready now', 31, INK, True)
    c.line([(X(0), 336), (X(0), 354), (X(470) - 4, 354), (X(470) - 4, 336)], INK, 4)
    c.text(X(235), 400, 'waits 470 µs at most', 34, INK, True, 'c')
    c.text(X(605), 400, 'has arrived after 605', 34, SENSE, True, 'r')
    c.text(24, 446, 'microseconds', 29, GRY)
    save_png(c, AS + 'A3_part2_G14_worst_case.png')

# FIGURE A3_part2_G15_where_to_measure.png
#        A3.G15 "Where to put the points"
#        only this one: python3 A3/A3_part2_go_deeper_figures.py band
if do('band'):
    s = 0.5  # mm, noise of one mean of 1,000 values
    W, H = 1240, 700
    c = two(W, H, 'All points near 1 m', 'Points over the whole range')
    x = np.linspace(0, 3, 200)
    for i, d in enumerate((np.linspace(0.8, 1.2, 10), np.linspace(0.25, 2.75, 10))):
        A = np.c_[d, np.ones(10)]
        C_ = s * s * np.linalg.inv(A.T @ A)
        sd = np.sqrt([np.array([q, 1]) @ C_ @ np.array([q, 1]) for q in x])
        print('sigma of scale %', round(100 * math.sqrt(C_[0, 0]) / 1000, 4), ' sigma of offset mm', round(math.sqrt(C_[1, 1]), 2), ' 2 sigma at 3 m: mm', round(2 * sd[-1], 1), ' correlation', round(C_[0, 1] / math.sqrt(C_[0, 0] * C_[1, 1]), 2))
        P = Plot(c, (90 + i * 620, 110, 500, 440), (0, 3), (-6, 6))
        P.axes((0, 1, 2, 3), (-5, 0, 5), 'true distance (m)', 'mm', fy=lambda v: f'{v:+d}' if v else '0')
        col = ACT if i == 0 else GRN
        c.c.save()
        c.c.rectangle(P.box[0], P.box[1], P.box[2], P.box[3])
        c.c.clip()
        poly(c, [P.P(q) for q in zip(x, 2 * sd)] + [P.P(q) for q in zip(x[::-1], -2 * sd[::-1])], col, 0.3)
        c.c.restore()
        c.line([(P.X(0), P.Y(0)), (P.X(3), P.Y(0))], INK, 3)
        [c.circ(P.X(q), P.Y(0), 9, fill=INK) for q in d]
    c.text(24, 676, 'the line is unsure at 3 m', 31, ACT, True)
    c.text(654, 676, 'sure everywhere, also with ten points', 31, GRN, True)
    save_png(c, AS + 'A3_part2_G15_where_to_measure.png')

# FIGURE A3_part2_G17_error_in_picture.png
#        A3.G17 "A wrong angle and a wrong place look different"
#        f = 629 px is the camera of the pictures in A3.5
#        only this one: python3 A3/A3_part2_go_deeper_figures.py place
if do('place'):
    f = 560 / 2 / math.tan(math.radians(24))
    z = np.linspace(0.5, 6, 200)
    W, H = 1240, 600
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(24, 48, 'How far the laser points lie beside the object in the picture', 33, INK, True)
    P = Plot(c, (100, 110, 1080, 380), (0, 6), (0, 70))
    P.axes(range(0, 7), (0, 20, 40, 60), 'distance of the object (m)', 'pixels')
    P.curve(z, f * 0.05 / z, SENSE, 6)
    P.curve([0, 6], [f * math.tan(math.radians(2))] * 2, ACT, 6)
    print('f', round(f), ' 2 deg px', round(f * math.tan(math.radians(2)), 1), ' 5 cm: px at 0.5, 1, 3, 6 m', [round(f * 0.05 / q, 1) for q in (0.5, 1, 3, 6)])
    c.text(1170, P.Y(22) - 20, 'angle wrong by 2°: the same at every distance', 33, ACT, True, 'r')
    c.text(P.X(1.0) + 14, P.Y(46), 'place wrong by 5 cm: seen only near the robot', 33, SENSE, True)
    save_png(c, AS + 'A3_part2_G17_error_in_picture.png')

# FIGURE A3_part2_G17_delay_by_shifting.png
#        A3.G17 "How late is one of them? Shift until it fits"
#        simulation: two sensors measure the same turning, 100 values per second; the second is 47 ms late and noisy
#        only this one: python3 A3/A3_part2_go_deeper_figures.py shift
if do('shift'):
    r = np.random.default_rng(5)
    dt, late = 0.01, 0.047
    t = np.arange(0, 20, dt)
    g = lambda q: 50 * np.sin(2 * pi * 0.63 * q) + 34 * np.sin(2 * pi * 1.13 * q + 1) + 20 * np.sin(2 * pi * 1.9 * q + 2)
    a = g(t) + r.normal(size=len(t)) * 1.0
    b = g(t - late) + r.normal(size=len(t)) * 6
    lags = np.arange(-20, 21)
    cc = np.array([np.corrcoef(a[30:-30], np.roll(b, -k)[30:-30])[0, 1] for k in lags])
    i = cc.argmax()
    frac = 0.5 * (cc[i - 1] - cc[i + 1]) / (cc[i - 1] - 2 * cc[i] + cc[i + 1])
    est = (lags[i] + frac) * dt * 1000
    print('best whole step', lags[i] * 10, 'ms, with a parabola', round(est, 1), 'ms, truth 47; error at 90 deg/s without correction deg', round(90 * late, 1))
    J['shift'] = float(est)
    c = two(1240, 700, 'Turning speed from two sensors', 'How well they fit')
    P = Plot(c, (80, 110, 510, 440), (3, 5), (-100, 165))
    P.axes((3, 4, 5), (-90, 0, 90), 'seconds', '°/s')
    P.curve(t, b, ACT, 4)
    P.curve(t, a, SENSE, 5)
    c.text(100, 150, 'gyroscope', 31, SENSE, True)
    c.text(330, 150, 'camera, late', 31, ACT, True)
    Q = Plot(c, (740, 110, 470, 440), (-200, 200), (-0.2, 1.05))
    Q.axes((-200, -100, 0, 100, 200), (0, 0.5, 1), 'shift (ms)', 'correlation', fy=lambda v: f'{v:g}')
    Q.curve(lags * 10, cc, THINK, 6)
    c.circ(Q.X(est), Q.Y(cc[i]), 13, fill=ACT)
    c.line([(Q.X(est), Q.Y(cc[i])), (Q.X(est), Q.Y(-0.2))], ACT, 4, 1, [10, 8])
    c.text(Q.X(est) + 16, Q.Y(0.12), f'{est:.0f} ms', 36, ACT, True)
    c.text(654, 676, 'The best fit gives the delay.', 31, INK, True)
    c.text(24, 676, 'move the robot in all directions', 30, GRY)
    save_png(c, AS + 'A3_part2_G17_delay_by_shifting.png')

# FIGURE A3_part2_G18_clocks.png
#        A3.G18 "Trust the message with the shortest way"
#        simulation: 400 exchanges, true offset 500 microseconds, way 100 microseconds, random waiting in each direction
#        only this one: python3 A3/A3_part2_go_deeper_figures.py clocks
if do('clocks'):
    r = np.random.default_rng(8)
    n = 400
    there, back = 100 + r.exponential(60, n), 100 + r.exponential(60, n)
    off = 500 + (there - back) / 2
    way = there + back
    best = np.argsort(way)[:10]
    print('offset: all', round(off.mean(), 1), '+-', round(off.std(), 1), ' best ten of 400', round(off[best].mean(), 1), '+-', round(off[best].std(), 1), ' shortest', round(off[way.argmin()], 1))
    way2, off2 = way + 80, off + 40  # one direction always 80 longer
    print('one way always 80 longer: shortest', round(off2[way.argmin()], 1))
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(24, 48, '400 exchanges of messages, the clock is wrong by 500 µs', 33, INK, True)
    P = Plot(c, (100, 110, 1080, 420), (180, 620), (320, 680))
    P.axes((200, 300, 400, 500, 600), (400, 500, 600), 'time there and back (µs)', 'calculated error of the clock (µs)')
    for a_, b_ in zip(way, off):
        if a_ < 620:
            c.circ(P.X(a_), P.Y(b_), 6, fill=SENSE, a=0.75)
    [c.circ(P.X(way[i]), P.Y(off[i]), 9, fill=ACT) for i in best]
    c.line([(P.X(180), P.Y(500)), (P.X(620), P.Y(500))], INK, 3, 1, [14, 9])
    c.line([P.P((200, 500)), P.P((520, 660))], GRY, 3, 1, [6, 8])
    c.line([P.P((200, 500)), P.P((520, 340))], GRY, 3, 1, [6, 8])
    c.text(P.X(206), P.Y(585), 'the ten quickest:', 32, ACT, True)
    c.text(P.X(206), P.Y(560), 'almost exact', 32, ACT, True)
    c.text(P.X(420), P.Y(655), 'waited on the way there', 31, GRY, True, 'r')
    c.text(P.X(420), P.Y(335), 'waited on the way back', 31, GRY, True, 'r')
    save_png(c, AS + 'A3_part2_G18_clocks.png')

json.dump(J, open(JP, 'w'), indent=1, default=float)
