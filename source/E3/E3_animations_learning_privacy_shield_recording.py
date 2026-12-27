import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from E3_animations_stopping_and_testing import *
from E3_scenario_test import *

do = do_(sys.argv[1:])

# FIGURE E3_slide18_topic2_hunt.gif
#        E3, slide 18 "Do not wait for failures, hunt them" | topic E3.2 Testing
#        only this one: python3 E3/E3_animations_learning_privacy_shield_recording.py hunt
if do('hunt'):
    import E3_scenario_search as Q

    cr = [(i, Q.rand(np.random.default_rng(i))[0]) for i in range(60)]
    ch = [(i, Q.hunt(np.random.default_rng(i))[0]) for i in range(300)]
    a = min(cr, key=lambda r: abs(r[1] - 44))  # 44 and 18: the medians of E3_scenario_search.py
    b = min(ch, key=lambda r: abs(r[1] - 18))
    print(a, b)
    na, PA, HA = Q.rand(np.random.default_rng(a[0]))
    nb, PB_, HB, MB = Q.hunt(np.random.default_rng(b[0]))
    PA = PA[:na]
    PB_ = PB_[:nb]
    n = 120
    G1 = np.stack(np.meshgrid(np.linspace(Q.LO[0], Q.HI[0], n), np.linspace(Q.LO[1], Q.HI[1], n)), -1).reshape(-1, 2)
    bad = (Q.run(G1)[0] > 0).reshape(n, n)
    W, H = 1240, 720
    P = 500
    X = [70, 700]
    Y0 = 130
    fr = []
    f = lambda i, p: (X[i] + (p[0] - Q.LO[0]) / (Q.HI[0] - Q.LO[0]) * P, Y0 + P - (p[1] - Q.LO[1]) / (Q.HI[1] - Q.LO[1]) * P)
    for k in range(max(na, nb) + 1):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        for i, (t, cl, Z, m) in enumerate((('Random scenarios', GRY, PA, na), ('Search near the worst ones', THINK, PB_, nb))):
            c.text(X[i], 62, t, 36, cl if i else INK, True)
            q = min(k, m)
            fin = k >= m
            c.text(X[i], 106, f'run {q}' + (': first contact' if fin else ''), 34, ACT if fin else GRY, True)
            c.rrect(X[i], Y0, P, P, 2, fill=WHITE)
            for jj in range(n):
                r = np.where(bad[jj])[0]
                if len(r):
                    c.rrect(X[i] + r[0] / n * P, Y0 + P - (jj + 1) / n * P, (r[-1] - r[0] + 1) / n * P, P / n + 0.6, 0.1, fill=ACT, a=0.35)
            c.rrect(X[i], Y0, P, P, 2, stroke=GRY, lw=2)
            for j in range(q):
                x, y = f(i, Z[j])
                last = fin and j == m - 1
                c.circ(x, y, 17 if last else 9, fill=ACT if last else cl, stroke=INK if last else WHITE, w=3 if last else 2)
            c.text(X[i], Y0 + P + 38, 'door 0.4 m away', 30, GRY)
            c.text(X[i] + P, Y0 + P + 38, '9 m', 30, GRY, al='r')
        k_ = c.c
        k_.save()
        k_.translate(50, Y0 + P - 20)
        k_.rotate(-pi / 2)
        c.text(0, 0, 'slow walker', 30, GRY)
        k_.restore()
        k_.save()
        k_.translate(50, Y0 + 135)
        k_.rotate(-pi / 2)
        c.text(0, 0, 'fast walker', 30, GRY)
        k_.restore()
        c.text(620, Y0 + P + 76, 'Pale orange: crossings with a contact. The search does not get this information.', 30, INK, al='c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E3_slide18_topic2_hunt.gif', 5, 64, dither='none', hold_last=12)

