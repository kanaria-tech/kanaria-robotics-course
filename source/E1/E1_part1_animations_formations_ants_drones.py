import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

exec(open((ROOT + '/E1/E1_part1_animations_2d.py')).read().split('# ------------------------------------------------------------ film or flock')[0])
from scipy.optimize import linear_sum_assignment as lsa

# ------------------------------------------------------------ meeting point, then formations: consensus with offsets

# FIGURE E1_part1_topic2_form.gif
#        E1, part 1, "From a meeting point to a formation" | topic E1.2 Swarms | also a picture in the book
#        only this one: python3 E1/E1_part1_animations_formations_ants_drones.py form
if do('form'):
    H = 700
    n = 10
    g = np.random.default_rng(4)
    x = g.random((n, 2)) * np.array([9.6, 5.0]) + np.array([0.8, 0.6])
    A = np.zeros((n, n))
    for i in range(n):
        for d in (1, 2):
            A[i, (i + d) % n] = A[(i + d) % n, i] = 1
    zero = np.zeros((n, 2))
    ring = np.array([[2.2 * c_(2 * pi * i / n), 2.2 * s_(2 * pi * i / n)] for i in range(n)])
    V = np.array([[-0.72 * abs(i - 4.5) if n % 2 == 0 else 0, 0.5 * (i - 4.5)] for i in range(n)], float)  # a wedge like a flock of geese
    V -= V.mean(0)
    # two rows of five
    sq = np.array([[1.15 * (i % 5 - 2), -0.75] if i < 5 else [1.15 * (2 - i % 5), 0.75] for i in range(n)], float)
    seq = [
        ('Nobody has a place yet', None, 8),
        ('Offset 0: they meet', zero, 30),
        ('Offset on a circle', ring, 30),
        ('Offset on a wedge', V, 34),
        ('Offset in two rows', sq, 34),
    ]
    fr = []
    drift = np.array([0.0, 0.0])
    for name, o, m in seq:
        for k in range(m):
            c = Cv(W, H)
            panel(c, 0, W, H, name)
            mx = x.mean(0)
            P = [(620 + (q[0] - mx[0]) * 120, 382 - (q[1] - mx[1]) * 120) for q in x]
            for i in range(n):
                for j in range(i):
                    if A[i, j]:
                        c.line([P[i], P[j]], LINE, 2.5)
            for i, p in enumerate(P):
                c.circ(*p, 16, fill=SENSE if o is not None else INK)
                c.circ(*p, 6, fill=WHITE)
            c.text(W - 28, 48, 'every robot knows only its four neighbours', 30, GRY, al='r')
            fr.append(c.arr())
            if o is not None:
                d = x[None] - x[:, None] - (o[None] - o[:, None])
                x = x + 0.10 * (d * A[..., None]).sum(1)
    write_gif(fr, GIF + 'E1_part1_topic2_form.gif', 13, 64, dither='none', hold_last=12)
# ------------------------------------------------------------ the wave runs backwards

