"""C4, part 1: figures and animations of C4.3 "From the first scan to 'go to the dinosaur'".

    python3 C4/C4_part1_animations_localisation.py             all of them
    python3 C4/C4_part1_animations_localisation.py run carried  only these

The filter is in C4_part1_particle_filter.py. Everything that is drawn as a guess is a guess of this filter."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
from C4_part1_drawing import *
import C4_part1_particle_filter as PF

do = do_(sys.argv[1:] if __name__ == '__main__' else ['-'])
Q = tour()
T, K, S, O, F, Z, ang, Of, n, E, X = (Q[k] for k in 'T K S O F Z ang Of n E X'.split())  # part 2 of the lecture uses them


def guesses(c, V, P, r=4.0, a=0.7, col=ACT):
    for p in P:
        x, y = V(p)
        c.circ(x, y, r, fill=col, a=a)
        c.line([(x, y), (x + 11 * c_(p[2]), y - 11 * s_(p[2]))], col, 2, a * 0.85)


def group(P, t, r=1.0):
    """share of the guesses near the true place, and near the place that looks like it (museum turned by half a turn)"""
    a = np.hypot(P[:, 0] - t[0], P[:, 1] - t[1]) < r
    b = np.hypot(P[:, 0] - (16 - t[0]), P[:, 1] - (10 - t[1])) < r
    return a.mean(), b.mean()


# FIGURE C4_part1_topic3_run.gif
#        C4.3, "Next morning: where am I on this map?" and "A whole run" | also in the book
#        only this one: python3 C4/C4_part1_animations_localisation.py run
RUN = dict(N=1200, seed=int(os.environ.get('SEED', '90')), M=60)
if do('run'):
    w = PF.World()
    V = View(17, 64, 850)
    c = canvas(1240, 620, [(0, 884, '1,200 guesses on the finished map', ''), (900, 340, 'Where they are', '')])
    base = c.arr()
    V.paste(base, true_grid(), unk=BG)
    fr, log = [], []

    def cb(k, P, v, t, z):
        c = from_arr(base.copy())
        guesses(c, V, P)
        bot(c, V, t, 0.28)
        a, b = group(P, t)
        log.append((round(k * 0.3, 1), round(float(a), 2), round(float(b), 2)))
        for i, (name, s, col) in enumerate((('around the robot', a, GRN), ('at the twin place', b, ACT), ('elsewhere', 1 - a - b, GRY))):
            y = 112 + 118 * i
            c.text(924, y, name, 31, INK)
            c.rrect(924, y + 18, 190, 34, 5, fill=(0.88, 0.90, 0.92))
            if s > 0.01:
                c.rrect(924, y + 18, max(10, 190 * s), 34, 5, fill=col)
            c.text(1222, y + 47, f'{s * 100:.0f}%', 34, col, True, 'r')
        c.text(924, 494, 'driven so far', 31, GRY)
        c.text(924, 552, f'{k * 0.3:.1f} m', 52, INK, True)
        fr.append(c.arr())

    P, e, sp, t = PF.run(w, RUN['N'], RUN['seed'], M=RUN['M'], cb=cb)
    print('run', PF.verdict(e, sp), 'error at the end %.0f cm' % (100 * np.median(e[-5:])), 'driven, robot, twin:', log)
    write_gif([fr[0]] * 6 + fr, GIF + 'C4_part1_topic3_run.gif', 8, 64, dither='none', hold_last=14)

# FIGURE C4_part1_topic3_weigh.png
#        C4.3, "Weigh: does the scan fit?" | one real scan of the simulated laser, laid on the map at three guesses
#        only this one: python3 C4/C4_part1_animations_localisation.py weigh
if do('weigh'):
    w = PF.World()
    r = np.random.default_rng(0)
    t = w.route[420]
    z = w.scan(t, r)
    G3 = np.array([[t[0] + 0.01, t[1] - 0.01, t[2] + 0.005], [16 - t[0], 10 - t[1], t[2] + pi], [2.9, 4.4, 1.2]])
    q, d = PF.fit(w, G3, z)
    v = PF.weigh(w, G3, z)
    print('weigh: truth', np.round(t, 2), 'beams with an answer', int((z == z).sum()), 'mean distance cm', np.round(np.minimum(d, PF.FAR).mean(1) * 100, 1), 'shares', np.round(v, 3))
    c = canvas(1240, 486, [(i * 416, 408, f'Guess {"ABC"[i]}', ('fits', 'fits almost as well', 'does not fit')[i]) for i in range(3)])
    V = [View(8 + 416 * i, 106, 392) for i in range(3)]
    a = c.arr()
    [u.paste(a, true_grid(), unk=BG) for u in V]
    c = from_arr(a)
    for i, (u, g) in enumerate(zip(V, G3)):
        for h in pts(z, ang, g):
            c.circ(*u(h), 4.2, fill=ACT)
        bot(c, u, g, 0.36)
        c.text(24 + 416 * i, 412, f'mean distance: {np.minimum(d[i], PF.FAR).mean() * 100:.1f} cm', 32, INK)
        c.text(24 + 416 * i, 458, f'weight {v[i]:.2f}', 38, (GRN, ACT, RD)[i], True)
    save('C4_part1_topic3_weigh.png', c)

# FIGURE C4_part1_topic3_draw.png
#        C4.3, "Draw again" | ten guesses, their weights and the number of copies with one random number
#        only this one: python3 C4/C4_part1_animations_localisation.py draw
if do('draw'):
    v = np.array([0.02, 0.05, 0.28, 0.17, 0.03, 0.01, 0.04, 0.24, 0.14, 0.02])
    u = (0.3 + np.arange(10)) / 10
    k = np.bincount(np.searchsorted(np.cumsum(v), u), minlength=10)
    print('draw: weights', v, v.sum(), 'copies', k, k.sum())
    c = Cv(1240, 560)
    c.rrect(1, 1, 1238, 558, 18, fill=LT)
    c.text(24, 46, 'Weight of each guess', 35, INK, True)
    c.text(24, 366, 'After drawing again: ten guesses, all with the same weight', 35, INK, True)
    for i in range(10):
        x = 90 + i * 118
        h = v[i] * 560
        col = SENSE if k[i] else GRY
        c.rrect(x - 34, 262 - h, 68, h, 4, fill=col)
        c.text(x, 250 - h, f'{v[i]:.2f}', 32, INK, True, 'c')
        c.text(x, 300, 'ABCDEFGHIJ'[i], 32, INK, False, 'c')
        for m in range(k[i]):
            c.circ(x, 410 + 34 * m, 13, fill=ACT)
            c.line([(x, 410 + 34 * m), (x + 24, 410 + 34 * m)], ACT, 5)
        c.text(x, 540, f'{k[i]} ×' if k[i] else '–', 32, INK if k[i] else GRY, bool(k[i]), 'c')
    save('C4_part1_topic3_draw.png', c)

# FIGURE C4_part1_topic3_twins.png
#        C4.3, "Two places that look alike" | the scans at two places on the same map, turned by half a turn
#        only this one: python3 C4/C4_part1_animations_localisation.py twins
if do('twins'):
    w = PF.World()
    t = w.route[420]
    m = np.array([16 - t[0], 10 - t[1], t[2] + pi])
    c = canvas(1240, 560, [(0, 740, 'Two places on the map', ''), (756, 484, 'What the laser sees there', '')])
    a = c.arr()
    V = View(12, 64, 716)
    V.paste(a, true_grid(), unk=BG)
    c = from_arr(a)
    for i, (p, col) in enumerate(((t, SENSE), (m, ACT))):
        z = cast(p, PF.BEAMS, None, PF.RANGE)
        for q in pts(z, PF.BEAMS, p):
            c.circ(*V(q), 5, fill=col)
        bot(c, V, p, 0.32)
        x, y = V(p)
        c.text(x + 34, y + 12, 'AB'[i], 44, col, True)
        U = View(806, 62 + 246 * i, 384, (-3.7, -2.4, 3.7, 2.2))
        for q in pts(z, PF.BEAMS):
            if -2.35 < q[1] < 2.15:
                c.circ(*U(q), 5, fill=col)
        bot(c, U, (0, 0, 0), 0.22)
        c.text(780, 100 + 246 * i, 'AB'[i], 44, col, True)
    save('C4_part1_topic3_twins.png', c)

# FIGURE C4_part1_topic3_carried.gif
#        C4.3, "Somebody carries the robot away" | the same drive twice: without and with new random guesses | also in the book
#        only this one: python3 C4/C4_part1_animations_localisation.py carried
if do('carried'):
    w = PF.World()
    N, i0, M, at = 1200, 40, 66, 12
    r = np.random.default_rng(1000)
    P0 = np.stack([w.route[i0][0] + r.normal(size=N) * 0.4, w.route[i0][1] + r.normal(size=N) * 0.4, w.route[i0][2] + r.normal(size=N) * 0.2], 1)
    rec = []
    for new in (0.0, 0.05):
        h = []
        P, e, sp, t = PF.run(w, N, int(os.environ.get('SEED', '17')), i0=i0, M=M, P=P0, new=new, carry=(at, 400), cb=lambda k, P, v, t, z: h.append((P.copy(), t.copy(), v.copy())))
        rec.append((h, e))
        print('carried, new', new, PF.verdict(e, sp), 'error at the end %.2f m' % np.median(e[-5:]), 'found after step', next((k for k in range(at, M) if (e[k:] < 0.5).all()), None))
    V = [View(8 + 628 * i, 104, 596) for i in range(2)]
    base = canvas(1240, 574, [(0, 612, 'No new guesses', ''), (628, 612, '5% new random guesses in every step', '')]).arr()
    [u.paste(base, true_grid(), unk=BG) for u in V]
    fr = []
    for k in range(M + 1):
        c = from_arr(base.copy())
        for i, u in enumerate(V):
            P, t, v = rec[i][0][k]
            guesses(c, u, P[:: 2], 3.4)
            bot(c, u, t, 0.34)
            e = rec[i][1][k]
            c.text(24 + 628 * i, 86, 'error of the place', 31, GRY)
            c.text(290 + 628 * i, 88, f'{e:.1f} m' if e >= 0.995 else f'{e * 100:.0f} cm', 40, ACT if e > 0.5 else GRN, True)
            c.text(24 + 628 * i, 548, 'driving' if k < at else 'carried to the other side' if k < at + 9 else 'driving on', 31, INK if k < at or k >= at + 9 else RD, at <= k < at + 9)
        fr += [c.arr()] * (12 if k == at else 1)
    write_gif([fr[0]] * 6 + fr, GIF + 'C4_part1_topic3_carried.gif', 8, 64, dither='none', hold_last=16)

# FIGURE C4_part1_topic3_tf.gif
#        C4.3, "Smooth or right? Keep both answers" | also in the book
#        only this one: python3 C4/C4_part1_animations_localisation.py tf
if do('tf'):
    a2 = np.radians(np.arange(0, 360, 1.0))
    ref = np.vstack([pts(cast(p, a2), a2, p) for p in T[::25]])
    A = T[:520]
    Oo = odometry(A, scale=1.015, bias=math.radians(1.0))
    r = np.random.default_rng(3)
    corr = np.zeros(3)
    M = []
    for i, p in enumerate(A):
        if i % 20 == 0 and i:
            z = cast(p, ang, None, 3.5) + r.normal(size=len(ang)) * 0.05
            q = icp(pts(z, ang), ref, comp(corr, Oo[i]), dmax=0.5)
            c0, s0 = c_(q[2] - Oo[i, 2]), s_(q[2] - Oo[i, 2])
            corr = np.array([q[0] - c0 * Oo[i, 0] + s0 * Oo[i, 1], q[1] - s0 * Oo[i, 0] - c0 * Oo[i, 1], q[2] - Oo[i, 2]])
        M.append(comp(corr, Oo[i]))
    M = np.array(M)
    eo = np.hypot(*(Oo - A)[:, :2].T) * 100
    em = np.hypot(*(M - A)[:, :2].T) * 100
    ju = np.hypot(*(np.diff(M[:, :2], axis=0)).T)
    print('tf: after %.0f m wheels wrong by %.0f cm; map: largest %.1f, mean %.1f cm; largest jump in one step %.1f cm (a step is 5 cm)' % (len(A) * 0.05, eo[-1], em.max(), em.mean(), ju.max() * 100))
    V = View(12, 72, 720)
    top = math.ceil(eo.max() / 100) * 100
    fr = []
    for i in list(range(0, 520, 8)) + [519]:
        c = canvas(1240, 580, [(0, 744, 'Two answers to “where am I?”', ''), (760, 480, 'Error in centimetres', '')])
        a = c.arr()
        V.paste(a, true_grid(), unk=BG)
        c = from_arr(a)
        c.line([V(p) for p in Oo[: i + 1 : 3]] + [V(Oo[i])], ACT, 5)
        c.line([V(p) for p in M[: i + 1 : 2]] + [V(M[i])], SENSE, 5)
        bot(c, V, Oo[i], 0.24, 0.45)
        bot(c, V, M[i], 0.28)
        x0, y0, pw, ph = 840, 420, 370, 300
        c.line([(x0, y0 - ph), (x0, y0), (x0 + pw, y0)], LINE, 3)
        [c.text(x0 - 10, y0 - ph * v / top + 9, str(v), 30, GRY, False, 'r') for v in range(0, top + 1, 100)]
        f_ = lambda v, k: (x0 + pw * k / 520, y0 - ph * v / top)
        c.line([f_(eo[k], k) for k in range(0, i + 1, 2)] + [f_(eo[i], i)], ACT, 5)
        c.line([f_(em[k], k) for k in range(0, i + 1)] + [f_(em[i], i)], SENSE, 5)
        c.text(784, 486, 'orange: wheels only', 32, ACT, True)
        c.text(784, 530, 'teal: corrected with the map', 32, SENSE, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C4_part1_topic3_tf.gif', 12, 64, dither='none', hold_last=24)

# FIGURE C4_part1_topic3_arrows.png
#        C4.3, "Two arrows lead to the robot" | drawn with the numbers of the slide
#        only this one: python3 C4/C4_part1_animations_localisation.py arrows
if do('arrows'):
    W_, H_ = 1240, 600
    c = Cv(W_, H_)
    c.rrect(1, 1, W_ - 2, H_ - 2, 18, fill=LT)
    q, ox, oy = 128, 250, 500  # pixels for one metre, place of the map corner
    P = lambda x, y: (ox + x * q, oy - y * q)
    for i in range(0, 8):
        c.line([P(i, 0), P(i, 3.6)], LINE, 2)
    for j in range(0, 4):
        c.line([P(0, j), P(7.4, j)], LINE, 2)

    def corner(x, y, col, name, dx, dy):
        a, b = P(x, y)
        c.arrow(a, b, a + 78, b, RED, 6, 18)
        c.arrow(a, b, a, b - 78, GREEN, 6, 18)
        c.circ(a, b, 9, fill=INK)
        c.text(a + dx, b + dy, name, 40, col, True)

    m, o, rb = (0, 0), (-0.8, 0.6), (5.2, 2.6)
    c.arrow(*P(*o), P(*rb)[0] - 34, P(*rb)[1] + 10, ACT, 7, 26)
    corner(*o, INK, 'odom', -120, -18)
    corner(*m, INK, 'map', -84, 40)
    c.arrow(*P(*m), P(*o)[0] + 9, P(*o)[1] + 8, SENSE, 9, 24)
    c.bot(*P(*rb), 0, 34)
    c.text(P(*rb)[0] + 48, P(*rb)[1] + 12, 'robot', 40, INK, True)
    c.text(*P(2.55, 1.05), 'from the wheels: (6.0, 2.0)', 38, ACT, True)
    c.text(*P(0.15, -0.42), 'correction: (−0.8, +0.6)', 38, SENSE, True)
    c.text(P(7.4, 0)[0] + 8, P(7.4, 0)[1] + 40, '1 square = 1 m', 30, GRY, False, 'r')
    save('C4_part1_topic3_arrows.png', c)
