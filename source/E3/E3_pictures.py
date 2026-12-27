import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys
from canvas2d import *
import json, E3_train_learned_driver as T

do = do_(sys.argv[1:])
sv = lambda c, n: cv2.imwrite(AS + full_name(f'e3_{n}.png'), c.arr()[..., ::-1])

# FIGURE E3_slide06_topic1_risk.png
#        E3, slide 6 "Three questions give a number for the risk" | topic E3.1 Risk and standards | book: Figure 37.1 (page 562)
#        only this one: python3 E3/E3_pictures.py risk
if do('risk'):
    W, H = 1406, 1010
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 20, fill=LT)
    LV = [('a', 0.35), ('b', 0.5), ('b', 0.5), ('c', 0.65), ('c', 0.65), ('d', 0.82), ('d', 0.82), ('e', 1.0)]
    ys = [165 + i * 103 for i in range(8)]
    X = [60, 360, 650, 940, 1200]
    f = lambda v: tuple(np.array((0.99, 0.86, 0.62)) * (1 - v) + np.array((0.80, 0.22, 0.10)) * v)
    for x, t in ((X[0] + 130, 'How bad?'), (X[1] + 145, 'How often there?'), (X[2] + 150, 'Can you avoid it?'), (X[4] + 80, 'Level')):
        c.text(x, 68, t, 35, GRY, True, 'c')

    def nd(x, y, t, cl):
        c.rrect(x, y - 33, 232, 66, 12, fill=cl)
        c.text(x + 116, y + 12, t, 33, WHITE, True, 'c')

    mid = lambda a, b: (ys[a] + ys[b]) / 2
    for i, (a, b, t) in enumerate(((0, 3, 'light injury'), (4, 7, 'serious injury'))):
        y = mid(a, b)
        nd(X[0], y, t, (AMB, ACT)[i] if i else SENSE)
        for j, t2 in enumerate(('rarely', 'often')):
            q = a + 2 * j
            y2 = mid(q, q + 1)
            c.line([(X[0] + 232, y), (X[1], y2)], GRY, 4)
            nd(X[1], y2, t2, THINK)
            for m, t3 in enumerate(('yes, possible', 'hardly')):
                y3 = ys[q + m]
                c.line([(X[1] + 232, y2), (X[2], y3)], GRY, 4)
                nd(X[2], y3, t3, DK)
                c.line([(X[2] + 232, y3), (X[4], y3)], GRY, 4)
                l, v = LV[q + m]
                c.rrect(X[4], y3 - 37, 150, 74, 12, fill=f(v))
                c.text(X[4] + 75, y3 + 15, 'PL ' + l, 40, WHITE if v > 0.6 else INK, True, 'c')
    sv(c, 'risk')


def hum(g):
    r = np.maximum(0, g - 0.5)
    return np.minimum(1.5, 0.6 * (np.sqrt(0.25 + 2 * r / 0.6) - 0.5))