# FIGURE E1_part1_slide24_topic2_chain.gif
#        E1, part 1, slide 24 "Do not only look at the one in front" | topic E1.2 Swarms
#        only this one: python3 E1/E1_part1_animations_formations_ants_drones.py chain
if do('chain'):
    H = 470
    J = json.load(open((ROOT + '/E1/E1_part1_numbers.json')))
    src = open((ROOT + '/E1/E1_part1_numbers.py')).read()
    a = src.index("    def chain(")
    b = src.index("    for look in ('front'")
    ns = {'np': np, 'math': math}
    exec('\n'.join(l[4:] for l in src[a:b].split('\n')), ns)
    S = {k: ns['chain'](look=k) for k in ('front', 'leader')}
    fr = []
    sc = 66
    ts = [i for i in range(80, int(30 / 0.05), 5)]
    for i in ts:
        c = Cv(W, H)
        for q, (k, t1) in enumerate((('front', 'Each one looks at the robot in front'), ('leader', 'Each one also hears the first robot by radio'))):
            y0 = q * 240
            panel(c, 0, W, 225, t1, y=y0, sz=33)
            t, x, v = S[k][i]
            y = y0 + 140
            clip(c, 4, y0 + 60, W - 8, 160)
            X0 = x[0] - 0
            c.rrect(10, y + 22, W - 20, 7, 3, fill=LINE)
            for g in range(-2, 30):
                X = 1150 - (t * 1 - 0) * 0 + ((g * 2 - (x[0] % 2)) * sc) - 26 * sc / 2 - 0
                c.rrect(X % (W + 0), y + 34, 40, 5, 2, fill=LINE)
            for j in range(8):
                X = 1150 - (x[0] - x[j]) * sc
                u = min(max(v[j], 0), 1)
                col = mix(ACT, SENSE, min(1, max(0, (u - 0.1) / 0.75)))
                c.rrect(X - 30, y - 24, 60, 34, 8, fill=col)
                [c.circ(X + e, y + 14, 9, fill=INK) for e in (-16, 16)]
                c.text(X, y + 2, str(j + 1), 27, WHITE, True, 'c')
                c.text(X, y - 36, f'{max(v[j],0):.1f}', 27, ACT if u < 0.35 else GRY, u < 0.35, 'c')
            un(c)
        c.text(W - 26, 46, 'speed in m/s', 28, GRY, al='r')
        fr.append(c.arr())
    k0 = [j for j, i in enumerate(ts) if S['front'][i][2][5] < 0.02]
    print('6th stands at', [S['front'][ts[j]][0] for j in k0][:3])
    k0 = k0[len(k0) // 2]
    fr = fr[k0:] + fr[:k0]
    write_gif(fr, GIF + 'E1_part1_slide24_topic2_chain.gif', 12, 128, dither='none', hold_first=14)
# ------------------------------------------------------------ paint on the floor: two ways, one is twice as long

# FIGURE E1_part1_topic2_ants.gif
#        E1, part 1, slide 25 "Talking without a radio: leave a trace" | topic E1.2 Swarms
#        only this one: python3 E1/E1_part1_animations_formations_ants_drones.py ants
if do('ants'):
    H = 600
    g = random.Random(3)
    L = {0: 30, 1: 60}
    ph = [1.0, 1.0]
    N = 40
    ants = []
    hist = []
    fr = []
    tot = [0, 0]

    def pos(b, u):  # 0..1 from nest to food
        x = 190 + 860 * u
        y = 330 - (118 if b == 0 else -0) * 0
        if b == 0:
            return (x, 330 - 95 * s_(pi * u) ** 0.6 if 0 < u < 1 else 330)
        return (190 + 860 * u + (0 if 0 < u < 1 else 0), 330 + 190 * (abs(s_(pi * u)) ** 0.45))

    share = []
    pher = []
    for t in range(420):
        if t % 3 == 0 and len(ants) < N:
            ants.append([0, 0 if g.random() < 0.5 else 1, 0, 1])
        for a in ants:
            if a[2] == 0:  # at an end: choose by smell
                p0 = (ph[0] + 0.6) ** 2
                p1 = (ph[1] + 0.6) ** 2
                a[1] = 0 if g.random() < p0 / (p0 + p1) else 1
            a[2] += 1
            if a[2] >= L[a[1]]:
                ph[a[1]] += 0.35
                tot[a[1]] += 1
                a[2] = 0
                a[3] = -a[3]
                a[0] = 0
        ph = [max(p * 0.985, 0.02) for p in ph]
        share.append(sum(1 for a in ants if a[1] == 0) / max(1, len(ants)))
        pher.append(ph[:])
        if t % 4 == 0:
            c = Cv(W, H)
            panel(c, 0, W, H, 'No ant measures the way. Each one leaves a trace.')
            mx = max(max(ph), 1e-3)
            for b in (0, 1):
                pts = [pos(b, i / 80) for i in range(81)]
                c.line(pts, (0.83, 0.86, 0.89), 30)
                c.line(pts, THINK, 26, min(0.85, 0.06 + 0.8 * ph[b] / 8))
            for a in ants:
                u = a[2] / L[a[1]]
                u = u if a[3] > 0 else 1 - u
                X, Y = pos(a[1], min(max(u, 0.001), 0.999))
                c.circ(X, Y, 8, fill=INK)
            for X, l, cl in ((190, 'nest', INK), (1050, 'food', GRN)):
                c.circ(X, 330, 40, fill=cl)
                c.text(X, 408, l, 30, cl, True, 'c')
            c.text(620, 205, 'short way', 29, GRY, al='c')
            c.text(620, 572, 'way that takes twice as long', 29, GRY, al='c')
            c.text(W - 26, 96, '%d%% take the short way' % round(100 * np.mean(share[-24:])), 34, THINK, True, 'r')
            fr.append(c.arr())
    print('ants', [round(np.mean(share[i : i + 24]), 2) for i in range(0, 420, 60)])
    write_gif(fr, GIF + 'E1_part1_topic2_ants.gif', 12, 96, dither='none', hold_last=16)


# ------------------------------------------------------------ a light show: orange -> bird
def shape_pts(draw, n, seed):
    c = Cv(600, 600, (0, 0, 0))
    draw(c)
    im = c.arr().astype(int)
    m = np.argwhere(im.sum(2) > 40)
    g = np.random.default_rng(seed)
    p = m[g.choice(len(m), n, replace=False)].astype(float)
    for _ in range(40):  # Lloyd: spread the points evenly
        d = ((m[:, None, ::1] - p[None]) ** 2).sum(2) if len(m) < 6000 else None
        if d is None:
            m = m[g.choice(len(m), 5500, replace=False)]
            d = ((m[:, None] - p[None]) ** 2).sum(2)
        a = d.argmin(1)
        for i in range(n):
            if (a == i).any():
                p[i] = m[a == i].mean(0)
    q = np.clip(p.round().astype(int), 0, 599)
    return np.c_[p[:, 1], p[:, 0]], im[q[:, 0], q[:, 1]] / 255.0


def orange(c):
    c.circ(300, 335, 205, fill=(1, 0.60, 0.15))
    poly(c, [(300, 140), (350, 70), (440, 55), (400, 120)], (0.35, 0.85, 0.35))
    c.line([(300, 140), (292, 95)], (0.55, 0.75, 0.35), 12)


def bird(c):  # a butterfly
    for m in (-1, 1):
        k = c.c
        X = lambda x: 300 + m * x
        k.move_to(X(12), 290)
        k.curve_to(X(60), 120, X(210), 50, X(265), 95)
        k.curve_to(X(300), 170, X(230), 310, X(12), 318)
        k.close_path()
        c.col((0.30, 0.78, 1.0))
        k.fill()
        k.move_to(X(12), 322)
        k.curve_to(X(120), 325, X(215), 370, X(200), 455)
        k.curve_to(X(170), 540, X(60), 500, X(12), 350)
        k.close_path()
        c.col((0.78, 0.52, 1.0))
        k.fill()
    c.line([(300, 225), (300, 470)], (1, 0.95, 0.75), 20)


# FIGURE E1_part1_topic2_show.gif
#        E1, part 1, "How 320 drones change their picture" | topic E1.2 Swarms
#        only this one: python3 E1/E1_part1_animations_formations_ants_drones.py show
if do('show'):
    n = 320
    Pa, Ca = shape_pts(orange, n, 1)
    Pb, Cb = shape_pts(bird, n, 2)
    np.savez('/tmp/robotics/E1/show.npz', Pa=Pa, Ca=Ca, Pb=Pb, Cb=Cb)
    sc = 0.21  # 1 px = 0.21 m -> about 90 m
    D = np.linalg.norm(Pa[:, None] - Pb[None], axis=2) * sc
    g = np.random.default_rng(0)
    rnd = g.permutation(n)
    r, b = lsa(D**2)

    def mn(idx):  # the smallest distance of two drones during the flight, exactly
        A_ = (Pa[:, None] - Pa[None]) * sc
        B_ = (Pb[idx][:, None] - Pb[idx][None]) * sc - A_
        u = np.clip(-(A_ * B_).sum(2) / np.maximum((B_ * B_).sum(2), 1e-12), 0, 1)
        return float((np.linalg.norm(A_ + u[..., None] * B_, axis=2) + np.eye(n) * 99).min())

    st = dict(
        rand=[float(D[range(n), rnd].mean()), float(D[range(n), rnd].max()), mn(rnd)],
        opt=[float(D[r, b].mean()), float(D[r, b].max()), mn(b)],
        still=[min(float((np.linalg.norm(Q[:, None] - Q[None], axis=2) + np.eye(n) * 999).min()) * sc for Q in (Pa, Pb))],
    )
    print(st)
    json.dump(st, open((ROOT + '/E1/E1_part1_drone_show.json'), 'w'))
    H = 700
    fr = []
    seqs = [('Places given by chance', rnd), ('Best places calculated', b)]
    for k in range(64):
        u = ease((k - 8) / 40)
        c = Cv(W, H)
        for q, (t1, idx) in enumerate(seqs):
            c.rrect(640 * q, 0, 600, H, 18, fill=DK)
            c.text(640 * q + 26, 50, t1, 35, WHITE, True)
            Q = Pa + (Pb[idx] - Pa) * u
            col = Ca * (1 - u) + Cb[idx] * u
            for p, cc in zip(Q, col):
                X, Y = 640 * q + 20 + p[0] * 0.93, 85 + p[1] * 0.95
                c.circ(X, Y, 8, fill=tuple(cc), a=0.22)
                c.circ(X, Y, 4.2, fill=tuple(cc))
            w = st['rand' if q == 0 else 'opt']
            c.text(
                640 * q + 26,
                H - 28,
                f'longest flight {w[1]:.0f} m,  smallest gap ' + ('under 1 cm' if w[2] < 0.01 else f'{w[2]:.1f} m'),
                30,
                (0.80, 0.86, 0.90),
            )
        fr.append(c.arr())
    k0 = 26
    fr = fr[k0:] + fr[:k0]
    write_gif(fr, GIF + 'E1_part1_topic2_show.gif', 14, 160, dither='none', hold_first=6)
