"""Deck C3_2, pictures of C3.2 and C3.3: walk hundred kf1 cov. python3 C3/C3_part2_noise_and_kalman_filter.py name ...
The numbers of the slides come from C3_part2_numbers.py, newer pictures from C3_part2_figures.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import json

do = do_(sys.argv[1:])
PF = ROOT + '/C3/C3_part2_noise_and_kalman_filter.json'
J = json.load(open(PF)) if os.path.exists(PF) else {}
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
V_ = (0.60, 0.55, 0.92)
GR = (0.55, 0.63, 0.70)
g_ = lambda x, m, s: np.exp(-0.5 * ((x - m) / s) ** 2) / s / math.sqrt(2 * pi)
wr = lambda n, c: cv2.imwrite(AS + n, (c if isinstance(c, np.ndarray) else c.arr())[..., ::-1])


def curve(c, xs, ys, X, Y, col, w=6, fill=0.18):
    k = np.asarray(ys) > 0.004
    xs, ys = np.asarray(xs)[k], np.asarray(ys)[k]
    p = [(X(a), Y(b)) for a, b in zip(xs, ys)]
    poly(c, [(p[0][0], Y(0))] + p + [(p[-1][0], Y(0))], col, fill) if fill else None
    c.line(p, col, w)


# FIGURE C3_part2_slide07_topic2_walk.gif
#        C3, part 2, topic C3.2 Uncertainty and the Bayes filter
#        only this one: python3 C3/C3_part2_noise_and_kalman_filter.py walk
if do('walk'):
    W, H = 1240, 600
    N = 100
    M = 60
    r = np.random.default_rng(3)
    p = np.cumsum(r.normal(size=(M, N)), 1)
    p = np.column_stack([np.zeros(M), p])
    fr = []
    X = lambda t: 120 + t * 10.6
    Y = lambda v: 300 - v * 6.6
    for k in list(range(2, N + 1, 2)):
        c = Cv(W, H, PBf)
        [c.line([(X(0), Y(q)), (X(100), Y(q))], (0.83, 0.86, 0.89), 2) for q in (-30, -20, -10, 0, 10, 20, 30)]
        [c.text(105, Y(q) + 10, mi(q), 28, GRY, al='r') for q in (-30, -20, -10, 0, 10, 20, 30)]
        t = np.arange(0, k + 1)
        up = [(X(i), Y(2 * math.sqrt(i))) for i in t]
        dn = [(X(i), Y(-2 * math.sqrt(i))) for i in t[::-1]]
        poly(c, up + dn, THINK, 0.16)
        for m in range(M):
            c.line([(X(i), Y(p[m, i])) for i in t], SENSE, 2.2, 0.45)
        c.line(up, THINK, 6)
        c.line(dn, THINK, 6)
        c.line([(X(i), Y(0.3 * i)) for i in t], ACT, 7)
        c.text(X(0) + 8, 38, 'error in cm', 28, GRY)
        c.text(X(100), H - 14, '100 steps', 28, GRY, al='r')
        c.rrect(330, 14, 330, 48, 10, fill=WHITE)
        c.text(495, 48, 'always 3 mm too far', 30, ACT, True, 'c')
        c.rrect(330, H - 62, 330, 48, 10, fill=WHITE)
        c.text(495, H - 28, 'random, 1 cm per step', 30, SENSE, True, 'c')
        fr.append(c.arr())
    J['walk'] = dict(std=float(p[:, 100].std()), inside=float((np.abs(p[:, 100]) < 20).mean()))
    print(J['walk'])
    write_gif(fr, GIF + 'C3_part2_slide07_topic2_walk.gif', 12, 96, dither='none', hold_last=16)

# FIGURE C3_part2_slide08_topic2_100.png
#        C3, part 2, topic C3.2 Uncertainty and the Bayes filter
#        only this one: python3 C3/C3_part2_noise_and_kalman_filter.py hundred
if do('hundred'):
    W, H = 1240, 620
    c = Cv(W, H, PBf)
    s = 54
    x0, y0 = 40, 60
    r = np.random.default_rng(0)
    door = set(range(20))
    for i in range(100):
        a, b = i // 10, i % 10
        x, y = x0 + s * a + s / 2, y0 + s * b + s / 2
        d = i < 20
        alarm = (i < 16) if d else (i >= 20 and i < 28)
        c.circ(x, y, 20, fill=SENSE if d else (0.72, 0.77, 0.81))
        if alarm:
            c.circ(x, y, 25, stroke=ACT, w=6)
    c.text(40, 42, '100 places in the corridor', 32, INK, True)
    X = 640
    c.circ(X + 20, 110, 20, fill=SENSE)
    c.text(X + 60, 121, '20 are doors', 34, INK)
    c.circ(X + 20, 170, 20, fill=(0.72, 0.77, 0.81))
    c.text(X + 60, 181, '80 are walls', 34, INK)
    c.circ(X + 20, 232, 25, stroke=ACT, w=6)
    c.text(X + 60, 243, 'the sensor says “door”', 34, ACT, True)
    c.rrect(X, 290, 560, 280, 16, fill=WHITE)
    c.text(X + 30, 344, '16 of the 20 doors ring', 32, INK)
    c.text(X + 30, 392, '8 of the 80 walls ring too', 32, INK)
    c.line([(X + 30, 418), (X + 530, 418)], LINE, 3)
    c.text(X + 30, 478, '24 alarms, 16 are true:', 32, INK)
    c.text(X + 30, 544, '16 / 24 = 67%', 50, ACT, True)
    wr('C3_part2_slide08_topic2_100.png', c)

# FIGURE C3_part2_slide15_topic3_kf1.gif
#        C3, part 2, topic C3.3 The Kalman filter
#        only this one: python3 C3/C3_part2_noise_and_kalman_filter.py kf1
if do('kf1'):
    W, H = 1240, 640
    r = np.random.default_rng(12)
    X = lambda x: 70 + x * 150
    Y = lambda p: 560 - p * 150
    xs = np.linspace(-0.3, 7.7, 500)
    m, s = 0.6, 0.12
    tru = 0.6
    fr = []
    lg = []

    def scene(tru, curves, title, col, z=None, sub=''):
        c = Cv(W, H, PBf)
        c.text(30, 48, title, 36, col, True)
        c.text(W - 30, 48, sub, 34, col, True, 'r')
        c.line([(30, 150), (W - 30, 150)], GRY, 6)
        x = X(tru)
        c.rrect(x - 36, 96, 72, 34, 10, fill=INK)
        c.rrect(x - 14, 78, 28, 20, 6, fill=SENSE)
        [c.circ(x + q, 138, 11, fill=ACT) for q in (-20, 20)]
        c.line([(30, 560), (W - 30, 560)], GRY, 4)
        [c.text(X(q), 606, f'{q} m', 28, GRY, al='c') for q in range(8)]
        for mm, ss, cl, w, f in curves:
            curve(c, xs, np.minimum(g_(xs, mm, ss), 3.05), X, Y, cl, w, f)
        if z is not None:
            c.line([(X(z), 150), (X(z), Y(min(3.05, g_(z, z, 0.35))))], SENSE, 5, 1, [12, 10])
        return c.arr()

    for k in range(5):
        v = 1.15
        e = r.normal() * 0.22
        m0, s0 = m, s
        for u in np.linspace(0, 1, 9)[1:]:
            ss = math.sqrt(s0**2 + u * 0.25**2)
            fr.append(scene(tru + u * (v + e), [(m0 + u * v, ss, THINK, 6, 0.2)], 'predict: the wheels say 1.15 m', THINK, None, f'± {100*ss:.0f} cm'))
        tru += v + e
        m, s = m0 + v, math.sqrt(s0**2 + 0.25**2)
        z = tru + r.normal() * 0.35
        sp = s
        fr += [scene(tru, [(m, s, THINK, 6, 0.2), (z, 0.35, SENSE, 6, 0.14)], 'look: the sensor says ...', SENSE, z, '± 35 cm')] * 6
        K = s * s / (s * s + 0.35**2)
        m1, s1 = m + K * (z - m), math.sqrt(1 - K) * s
        for u in (0.35, 0.7, 1):
            fr.append(
                scene(
                    tru,
                    [(m, s, THINK, 4, 0.07), (z, 0.35, SENSE, 4, 0.05), (m + u * (m1 - m), s + u * (s1 - s), ACT, 7, 0.28)],
                    f'correct: K = {K:.2f}',
                    ACT,
                    z,
                    f'± {100*(s+u*(s1-s)):.0f} cm',
                )
            )
        fr += [fr[-1]] * 6
        m, s = m1, s1
        lg.append((sp, K, s1, abs(m - tru)))
    J['kf1'] = lg
    print(np.round(lg, 3))
    i = 23 * 3 + 17
    write_gif(fr[i:] + fr[:i], GIF + 'C3_part2_slide15_topic3_kf1.gif', 10, 96, dither='none')


# FIGURE C3_part2_slide20_topic3_cov.png
#        C3, part 2, topic C3.3 The Kalman filter
#        only this one: python3 C3/C3_part2_noise_and_kalman_filter.py cov
if do('cov'):
    W, H = 1240, 480
    c = Cv(W, H, PBf)
    r = np.random.default_rng(4)
    n = 500
    th = r.normal(size=n) * math.radians(4)
    y0 = r.normal(size=n) * 0.03
    y = y0 + 4 * np.sin(th)
    x = 4 * np.cos(th) + r.normal(size=n) * 0.05
    s = 195
    ox, oy = 90, 240
    T = lambda a, b: (ox + s * a, oy - s * b * 1.0)
    cc = lambda t: tuple(np.array(ACT) * max(0, t) + np.array(SENSE) * max(0, -t) + np.array((0.72, 0.77, 0.81)) * (1 - abs(t)))
    for i in range(0, n, 4):
        u = max(-1, min(1, math.degrees(th[i]) / 6))
        c.line([T(0, y0[i]), T(x[i], y[i])], cc(u), 2, 0.35)
    for i in range(n):
        u = max(-1, min(1, math.degrees(th[i]) / 6))
        q = T(x[i], y[i])
        c.arrow(q[0], q[1], q[0] + 34 * c_(th[i] * 2.2), q[1] - 34 * s_(th[i] * 2.2), cc(u), 3, 8)
    c.bot(ox, oy, 0, 30)
    C = np.cov(np.vstack([y, th]))
    rho = C[0, 1] / math.sqrt(C[0, 0] * C[1, 1])
    K = C[1, 0] / (C[0, 0] + 0.10**2)
    post = math.sqrt(C[1, 1] - K * C[0, 1])
    J['cov'] = dict(
        rho=float(rho), before=math.degrees(math.sqrt(C[1, 1])), after=math.degrees(post), sy=float(math.sqrt(C[0, 0])), per10=math.degrees(K * 0.10)
    )
    print(J['cov'])
    c.text(930, 60, 'too far left:', 32, ACT, True)
    c.text(930, 98, 'also looks to the left', 32, ACT)
    c.text(930, 410, 'too far right:', 32, SENSE, True)
    c.text(930, 448, 'also looks to the right', 32, SENSE)
    wr('C3_part2_slide20_topic3_cov.png', c)
if __name__ == '__main__':  # other programs import this file, and several at once must not write
    json.dump(J, open(PF, 'w'))