# FIGURE E3_notonslide_fleet.gif
#        not on a slide
#        only this one: python3 E3/E3_animations_learning_privacy_shield_recording.py fleet
if do('fleet'):
    rng = np.random.default_rng(12)
    n = 70
    W, H = 1240, 800
    PW, PH = 580, 440
    pos = rng.uniform([20, 20], [PW - 20, PH - 20], (n, 2))
    th = rng.uniform(0, 2 * pi, n)
    inf = np.zeros(n, bool)
    inf[np.argmin(np.hypot(*(pos - [PW / 2, PH / 2]).T))] = 1
    Rr = 62
    fr = []
    hist = []
    NF = 110
    s0 = int(np.argmax(inf))
    for k in range(NF):
        for _ in range(2):
            th += rng.normal(0, 0.25, n)
            pos += 2.2 * np.column_stack([np.cos(th), np.sin(th)])
            for d, L in ((0, PW), (1, PH)):
                o = (pos[:, d] < 16) | (pos[:, d] > L - 16)
                pos[:, d] = np.clip(pos[:, d], 16, L - 16)
                th[o] += pi / 2 + 0.7
        dd = np.hypot(pos[:, None, 0] - pos[None, :, 0], pos[:, None, 1] - pos[None, :, 1])
        near = (dd < Rr) & inf[None, :]
        new = (~inf) & (rng.random(n) < 1 - (1 - 0.05) ** near.sum(1))
        inf |= new
        hist.append(int(inf.sum()))
        c = Cv(W, H)
        for i, (t, cl, I) in enumerate((('The same key in all 70 robots', ACT, inf), ('Every robot has its own key', SENSE, np.arange(n) == s0))):
            x0 = 8 + i * 624
            c.rrect(x0, 2, 600, 540, 18, fill=LT)
            c.text(x0 + 24, 50, t, 35, cl, True)
            c.c.save()
            c.c.rectangle(x0, 2, 600, 540)
            c.c.clip()
            for j in range(n):
                p = (x0 + 10 + pos[j, 0], 80 + pos[j, 1])
                if I[j]:
                    c.circ(*p, Rr, fill=ACT, a=0.05)
            c.c.restore()
            for j in range(n):
                p = (x0 + 10 + pos[j, 0], 80 + pos[j, 1])
                c.bot(p[0], p[1], th[j], 14, body=ACT if I[j] else INK, eye=WHITE if I[j] else SENSE)
        c.rrect(8, 558, 1224, 236, 18, fill=LT)
        xs = lambda q: 320 + q / NF * 860
        ys = lambda v: 772 - v / 70 * 180
        c.text(30, 606, 'Robots under', 30, GRY)
        c.text(30, 640, 'foreign control', 30, GRY)
        c.text(30, 700, f'{hist[-1]} against 1', 40, ACT, True)
        c.line([(320, 772), (1190, 772)], GRY, 2)
        c.line([(320, ys(70)), (1190, ys(70))], LINE, 2, dash=[8, 8])
        c.text(1190, ys(70) + 30, 'all 70', 28, GRY, al='r') if hist[-1] < 66 else 0
        if k:
            c.line([(xs(q), ys(v)) for q, v in enumerate(hist)], ACT, 6)
            c.line([(xs(0), ys(1)), (xs(k), ys(1))], SENSE, 5)
        fr.append(c.arr())
    print('fleet', hist[::12], hist[-1], 'half at frame', next(i for i, v in enumerate(hist) if v >= 35))
    write_gif(fr, GIF + 'E3_notonslide_fleet.gif', 12, 64, dither='none', hold_last=20)

