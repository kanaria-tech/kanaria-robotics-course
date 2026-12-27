"""A3, part 1: figures of the Go deeper part (A3.G1 to A3.G10) and the picture of the base station. All curves are simulated here."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
from A3_part1_plot import Plot, save_png

do = do_(sys.argv[1:])
c0 = 299792458.0
P_ = AS + 'A3_part1_'


def sheet(W=1240, H=640):
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    return c


def sat(c, p, lab=None, s=1.0):
    x, y = p
    [c.rrect(x + sg * (34 * s) - 19 * s, y - 9 * s, 38 * s, 18 * s, 3, fill=THINK) for sg in (-1, 1)]
    c.rrect(x - 13 * s, y - 13 * s, 26 * s, 26 * s, 5, fill=INK)
    if lab:
        c.text(x, y - 26 * s, lab, 29, INK, True, 'c')


# FIGURE A3_part1_topic8_correction.png
#        A3, part 1, "A second receiver that stands still gives centimetres" | topic A3.8 Absolute position
#        only this one: python3 A3/A3_part1_go_deeper_figures.py base
if do('base'):
    W, H = 1240, 700
    c = sheet(W, H)
    c.rrect(20, 150, 1200, 66, 14, fill=(0.82, 0.90, 0.93))
    c.text(1200, 193, 'the atmosphere', 29, GRY, False, 'r')
    S = [(330, 74), (640, 60), (950, 74)]
    b, r_ = (190, 470), (900, 470)
    for i, (s, col) in enumerate(zip(S, (SENSE, ACT, THINK))):
        for q in (b, r_):
            c.line([(s[0], s[1] + 18), (q[0], q[1] - 62)], col, 4, 0.75)
        sat(c, s, None, 1.25)
        c.text(s[0] + 74, s[1] + 11, str(i + 1), 34, col, True)
    c.line([(20, 520), (1220, 520)], (0.55, 0.45, 0.33), 7)
    # base: tripod
    for dx in (-34, 0, 34):
        c.line([(b[0], b[1] - 42), (b[0] + dx, 516)], INK, 6)
    c.rrect(b[0] - 30, b[1] - 62, 60, 24, 10, fill=INK)
    # tractor
    x, y = r_
    c.rrect(x - 78, y - 22, 118, 40, 8, fill=ACT)
    c.rrect(x - 78, y - 60, 60, 44, 8, fill=(0.80, 0.88, 0.92), stroke=ACT, lw=6)
    c.circ(x - 50, y + 24, 27, fill=INK)
    c.circ(x - 50, y + 24, 10, fill=LT)
    c.circ(x + 24, y + 32, 18, fill=INK)
    c.circ(x + 24, y + 32, 7, fill=LT)
    c.rrect(x - 18, y - 70, 40, 14, 6, fill=INK)
    c.text(b[0], 562, 'base: never moves,', 30, INK, True, 'c')
    c.text(b[0], 596, 'knows its exact place', 30, INK, False, 'c')
    c.text(r_[0], 562, 'robot: moves,', 30, INK, True, 'c')
    c.text(r_[0], 596, 'subtracts the same errors', 30, INK, False, 'c')
    c.rrect(382, 384, 330, 118, 14, fill=WHITE)
    c.text(547, 416, 'errors by radio', 28, GRY, False, 'c')
    for i, (t, col) in enumerate((('+2.4 m', SENSE), ('+3.1 m', ACT), ('−0.8 m', THINK))):
        c.text(438 + 110 * i, 452, str(i + 1), 28, col, True, 'c')
        c.text(438 + 110 * i, 488, t, 29, col, True, 'c')
    c.arrow(250, 440, 376, 440, INK, 5, 17)
    c.arrow(716, 440, 806, 440, INK, 5, 17)
    c.text(620, 662, 'Both see the same satellites through almost the same air, so they make the same errors.', 30, INK, False, 'c')
    save_png(c, P_ + 'topic8_correction.png')

# FIGURE A3_part1_G1_four_states.png
#        A3, part 1, "Four states, and a test for lost counts" | Go deeper A3.G1
if do('states'):
    W, H = 1240, 640
    c = Cv(W, H)
    panel(c, 0, 610, H, 'Four states in a circle', 'A and B: light on = 1, off = 0')
    o, R = (305, 370), 168
    N = [('00', (-1, 1)), ('10', (1, 1)), ('11', (1, -1)), ('01', (-1, -1))]
    pos = [(o[0] + a * R * 0.86, o[1] - b * R * 0.86) for _, (a, b) in N]
    for i in range(4):
        p, q = np.array(pos[i]), np.array(pos[(i + 1) % 4])
        d = (q - p) / np.hypot(*(q - p))
        n = np.array((-d[1], d[0]))
        c.arrow(*(p + d * 62 - n * 15), *(q - d * 62 - n * 15), GRN, 6, 20)
        c.arrow(*(q - d * 62 + n * 15), *(p + d * 62 + n * 15), THINK, 6, 20)
    for i in (0, 1):
        p, q = np.array(pos[i]), np.array(pos[i + 2])
        d = (q - p) / np.hypot(*(q - p))
        c.line([tuple(p + d * 62), tuple(q - d * 62)], RED, 5, 0.9, [4, 14])
    for (t, _), p in zip(N, pos):
        c.circ(*p, 54, fill=WHITE, stroke=INK, w=5)
        c.text(p[0], p[1] + 15, t, 44, INK, True, 'c')
    c.text(305, 176, '+1', 36, GRN, True, 'c')
    c.text(305, 282, '−1', 36, THINK, True, 'c')
    panel(c, 630, 610, H, 'Two methods for the speed', 'a slow shaft, 4,096 steps per turn')
    dt = 1e-5
    t = np.arange(0, 1.0, dt)
    v = 0.20 + 0.03 * np.sin(2 * pi * 1.0 * t)
    a = np.cumsum(v) * dt * 4096
    n = np.floor(a).astype(int)
    k = int(0.010 / dt)
    tc = t[k::k]
    vc = np.diff(n[::k]) / 4096 / 0.010
    e = np.where(np.diff(n) > 0)[0]
    te = t[e]
    vp = 1 / np.diff(te) / 4096
    print('states: count step in 10 ms, turns/s', round(1 / 4096 / 0.01, 4), 'values', sorted(set(vc.round(4))), 'period method error', np.abs(vp - v[e[1:]]).max().round(4))
    P = Plot(c, (740, 130, 470, 360), (0, 1), (0.12, 0.28))
    P.axes((0, 0.5, 1), (0.15, 0.20, 0.25), 'seconds', '', fx=lambda q: f'{q:g}', fy=lambda q: f'{q:.2f}')
    xs = np.repeat(np.r_[tc, 1.0], 2)[1:-1]
    ys = np.repeat(vc, 2)
    P.curve(xs[: len(ys)], ys[: len(xs)], ACT, 3)
    P.curve(te[1::6], vp[::6], SENSE, 6)
    c.text(660, 586, 'turns per second:', 28, GRY)
    c.text(872, 586, 'counts in 10 ms', 28, ACT, True)
    c.text(872, 620, 'time from count to count', 28, SENSE, True)
    save_png(c, P_ + 'G1_four_states.png')

# FIGURE A3_part1_G2_allan.png
#        A3, part 1, "The Allan deviation shows both in one plot" | Go deeper A3.G2
#        Simulation: 100 hours at 1 value per second; slowly wandering offset (flicker) of 2 deg/h, random walk, and white noise: the data sheet has 0.014 deg/s/sqrt(Hz),
#        one-sided (0.1 deg/s at a bandwidth of 47 Hz), so the Allan deviation at 1 s is 0.014 / sqrt(2). Overlapping estimate.
if do('allan'):
    r = np.random.default_rng(1)
    n = 360000
    N, B, K = 0.014 / math.sqrt(2), 2 / 3600, 8e-6
    w = r.normal(size=n) * N
    # flicker noise by its two-sided spectrum S = B^2 / (2 pi f): the mean of |X|^2 is n S
    f = np.fft.rfftfreq(n, 1.0)
    f[0] = f[1]
    S = B**2 / (2 * pi * f)
    X = np.sqrt(S * n / 2) * (r.normal(size=len(f)) + 1j * r.normal(size=len(f)))
    fl = np.fft.irfft(X, n)
    rw = np.cumsum(r.normal(size=n)) * K
    y = w + fl + rw
    cs = np.r_[0, np.cumsum(fl)]

    def adev(m):
        d = cs[2 * m :] - 2 * cs[m:-m] + cs[: -2 * m]
        return math.sqrt(np.mean(d**2) / 2) / m

    T = np.unique(np.round(np.logspace(0, 4.6, 60)).astype(int))
    flat = np.array([adev(m) for m in T if 30 < m < 3000]).mean() * 3600
    print('allan: flicker alone, deg/h', round(flat, 2), 'expected', round(0.664 * B * 3600, 2))
    one = fl.reshape(-1, 60).sum(1)
    print('allan: flicker alone, angle error of one minute (standard deviation), deg', round(one.std(), 3), ' a constant 2 deg/h would give', round(2 / 60, 3))
    cs = np.r_[0, np.cumsum(y)]
    A = np.array([adev(m) for m in T])
    i = A.argmin()
    print('allan: at 1 s', A[0].round(4), 'minimum', A[i], 'deg/s =', (A[i] * 3600).round(2), 'deg/h at s', T[i], ' /0.664 =', (A[i] * 3600 / 0.664).round(2))
    W, H = 1240, 700
    c = sheet(W, H)
    P = Plot(c, (170, 80, 1030, 490), (1, 4e4), (2e-4, 3e-2), True, True)
    sup = {1: '1', 10: '10', 100: '100', 1000: '1,000', 10000: '10,000'}
    P.axes((1, 10, 100, 1000, 10000), (3e-4, 1e-3, 3e-3, 1e-2), 'averaging time in seconds', 'Allan deviation in degrees per second', fx=lambda v: sup[v], fy=lambda v: f'{v:g}')
    P.curve(T, N / np.sqrt(T), GRY, 3, 1, [10, 9])
    P.curve(T, 0 * T + 0.664 * B, GRY, 3, 1, [10, 9])
    P.curve(T, A, ACT, 7)
    c.circ(P.X(1), P.Y(N), 12, fill=SENSE)
    c.text(P.X(1.35), P.Y(0.0165), 'noise: read 0.010 at 1 s', 31, SENSE, True)
    c.text(P.X(14), P.Y(0.0044), 'falls with the square root of the time', 29, INK)
    c.text(P.X(1.35), P.Y(0.664 * B) + 40, 'wandering offset: 2° per hour × 0.66', 31, THINK, True)
    c.text(P.X(3.8e4), P.Y(0.0021), 'rises again:', 29, INK, False, 'r')
    c.text(P.X(3.8e4), P.Y(0.0021) + 36, 'longer averages do not help', 29, INK, False, 'r')
    save_png(c, P_ + 'G2_allan.png')


def imu_data(off=1.0, seed=4, T=60, fs=100):
    """the same data as in A3_part1_pictures_and_chart_data.py ch"""
    r = np.random.default_rng(seed)
    t = np.arange(0, T, 1 / fs)
    true = 12 * np.sin(2 * pi * t / 9) * np.minimum(1, t / 3)
    gy = np.gradient(true, 1 / fs) + off + r.normal(size=len(t)) * 0.014 * np.sqrt(fs / 2)
    mv = cv2.GaussianBlur(r.normal(size=(1, len(t))), (0, 0), 12)[0]
    mv /= mv.std()
    return t, true, gy, true + mv * 4.5 + r.normal(size=len(t)) * 1.0


# FIGURE A3_part1_G3_two_filters.png
#        A3, part 1, "One line of code is two filters that add up to one" | Go deeper A3.G3
if do('filt'):
    W, H = 1240, 640
    c = Cv(W, H)
    panel(c, 0, 610, H, 'Each sensor keeps its good part')
    panel(c, 630, 610, H, 'Which time constant?')
    f = np.logspace(-2, 1, 120)
    tau = 1.0
    lo = 1 / np.sqrt(1 + (2 * pi * f * tau) ** 2)
    P = Plot(c, (90, 110, 490, 380), (0.01, 10), (0, 1.08), True)
    P.axes((0.01, 0.1, 1, 10), (0, 0.5, 1), 'changes per second', '', fx=lambda v: f'{v:g}', fy=lambda v: f'{v:g}')
    P.curve(f, lo, SENSE, 7)
    P.curve(f, 2 * pi * f * tau * lo, ACT, 7)
    c.text(24, 88, 'accelerometer', 30, SENSE, True)
    c.text(230, 88, 'gyroscope', 30, ACT, True)
    c.text(24, 598, 'size that gets through, 1 = all', 28, GRY)

    def err(tau, off):
        t, tr, gy, ac = imu_data(off)
        k = tau / (tau + 0.01)
        e, out = 0.0, []
        for g_, a in zip(gy, ac):
            e = k * (e + g_ * 0.01) + (1 - k) * a
            out.append(e)
        return float(np.sqrt(np.mean((np.array(out) - tr)[1000:] ** 2)))

    T = np.logspace(-1.3, 1.5, 34)
    E1 = np.array([err(q, 1.0) for q in T])
    E0 = np.array([err(q, 0.05) for q in T])
    print('filt: best tau with offset 1:', T[E1.argmin()].round(2), E1.min().round(2), ' offset .05:', T[E0.argmin()].round(1), E0.min().round(2), ' at 1 s:', round(err(1.0, 1.0), 2), round(err(1.0, 0.05), 2))
    P = Plot(c, (720, 110, 490, 380), (0.05, 30), (0, 6), True)
    P.axes((0.1, 1, 10), (0, 2, 4, 6), 'time constant in seconds', '', fx=lambda v: f'{v:g}')
    P.curve(T, E1, ACT, 7)
    P.curve(T, E0, SENSE, 7)
    c.text(654, 88, 'offset 1° per second', 30, ACT, True)
    c.text(940, 88, '0.05° per second', 30, SENSE, True)
    c.text(654, 598, 'error of the tilt in degrees', 28, GRY)
    save_png(c, P_ + 'G3_two_filters.png')

# FIGURE A3_part1_G4_observer.png
#        A3, part 1, "The momentum observer: a torque without a sensor" | Go deeper A3.G4
#        One joint: inertia 0.128 kg m2, friction 0.1 Nm s, gravity 3.53 Nm. A hand pushes with 4 Nm. Model error: 5 percent of the gravity
if do('observer'):
    I, B, TG, dt = 0.128, 0.1, 3.5316, 0.001
    r = np.random.default_rng(0)

    def run(K):
        q, w, s, res = -1.0, 0.0, 0.0, 0.0
        T_, E_, R_, p0 = [], [], [], 0.0
        for k in range(2000):
            t = k * dt
            a = min(1, t / 1.8)
            qr, vr = -1.0 + 1.6 * (3 * a * a - 2 * a**3), 1.6 * (6 * a - 6 * a * a) / 1.8 * (a < 1)
            ext = -4.0 * (1.0 < t < 1.4)
            tau = TG * c_(q) + 60 * (qr - q) + 5 * (vr - w) + r.normal() * 0.05
            w += dt * (tau + ext - B * w - TG * c_(q)) / I
            q += dt * w
            s += dt * (tau - B * w - 0.95 * TG * c_(q) + res)
            res = K * (I * w - p0 - s)
            T_.append(t)
            E_.append(ext)
            R_.append(res)
        return np.array(T_), np.array(E_), np.array(R_)

    W, H = 1240, 640
    c = sheet(W, H)
    P = Plot(c, (110, 90, 760, 440), (0.8, 1.8), (-5, 1))
    P.axes((0.8, 1.0, 1.2, 1.4, 1.6, 1.8), (-4, -2, 0), 'seconds', 'torque from outside, in Nm', fx=lambda v: f'{v:g}')
    for K, col in ((100, SENSE), (20, ACT)):
        T_, E_, R_ = run(K)
        P.curve(T_, R_, col, 6)
        i = np.where((T_ > 1) & (np.abs(R_) > 1.5))[0][0]
        print('observer K', K, 'alarm at 1.5 Nm after ms', round((T_[i] - 1) * 1000), 'rest error before', R_[900:990].mean().round(2))
    P.curve(T_, E_, INK, 4, 1, [10, 8])
    for i, (t1, t2, col) in enumerate((('true push', 'a hand, 4 Nm', INK), ('K = 100 per second', 'fast', SENSE), ('K = 20 per second', 'slow', ACT))):
        c.line([(905, 130 + 120 * i), (955, 130 + 120 * i)], col, 7, 1, [10, 9] if i == 0 else None)
        c.text(970, 140 + 120 * i, t1, 31, col, True)
        c.text(970, 176 + 120 * i, t2, 28, GRY)
    save_png(c, P_ + 'G4_observer.png')

# FIGURE A3_part1_G5_phase.png
#        A3, part 1, "Time of flight with waves: exact, but it repeats" | Go deeper A3.G5
if do('phase'):
    W, H = 1240, 620
    c = sheet(W, H)
    P = Plot(c, (110, 90, 1090, 400), (0, 9), (0, 360))
    P.axes(range(0, 10), (0, 90, 180, 270, 360), 'true distance in metres', 'measured phase in degrees')
    for f, col, w in ((100e6, ACT, 4), (20e6, SENSE, 7)):
        z = np.linspace(0, 9, 4000)
        U = c0 / 2 / f
        ph = (z / U % 1) * 360
        s = 0
        for i in np.r_[np.where(np.diff(ph) < 0)[0] + 1, len(z)]:
            P.curve(z[s:i], ph[s:i], col, w)
            s = i
        print('phase: MHz', f / 1e6, 'unambiguous m', round(U, 2))
    c.text(P.X(0.1), 588, '20 MHz: coarse, unique up to 7.5 m', 31, SENSE, True)
    c.text(P.X(4.6), 588, '', 31)
    c.text(1200, 48, '100 MHz: fine, repeats every 1.5 m', 31, ACT, True, 'r')
    save_png(c, P_ + 'G5_phase.png')

# FIGURE A3_part1_G6_returns_and_model.png
#        A3, part 1, "One beam, two surfaces, one wrong point" | Go deeper A3.G6
if do('returns'):
    W, H = 1240, 640
    c = Cv(W, H)
    panel(c, 0, 610, H, 'One beam, two echoes', 'half on a box at 3 m, half on a wall')
    t = np.linspace(2.0, 6, 900)
    sig = 0.30  # half length of the pulse in metres of distance
    ec = lambda d, a: a * np.exp(-((t - d) ** 2) / 2 / sig**2)
    for i, (d2, txt, col) in enumerate(((4.6, 'wall at 4.6 m: two peaks', GRN), (3.6, 'wall at 3.6 m: one wide peak', RED))):
        P = Plot(c, (60, 124 + 226 * i, 510, 160), (2, 6), (0, 1.75))
        s = ec(3.0, 1.0) + ec(d2, 0.8)
        P.curve(t, ec(3.0, 1.0), GRY, 3, 1, [8, 8])
        P.curve(t, ec(d2, 0.8), GRY, 3, 1, [8, 8])
        P.curve(t, s, col, 6)
        P.axes((2, 3, 4, 5, 6), (), 'metres' if i else '', grid=False)
        c.text(560, 150 + 226 * i, txt, 29, col, True, 'r')
        if i:
            m = t[s.argmax()]
            pk = t[1:-1][(s[1:-1] > s[:-2]) & (s[1:-1] > s[2:])]
            cen = (t * s).sum() / s.sum()
            print('returns: peaks', pk.round(2), 'centre of the wide peak', cen.round(2))
            c.text(P.X(cen) + 120, P.Y(0.66) + 32, 'the middle of the echo', 26, GRY)
            c.line([(P.X(cen), P.Y(0)), (P.X(cen), P.Y(1.1))], RED, 3, 1, [4, 9])
            c.text(P.X(cen) + 120, P.Y(0.66), f'reported: {cen:.1f} m', 28, INK, True)
    panel(c, 630, 610, H, 'A model of the sensor', 'an object stands at 4 m. What is reported?')
    z = np.linspace(0, 8, 1600)
    hit = np.exp(-((z - 4) ** 2) / 2 / 0.12**2) / 0.12 / math.sqrt(2 * pi)
    sh = np.where(z < 4, 0.6 * np.exp(-0.6 * z), 0) / (1 - math.exp(-0.6 * 4))
    mx = np.where(z > 7.92, 1 / 0.08, 0)
    rn = np.ones_like(z) / 8
    p = 0.72 * hit + 0.14 * sh + 0.06 * mx + 0.08 * rn
    P = Plot(c, (670, 150, 540, 340), (0, 8), (0, 2.6))
    P.axes((0, 2, 4, 6, 8), (), 'reported distance in metres', grid=False)
    z2 = z[z <= 7.92]
    P.curve(z2, p[z <= 7.92], THINK, 6)
    c.line([P.P((7.96, 0)), P.P((7.96, 0.06 / 0.08))], THINK, 8)
    print('model: sum', np.trapezoid(p, z).round(3), 'highest', p.max().round(2))
    for n, x, y, tx, ty in ((1, 4.75, 2.1, 0, 0), (2, 1.2, 0.42, 0, 0), (3, 7.45, 0.72, 0, 0), (4, 5.9, 0.26, 0, 0)):
        c.circ(P.X(x), P.Y(y), 24, fill=WHITE, stroke=THINK, w=5)
        c.text(P.X(x), P.Y(y) + 11, str(n), 32, THINK, True, 'c')
    c.text(1210, 598, 'likely = high', 28, GRY, False, 'r')
    save_png(c, P_ + 'G6_returns_and_model.png')

# FIGURE A3_part1_G7_ramps.png
#        A3, part 1, "A rising frequency turns distance into a tone" | Go deeper A3.G7
if do('ramps'):
    W, H = 1240, 640
    c = Cv(W, H)
    panel(c, 0, 700, H, 'The frequency climbs again and again')
    P = Plot(c, (120, 110, 550, 400), (0, 3.0), (0, 1.25))
    d = 0.26
    for k in range(3):
        P.curve([k, k + 0.9], [0.1, 1.0], SENSE, 7)
        P.curve([k + d, k + 0.9 + d], [0.1, 1.0], ACT, 7)
    P.axes((), (), '', '', grid=False)
    c.text(670, 542, 'time', 29, INK, False, 'r')
    c.text(120, 98, 'frequency', 29, INK)
    c.text(24, 552, 'sent', 32, SENSE, True)
    c.text(110, 552, 'echo, a little later', 32, ACT, True)
    x = 0.62
    ys, ye = 0.1 + x, 0.1 + (x - d)
    c.arrow(P.X(x), P.Y((ys + ye) / 2), P.X(x), P.Y(ys) + 3, INK, 4, 14)
    c.arrow(P.X(x), P.Y((ys + ye) / 2), P.X(x), P.Y(ye) - 3, INK, 4, 14)
    c.text(24, 598, 'The gap between the two lines gives the distance.', 29, INK)
    panel(c, 720, 520, H, 'From ramp to ramp', 'the wave of the gap, four times')
    a0 = 0.6
    for k in range(4):
        y = 190 + 104 * k
        c.line([(800, y), (1130, y)], LINE, 2)
        X_ = np.linspace(0, 1, 200)
        c.line([(800 + 330 * q, y - 36 * math.sin(2 * pi * 2.2 * q + a0 + k * 0.75)) for q in X_], THINK, 5)
        c.text(744, y + 10, str(k + 1), 32, GRY, True)
        px = (pi / 2 - a0 - k * 0.75 + 2 * pi) / (2 * pi * 2.2)
        c.circ(800 + 330 * px, y - 36, 9, fill=RED)
        c.text(1150, y + 10, f'{k*43}°', 30, RED, True)
    c.text(744, 598, 'The wave shifts: the object moves.', 29, INK)
    save_png(c, P_ + 'G7_ramps.png')

# FIGURE A3_part1_G8_threshold.png
#        A3, part 1, "Moving the threshold moves both errors" | Go deeper A3.G8
#        Echo strength: normal distribution, mean 0 without and 2 with an object, spread 1. Two independent sensors of the same quality
if do('roc'):
    from scipy.stats import norm

    W, H = 1240, 640
    c = Cv(W, H)
    panel(c, 0, 610, H, 'One sensor, one threshold')
    x = np.linspace(-3.4, 5.4, 400)
    P = Plot(c, (40, 110, 540, 330), (-3.4, 5.4), (0, 0.44))
    th = 1.0
    for m, col in ((0, GRY), (2, SENSE)):
        y = norm.pdf(x, m)
        P.curve(x, y, col, 6)
        s = x >= th if m == 0 else x <= th
        poly(c, [P.P((x[s][0], 0))] + [P.P(q) for q in zip(x[s], y[s])] + [P.P((x[s][-1], 0))], RED if m == 0 else ACT, 0.45)
    c.line([P.P((th, 0)), P.P((th, 0.44))], INK, 5)
    P.axes((), (), 'strength of the echo', grid=False)
    c.text(P.X(-3.2), P.Y(0.40), 'nothing there', 30, GRY, True)
    c.text(P.X(5.3), P.Y(0.40), 'object there', 30, SENSE, True, 'r')
    c.text(24, 560, 'left of the line, with object: missed', 29, ACT, True)
    c.text(24, 598, 'right of the line, nothing there: false alarm', 29, RED, True)
    panel(c, 630, 610, H, 'Move the threshold')
    P = Plot(c, (740, 110, 460, 400), (0, 0.5), (0.5, 1.0))
    P.axes((0, 0.1, 0.2, 0.3, 0.4, 0.5), (0.5, 0.6, 0.7, 0.8, 0.9, 1.0), 'false alarms', '', fx=lambda v: f'{v*100:.0f}%', fy=lambda v: f'{v*100:.0f}%')
    ths = np.linspace(-2, 6, 400)
    P.curve(norm.sf(ths), norm.sf(ths - 2), SENSE, 6)
    s2 = math.sqrt(2)
    P.curve(norm.sf(ths / s2), norm.sf((ths - 4) / s2), THINK, 6)
    f1, h1 = norm.sf(th), norm.sf(th - 2)
    pts = (('one sensor', f1, h1, SENSE), ('or', 1 - (1 - f1) ** 2, 1 - (1 - h1) ** 2, ACT), ('and', f1**2, h1**2, ACT))
    for n, a, b, col in pts:
        c.circ(P.X(a), P.Y(b), 12, fill=col)
        print('roc:', n, 'false alarms', round(a, 3), 'found', round(b, 3))
    i = np.argmin(np.abs(norm.sf(ths / s2) - f1))
    print('roc: both strengths added, same false alarms', round(norm.sf(ths[i] / s2), 3), 'found', round(norm.sf((ths[i] - 4) / s2), 3))
    c.text(P.X(pts[0][1]) + 20, P.Y(pts[0][2]) + 34, 'one sensor', 29, SENSE, True)
    c.text(P.X(0.30), P.Y(0.888), 'two, “or”', 29, ACT, True)
    c.text(P.X(0.13), P.Y(0.695), 'two, “and”', 29, ACT, True)
    c.text(P.X(0.16), P.Y(0.555), 'both strengths added', 29, THINK, True)
    c.text(744, 98, 'objects found', 28, GRY)
    save_png(c, P_ + 'G8_threshold.png')

# FIGURE A3_part1_G9_shape_from_colours.png
#        A3, part 1, "Three lamps, one surface" | Go deeper A3.G9
#        A hexagon nut is pressed 0.6 mm into a gel; three lamps; matt surface; noise 1 percent; the slopes and the height are calculated back from the colours
if do('colours'):
    n = 240
    px = 16.0 / n  # mm per pixel
    yy, xx = (np.mgrid[0:n, 0:n] - n / 2 + 0.5) * px
    hexd = np.max([np.abs(xx * math.cos(a) + yy * math.sin(a)) for a in np.radians((0, 60, 120))], axis=0)
    body = ((hexd < 5.0) & (np.hypot(xx, yy) > 2.6)).astype(float)
    h = cv2.GaussianBlur(body * 0.6, (0, 0), 0.45 / px)
    gy_, gx_ = np.gradient(h, px)
    Nn = np.dstack([-gx_, -gy_, np.ones_like(h)])
    Nn /= np.linalg.norm(Nn, axis=2, keepdims=True)
    L = np.array([(c_(a) * c_(math.radians(40)), s_(a) * c_(math.radians(40)), s_(math.radians(40))) for a in np.radians((90, 210, 330))])
    r = np.random.default_rng(0)
    I_ = np.clip(Nn @ L.T, 0, None) + r.normal(size=(n, n, 3)) * 0.01
    M = I_ @ np.linalg.inv(L).T
    M /= np.linalg.norm(M, axis=2, keepdims=True)
    p, q = -M[..., 0] / M[..., 2], -M[..., 1] / M[..., 2]
    fx, fy = np.meshgrid(np.fft.fftfreq(n, px), np.fft.fftfreq(n, px))
    den = (2 * pi) ** 2 * (fx**2 + fy**2)
    den[0, 0] = 1
    Z = (-2j * pi * fx * np.fft.fft2(p) - 2j * pi * fy * np.fft.fft2(q)) / den
    Z[0, 0] = 0
    z = np.real(np.fft.ifft2(Z))
    z -= z[:12].mean()
    print('colours: height max true', h.max().round(3), 'found', z.max().round(3), 'rms error mm', np.sqrt(np.mean((z - h) ** 2)).round(4))
    W, H = 1240, 560
    c = Cv(W, H)
    for i, (a, b) in enumerate((('What the camera sees', 'three lamps, three colours'), ('Slopes, calculated', 'grey = flat'), ('Height, calculated', 'cut through the middle'))):
        panel(c, i * 420, 400, H, a, b, sz=33)
    a = c.arr()
    im1 = np.clip(I_ / I_.max() * 255, 0, 255).astype(np.uint8)
    im2 = np.clip((M * [0.9, 0.9, 0] + 0.5) * 255, 0, 255)
    im2 = np.repeat(np.clip(128 + 150 * (M[..., :1] * 0.7 + M[..., 1:2] * 0.7), 0, 255), 3, axis=2).astype(np.uint8)
    for i, im in enumerate((im1, im2)):
        a[116:476, i * 420 + 20 : i * 420 + 380] = cv2.resize(im, (360, 360), interpolation=cv2.INTER_CUBIC)
    c = from_arr(a)
    P = Plot(c, (930, 150, 280, 250), (-8, 8), (-0.1, 0.8))
    P.axes((-8, 0, 8), (0, 0.6), '', 'mm', fy=lambda v: f'{v:g}')
    P.curve(xx[n // 2], h[n // 2], GRY, 9, 0.7)
    P.curve(xx[n // 2], z[n // 2], ACT, 4)
    c.text(930, 476, 'true', 29, GRY, True)
    c.text(1000, 476, 'calculated', 29, ACT, True)
    c.text(24, 526, '1. picture in three colours', 29, INK, True)
    c.text(444, 526, '2. three numbers, one slope', 29, INK, True)
    c.text(864, 526, '3. add up the slopes', 29, INK, True)
    save_png(c, P_ + 'G9_shape_from_colours.png')

# FIGURE A3_part1_G10_sky.png
#        A3, part 1, "DOP: geometry as a number" | Go deeper A3.G10
if do('sky'):
    OPEN = ([75, 50, 45, 40, 35, 30, 25, 20], [30, 100, 200, 290, 340, 60, 150, 250])
    STREET = ([75, 62, 50, 38, 55], [170, 8, 352, 5, 187])
    W, H = 1240, 640
    c = Cv(W, H)
    for i, (n, s) in enumerate((('Open sky', OPEN), ('Street from south to north', STREET))):
        x = i * 630
        panel(c, x, 610, H, n)
        o, R = (x + 232, 350), 178
        c.circ(*o, R, fill=WHITE, stroke=GRY, w=3)
        for e in (30, 60):
            c.circ(*o, R * (1 - e / 90), stroke=LINE, w=2)
        if i:
            k = c.c
            for sg in (1, -1):
                k.new_sub_path()
                a = math.acos(0.30)
                k.arc(o[0], o[1], R, -a if sg > 0 else pi - a, a if sg > 0 else pi + a)
                k.close_path()
                c.col((0.70, 0.75, 0.79), 0.9)
                k.fill()
        for t, dx, dy in (('N', 0, -R - 12), ('S', 0, R + 36), ('E', R + 20, 10), ('W', -R - 22, 10)):
            c.text(o[0] + dx, o[1] + dy, t, 29, GRY, True, 'c')
        el, az = np.radians(s[0]), np.radians(s[1])
        for e, a in zip(el, az):
            q = R * (1 - e / (pi / 2))
            c.circ(o[0] + q * math.sin(a), o[1] - q * math.cos(a), 13, fill=ACT, stroke=WHITE, w=3)
        G_ = np.c_[-np.cos(el) * np.sin(az), -np.cos(el) * np.cos(az), -np.sin(el), np.ones(len(el))]
        Q = np.sqrt(np.diag(np.linalg.inv(G_.T @ G_)))
        print('sky:', n, 'E N U clock', Q.round(2), 'HDOP', np.hypot(Q[0], Q[1]).round(2), 'VDOP', Q[2].round(2))
        for j, (t, v) in enumerate(zip(('east', 'north', 'up'), Q)):
            y = 190 + 118 * j
            c.text(x + 476, y, t, 29, GRY)
            c.text(x + 476, y + 52, f'{v:.1f}', 50, RED if v > 4 else INK, True)
    save_png(c, P_ + 'G10_sky.png')

# FIGURE A3_part1_G10_waves.png
#        A3, part 1, "RTK: find the whole number of waves" | Go deeper A3.G10
if do('waves'):
    W, H = 1240, 620
    c = Cv(W, H)
    lam = 0.1903
    tr = np.array((0.31, 0.27))
    D1 = np.radians((62, 118, 12))

    def cand(m):
        """the crossings of the first two families of lines within half a metre; with m = 3 only those within 2 cm of a line of the third satellite"""
        u = [np.array((c_(d), s_(d))) for d in D1]
        A = np.linalg.inv(np.array(u[:2]))
        P_c = [tr + A @ (np.array((a, b)) * lam) for a in range(-6, 7) for b in range(-6, 7)]
        P_c = [q for q in P_c if np.hypot(*(q - tr)) < 0.5]
        off = lambda q: abs(((q - tr) @ u[2]) / lam - round(((q - tr) @ u[2]) / lam)) * lam
        return P_c if m == 2 else [q for q in P_c if off(q) < 0.02]

    for i, (n, sub, D, m) in enumerate((('Two satellites', '19 candidates within half a metre', D1, 2), ('Three satellites', '5 are left, if 2 cm of error are allowed', D1, 3))):
        x = i * 630
        panel(c, x, 610, H, n, sub)
        k = c.c
        k.save()
        k.rectangle(x + 4, 104, 602, 512)
        k.clip()
        S = 430.0
        o = np.array((x + 170, 480))
        X = lambda p: (o[0] + p[0] * S, o[1] - p[1] * S)
        for d, col in list(zip(D, (SENSE, ACT, THINK)))[:m]:
            u = np.array((c_(d), s_(d)))
            v = np.array((-s_(d), c_(d)))
            base = tr @ u
            for j in range(-9, 10):
                q = u * (base + j * lam)
                c.line([X(q - 3 * v), X(q + 3 * v)], col, 3.5, 0.8)
        c.circ(*X(tr), 0.5 * S, stroke=INK, w=3)
        for q in cand(m):
            c.circ(*X(q), 11, fill=INK if np.hypot(*(q - tr)) > 1e-6 else GRN)
        c.circ(*X(tr), 21, stroke=GRN, w=6)
        k.restore()
    print('waves: candidates within 0.5 m with two satellites', len(cand(2)), 'with three, 2 cm allowed', len(cand(3)))
    save_png(c, P_ + 'G10_waves.png')

# FIGURE A3_part1_G10_messages.png
#        A3, part 1, "Radio ranging: two clocks that run differently" | Go deeper A3.G10
#        Not to scale: the flight takes 33 ns for 10 m, the reply 300 us
if do('messages'):
    W, H = 1240, 640
    c = Cv(W, H)
    c0_ = 299792458.0
    tf, D = 10 / c0_, 300e-6
    for ea, eb in ((0, 20e-6), (-10e-6, 10e-6), (20e-6, 40e-6)):  # clock errors of robot and anchor
        R1, D1_, R2, D2_ = (2 * tf + D) * (1 + ea), D * (1 + eb), (2 * tf + D) * (1 + eb), D * (1 + ea)
        two = (R1 - D1_) / 2
        three = (R1 * R2 - D1_ * D2_) / (R1 + R2 + D1_ + D2_)
        print('messages: clock errors ppm', ea * 1e6, eb * 1e6, 'error of the distance with two messages m', round((two - tf) * c0_, 3), 'with three mm', round((three - tf) * c0_ * 1000, 3))
    for i, (n, sub, ts) in enumerate((('Two messages', 'question, answer', (0.06, 0.24, 0.58, 0.76)), ('Three messages', 'question, answer, answer to the answer', (0.02, 0.14, 0.38, 0.50, 0.74, 0.86)))):
        x = i * 630
        panel(c, x, 610, H, n, sub)
        xa, xb = x + 170, x + 440
        y = lambda t: 160 + 460 * t
        for q, l, col in ((xa, 'robot', SENSE), (xb, 'anchor', THINK)):
            c.line([(q, y(0) - 6), (q, y(0.94))], LINE, 5)
            c.text(q, y(0) - 18, l, 30, col, True, 'c')
        for j in range(0, len(ts), 2):
            a, b = ((xa, y(ts[j])), (xb, y(ts[j + 1]))) if j % 4 == 0 else ((xb, y(ts[j])), (xa, y(ts[j + 1])))
            col = SENSE if j % 4 == 0 else THINK
            c.line([a, b], col, 6)
            c.circ(*b, 11, fill=col)
        br = [(xa, -1, ts[0], ts[3], 'R₁', SENSE), (xb, 1, ts[1], ts[2], 'D₁', THINK)]
        if i:
            br += [(xb, 1, ts[2], ts[5], 'R₂', THINK), (xa, -1, ts[3], ts[4], 'D₂', SENSE)]
        for q, sg, a, b, l, col in br:
            w = 26
            c.line([(q + sg * w, y(a) + 9), (q + sg * w, y(b) - 9)], col, 12)
            c.text(q + sg * 48, y((a + b) / 2) + 12, l, 38, col, True, 'l' if sg > 0 else 'r')
    save_png(c, P_ + 'G10_messages.png')
