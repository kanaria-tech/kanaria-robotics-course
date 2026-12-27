"""C8: the animations.
    .venv/bin/python C8/C8_animations.py [evening FOLDER | walks | explore | borders]
evening needs the pictures of a hidden Webots: C8_webots_pictures.py FOLDER 1 528 4 SURE=0.95 LUCK=8 nowords"""
import glob
import os
import sys

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from C8_draw import *  # noqa: E402,F403

todo = sys.argv[1:]
do = lambda n: not todo or n in todo
M = NUM['museum']

if 'evening' in todo:
    D = todo[1]
    st = [list(map(float, l.split())) for l in open(D + '/state.txt')]
    fs = sorted(glob.glob(D + '/0*.jpg'))[:len(st)]
    W, H0 = 900, 506
    fr, last, said, seen = [], 0, '', 0.5
    for f, (b, n, x, y) in zip(fs, st):
        im = cv2.imread(f)[..., ::-1]
        im = cv2.resize(im[6:, :], (W, H0), interpolation=cv2.INTER_AREA)
        c = Cv(W, H0 + 104, LT)
        c = from_arr(np.vstack([im, c.arr()[:104]]))
        if n != last:
            said, last = 'statue' if b > seen else 'vase', n
        seen = b
        c.text(24, H0 + 66, f'look {int(n)}:' if n else 'no look yet', 38, INK)
        if n:
            c.text(140, H0 + 66, f'“{said}”', 38, SENSE, True)
        for i, (t, p) in enumerate((('north', b), ('south', 1 - b))):
            X = 330 + i * 285
            c.text(X, H0 + 40, t, 30, INK)
            c.text(X + 250, H0 + 40, f'{100 * p:.1f}%' if p not in (0.5,) else '50%', 32, THINK, True, al='r')
            c.rrect(X, H0 + 54, 250, 26, 6, fill=THINK, a=0.15)
            c.rrect(X, H0 + 54, max(4, 250 * p), 26, min(6, 125 * p), fill=THINK)
        fr.append(c.arr())
    k = max(1, len(fr) // 100)
    fr = fr[::k]
    gif(fr, 'topic1_evening', 12, 96, hold_last=14)
    # four still pictures for the book: no look yet, after the first look, after the third, the end
    looks = [int(q[1]) for q in st[:len(fs)]][::k]
    four = [fr[2], fr[looks.index(1) + 2], fr[looks.index(3) + 2], fr[-1]]
    h, w = four[0].shape[:2]
    page = np.full((2 * h + 16, 2 * w + 16, 3), 255, np.uint8)
    for i, q in enumerate(four):
        y, x = (i // 2) * (h + 16), (i % 2) * (w + 16)
        page[y:y + h, x:x + w] = q[..., :3]
    cv2.imwrite('../book/fig/C8/topic1_evening.jpg', page[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 92])

if do('walks'):
    # 200 evenings, all in the north; the robot looks until one side leads by three. The random numbers are drawn once
    rng = np.random.default_rng(20)
    N, T = 200, 26
    k, done = np.zeros(N, int), np.zeros(N, int)
    path = [k.copy()]
    for t in range(T):
        go = done == 0
        k = k + np.where(go, np.where(rng.random(N) < EYE, 1, -1), 0)
        done = np.where(go & (abs(k) == 3), t + 1, done)
        path.append(k.copy())
    path = np.array(path)
    jit = rng.uniform(-0.32, 0.32, N)
    W, H0 = 1000, 520
    fr = []
    end = int(done.max()) if (done > 0).all() else T
    for t in range(0, end * 4 + 1):
        u, i = (t % 4) / 4, t // 4
        c = card(W, H0)
        ax = Axes(c, 50, 66, 590, 380, 0, end, -3.4, 3.4, 28)       # the longest evening ends at the right border
        for s, w in ((3, 'goes right'), (-3, 'goes left: alarm')):
            Y = ax(0, s)[1]
            c.line([(50, Y), (640, Y)], ACT if s > 0 else REDA, 5, dash=[12, 10])
            c.text(50, Y - 24 if s > 0 else Y + 40, w, 30, ACT if s > 0 else REDA, True)
        c.text(640, ax(0, 0)[1] - 6, '50%', 28, GRY, al='r')
        c.line([(50, ax(0, 0)[1]), (640, ax(0, 0)[1])], LINE, 2)
        for j in range(N):
            m = min(i, done[j] or 99)
            pts_ = [ax(q, path[q][j] + jit[j]) for q in range(m + 1)]
            if m == i and i < end:
                a, b = path[i][j], path[min(i + 1, len(path) - 1)][j]
                pts_.append(ax(i + u, a + (b - a) * u + jit[j]))
            col = THINK if not (done[j] and done[j] <= i) else (GRN if path[-1][j] > 0 else REDA)
            if len(pts_) > 1:
                c.line([p for p in pts_ if p[0] <= 642], col, 1.4, 0.16)
            if pts_[-1][0] <= 642:
                c.circ(*pts_[-1], 4.5, fill=col, a=0.9)
        r = int(((done > 0) & (done <= i) & (path[-1] > 0)).sum())
        w = int(((done > 0) & (done <= i) & (path[-1] < 0)).sum())
        c.text(676, 120, f'look {i}', 40, INK, True)
        for y, n, u_, col, good in ((210, r, 'in the workshop', GRN, True), (300, w, 'alarm', REDA, False), (390, N - r - w, 'still looking', THINK, None)):
            if good is not None:
                tick(c, 694, y - 12, 18, good)
            else:
                c.circ(694, y - 12, 12, fill=THINK)
            c.text(790, y, str(n), 42, col, True, al='r')
            c.text(802, y, u_, 27, INK)
        fr.append(c.arr())
    looks = done.mean()
    print('evenings', N, 'alarm', w, 'mean looks', round(float(looks), 2), 'longest', end, '| exact: 1.54% and 4.85')
    fr = [fr[0]] * 4 + fr
    gif(fr, 'topic3_walks', 10, 64, hold_last=18)

if do('borders'):
    # value iteration on the belief: the price after 0, 1, 2 ... rounds
    b = Best(N=60)
    h = [dict(b.stop)] + b.history
    ks = np.linspace(-6, 6, 241)
    # the same on a fine grid of beliefs, so that the curve has no corners between the leads
    B = np.linspace(0.0005, 0.9995, 2001)
    V = np.minimum(B, 1 - B) * WRONG
    stop = V.copy()
    C = [V]
    for _ in range(60):
        p = B * EYE + (1 - B) * (1 - EYE)
        up, dn = B * EYE / p, B * (1 - EYE) / (1 - p)
        V = np.minimum(stop, LOOK + p * np.interp(up, B, V) + (1 - p) * np.interp(dn, B, V))
        C.append(V)
    W, H0 = 1000, 520
    fr = []
    rounds = [0, 1, 2, 3, 4, 5, 6, 8, 10, 14, 20, 40]
    for i, n in enumerate(rounds):
        for u in ([1] * 7 if i else [1] * 8):
            c = card(W, H0)
            ax = Axes(c, 100, 70, 860, 340, 0, 100, 0, 310, 28)
            ax.frame((0, 20, 50, 80, 100), (0, 100, 200, 300), 'belief: north', 'price from here on', xf=lambda v: f'{v}%', yf=lambda v: f'{v} s')
            ax.line(100 * B, stop, ACT, 4, 0.55, dash=[10, 9])
            ax.line(100 * B, C[n], THINK, 7)
            look = C[n] < stop - 1e-6
            y = 70 + 340 - 10
            if look.any():
                x0, x1 = ax(100 * B[look].min(), 0)[0], ax(100 * B[look].max(), 0)[0]
                c.rrect(x0, y - 8, x1 - x0, 18, 4, fill=SENSE)
                if x1 - x0 > 200:
                    c.text((x0 + x1) / 2, y - 20, 'look', 30, SENSE, True, al='c')
            c.rrect(664, 16, 310, 50, 10, fill=THINK)
            c.text(819, 51, f'after {n} round{"s" if n != 1 else ""}', 32, WHITE, True, al='c')
            m = float(np.interp(.5, B, C[n]))
            X, Y = ax(50, m)
            c.circ(X, Y, 10, fill=INK)
            c.text(X + 18, Y - 10 if n else Y + 34, f'{m:.1f} s' if n else '300 s', 32, INK, True)
            fr.append(c.arr())
    print('at 50%:', [round(float(np.interp(.5, B, C[n])), 2) for n in rounds], 'looks between', round(100 * B[(C[-1] < stop - 1e-6)].min(), 1), round(100 * B[(C[-1] < stop - 1e-6)].max(), 1))
    gif(fr, 'topic5_borders', 8, 48, hold_last=10)

if do('explore'):
    from C8_explore import CELL, NX, NY, explore  # noqa: E402
    seed = 6
    A = {n: explore(seed, n, keep=True) for n in ('near', 'both')}
    s = 4.9
    W, H0 = 1330, 620
    way = {n: [f[3] for f in A[n][1]] for n in A}
    top = max(w[-1] for w in way.values())
    fr = []
    K = 84
    for q in range(K + 1):
        c = card(W, H0)
        L = top * q / K
        arr = c.arr()
        info = []
        for i, n in enumerate(('near', 'both')):
            log, F, Wl, floor = A[n]
            j = max(0, int(np.searchsorted(way[n], L, side='right')) - 1)
            x, y, Mp, w, goals = F[j]
            im = np.full((NY, NX, 3), (205, 212, 219), np.uint8)
            im[Mp == 0] = (255, 255, 255)
            im[Mp == 1] = (23, 33, 43)
            im = cv2.resize(im, (int(NX * s), int(NY * s)), interpolation=cv2.INTER_NEAREST)
            x0, y0 = 14 + i * (int(NX * s) + 14), 76
            arr[y0:y0 + im.shape[0], x0:x0 + im.shape[1]] = im[:, :]
            info.append((n, x0, y0, F, j, x, y, goals, w, log[j][1]))
        c = from_arr(arr)
        for n, x0, y0, F, j, x, y, goals, w, known in info:
            c.text(x0 + 6, 52, {'near': 'to the nearest edge', 'both': 'much behind it, but near'}[n], 36, INK, True)
            P = [(x0 + (f[0] + .5) * s, y0 + (f[1] + .5) * s) for f in F[:j + 1]]
            if len(P) > 1:
                c.line(P, ACT, 3.5, 0.8)
            for a, b in goals:
                c.circ(x0 + (a + .5) * s, y0 + (b + .5) * s, 7, stroke=SENSE, w=3.5)
            c.circ(*P[-1], 10, fill=ACT, stroke=WHITE, w=3)
            c.text(x0 + 6, H0 - 40, f'{w:.0f} m driven,', 36, INK)
            c.text(x0 + 236, H0 - 40, f'{100 * known:.0f}% known', 36, THINK, True)
            if j == len(F) - 1:
                tick(c, x0 + 470, H0 - 52, 18)
        fr.append(c.arr())
    fr = [cv2.resize(f, (1000, int(1000 * H0 / W)), interpolation=cv2.INTER_AREA) for f in fr]
    print({n: (round(w[-1], 1), next(round(a, 1) for a, k in A[n][0] if k >= .9)) for n, w in way.items()})
    gif(fr, 'topic4_explore', 10, 48, hold_last=16)