# FIGURE E3_slide41_topic6_cbf.gif
#        E3, slide 41 "Correct as little as possible" | topic E3.6 Guarding learned robots | book: Figure 37.8 (page 573)
#        only this one: python3 E3/E3_animations_learning_privacy_shield_recording.py cbf
if do('cbf'):
    W, H = 1240, 760
    OB = [(3.4, 2.15, 0.62), (5.6, 3.15, 0.62), (5.5, 0.95, 0.62), (7.9, 2.0, 0.62)]
    M = 124
    ox, oy = 14, 690
    Fx = lambda p: (ox + p[0] * M, oy - p[1] * M)
    rng = np.random.default_rng(3)
    dt = 0.06
    al = 3.0
    fr = []
    mn = 9
    ad = []

    def pol(p, k):
        g = np.array([9.4, 2.05])
        d = g - p
        d /= max(1e-6, np.linalg.norm(d))
        w = 0.75 * s_(k * 0.11) + 0.35 * s_(k * 0.27 + 1)
        R_ = np.array([[c_(w), -s_(w)], [s_(w), c_(w)]])
        return R_ @ d * 1.15

    p = np.array([0.7, 2.0])
    tr = [p.copy()]
    gh = [p.copy()]
    q = p.copy()
    k = 0
    hit = 0
    while p[0] < 9.2 and k < 330:
        u = pol(p, k)
        w = u.copy()
        A_ = []
        for x, y, r in OB:
            d = p - [x, y]
            h = d @ d - (r + 0.24) ** 2
            A_.append((2 * d, -al * h))
        for _ in range(60):
            for a, b in A_:
                e = a @ w - b
                if e < 0:
                    w = w - a * e / (a @ a)
        n_ = np.linalg.norm(w)
        w = w * min(1, 1.15 / n_)
        p = p + w * dt
        mn = min(mn, min(math.hypot(p[0] - x, p[1] - y) - r - 0.24 for x, y, r in OB))
        ug = pol(q, k)
        q = q + ug * dt
        ing = any(math.hypot(q[0] - x, q[1] - y) < r + 0.24 for x, y, r in OB)
        hit += ing
        ad.append(np.linalg.norm(w - u))
        tr.append(p.copy())
        gh.append(q.copy())
        k += 1
        if k % 3:
            continue
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        c.text(26, 50, 'The filter changes the command as little as possible', 35, INK, True)
        c.line([(28, 84), (80, 84)], THINK, 8)
        c.text(94, 94, 'wanted way', 30, THINK, True)
        c.line([(450, 84), (502, 84)], ACT, 8)
        c.text(516, 94, 'after the filter', 30, ACT, True)
        c.circ(770, 84, 11, fill=AMB)
        c.text(792, 94, 'person, distance to keep', 30, GRY)
        for x, y, r in OB:
            P = Fx((x, y))
            c.c.save()
            c.c.translate(*P)
            c.circ(0, 0, (r + 0.24) * M, fill=AMB, a=0.16)
            c.circ(0, 0, (r + 0.24) * M, stroke=AMB, w=3)
            c.c.restore()
            pers(c, *P, 26)
        c.line([Fx(z) for z in gh], THINK, 3, 0.45, dash=[9, 9])
        c.line([Fx(z) for z in tr], ACT, 5, 0.9)
        P = Fx(p)
        c.bot(P[0], P[1], -math.atan2(w[1], w[0]), 30)
        for v, cl in ((u, THINK), (w, ACT)):
            if np.linalg.norm(v) > 0.08:
                c.arrow(P[0], P[1], P[0] + v[0] * 105, P[1] - v[1] * 105, cl, 8, 24)
        G_ = Fx((9.4, 2.05))
        c.circ(*G_, 20, stroke=GRN, w=8)
        fr.append(c.arr())
    print('cbf steps', k, 'min distance to border', round(mn, 3), 'ghost inside', hit, 'share changed', np.mean(np.array(ad) > 0.02))
    write_gif(fr, GIF + 'E3_slide41_topic6_cbf.gif', 16, 64, dither='none', hold_last=16)