# FIGURE E3_slide38_topic6_heat.png
#        E3, slide 38 "A network that learned the wrong thing" | topic E3.6 Guarding learned robots | book: Figure 37.7 (page 572)
#        only this one: python3 E3/E3_pictures.py heat
if do('heat'):
    P = [[np.array(w), np.array(b)] for w, b in json.load(open((ROOT + '/webots_exercises/E3_guardian/controllers/guardian/network.json')))]
    xs = np.linspace(0, 9, 280)
    gs = np.linspace(0, 3, 120)
    G1, X1 = np.meshgrid(gs, xs, indexing='ij')
    net = T.net(P, np.column_stack([X1.ravel() / 9 * 2 - 1, np.ones(X1.size), G1.ravel() / 2 - 1])).reshape(G1.shape).clip(0, 1.5)
    h = hum(G1)
    tr = X1 + 0.3 + G1
    col = lambda z: (np.stack([np.interp(z, [0, 0.75, 1.5], q) for q in ((222, 250, 40), (245, 205, 150), (240, 120, 150))], -1))
    col = lambda z: (np.stack([np.interp(z, [0, 0.5, 1, 1.5], q) for q in ((11, 143, 250, 228), (138, 205, 214, 87), (143, 196, 140, 46))], -1)).astype(
        np.uint8
    )
    W, H = 1406, 1060
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 20, fill=LT)
    a = c.arr()
    PW, PH = 1180, 330
    X0 = 150
    Y = (100, 560)
    for y, z in zip(Y, (h, net)):
        a[y : y + PH, X0 : X0 + PW] = cv2.resize(col(z)[::-1], (PW, PH), interpolation=cv2.INTER_CUBIC)
    c = from_arr(a)
    for y, t, cl in zip(Y, ('What the human driver would do', 'What the network has learned'), (SENSE, THINK)):
        c.text(X0, y - 26, t, 38, cl, True)
        c.rrect(X0, y, PW, PH, 1, stroke=GRY, lw=2)
        for g_ in range(4):
            c.text(X0 - 16, y + PH - g_ * 110 + 10, f'{g_} m', 28, GRY, al='r')
        for i, d in enumerate((2.4, 4.5, 6.6)):
            # the free way that belongs to a person standing in this door, for a cart front at x
            pts = [(X0 + x / 9 * PW, y + PH - (d - 0.18 - x - 0.3) / 3 * PH) for x in np.linspace(max(0, d - 0.48 - 3), d - 0.48, 20)]
            c.line(pts, WHITE, 8)
            c.line(pts, INK, 3, dash=[10, 8])
            c.text(X0 + (d - 1.7) / 9 * PW + (0), y + PH - 10 - (0), f'person at door {i+1}', 28, INK, True, 'c') if 0 else 0
    c.text(X0 + PW / 2, Y[1] + PH + 88, 'position of the cart along the lane, 0 to 9 m', 30, GRY, al='c')
    for i, d in enumerate((2.4, 4.5, 6.6)):
        c.text(X0 + (d - 0.48) / 9 * PW, Y[1] + PH + 44, f'door {i+1}', 30, ACT if i == 2 else INK, True, 'c')
        c.text(X0 + (d - 0.48) / 9 * PW, Y[0] + PH + 40, f'door {i+1}', 30, ACT if i == 2 else INK, True, 'c')
    k_ = c.c
    k_.save()
    k_.translate(50, Y[0] + PH - 40)
    k_.rotate(-pi / 2)
    c.text(0, 0, 'free way ahead', 30, GRY)
    k_.restore()
    for i in range(120):
        c.rrect(X0 + 700 + i * 2, 42, 3, 26, 0.1, fill=tuple(col(np.array(i / 119 * 1.5)) / 255.0))
    c.text(X0 + 684, 66, 'stop', 30, GRY, al='r')
    c.text(X0 + 952, 66, 'full speed', 30, GRY)
    sv(c, 'heat')
    # out of distribution? distance to the nearest training example
    X, Yy = T.demos([2.4, 4.5], 400, np.random.default_rng(1))
    from scipy.spatial import cKDTree

    s_c = np.array([4.5, 1, 2.0])
    tt = cKDTree(X * s_c)
    q = lambda x, g: tt.query(np.array([x / 9 * 2 - 1, 1, g / 2 - 1]) * s_c)[0]
    own = tt.query(X[::7] * s_c, k=2)[0][:, 1]
    print('typical neighbour distance (m): median %.3f, 99%% %.3f' % (np.median(own), np.quantile(own, 0.99)))
    for d in (2.4, 4.5, 6.6):
        print(
            'door',
            d,
            [
                (
                    'gap %.1f' % g,
                    'dist %.3f' % q(d - 0.48 - g, g),
                    'net %.2f' % T.net(P, np.array([[(d - 0.48 - g) / 9 * 2 - 1, 1, g / 2 - 1]]))[0],
                    'human %.2f' % hum(g),
                )
                for g in (0.5, 1, 2)
            ],
        )
    print('a person at x=8:', [('%.3f' % q(8 - 0.48 - g, g)) for g in (0.5, 1, 2)])
    print('rmse all', np.sqrt(np.mean((T.net(P, X) - Yy) ** 2)), 'n', len(X))
    ga = (X[:, 2] + 1) * 2
    w = (np.abs((X[:, 0] + 1) * 4.5 + X[:, 1] * (ga + 0.18) - 6.6) < 0.12) & (ga < 3.9)
    print(
        'examples with an echo at door 3:', w.sum(), 'of them closer than 1 m', (w & (ga < 1)).sum(), 'teacher mean speed there %.2f' % Yy[w & (ga < 1)].mean()
    )

