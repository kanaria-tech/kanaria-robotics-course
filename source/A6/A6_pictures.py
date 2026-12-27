"""Still pictures of lecture A6. The curves and maps come from A6/A6_model.py, A6/A6_maps.py and A6/A6_numbers.py.

    .venv/bin/python A6/A6_maps.py                 first (1 minute)
    .venv/bin/python A6/A6_pictures.py             all pictures
    .venv/bin/python A6/A6_pictures.py margins     one"""

import sys

from A6_draw import *
from A6_numbers import limit_delay, loop, margins
from PIL import Image

which = sys.argv[1:]
do = lambda n: not which or n in which
L3 = np.array(LOADS)
M = np.load(ROOT + '/A6/intermediate/A6_maps.npz')
def map_axes(c, x, y, w, h, D1=100, ticks=(0.25, 0.5, 1, 2, 4), ylab=True):
    X = lambda s: x + w * math.log2(s / 0.25) / 4
    Y = lambda ms: y + h * (1 - ms / D1)
    c.line([(x, y), (x, y + h), (x + w, y + h)], INK, 3)
    for s in ticks:
        c.line([(X(s), y + h), (X(s), y + h + 8)], INK, 3)
        c.text(X(s), y + h + 40, f'{s:g}', 30, INK, False, 'c')
    for ms in range(0, D1 + 1, 20):
        c.line([(x - 8, Y(ms)), (x, Y(ms))], INK, 3)
        c.text(x - 16, Y(ms) + 10, str(ms), 30, INK, False, 'r')
    return X, Y


def border(ok, axis_s, lo=False):
    """for each delay the largest (or smallest) strength that works, or nan"""
    out = []
    for r in ok:
        s = axis_s[r]
        out.append(np.nan if not len(s) else s.min() if lo else s.max())
    return np.array(out)


# FIGURE A6_topic2_read_curve.png   the curve of the 1 kg arm of the exercise with the four numbers marked
if do('read'):
    o = run(load=1.0, delay=0.02)
    t, q = o['t'], o['q'][:, 0]
    f = facts(o)
    c = Cv(W, 640)
    c.rrect(0, 0, W, 640, 18, fill=LT)
    X, Y = scale(80, 60, 1110, 480, 0, 8, -12.5, 5)
    c.rrect(80, Y(2), 1110, Y(-2) - Y(2), 2, fill=(0.80, 0.91, 0.84))
    target(c, 80, 1190, Y(0))
    axes(c, 80, 60, 1110, 480)
    for v in (-10, -5, 0):
        c.text(70, Y(v) + 10, mi(f'{v}°'), 30, GRY, False, 'r')
    for s in range(0, 9, 2):
        c.text(X(s), 580, f'{s} s', 30, GRY, False, 'c')
    curve(c, X, Y, t, q, 0, len(t) - 1, ACT, 6)
    c.text(1185, Y(2) - 12, 'band of 2° around the target', 30, (0.10, 0.42, 0.24), False, 'r')
    k = int(q[:2000].argmin())
    c.arrow(X(t[k]) + 2, Y(0) + 4, X(t[k]) + 2, Y(q[k]) - 4, INK, 4, 18)
    c.text(X(t[k]) + 66, Y(-10.6), '1 sinks by', 32, INK, True)
    c.text(X(t[k]) + 66, Y(-10.6) + 34, f'{-q[k]:.1f}° under the load', 32, INK)
    k2 = 2000 + int(q[2000:].argmin())
    c.arrow(X(t[k2]), Y(0) + 4, X(t[k2]), Y(q[k2]) - 4, INK, 4, 18)
    c.text(X(t[k2]) - 14, Y(-6.9), f'… and by {-q[k2]:.1f}°', 32, INK, False, 'r')
    c.text(X(t[k2]) - 14, Y(-6.9) + 34, 'after the push', 32, INK, False, 'r')
    k3 = int(q.argmax())
    c.line([(X(t[k3]), Y(q[k3])), (X(t[k3]) + 30, Y(4.05))], INK, 3)
    c.text(X(t[k3]) + 38, Y(4.1) + 10, f'2 swings {q[k3]:.1f}° past the target', 32, INK, True)
    b = 4.0 + float(f['back'][0])
    yb = Y(-3.4)
    c.line([(X(4.0), yb - 14), (X(4.0), yb + 14)], INK, 4)
    c.line([(X(b), yb - 14), (X(b), yb + 14)], INK, 4)
    c.line([(X(4.0), yb), (X(b), yb)], INK, 4)
    c.text(X(b) + 18, yb + 10, f'3 stays within 2° after {b - 4:.2f} s', 32, INK, True)
    c.text(X(0.5), Y(0) - 22, 'load', 30, GRY, False, 'c')
    c.text(X(4.0), Y(2) - 14, 'push', 30, GRY, False, 'c')
    c.text(X(5.05), Y(-9.4), f'4 largest torque: {float(f["effort"][0]):.1f} of 12 Nm', 32, INK, True)
    c.text(X(5.05), Y(-9.4) + 36, '(not in this curve)', 30, GRY)
    save(c, 'A6_topic2_read_curve.png')