# FIGURE E3_slide25_topic3_priv.gif
#        E3, slide 25 "How much must the robot really see?" | topic E3.3 Ethics | book: Figure 37.5 (page 569)
#        only this one: python3 E3/E3_animations_learning_privacy_shield_recording.py priv
if do('priv'):
    w, h = 606, 340
    W, H = 1240, 800
    NF = 60
    fr = []
    NAM = [
        ('1  The full picture', '14 MB per second', ACT),
        ('2  The face removed', '14 MB per second', AMB),
        ('3  Only the joints', '2 kB per second', SENSE),
        ('4  Only distances', '14 kB per second', SENSE),
    ]

    def scene(k, only=False):
        c = Cv(w, h, (0.93, 0.90, 0.85) if not only else WHITE)
        u = 2 * pi * k / NF
        x = 300 + 70 * s_(u)
        st = s_(3 * u)
        J = {}
        hip = (x, 212)
        neck = (x + 6, 128)
        head = (x + 8, 98)
        kn = [(x - 16 + 26 * st, 258), (x + 16 - 26 * st, 258)]
        ft = [(x - 22 + 34 * st - 10 * max(0, -st), 308), (x + 22 - 34 * st - 10 * max(0, st), 308)]
        sh = [(x - 26, 140), (x + 34, 140)]
        el = [(x - 46 - 10 * st, 178), (x + 54 - 10 * st, 176)]
        ha = [(x - 38 - 26 * st, 214), (x + 52 - 26 * st, 210)]
        J = dict(hip=hip, neck=neck, head=head, kn=kn, ft=ft, sh=sh, el=el, ha=ha)
        if not only:
            c.rrect(-5, 300, w + 10, 50, 1, fill=(0.62, 0.48, 0.36))
            c.rrect(40, 196, 150, 84, 16, fill=(0.36, 0.50, 0.62))
            c.rrect(30, 226, 30, 78, 10, fill=(0.30, 0.43, 0.55))
            c.rrect(172, 226, 30, 78, 10, fill=(0.30, 0.43, 0.55))
            c.rrect(66, 48, 104, 74, 3, fill=(0.99, 0.98, 0.95), stroke=(0.45, 0.33, 0.22), lw=6)
            poly(c, [(74, 116), (108, 72), (130, 100), (142, 88), (162, 116)], (0.45, 0.66, 0.52))
            c.circ(146, 68, 8, fill=(0.95, 0.75, 0.30))
            c.rrect(452, 150, 120, 154, 4, fill=(0.70, 0.52, 0.34))
            [c.rrect(462, 160 + j * 36, 100, 28, 2, fill=(0.55, 0.40, 0.26)) for j in range(4)]
            c.text(512, 142, 'family photo', 17, (0.4, 0.3, 0.2), al='c')
            c.rrect(482, 86, 60, 44, 3, fill=WHITE, stroke=(0.45, 0.33, 0.22), lw=5)
            [c.circ(498 + j * 14, 106, 6, fill=(0.80, 0.60, 0.45)) for j in range(3)]
        b = (0.80, 0.30, 0.30) if not only else INK
        l = (0.22, 0.28, 0.40) if not only else INK
        sk = (0.86, 0.66, 0.50) if not only else INK
        for i in (0, 1):
            c.line([(hip[0] + (-8, 8)[i], hip[1]), kn[i], ft[i]], l, 22)
            c.line([sh[i], el[i]], b, 17)
            c.line([el[i], ha[i]], sk, 12)
            c.circ(*ha[i], 8, fill=sk)
        c.rrect(x - 24, 132, 62, 86, 20, fill=b)
        c.line([neck, (neck[0], 136)], sk, 14)
        c.circ(*head, 29, fill=sk)
        if not only:
            k_ = c.c
            k_.new_sub_path()
            k_.arc(head[0], head[1] - 4, 30, pi * 1.02, 2 * pi * 0.99)
            k_.close_path()
            c.col((0.25, 0.17, 0.12))
            k_.fill()
            [c.circ(head[0] + a, head[1] + 1, 8, stroke=(0.1, 0.1, 0.12), w=3) for a in (-10, 12)]
            [c.circ(head[0] + a, head[1] + 1, 2.6, fill=INK) for a in (-10, 12)]
            c.line([(head[0] - 7, head[1] + 16), (head[0] + 1, head[1] + 19), (head[0] + 10, head[1] + 15)], (0.6, 0.2, 0.2), 3)
            c.line([(head[0] - 2, head[1] + 1), (head[0] + 4, head[1] + 1)], (0.1, 0.1, 0.12), 3)
        return c, J

    rs = np.random.default_rng(2)
    pts = [(a, b) for a in range(8, w, 15) for b in range(8, h, 15)]
    for k in range(NF):
        c0, J = scene(k)
        a1 = c0.arr()
        a2 = a1.copy()
        hx, hy = map(int, J['head'])
        r = 38
        roi = a2[hy - r : hy + r, hx - r : hx + r]
        a2[hy - r : hy + r, hx - r : hx + r] = cv2.resize(cv2.resize(roi, (6, 6), interpolation=cv2.INTER_AREA), (2 * r, 2 * r), interpolation=0)
        roi = a2[82:134, 478:546]
        a2[82:134, 478:546] = cv2.resize(cv2.resize(roi, (5, 4), interpolation=cv2.INTER_AREA), (68, 52), interpolation=0)
        c3 = Cv(w, h, DK)
        m = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        B = (
            [(J['neck'], J['hip']), (J['neck'], J['sh'][0]), (J['neck'], J['sh'][1])]
            + [(J['sh'][i], J['el'][i]) for i in (0, 1)]
            + [(J['el'][i], J['ha'][i]) for i in (0, 1)]
            + [(J['hip'], J['kn'][i]) for i in (0, 1)]
            + [(J['kn'][i], J['ft'][i]) for i in (0, 1)]
            + [(J['neck'], J['head'])]
        )
        for a, b in B:
            c3.line([a, b], T_, 6)
        for p in [J['neck'], J['hip'], J['head']] + J['sh'] + J['el'] + J['ha'] + J['kn'] + J['ft']:
            c3.circ(*p, 8, fill=Y_)
        c1, _ = scene(k, True)
        mk = c1.arr()[..., 0] < 128
        c4 = Cv(w, h, DK)
        for a, b in pts:
            z = 0.35 if mk[b, a] else (0.62 if (30 < a < 202 and 196 < b < 304) or (452 < a < 572 and 150 < b < 304) else 1)
            cl = tuple(np.array(O_) * (1 - z) * 1.5 * np.ones(3) * 0.0 + np.array(O_ if z < 0.5 else Y_ if z < 0.9 else (0.30, 0.42, 0.50)))
            c4.circ(a, b, 4.2 if z < 0.9 else 2.6, fill=cl)
        im = np.full((H, W, 3), 255, np.uint8)
        c = Cv(W, H)
        for i in range(4):
            x, y = (i % 2) * 630, (i // 2) * 402
            c.rrect(x + 1, y + 1, 608, 394, 14, fill=LT)
            c.text(x + 14, y + 38, NAM[i][0], 32, INK, True)
            c.text(x + 594, y + 38, NAM[i][1], 28, NAM[i][2] if i != 1 else GRY, True, 'r')
        im = c.arr()
        for i, a in enumerate((a1, a2, c3.arr(), c4.arr())):
            x, y = (i % 2) * 630 + 2, (i // 2) * 402 + 52
            im[y : y + h, x : x + w] = a
        fr.append(im)
    write_gif(fr, GIF + 'E3_slide25_topic3_priv.gif', 12, 128, dither='none')

# FIGURE E3_slide14_topic2_opener.gif
#        E3, slide 14 "How do you know that it works?" | topic E3.2 Testing
#        only this one: python3 E3/E3_animations_learning_privacy_shield_recording.py o2
if do('o2'):
    S = 760
    n = 14
    NF = 72
    rng = np.random.default_rng(8)
    a = S - 120
    g_ = a / n
    bad = rng.random((n, n)) < 0.07
    fr = []
    for k in range(NF):
        c = Cv(S, S, DK)
        u = k / NF
        for i in range(n):
            for j in range(n):
                f = (i + j) / (2 * n) * 0.55
                x, y = 60 + i * g_, 60 + j * g_
                z = (u - f) % 1
                cl = (0.19, 0.26, 0.32) if z > 0.62 else (O_ if bad[i, j] else GN if (i * 7 + j * 3) % 5 else T_)
                s0 = 0.40 * g_ * (1 if z > 0.62 or z > 0.06 else 0.5 + z / 0.06 * 0.5)
                s1 = s0 * (1.22 if bad[i, j] and 0.06 < z < 0.62 else 1)
                c.rrect(x + g_ / 2 - s1, y + g_ / 2 - s1, 2 * s1, 2 * s1, 6, fill=cl, a=1 if z > 0.62 or bad[i, j] else 0.85)
                if bad[i, j] and 0.06 < z < 0.62:
                    q = s1 * 0.45
                    X_, Y_2 = x + g_ / 2, y + g_ / 2
                    c.line([(X_ - q, Y_2 - q), (X_ + q, Y_2 + q)], WHITE, 5)
                    c.line([(X_ + q, Y_2 - q), (X_ - q, Y_2 + q)], WHITE, 5)
        fr.append(c.arr())
    j = int(0.6 * NF)
    write_gif(fr[j:] + fr[:j], GIF + 'E3_slide14_topic2_opener.gif', 12, 64, dither='none')

# FIGURE E3_slide23_topic3_opener.gif
#        E3, slide 23 "Is it right to do it?" | topic E3.3 Ethics
#        only this one: python3 E3/E3_animations_learning_privacy_shield_recording.py o3
if do('o3'):
    S = 760
    NF = 80
    fr = []
    C0 = (380, 380)
    R = 290
    for k in range(NF):
        u = 2 * pi * k / NF
        op = 0.5 + 0.5 * c_(u)
        c = Cv(S, S, DK)
        k_ = c.c
        c.circ(*C0, R + 42, fill=(0.16, 0.23, 0.29))
        c.circ(*C0, R + 42, stroke=T_, w=5)
        k_.save()
        k_.arc(*C0, R, 0, 2 * pi)
        k_.clip()
        c.rrect(90, 90, 580, 580, 1, fill=(0.93, 0.90, 0.85))
        c.rrect(90, 520, 580, 200, 1, fill=(0.62, 0.48, 0.36))
        for x, cl in ((265, (0.80, 0.30, 0.30)), (380, SENSE), (495, THINK)):
            c.circ(x, 330 + 18 * (x != 380), 44, fill=(0.86, 0.66, 0.50))
            c.rrect(x - 52, 382 + 18 * (x != 380), 104, 170, 34, fill=cl)
            [c.circ(x + a, 328 + 18 * (x != 380), 5, fill=INK) for a in (-15, 15)]
        # shutter blades
        nb = 9
        rr = 18 + op * 250
        tw = 0.9 * (1 - op)
        pts = [(C0[0] + rr * c_(2 * pi * i / nb + tw), C0[1] + rr * s_(2 * pi * i / nb + tw)) for i in range(nb)]
        far = [(C0[0] + (R + 70) * c_(2 * pi * i / nb + tw + 0.75), C0[1] + (R + 70) * s_(2 * pi * i / nb + tw + 0.75)) for i in range(nb)]
        for i in range(nb):
            j = (i + 1) % nb
            s_h = 0.24 + 0.10 * (i % 2)
            poly(c, [pts[i], pts[j], far[j], far[i]], (s_h * 0.75, s_h, s_h * 1.18))
        for i in range(nb):
            c.line([pts[i], far[i]], (0.55, 0.63, 0.70), 2.5, 0.7)
            c.line([pts[i], pts[(i + 1) % nb]], (0.55, 0.63, 0.70), 2.5, 0.7)
        k_.restore()
        c.circ(*C0, R, stroke=(0.55, 0.63, 0.70), w=6)
        c.circ(*C0, R + 42, stroke=T_, w=8)
        [c.circ(C0[0] + (R + 21) * c_(a), C0[1] + (R + 21) * s_(a), 5, fill=(0.55, 0.63, 0.70)) for a in np.arange(24) * pi / 12]
        c.circ(C0[0] + 262, C0[1] - 262, 15, fill=O_ if op > 0.12 else (0.35, 0.42, 0.48))
        fr.append(c.arr())
    j = int(NF * 0.18)
    write_gif(fr[j:] + fr[:j], GIF + 'E3_slide23_topic3_opener.gif', 12, 96, dither='none')

# FIGURE E3_notonslide_o5.gif
#        not on a slide
#        only this one: python3 E3/E3_animations_learning_privacy_shield_recording.py o5
if do('o5'):
    S = 760
    NF = 84
    fr = []
    C0 = (380, 380)
    rng = np.random.default_rng(6)
    PK = [(rng.uniform(0, 2 * pi), i / 22 + rng.uniform(-0.01, 0.01), i % 3 == 0) for i in range(22)]
    Rs = 205
    for k in range(NF):
        c = Cv(S, S, DK)
        u = k / NF
        g1 = 0.5 + 0.5 * s_(4 * pi * u)
        for j in range(3):
            r = Rs + 60 + ((u * 2 + j / 3) % 1) * 150
            c.circ(*C0, r, stroke=(0.55, 0.63, 0.70), w=2, a=0.35 * (1 - (r - Rs - 60) / 150))
        c.circ(*C0, Rs, fill=T_, a=0.10)
        c.circ(*C0, Rs, stroke=T_, w=9, a=0.25)
        c.circ(*C0, Rs, stroke=T_, w=4)
        c.bot(*C0, -0.5 + 0.25 * s_(2 * pi * u), 92, body=(0.94, 0.96, 0.97), eye=SENSE)
        for a, t0, good in PK:
            z = ((u - t0) % 1) / 0.42
            if z > 1:
                continue
            r = 400 - z * (400 - 90) if good else (400 - z / 0.62 * (400 - Rs - 14) if z < 0.62 else Rs + 14 + (z - 0.62) / 0.38 * 110)
            al = 1 if good and z < 0.85 else (1 - z) / 0.15 if good else 1 if z < 0.62 else max(0, 1 - (z - 0.62) / 0.38)
            p = (C0[0] + r * c_(a), C0[1] + r * s_(a))
            cl = GN if good else O_
            c.rrect(p[0] - 19, p[1] - 14, 38, 28, 5, fill=cl, a=al)
            c.line([(p[0] - 17, p[1] - 11), (p[0], p[1] + 3), (p[0] + 17, p[1] - 11)], DK, 3, al)
            if not good and 0.62 < z < 0.80:
                q = (C0[0] + Rs * c_(a), C0[1] + Rs * s_(a))
                c.circ(*q, 18 + 90 * (z - 0.62), stroke=O_, w=5, a=1 - (z - 0.62) / 0.18)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E3_notonslide_o5.gif', 14, 64, dither='none')

# FIGURE E3_slide45_simulation_rec.gif
#        E3, slide 45 "This week in simulation: the guardian" | Exercise and wrap-up | book: Figure 37.9 (page 575)
#        only this one: python3 E3/E3_animations_learning_privacy_shield_recording.py rec
if do('rec'):
    fr = []
    W = 1240
    for i in range(135):
        a = [cv2.imread(f'{ROOT}/E3/rec{k}/{i:03d}.jpg')[..., ::-1][128:600] for k in (0, 1)]
        a = [cv2.resize(q, (W, int(472 * W / 1600)), interpolation=cv2.INTER_AREA) for q in a]
        h = a[0].shape[0]
        c = from_arr(np.vstack([a[0], np.full((10, W, 3), 255, np.uint8), a[1]]))
        for j, (t, cl) in enumerate((('Without a guardian', ACT), ('With the guardian', GRN))):
            c.rrect(14, 14 + j * (h + 10), 330, 52, 10, fill=WHITE)
            c.text(32, 50 + j * (h + 10), t, 34, cl, True)
        fr.append(c.arr())
    fr = fr[62:]
    print(fr[0].shape, len(fr))
    j = 38
    write_gif(fr[j:] + fr[:j], GIF + 'E3_slide45_simulation_rec.gif', 8, 128, dither='none')
