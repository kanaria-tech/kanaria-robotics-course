import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import pickle, json, collections

do = do_(sys.argv[1:])
T = '/tmp/robotics/D3/'
J = {}


def head(c, t1, t2='', W=1240, H=640):
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(24, 48, t1, 34, INK, True)
    c.text(24, 88, t2, 29, GRY) if t2 else None


# ---- 1 the next word: a trigram model that has read made-up kitchen sentences

# FIGURE D3_part1_slide06_topic1_next.gif
#        D3, part 1, slide 6 "A language model guesses the next word" | topic D3.1 From chatbot to VLA
#        only this one: python3 D3/D3_part1_animations_2d.py next
if do('next'):
    r = np.random.default_rng(4)
    ob = ['lemon', 'lemon', 'lemon', 'cup', 'cup', 'spoon', 'plate', 'apple', 'bottle']
    cl = ['blue', 'blue', 'green', 'red', 'white']
    pl = ['bowl', 'bowl', 'box', 'sink']
    V = []
    for _ in range(2000):
        k = r.integers(5)
        o = r.choice(ob)
        if k <= 1:
            V.append(['put', 'the', o, 'into', 'the', r.choice(cl), r.choice(pl)])
        elif k == 2:
            V.append(['give', 'me', 'the', r.choice(cl), r.choice(ob)])
        elif k == 3:
            V.append(['open', 'the', r.choice(['drawer', 'door', 'bottle'])])
        else:
            V.append(['put', 'the', o, 'on', 'the', r.choice(['table', 'plate', 'shelf'])])
    C = collections.defaultdict(collections.Counter)
    for s in V:
        s = ['<', '<'] + s + ['.']
        for i in range(2, len(s)):
            C[s[i - 2], s[i - 1]][s[i]] += 1
    sent = ['put', 'the', 'lemon', 'into', 'the', 'blue', 'bowl', '.']
    W, H = 1240, 640
    fr = []
    ST = []
    for i, w in enumerate(sent):
        a = (['<', '<'] + sent)[i : i + 2]
        n = C[tuple(a)]
        tot = sum(n.values())
        top = n.most_common(5)
        ST.append((sent[:i], [(x, c_ / tot) for x, c_ in top], w))
    print([(x[2], x[1][:3]) for x in ST])
    for i, (pre, top, w) in enumerate(ST):
        for k in range(11):
            u = ease(k / 5)
            c = Cv(W, H)
            head(c, 'What is the next word?', 'a tiny model that has read 2,000 made-up kitchen sentences')
            x = 40
            for q in pre:
                wd = c.text(0, -90, q, 40, INK, True) + 30
                c.rrect(x, 120, wd, 64, 12, fill=THINK)
                c.text(x + 15, 166, q, 40, WHITE, True)
                x += wd + 10
            c.rrect(x, 120, 120, 64, 12, stroke=ACT, lw=4) if k < 8 else None
            if k >= 8:
                wd = c.text(0, -90, w, 40, INK, True) + 30
                c.rrect(x, 120, wd, 64, 12, fill=ACT)
                c.text(x + 15, 166, w, 40, WHITE, True)
            for j, (q, p) in enumerate(top):
                y = 262 + j * 74
                pick = q == w and k >= 6
                c.text(200, y + 12, q, 38, ACT if pick else INK, pick, 'r')
                c.rrect(225, y - 24, max(8, 820 * p * u), 50, 8, fill=ACT if pick else SENSE)
                c.text(240 + max(8, 820 * p * u), y + 12, f'{100*p:.0f}%', 34, ACT if pick else GRY, True)
            fr.append(c.arr())
    j = 33
    write_gif([fr[j - 1]] * 10 + fr[j:] + fr[:j], GIF + 'D3_part1_slide06_topic1_next.gif', 8, 48, dither='none')
# ---- 2 a picture becomes a row of pieces
K8 = cv2.imread(AS + 'D3_part1_slide09_topic1_kitchen.png')[..., ::-1].copy()