# FIGURE A6_topic3_map_one.png   strength and age of the data for the empty hand
# FIGURE A6_topic3_map_three.png   the same for three loads; green: all three work
# FIGURE A6_topic6_one_test.png   one test is one point of the map
# FIGURE A6_topic6_margins.png   the margins of the delivered setting as arrows
if do('maps') or do('margins'):
    S, D, OK = M['S'], M['D'], M['W']
    n = 100

    # one arm
    c = Cv(W, 640)
    c.rrect(0, 0, W, 640, 18, fill=LT)
    x, y, w, h = 130, 60, 1070, 470
    e = OK[0]
    field(c, x, y, w, h, regions([(~e, ONE_H), (e, ALL)], w, h))
    X, Y = map_axes(c, x, y, w, h)
    c.text(X(0.42), Y(25), 'passes the test', 40, (0.08, 0.38, 0.22), True, 'c')
    c.text(X(2.0), Y(75), 'fails the test', 40, (0.62, 0.17, 0.07), True, 'c')
    c.circ(X(1), Y(20), 13, fill=INK, stroke=WHITE, w=3)
    c.text(X(1) + 22, Y(20) + 11, 'as delivered', 30, INK, True)
    c.text(x + w, 620, 'strength of all corrections', 30, INK, False, 'r')
    c.text(x + 10, 44, 'age of the data in ms', 30, INK)
    save(c, 'A6_topic3_map_one.png')

    def base():
        c = Cv(W, 640)
        c.rrect(0, 0, W, 640, 18, fill=LT)
        all3, fails_e, fails_h = OK.all(0), ~OK[0], ~OK[2]
        field(c, x, y, w, h, regions([(fails_e & ~fails_h, ONE_E), (fails_h & ~fails_e, ONE_H), (all3, ALL)], w, h))
        X, Y = map_axes(c, x, y, w, h)
        c.text(x + w, 620, 'strength of all corrections', 30, INK, False, 'r')
        c.text(x + 10, 44, 'age of the data in ms', 30, INK)
        return c, X, Y

    c, X, Y = base()
    c.text(X(1.15), Y(14), 'all three work', 40, (0.08, 0.38, 0.22), True, 'c')
    c.text(X(1.3), Y(62), 'the empty', 38, KTEXT, True, 'c')
    c.text(X(1.3), Y(62) + 42, 'hand fails', 38, KTEXT, True, 'c')
    c.text(X(0.365), Y(27), 'the 1 kg', 38, (0.62, 0.17, 0.07), True, 'c')
    c.text(X(0.365), Y(27) + 42, 'hand fails', 38, (0.62, 0.17, 0.07), True, 'c')
    c.text(X(1), Y(88), 'both fail', 36, (0.30, 0.35, 0.40), True, 'c')
    save(c, 'A6_topic3_map_three.png')

    c = Cv(W, 640)
    c.rrect(0, 0, W, 640, 18, fill=LT)
    c.rrect(x, y, w, h, 2, fill=WHITE)
    X, Y = map_axes(c, x, y, w, h)
    c.text(x + w, 620, 'strength of all corrections', 30, INK, False, 'r')
    c.text(x + 10, 44, 'age of the data in ms', 30, INK)
    c.circ(X(1), Y(20), 17, fill=GRN, stroke=WHITE, w=3)
    c.text(X(1) + 30, Y(20) + 11, 'tested today: works', 34, (0.10, 0.42, 0.24), True)
    for s, d_ in ((0.6, 45), (1.8, 45), (0.45, 12), (2.6, 15), (1.05, 70), (0.4, 80), (2.5, 80)):
        c.text(X(s), Y(d_) + 14, '?', 60, (0.72, 0.77, 0.81), True, 'c')
    save(c, 'A6_topic6_one_test.png')

    c, X, Y = base()
    me, mh = margins(0.0, 1.0, 0.02), margins(1.0, 1.0, 0.02)
    p = (X(1), Y(20))
    up = min(margins(m, 1.0, 0.02)['more'] for m in LOADS) * 1000
    st = min(margins(m, 1.0, 0.02)['up'] for m in LOADS)
    hi = float(border(OK[0], S)[int(np.argmin(abs(D - 0.02)))])
    lo = float(border(OK[2], S, True)[int(np.argmin(abs(D - 0.02)))])
    col = OK.all(0)[:, int(np.argmin(abs(S - 1)))]
    top = 1000 * float(D[col].max())
    print('margins from the model:', {k: round(v, 3) for k, v in me.items()}, {k: round(v, 3) for k, v in mh.items()}, '| on the map: up to strength', round(hi, 2), 'down to', round(lo, 2), 'up to', top, 'ms')
    c.arrow(p[0] + 16, p[1], X(hi), p[1], INK, 7, 24)
    c.arrow(p[0] - 16, p[1], X(lo), p[1], INK, 7, 24)
    c.arrow(p[0], p[1] - 16, p[0], Y(top), INK, 7, 24)
    c.circ(*p, 17, fill=GRN, stroke=WHITE, w=3)
    c.text(X(1.62), p[1] + 42, f'{math.floor(10 * hi) / 10:.1f} times as strong', 34, INK, True, 'c')
    c.text(X(0.735), p[1] + 42, f'{math.ceil(100 * lo) / 100:.2f} times', 34, INK, True, 'c')
    c.text(p[0] + 22, Y(33), f'{top - 20:.0f} ms later', 34, INK, True)
    c.text(X(1.42), Y(62), 'the empty', 36, KTEXT, True, 'c')
    c.text(X(1.42), Y(62) + 40, 'hand fails', 36, KTEXT, True, 'c')
    c.text(X(0.365), Y(60), 'the 1 kg', 36, (0.62, 0.17, 0.07), True, 'c')
    c.text(X(0.365), Y(60) + 40, 'hand fails', 36, (0.62, 0.17, 0.07), True, 'c')
    save(c, 'A6_topic6_margins.png')