# FIGURE E3_slide31_topic4_time.png
#        E3, slide 31 "What starts when?" | topic E3.4 Regulation | book: Figure 37.6 (page 570)
#        only this one: python3 E3/E3_pictures.py time
if do('time'):
    W, H = 1840, 730
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 20, fill=LT)
    f = lambda y, m, d=1: 90 + ((y - 2025) * 12 + (m - 1) + (d - 1) / 30) / 48 * 1660
    c.line([(60, 395), (1790, 395)], INK, 6)
    for y in range(2025, 2030):
        x = f(y, 1)
        c.line([(x, 380), (x, 410)], INK, 5)
        c.text(x + (0 if y < 2029 else -10), 446, str(y), 34, GRY, True, 'c')
    t = f(2026, 12, 25)
    c.line([(t, 120), (t, 640)], INK, 4, dash=[14, 10])
    c.rrect(t - 92, 640, 184, 60, 14, fill=INK)
    c.text(t, 681, 'Dec 2026', 34, WHITE, True, 'c')
    E = [
        ((2025, 2, 2), 'AI Act: prohibitions', ['2 Feb 2025'], THINK, -250, 0),
        ((2026, 8, 2), 'AI Act: transparency', ['2 Aug 2026'], THINK, -130, -190),
        ((2026, 12, 9), 'Product liability', ['also for software, 9 Dec 2026'], AMB, -265, -190),
        ((2027, 1, 20), 'Machinery Regulation', ['20 Jan 2027'], ACT, 150, 190),
        ((2027, 12, 2), 'AI Act: high risk', ['uses in Annex III, 2 Dec 2027'], THINK, -130, 20),
        ((2027, 12, 11), 'Cyber Resilience Act', ['11 Dec 2027'], SENSE, 240, 70),
        ((2028, 8, 2), 'AI rules for machines', ['2 Aug 2028, inside the', 'Machinery Regulation'], ACT, -270, -60),
    ]
    for d, n, s1, cl, dy, dx in E:
        x = f(*d)
        y = 395 + dy
        X_ = max(x + dx, 200)
        bot = y + 36 + 33 * (len(s1) - 1) + 14
        e = bot if dy < 0 else y - 36
        c.line([(x, 395), (x, e if abs(x - X_) < 120 else y - 12)], cl, 4)
        c.line([(x, y - 12), (X_ + 165, y - 12)], cl, 4) if X_ < x - 120 else 0
        c.line([(x, y - 12), (X_ - 165, y - 12)], cl, 4) if X_ > x + 120 else 0
        c.circ(x, 395, 13, fill=cl)
        c.text(X_, y, n, 35, cl if cl != AMB else (0.66, 0.44, 0.05), True, 'c')
        [c.text(X_, y + 36 + j * 33, z, 29, GRY, al='c') for j, z in enumerate(s1)]
    sv(c, 'time')

# FIGURE E3_slide47_simulation_trips.png
#        E3, slide 47 "The whole lecture in one picture" | Exercise and wrap-up
#        only this one: python3 E3/E3_pictures.py trips
if do('trips'):
    # real logs of Webots, made by  E3_webots_experiments.py trips  : place, speed, trip, time, contacts so far
    R = json.load(open(ROOT + '/E3/E3_webots_trips.json'))
    W, H = 1406, 960
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 20, fill=LT)
    X = lambda x: 130 + x / 9 * 1220
    PALE = (0.72, 0.77, 0.81)
    for i, (n, t, cl) in enumerate((('none', 'Without a guardian: 4 contacts, all at door 3', ACT), ('braking', 'With the braking rule: 0 contacts', GRN))):
        y0 = 425 + i * 445
        Y = lambda v: y0 - v / 1.6 * 270
        c.text(130, y0 - 296, t, 35, cl, True)
        c.line([(130, y0), (1350, y0)], GRY, 3)
        [c.text(112, Y(v) + 10, f'{v:.1f}', 28, GRY, al='r') for v in (0, 0.5, 1, 1.5)]
        [c.line([(130, Y(v)), (1350, Y(v))], LINE, 2) for v in (0.5, 1, 1.5)]
        for d, q in ((2.4, 1), (4.5, 2), (6.6, 3)):
            c.rrect(X(d) - 55, y0 - 270, 110, 270, 4, fill=AMB, a=0.16)
            c.text(X(d), y0 + 36, f'door {q}', 30, INK, True, 'c')
        marks = []
        for tr_ in range(12):
            L = [r for r in R[n] if r[2] == tr_]
            k0 = L[0][4]
            j = next((k for k, r in enumerate(L) if r[4] > k0), None)  # the moment of the contact
            pts = [(X(r[0]), Y(r[1])) for r in L]
            right = tr_ % 2 == 0
            kw = {} if right else dict(dash=[16, 9])
            if j is not None:
                c.line(pts[j::2], PALE, 3)
                marks.append(pts[max(0, j - 1)])
                pts = pts[: j + 1]
            c.line(pts[::2], THINK if right else SENSE, 3.5, 0.8, **kw)
        for x, y in marks:
            for sg in (-1, 1):
                c.line([(x - 15, y - 15 * sg), (x + 15, y + 15 * sg)], ACT, 8)
    c.text(130, 60, 'Speed in m/s, 12 trips', 32, INK, True)
    x = 560
    c.line([(x, 50), (x + 60, 50)], THINK, 5)
    c.text(x + 72, 60, 'to the right', 29, GRY)
    c.line([(x + 250, 50), (x + 310, 50)], SENSE, 5, dash=[16, 9])
    c.text(x + 322, 60, 'to the left', 29, GRY)
    for sg in (-1, 1):
        c.line([(x + 500, 50 - 12 * sg), (x + 524, 50 + 12 * sg)], ACT, 7)
    c.text(x + 540, 60, 'contact, then on', 29, GRY)
    sv(c, 'trips')