# FIGURE D3_part1_slide07_topic1_patch.gif
#        D3, part 1, slide 7 "A picture can be read like a sentence" | topic D3.1 From chatbot to VLA | book: Figure 30.2 (page 454)
#        only this one: python3 D3/D3_part1_animations_2d.py patch
if do('patch'):
    W, H = 1240, 640
    n = 8
    S = 480
    im = cv2.resize(K8, (S, S), interpolation=cv2.INTER_AREA)
    s = S // n
    fr = []
    N = 74

    def put(a, p, x, y, z):
        q = cv2.resize(p, (z, z), interpolation=cv2.INTER_AREA)
        x, y = int(x), int(y)
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(W, x + z), min(H, y + z)
        if x1 > x0 and y1 > y0:
            a[y0:y1, x0:x1] = q[y0 - y : y1 - y, x0 - x : x1 - x]

    zz = 56
    tx = lambda i: 560 + (i % 10) * 66
    ty = lambda i: 150 + (i // 10) * 66
    for k in range(N):
        c = Cv(W, H)
        head(c, 'A picture becomes a row of pieces: here 64, in many real models 256')
        c.text(560, 120, 'each piece is one “word” for the network', 30, GRY)
        a = c.arr()
        u = k / (N - 1)
        for i in range(n * n):
            px, py = i % n, i // n
            p = im[py * s : py * s + s, px * s : px * s + s]
            g_ = 6 * ease(u * 5)
            x0, y0 = 30 + px * (s + g_ * 0.35), 100 + py * (s + g_ * 0.35)
            t = ease((u - 0.18 - i / 64 * 0.55) / 0.14)
            x = x0 + (tx(i) - x0) * t
            y = y0 + (ty(i) - y0) * t
            z = int(round(s - (g_ if t <= 0 else g_) + (zz - s) * t))
            if t > 0:
                a[int(y0) : int(y0) + s - 6, int(x0) : int(x0) + s - 6] = (
                    a[int(y0) : int(y0) + s - 6, int(x0) : int(x0) + s - 6] * 0 + np.array([222, 228, 232])
                ).astype(np.uint8)
        for i in range(n * n):
            px, py = i % n, i // n
            p = im[py * s : py * s + s, px * s : px * s + s]
            g_ = 6 * ease(u * 5)
            x0, y0 = 30 + px * (s + g_ * 0.35), 100 + py * (s + g_ * 0.35)
            t = ease((u - 0.18 - i / 64 * 0.55) / 0.14)
            x = x0 + (tx(i) - x0) * t
            y = y0 + (ty(i) - y0) * t
            z = int(round(s - g_ + (zz - s + g_) * t))
            put(a, p, x, y, z)
        c = from_arr(a)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D3_part1_slide07_topic1_patch.gif', 14, 200, hold_last=16)
# ---- 3 which piece belongs to which word?

# FIGURE D3_part1_slide08_topic1_attn.gif
#        D3, part 1, slide 8 "Each word looks for its part of the picture" | topic D3.1 From chatbot to VLA | book: Figure 30.3 (page 454)
#        only this one: python3 D3/D3_part1_animations_2d.py attn
if do('attn'):
    n = 16
    im = cv2.resize(K8, (512, 512), interpolation=cv2.INTER_AREA)
    s = 32
    P = np.array([[im[j * s : j * s + s, i * s : i * s + s].reshape(-1, 3).mean(0) / 255 for i in range(n)] for j in range(n)]).reshape(-1, 3)
    import colorsys

    def fe(q):
        h, l, sa = colorsys.rgb_to_hls(*q)
        hue = lambda h0: max(0, 1 - abs((h - h0 + 0.5) % 1 - 0.5) / 0.07) * sa * min(1, l * 2.2)
        return [hue(0.14) * (sa > 0.6), hue(0.60), hue(0.42), hue(0.0), max(0, l - 0.80) * 5 * (sa < 0.6)]

    F = np.array([fe(q) for q in P])
    Q = dict(put=[0] * 5, the=[0] * 5, lemon=[1, 0, 0, 0, 0], into=[0] * 5, blue=[0, 1, 0, 0, 0], bowl=[0, 1, 0, 0, 0.25])
    sent = ['put', 'the', 'lemon', 'into', 'the', 'blue', 'bowl']
    W, H = 1240, 640
    fr = []
    out = {}

    def at(w):
        z = F @ np.array(Q[w], float) * 9
        a = np.exp(z - z.max())
        return a / a.sum()

    J['attn'] = {w: float(at(w).max()) for w in set(sent)}
    print(J['attn'])
    prev = np.full(256, 1 / 256.0)
    for i, w in enumerate(sent):
        a = at(w)
        for k in range(12):
            m = prev + (a - prev) * ease(k / 5)
            hm = cv2.resize((m / m.max()).reshape(n, n).astype(np.float32), (512, 512), interpolation=cv2.INTER_NEAREST)[..., None]
            flat = m.max() < 0.006
            g3 = im.mean(2, keepdims=True) * 0.45 + 40
            pic = (g3 * (1 - hm) + im * hm) if not flat else im * 0.45 + 60
            c = Cv(W, H)
            head(c, 'Each word looks for its pieces of the picture')
            b = c.arr()
            b[104:616, 30:542] = np.clip(pic, 0, 255).astype(np.uint8)
            c = from_arr(b)
            x = 590
            y = 150
            for j, q in enumerate(sent):
                wd = c.text(0, -90, q, 38, INK, True) + 30
                if x + wd > 1215:
                    x = 590
                    y += 78
                c.rrect(x, y, wd, 60, 12, fill=ACT if j == i else THINK)
                c.text(x + 15, y + 43, q, 38, WHITE, True)
                x += wd + 10
            c.text(590, 400, 'The strongest piece gets', 30, GRY)
            c.text(590, 462, f'{100*a.max():.0f}%' if a.max() > 0.01 else '0.4%', 56, ACT, True)
            c.text(590, 506, 'of the attention of this word.', 30, GRY)
            c.text(590, 590, '“put”, “the”, “into”: all pieces equal, 0.4%' if flat or a.max() < 0.006 else '', 29, GRY)
            fr.append(c.arr())
        prev = a
    write_gif([fr[35]] * 6 + fr[36:] + fr[:36], GIF + 'D3_part1_slide08_topic1_attn.gif', 9, 160)
    cv2.imwrite(T + 'attn.jpg', fr[34][..., ::-1])


# ---- 4 bins: one second of the real demonstration written with N steps
def chunk50():
    """50 movements (1 s at 50 Hz) of the hand: from the lemon over to the bowl, seen from above, in mm"""
    t = np.linspace(0, 1, 51)
    e = lambda x: np.array([q * q * q * (10 + q * (6 * q - 15)) for q in x])
    s = e(t)
    x = 215 + 20 * s + 34 * np.sin(pi * s) ** 2
    y = 85 - 200 * s
    z = 60 + 70 * np.sin(pi * s) ** 1.0
    P = np.column_stack([x, y, z])
    return P, np.diff(P, axis=0)


# FIGURE D3_part1_slide15_topic2_bins.gif
#        D3, part 1, slide 15 "Way 1: cut every axis into bins" | topic D3.2 Writing movements | book: Figure 30.5 (page 457)
#        only this one: python3 D3/D3_part1_animations_2d.py bins
if do('bins'):
    P, d = chunk50()
    LIM = 8.0
    W, H = 1240, 640
    fr = []
    Ns = [4, 8, 16, 32, 64, 256]
    print('max step', np.abs(d).max(0))
    res = {}

    def q(v, N):
        k = np.clip(((v + LIM) / (2 * LIM) * N).astype(int), 0, N - 1)
        return (k + 0.5) / N * 2 * LIM - LIM, k

    for N in Ns:
        e = np.cumsum(q(d, N)[0] - d, 0)
        res[N] = (float(np.linalg.norm(e[-1])), float(np.linalg.norm(e, axis=1).max()))
    J['bins'] = res
    print(res)

    def frame(N, m):
        c = Cv(W, H)
        panel(c, 0, 690, H, f'Sideways movement, cut into {N} bins', '50 movements in one second')
        panel(c, 710, 530, H, 'The way of the hand', 'seen from above')
        X = lambda i: 70 + i * 11.9
        Y = lambda v: 340 - v * 27
        if N <= 32:
            [c.line([(70, Y(-LIM + 2 * LIM * k / N)), (665, Y(-LIM + 2 * LIM * k / N))], LINE, 2) for k in range(N + 1)]
        else:
            c.rrect(70, Y(LIM), 595, Y(-LIM) - Y(LIM), 4, fill=(0.90, 0.92, 0.94))
        c.line([(X(i + 0.5), Y(d[i, 1])) for i in range(50)], SENSE, 6)
        v, _ = q(d[:, 1], N)
        pts = []
        [pts.extend([(X(i), Y(v[i])), (X(i + 1), Y(v[i]))]) for i in range(m)]
        c.line(pts, ACT, 4) if m else None
        c.text(70, 606, 'true', 30, SENSE, True)
        c.text(150, 606, 'written in bins', 30, ACT, True)
        f = lambda p: (975 + (p[1] + 15) * 1.75 * -1, 300 + (235 - p[0]) * 1.75)
        R = np.vstack([P[0], P[0] + np.cumsum(q(d, N)[0], 0)])
        c.circ(*f((235, -115)), 62, stroke=(0.13, 0.40, 0.80), w=8)
        c.line([f(p) for p in P], SENSE, 7)
        c.line([f(p) for p in R[: m + 1]], ACT, 5)
        c.circ(*f(P[0]), 15, fill=(0.98, 0.80, 0.12))
        c.circ(*f(R[m]), 11, fill=ACT)
        if m == 50:
            c.text(734, 560, f'{np.linalg.norm((R[-1]-P[-1])[:2]):.1f} mm', 48, ACT, True)
            c.text(734, 604, 'beside the goal after one second', 29, GRY)
        return c.arr()

    for N in Ns:
        fr += [frame(N, m) for m in list(range(0, 50, 6)) + [50]] + [frame(N, 50)] * 11
    J['bins2'] = {N: float(np.linalg.norm((np.cumsum(q(d, N)[0] - d, 0)[-1])[:2])) for N in Ns}
    print(J['bins2'])
    j = 21 * 3
    write_gif(fr[j - 10 :] + fr[: j - 10], GIF + 'D3_part1_slide15_topic2_bins.gif', 12, 48, dither='none')
# ---- 5 writing speed (times from the FAST paper; first row calculated from them)

# FIGURE D3_part1_slide17_topic2_slow.gif
#        D3, part 1, slide 17 "Writing word by word is slow" | topic D3.2 Writing movements | book: Figure 30.6 (page 458)
#        only this one: python3 D3/D3_part1_animations_2d.py slow
if do('slow'):
    W, H = 1240, 560
    rows = [
        ('one token per number', '700 tokens', 9.9, ACT),
        ('compressed first (FAST)', '53 tokens', 0.75, THINK),
        ('flow, ten steps', 'no tokens', 0.10, SENSE),
    ]
    fr = []
    fps = 10
    for k in range(0, int(10.4 * fps)):
        t = k / fps
        c = Cv(W, H)
        head(c, 'How long does the network write one second of movement?', 'two arms, 14 axes, 50 movements per second; real time', H=H)
        for i, (a, b, Tt, col) in enumerate(rows):
            y = 160 + i * 130
            c.text(24, y, a, 33, INK, True)
            c.text(24, y + 38, b, 29, GRY)
            c.rrect(420, y - 34, 640, 78, 12, fill=WHITE)
            f = min(1, t / Tt)
            c.rrect(420, y - 34, max(20, 640 * f), 78, 12, fill=col)
            c.text(1080, y + 16, f'{min(t,Tt):.2f} s' if Tt < 9 else f'{min(t,Tt):.1f} s', 38, col if f >= 1 else GRY, True)
            if f >= 1:
                c.text(440, y + 14, 'finished', 32, WHITE, True)
        c.text(24, 540, 'The robot needs a new second of movement every second.', 30, INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D3_part1_slide17_topic2_slow.gif', fps, 48, dither='none', hold_last=16)
# ---- 6 cosine waves

# FIGURE D3_part1_slide18_topic2_dct.gif
#        D3, part 1, slide 18 "Way 2: compress first, like a photo" | topic D3.2 Writing movements | book: Figure 30.7 (page 458)
#        only this one: python3 D3/D3_part1_animations_2d.py dct
if do('dct'):
    P, d = chunk50()
    v = d[:, 1]
    n = 50
    Tb = np.array([[math.sqrt((1 if k == 0 else 2) / n) * c_(pi * (i + 0.5) * k / n) for i in range(n)] for k in range(n)])
    co = Tb @ v
    q = np.round(co / 1.0)
    nz = [int((np.round(Tb @ d[:, a]) != 0).sum()) for a in range(3)]
    J['dct'] = dict(nz=nz, first=[int(x) for x in q[:12]], naive=150)
    print(J['dct'], 'err end mm', [float((Tb.T @ np.round(Tb @ d[:, a]) - d[:, a]).sum()) for a in range(3)])
    W, H = 1240, 640
    fr = []
    M = 12
    for m in range(0, M + 1):
        for k in range(8):
            u = ease(k / 5)
            c = Cv(W, H)
            panel(c, 0, 690, H, 'Movement as a sum of waves', f'{m} wave{"s" if m!=1 else ""} used')
            panel(c, 710, 530, H, 'How much of each wave', 'rounded to whole numbers')
            X = lambda i: 60 + i * 12
            Y = lambda z: 250 - z * 27 - 0
            Y = lambda z: 200 - z * 42
            c.line([(X(i + 0.5), Y(v[i])) for i in range(50)], SENSE, 6)
            w = q.copy()
            w[m:] = 0
            if m:
                w[m - 1] *= u
            r_ = Tb.T @ w
            c.line([(X(i + 0.5), Y(r_[i])) for i in range(50)], ACT, 5)
            c.text(60, 604, 'true', 30, SENSE, True)
            c.text(140, 604, 'rebuilt from the waves', 30, ACT, True)
            for j in range(M):
                x = 745 + j * 40
                h = q[j] * 5.4 * (u if j == m - 1 else 1)
                on = j < m
                y0 = 330
                c.rrect(x, min(y0, y0 - h), 32, max(4, abs(h)), 4, fill=(ACT if q[j] else GRY) if on else LINE)
                if on:
                    c.text(x + 16, y0 - h - 14 if h >= 0 else y0 - h + 34, mi(int(q[j])), 28, ACT if q[j] else GRY, True, 'c')
            c.text(734, 560, f'{nz[1]} numbers instead of 50', 38, ACT, True) if m == M else None
            c.text(734, 604, 'all waves after the last one round to 0', 28, GRY) if m == M else None
            fr.append(c.arr())
    write_gif(fr, GIF + 'D3_part1_slide18_topic2_dct.gif', 12, 48, dither='none', hold_last=22)


# ---- 7 flow matching: exact velocity field for a set of demonstrations around a vase
def demos(n=160, M=24, seed=0):
    r = np.random.default_rng(seed)
    t = np.linspace(0, 1, M)
    out = []
    for i in range(n):
        s = 1 if i % 2 else -1
        a = s * (0.62 + 0.10 * r.normal())
        b = 0.10 * r.normal()
        out.append(np.column_stack([-1 + 2 * t, a * np.sin(pi * t) + b * np.sin(2 * pi * t)]))
    return np.array(out)


# FIGURE D3_part1_slide20_topic2_flow.gif
#        D3, part 1, slide 20 "Way 3: start with noise and let it flow" | topic D3.2 Writing movements
# FIGURE D3_part1_slide19_topic2_mean.png
#        D3, part 1, slide 19 "The average of two good ideas can be a bad one" | topic D3.2 Writing movements
#        only this one: python3 D3/D3_part1_animations_2d.py flow
if do('flow'):
    D = demos()
    n, M, _ = D.shape
    Y1 = D[:, :, 1] * 1.0
    r = np.random.default_rng(3)
    x = r.normal(size=(18, M))
    X0 = x.copy()
    S = 10
    tr = [x.copy()]

    def vel(x, t):
        w = -((x[:, None] - t * Y1[None]) ** 2).sum(-1) / (2 * (1 - t) ** 2)
        w = np.exp(w - w.max(1, keepdims=True))
        w /= w.sum(1, keepdims=True)
        return (w @ Y1 - x) / (1 - t)

    def sample(S, x):
        L = [x.copy()]
        for k in range(S):
            x = x + vel(x, k / S) / S
            L.append(x.copy())
        return L

    tr = sample(S, X0)
    fin = tr[-1]
    mean = Y1[:60].mean(0)  # the 60 demonstrations of the picture
    J['flow'] = dict(left=int((fin[:, M // 2] > 0).sum()), right=int((fin[:, M // 2] < 0).sum()), mean_mid=float(mean[M // 2]))
    print(J['flow'])
    big_ = r.normal(size=(400, M))
    ref = sample(100, big_)[-1]
    J['flowsteps'] = {k: float(np.sqrt(((sample(k, big_)[-1] - ref) ** 2).mean())) for k in (1, 2, 3, 5, 10, 20)}
    print(J['flowsteps'])
    # how many paths hit the vase: D3_part1_numbers.py, block vase
    W, H = 1240, 640
    fr = []
    f = lambda t, y: (620 + (-1 + 2 * t) * 520, 350 - y * 205)
    N = 36
    for k in range(N + 1):
        u = min(1, k / N) * S
        i = min(S - 1, int(u))
        a = u - i
        z = tr[i] * (1 - a) + tr[i + 1] * a
        c = Cv(W, H)
        head(c, 'From noise to movement in ten steps', f'step {min(S,int(u+1e-6))} of 10')
        c.c.save()
        c.c.rectangle(4, 104, 1232, 470)
        c.c.clip()
        c.circ(620, 350, 52, fill=(0.70, 0.80, 0.84))
        c.circ(620, 350, 34, fill=(0.55, 0.68, 0.74))
        c.circ(620, 350, 52, stroke=GRY, w=4)
        c.text(620, 360, 'vase', 28, INK, True, 'c')
        for j in range(18):
            col = SENSE if fin[j, M // 2] > 0 else ACT
            c.line([f(m / (M - 1), z[j, m]) for m in range(M)], col, 3, 0.75)
        c.c.restore()
        c.circ(*f(0, 0), 16, fill=INK)
        c.circ(*f(1, 0), 16, fill=INK)
        c.text(f(0, 0)[0] - 0, 430, 'hand', 28, INK, True, 'c')
        c.text(f(1, 0)[0], 430, 'goal', 28, INK, True, 'c')
        if k == N:
            c.text(24, 612, 'Both ways around the vase are kept. No path goes through the middle.', 30, INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D3_part1_slide20_topic2_flow.gif', 9, 24, dither='none', hold_last=16)
    # the average answer
    c = Cv(1240, 560)
    c.rrect(1, 1, 1238, 558, 18, fill=LT)
    f = lambda t, y: (620 + (-1 + 2 * t) * 520, 280 - y * 220)
    [c.line([f(m / (M - 1), D[j, m, 1]) for m in range(M)], SENSE if j % 2 else ACT, 2, 0.35) for j in range(60)]
    c.circ(620, 280, 56, fill=(0.70, 0.80, 0.84))
    c.circ(620, 280, 56, stroke=GRY, w=4)
    c.line([f(m / (M - 1), mean[m]) for m in range(M)], INK, 9)
    c.circ(*f(0, 0), 18, fill=INK)
    c.circ(*f(1, 0), 18, fill=INK)
    c.text(150, 60, 'demonstrations: left of the vase', 32, SENSE, True)
    c.text(150, 530, 'demonstrations: right of the vase', 32, ACT, True)
    c.text(1216, 60, 'black: the average, into the vase', 32, INK, True, 'r')
    cv2.imwrite(AS + 'D3_part1_slide19_topic2_mean.png', c.arr()[..., ::-1])
# ---- 8 think and move

# FIGURE D3_part1_slide22_topic2_chunk.gif
#        D3, part 1, slide 22 "Chunks: think once, move fifty times" | topic D3.2 Writing movements | book: Figure 30.10 (page 460)
#        only this one: python3 D3/D3_part1_animations_2d.py chunk
if do('chunk'):
    W, H = 1240, 640
    fr = []
    N = 100
    Tt = 5.0
    th = 0.35
    ch = 1.0

    def lane(c, y, name, sub, seg, t, col, pos):
        c.text(24, y - 6, name, 32, INK, True)
        c.text(24, y + 32, sub, 28, GRY)
        x = lambda q: 430 + q * 130
        for a, b, k in seg:
            if a < t:
                c.rrect(x(a) + 1, y - (44 if k == 't' else 0), max(2, (min(b, t) - a) * 130 - 2), 40, 6, fill=THINK if k == 't' else col)
        c.line([(x(t), y - 60), (x(t), y + 56)], INK, 3)
        c.text(1216, y + 110, f'{pos:.1f} s of movement', 30, col, True, 'r')

    def segs(kind):
        o = []
        t = 0
        if kind == 0:
            while t < Tt:
                o += [(t, t + th, 't'), (t + th, t + th + ch, 'm')]
                t += th + ch
        else:
            o = [(0, th, 't')]
            t = th
            while t < Tt:
                o += [(t, t + ch, 'm'), (t + ch - th - 0.1, t + ch - 0.1, 't')]
                t += ch
        return o

    for k in range(N + 1):
        t = Tt * k / N
        c = Cv(W, H)
        head(c, 'Think, move, think, move', 'violet: the network writes the next second   orange, teal: the arm moves')
        for i, (nm, sb, col) in enumerate((('Stop and think', 'the arm waits', ACT), ('Think while moving', 'the arm never waits', SENSE))):
            sg = segs(i)
            mv = sum(max(0, min(b, t) - a) for a, b, q in sg if q == 'm')
            lane(c, 220 + i * 220, nm, sb, sg, t, col, mv)
        fr.append(c.arr())
    J['chunk'] = [sum(max(0, min(b, Tt) - a) for a, b, q in segs(i) if q == 'm') for i in (0, 1)]
    print(J['chunk'])
    write_gif(fr, GIF + 'D3_part1_slide22_topic2_chunk.gif', 20, 48, dither='none', hold_last=30)
# ---- 9 one outlier spoils the bins
if do('norm'):
    r = np.random.default_rng(2)
    v = np.r_[r.normal(size=20000) * 1.6, r.normal(size=60) * 4 + 90]
    v = np.clip(v, -6, None)
    lo, hi = v.min(), v.max()
    q1, q99 = np.percentile(v, [1, 99])
    J['norm'] = dict(
        lo=float(lo),
        hi=float(hi),
        q1=float(q1),
        q99=float(q99),
        w_all=float((hi - lo) / 256),
        w_q=float((q99 - q1) / 256),
        used=int(np.ceil((q99 - q1) / ((hi - lo) / 256))),
    )
    print(J['norm'])
P_ = 'D3/D3_part1_numbers.json'
O = json.load(open(P_)) if os.path.exists(P_) else {}
O.update(J)
json.dump(O, open(P_, 'w'), indent=0)