# FIGURE A6_topic3_slow_loop.png   the true angle and what a program sees that looks every 50 ms
if do('slow'):
    c = Cv(W, 560)
    c.rrect(0, 0, W, 560, 18, fill=LT)
    X, Y = scale(60, 70, 1130, 400, 0, 0.6, -1.15, 1.15)
    tt = np.linspace(0, 0.6, 601)
    v = np.sin(2 * math.pi * tt / 0.5)
    axes(c, 60, 70, 1130, 400)
    c.line([(X(a), Y(b)) for a, b in zip(tt, v)], ACT, 6)
    st = [(X(0), Y(0))]
    for k in range(12):
        z = math.sin(2 * math.pi * k * 0.05 / 0.5)
        st += [(X(0.05 * k), Y(z)), (X(0.05 * (k + 1)), Y(z))]
        c.circ(X(0.05 * k), Y(z), 8, fill=THINK)
    c.line(st, THINK, 5)
    c.line([(X(a), Y(math.sin(2 * math.pi * (a - 0.025) / 0.5))) for a in tt[25:]], GRY, 4, 1, [4, 11])
    c.text(X(0.262), Y(-0.55), 'the arm', 34, ACT, True, 'r')
    c.text(X(0.215), Y(0.95), 'what the program knows', 34, THINK, True)
    c.text(X(0.215), Y(0.95) + 40, 'grey: its average, 25 ms late', 32, GRY)
    c.text(X(0.6), 520, '0.6 s', 30, GRY, False, 'r')
    c.text(X(0), 520, 'a look every 50 ms', 30, GRY)
    save(c, 'A6_topic3_slow_loop.png')

# FIGURE A6_topic4_four_kinds.png   four kinds of disturbance as small curves
if do('kinds'):
    c = Cv(W, 600)
    r = np.random.default_rng(4)
    items = [('It stays', 'a load in the hand', SENSE), ('It is short', 'somebody bumps against it', ACT), ('It shakes', 'an engine, a rough floor', THINK), ('It is not there', 'the sensor reports something false', GRY)]
    tt = np.linspace(0, 1, 400)
    cur = [np.where(tt > 0.25, 0.75, 0.0), np.where((tt > 0.35) & (tt < 0.42), 0.95, 0.0), 0.62 * np.sin(2 * math.pi * 7 * tt), None]
    for i, (a, b, col) in enumerate(items):
        x, y = (i % 2) * 630, (i // 2) * 305
        panel(c, x, y, 610, 290, a, b, col if col != GRY else INK)
        X, Y = scale(x + 30, y + 110, 550, 150, 0, 1, -1, 1)
        c.line([(X(0), Y(0)), (X(1), Y(0))], LINE, 3)
        if cur[i] is None:
            z = r.normal(size=90) * 0.33
            for a_, b_ in zip(np.linspace(0, 1, 90), z):
                c.circ(X(a_), Y(b_), 5, fill=GRY)
        else:
            c.line([(X(a_), Y(b_)) for a_, b_ in zip(tt, cur[i])], col, 6)
    save(c, 'A6_topic4_four_kinds.png')

# FIGURE A6_topic4_shaking.png   the arm with 0.5 kg shaken slowly, in its own rhythm and fast, with and without control
if do('shaking'):
    c = Cv(W, 640)
    for i, (hz, t1, t2) in enumerate(((0.3, '0.3 times per second', 'slow: control wins'), (4.0, '4 times per second', 'control makes it worse'), (20.0, '20 times per second', 'no difference'))):
        x = i * 420
        o = run(load=0.5, delay=0.02, shake=0.5, shake_hz=hz, push=0, T=12.0 if hz > 1 else 20.0, load_at=0.0)
        n = round(2 / hz / DT)
        q = o['q'][-n:, 0] - o['q'][-n:, 0].mean()
        J, w = float(inertia(0.5)), 2 * math.pi * hz
        free = deg(0.5 / math.hypot(J * w * w, FRICTION * w))
        panel(c, x, 0, 400, 640, t1, '', INK)
        X, Y = scale(x + 30, 100, 340, 330, 0, n, -1.55 * free, 1.55 * free)
        c.line([(X(0), Y(0)), (X(n), Y(0))], LINE, 3)
        ph = math.atan2(-(FRICTION * w), -J * w * w)
        t_ = o['t'][-n:]
        z = free * np.sin(w * t_ + ph)
        c.line([(X(k), Y(z[k])) for k in range(0, n, max(1, n // 200))], GRY, 5, 1, [4, 11])
        c.line([(X(k), Y(q[k])) for k in range(0, n, max(1, n // 200))], ACT, 6)
        amp = np.ptp(q) / 2
        ratio = amp / free
        dg = 1 if free > 1 else 2 if free > 0.05 else 3
        c.text(x + 30, 490, f'without control: ±{free:.{dg}f}°', 32, GRY, True)
        c.text(x + 30, 535, f'with control: ±{amp:.{dg}f}°', 32, ACT, True)
        c.text(x + 30, 600, t2, 32, INK, True)
        print('shaking', hz, 'free', round(free, 3), 'with', round(amp, 3), 'ratio', round(ratio, 3))
    save(c, 'A6_topic4_shaking.png')


def ratio(f, m=0.5, s=1.0, d=0.02):
    return 1 / np.abs(1 + loop(2 * math.pi * f, m, s, d))


# FIGURE A6_topic4_three_zones.png   angle with control divided by angle without control, over the rhythm of the shaking
# FIGURE A6_topic4_waterbed.png   the same for strength 1 and 3
if do('zones'):
    f = np.geomspace(0.1, 40, 500)
    tick = (0.1, 0.3, 1, 3, 10, 30)

    def frame(hi):
        c = Cv(W, 620)
        c.rrect(0, 0, W, 620, 18, fill=LT)
        x, y, w, h = 90, 70, 1110, 440
        X = lambda v: x + w * math.log(v / 0.1) / math.log(400)
        Y = lambda v: y + h * (1 - v / hi)
        return c, x, y, w, h, X, Y

    r1 = ratio(f)
    one = f[np.where((r1[:-1] < 1) & (r1[1:] >= 1))[0][0]]
    c, x, y, w, h, X, Y = frame(1.75)
    c.rrect(X(0.1), y, X(one) - X(0.1), h, 1, fill=(0.80, 0.91, 0.84))
    c.rrect(X(one), y, X(15) - X(one), h, 1, fill=ONE_H)
    c.rrect(X(15), y, X(40) - X(15), h, 1, fill=NONE)
    c.line([(x, Y(1)), (x + w, Y(1))], INK, 3, 1, [4, 11])
    axes(c, x, y, w, h)
    c.line([(X(a), Y(b)) for a, b in zip(f, r1)], ACT, 7)
    c.text(X(0.115), Y(1.58), 'slow: held', 36, (0.08, 0.38, 0.22), True)
    c.text(X((one * 15) ** 0.5), Y(1.58), 'its own rhythm: worse', 36, (0.62, 0.17, 0.07), True, 'c')
    c.text(X(24.5), Y(0.62), 'fast: no', 34, (0.30, 0.35, 0.40), True, 'c')
    c.text(X(24.5), Y(0.62) + 40, 'difference', 34, (0.30, 0.35, 0.40), True, 'c')
    c.text(X(0.115), Y(1.0) - 14, 'as without control', 30, INK)
    for v in tick:
        c.text(X(v), 552, f'{v:g}', 30, INK, False, 'c')
    for v in (0.5, 1, 1.5):
        c.text(x - 12, Y(v) + 10, f'{v:g}', 30, INK, False, 'r')
    c.text(x + w, 596, 'shakes per second', 30, INK, False, 'r')
    c.text(x, 46, 'angle with control, divided by the angle without control', 32, INK, True)
    save(c, 'A6_topic4_three_zones.png')
    print('zones: crosses 1 at', round(one, 2), 'Hz, worst', r1.max().round(2), 'at', f[r1.argmax()].round(1), 'Hz; at 15 Hz', ratio(np.array([15.0])).round(2))
    r3 = ratio(f, s=3.0)
    c, x, y, w, h, X, Y = frame(3.4)
    c.line([(x, Y(1)), (x + w, Y(1))], INK, 3, 1, [4, 11])
    for r_, col, al in ((r3, THINK, 0.20), (r1, ACT, 0.25)):
        up = [(X(a), Y(max(b, 1))) for a, b in zip(f, r_)]
        c.line(up + [(X(f[-1]), Y(1)), (X(f[0]), Y(1))], col, 1, al, None, True, col)
    axes(c, x, y, w, h)
    c.line([(X(a), Y(b)) for a, b in zip(f, r1)], ACT, 7)
    c.line([(X(a), Y(b)) for a, b in zip(f, r3)], THINK, 7, 1, [18, 12])
    c.text(X(2.3), Y(1.62), 'strength 1', 36, ACT, True, 'c')
    c.text(X(5.2), Y(2.75), 'strength 3', 36, THINK, True, 'r')
    c.text(X(0.115), Y(0.36), 'pressed down here …', 34, INK, True)
    c.text(X(39), Y(2.95), '… it comes', 34, INK, True, 'r')
    c.text(X(39), Y(2.95) + 40, 'up here', 34, INK, True, 'r')
    for v in tick:
        c.text(X(v), 552, f'{v:g}', 30, INK, False, 'c')
    for v in (1, 2, 3):
        c.text(x - 12, Y(v) + 10, f'{v:g}', 30, INK, False, 'r')
    c.text(x + w, 596, 'shakes per second', 30, INK, False, 'r')
    c.text(x, 46, 'angle with control, divided by the angle without control', 32, INK, True)
    save(c, 'A6_topic4_waterbed.png')

# FIGURE A6_topic5_point_of_no_return.png   weight of the arm with 1 kg over the angle, and the limit of the motor
if do('edge'):
    c = Cv(W, 640)
    c.rrect(0, 0, W, 640, 18, fill=LT)
    P1 = float(pull(1.0))
    X, Y = scale(90, 80, 1110, 440, -90, 90, 0, 9)
    a = np.linspace(-90, 90, 361)
    p = P1 * np.cos(np.radians(a))
    e = deg(math.acos(7 / P1))
    c.rrect(X(-e), 80, X(e) - X(-e), 440, 1, fill=ONE_H)
    axes(c, 90, 80, 1110, 440)
    c.line([(X(-90), Y(7)), (X(90), Y(7))], AMB, 7)
    c.line([(X(u), Y(v)) for u, v in zip(a, p)], INK, 6)
    c.circ(X(45), Y(P1 * math.cos(rad(45))), 14, fill=GRN, stroke=WHITE, w=3)
    c.text(X(45) + 24, Y(P1 * math.cos(rad(45))) + 2, 'target: 5.4 Nm', 32, (0.10, 0.42, 0.24), True)
    c.circ(X(e), Y(7), 14, fill=ACT, stroke=WHITE, w=3)
    c.text(X(e) + 22, Y(7) - 20, f'{e:.0f}°: point of no return', 34, ACT, True)
    c.text(X(-88), Y(7) - 16, 'motor: at most 7 Nm', 32, (0.63, 0.40, 0.05), True)
    c.text(X(-72), Y(1.6), 'weight', 34, INK, True)
    c.text(X(0), Y(0.7), 'here the weight wins', 32, (0.62, 0.17, 0.07), True, 'c')
    for v in (-90, -45, 0, 45, 90):
        c.text(X(v), 562, mi(f'{v}°'), 30, INK, False, 'c')
    for v in (0, 4, 8):
        c.text(80, Y(v) + 10, str(v), 30, INK, False, 'r')
    c.text(X(90), 612, 'angle of the arm (0° is horizontal)', 30, INK, False, 'r')
    c.text(90, 52, 'torque at the joint with 1 kg, in Nm', 32, INK, True)
    save(c, 'A6_topic5_point_of_no_return.png')

# FIGURE A6_topic5_start_map.png   from which angle and speed does the arm come back?
if do('starts'):
    A, V, R = M['A'], M['V'], M['R']
    c = Cv(W, 660)
    c.rrect(0, 0, W, 660, 18, fill=LT)
    x, y, w, h = 130, 70, 1070, 470
    X, Y = scale(x, y, w, h, A[0], A[-1], V[0], V[-1])
    field(c, x, y, w, h, regions([(R == 0, ONE_H), (R == 1, (0.86, 0.91, 0.80)), (R == 2, ALL)], w, h))
    axes(c, x, y, w, h)
    c.line([(x, Y(0)), (x + w, Y(0))], WHITE, 3)
    for v in (-90, -45, 0, 45, 90):
        c.text(X(v), y + h + 40, mi(f'{v}°'), 30, INK, False, 'c')
    for v in (-400, -200, 0, 200, 400):
        c.text(x - 12, Y(v) + 10, mi(v), 30, INK, False, 'r')
    c.circ(X(45), Y(0), 15, fill=GRN, stroke=WHITE, w=4)
    c.text(X(70), Y(0) - 14, 'target', 34, (0.08, 0.38, 0.22), True, 'l')
    c.line([(X(68), Y(0) - 24), (X(49), Y(0) - 8)], (0.08, 0.38, 0.22), 3)
    o = run(load=1.0, target=45.0, motor=7.0, delay=0.02, push=np.array([10.0, 15.0]))
    k0, k1 = 2000, 2000 + 1100
    for i, col, words in ((0, INK, '10 N'), (1, ACT, '15 N')):
        q, w_ = o['q'][k0:k1, i], np.degrees(o['w'][k0:k1, i])
        c.line([(X(a_), Y(b_)) for a_, b_ in zip(q[::4], w_[::4]) if A[0] < a_ < A[-1]], col, 5, 1, None if i else [14, 9])
    c.text(X(50), Y(-150), 'push 10 N: back', 30, INK, True, 'l')
    c.line([(X(49.5), Y(-140)), (X(41), Y(-62))], INK, 2)
    c.text(X(4), Y(-190), 'push 15 N: falls', 30, (0.78, 0.22, 0.09), True, 'c')
    c.text(X(-20), Y(6), 'not back in 5 s', 34, (0.62, 0.17, 0.07), True, 'c')
    c.text(X(-45), Y(300), 'comes back', 38, (0.08, 0.38, 0.22), True, 'c')
    c.text(X(-15), Y(-410), 'swings through the bottom, then comes back', 32, (0.20, 0.36, 0.14), True, 'c')
    c.text(X(98), Y(380), 'over the top', 32, (0.62, 0.17, 0.07), True, 'c')
    c.text(x + w, 632, 'angle at the start', 30, INK, False, 'r')
    c.text(x - 90, 46, 'speed at the start in degrees per second (upwards: positive)', 30, INK)
    save(c, 'A6_topic5_start_map.png')

# FIGURE A6_topic6_random_arms.png   1,000 arms with random load, friction, age of the data and motor, for three strengths
if do('random'):
    r = np.random.default_rng(6)
    n = 1000
    K = dict(load=r.uniform(0, 1.5, n), friction=r.uniform(0.05, 0.3, n), delay=r.uniform(0.01, 0.05, n), motor=r.uniform(10.5, 12, n))
    c = Cv(W, 640)
    for i, s in enumerate((0.35, 1.0, 3.0)):
        f_ = facts(run(strength=s, keep=False, **K))['works']
        x = i * 420
        panel(c, x, 0, 400, 640, f'Strength {s:g}', f'{f_.sum():,} of 1,000 work', INK)
        X, Y = scale(x + 66, 130, 296, 402, 0, 1.5, 7, 53)
        c.rrect(x + 58, 122, 312, 418, 2, fill=WHITE)
        for a, b, ok in zip(K['load'], 1000 * K['delay'], f_):
            if ok:
                c.circ(X(a), Y(b), 3.6, fill=GRN, a=0.75)
            else:
                c.line([(X(a) - 5, Y(b) - 5), (X(a) + 5, Y(b) + 5)], ACT, 2.6)
                c.line([(X(a) - 5, Y(b) + 5), (X(a) + 5, Y(b) - 5)], ACT, 2.6)
        for v in (0, 0.5, 1, 1.5):
            c.text(X(v), 566, f'{v:g}', 30, INK, False, 'c')
        for v in (10, 30, 50):
            c.text(x + 54, Y(v) + 10, str(v), 30, INK, False, 'r')
        c.text(x + 370, 616, 'load in kg', 30, INK, False, 'r')
        c.text(x + 20, 616, 'age in ms ↑' if False else '↑ ms old', 30, INK)
    save(c, 'A6_topic6_random_arms.png')


# ------------------------------------------------------------------ dark pictures of the topic openers
def dark(w=1140, h=1180):
    return Cv(w, h, DARK)


LIGHT, SOFT = (0.93, 0.96, 0.97), (0.42, 0.52, 0.60)
if do('openers'):
    # FIGURE A6_topic1_opener.png   a ball in a bowl and one on a hill
    c = dark()
    u = np.linspace(-1, 1, 80)
    c.line([(570 + 440 * a, 860 - 330 * a * a * 1.0 + 0) if False else (570 + 440 * a, 560 + 330 * (1 - a * a)) for a in u], LIGHT, 14)
    for a, al in ((-0.86, 0.18), (-0.62, 0.3), (-0.36, 0.45)):
        c.circ(570 + 440 * a, 560 + 330 * (1 - a * a) - 66, 58, fill=AMB, a=al)
    c.circ(570, 890 - 66, 58, fill=AMB)
    c.line([(570 + 300 * a, 330 + 150 * a * a) for a in u], SOFT, 14)
    c.circ(570, 330 - 60, 50, stroke=ACT, w=8)
    save(c, 'A6_topic1_opener.png')
    # FIGURE A6_topic2_opener.png   a swing that dies out
    c = dark()
    t = np.linspace(0, 6, 600)
    v = np.exp(-0.42 * t) * np.cos(2 * math.pi * 0.62 * t)
    c.line([(90, 600), (1060, 600)], GRN, 6, 1, [6, 18])
    c.line([(90 + 160 * a, 600 - 360 * b) for a, b in zip(t, v)], ACT, 14)
    c.circ(90, 240, 42, fill=AMB)
    save(c, 'A6_topic2_opener.png')
    # FIGURE A6_topic3_opener.png   an arm and its late picture
    c = dark()
    arm(c, (170, 640), 760, 12, body=LIGHT)
    for k, al in ((-16, 0.34), (-9, 0.2), (-2, 0.12)):
        arm(c, (170, 640), 760, k, a=al, col=LIGHT, body=LIGHT)
    c.line([(170, 640), (1080, 640)], GRN, 6, 1, [6, 18])
    c.circ(570, 1000, 90, stroke=AMB, w=12)
    c.line([(570, 1000), (570, 940)], AMB, 12)
    c.line([(570, 1000), (612, 1020)], AMB, 12)
    save(c, 'A6_topic3_opener.png')
    # FIGURE A6_topic4_opener.png   waves of three rhythms on the way to the arm
    c = dark()
    for i, (n, amp, col) in enumerate(((1.0, 90, SENSE), (3.2, 70, THINK), (11, 40, SOFT))):
        y = 300 + 230 * i
        c.line([(70 + 520 * a, y + amp * math.sin(2 * math.pi * n * a)) for a in np.linspace(0, 1, 500)], col, 12)
        c.arrow(620, y, 720, y, col, 10, 36)
    arm(c, (770, 530), 300, 0, 0.5, body=LIGHT, post=330)
    save(c, 'A6_topic4_opener.png')
    # FIGURE A6_topic5_opener.png   a stick on a hand, falling
    c = dark()
    o_ = (430, 1010)
    for a_, al in ((3, 0.25), (9, 0.4), (19, 1.0)):
        e = (o_[0] + 760 * math.sin(rad(a_)), o_[1] - 760 * math.cos(rad(a_)))
        c.line([o_, e], AMB if al == 1 else LIGHT, 20, al)
    c.line([(430, 1010), (430, 240)], GRN, 6, 1, [6, 18])
    c.rrect(290, 1012, 280, 44, 22, fill=LIGHT)
    c.arrow(690, 1034, 860, 1034, ACT, 14, 46)
    save(c, 'A6_topic5_opener.png')
    # FIGURE A6_topic6_opener.png   the map with its safe middle
    c = dark()
    ok = M['W']
    al = ok.all(0)
    import cv2

    m = cv2.GaussianBlur(cv2.resize(al[::-1].astype(np.float32), (960, 820)), (0, 0), 9)
    a = np.clip((m - 0.5) * 9 + 0.5, 0, 1)[..., None]
    img = np.array((0.17, 0.24, 0.30)) * (1 - a) + np.array((0.22, 0.60, 0.40)) * a
    field(c, 90, 180, 960, 820, img)
    c.line([(90, 180), (90, 1000), (1050, 1000)], LIGHT, 8)
    p = (90 + 960 * 0.5, 180 + 820 * 0.8)
    c.circ(*p, 34, fill=LIGHT)
    c.circ(*p, 62, stroke=LIGHT, w=8)
    save(c, 'A6_topic6_opener.png')
