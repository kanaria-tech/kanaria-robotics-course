import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from D2_shared_drawing_helpers import *
import D2_part2_winding_road as RD
import warnings

warnings.filterwarnings('ignore')
BG = tuple(v / 255 for v in DKB)
GRd = (0.55, 0.62, 0.68)
PB2 = (0.17, 0.24, 0.30)
F1 = pickle.load(open(R2 + 'intermediate/road.pkl', 'rb'))  # D2_part2_drives_for_films.py
F2 = pickle.load(open(R2 + 'intermediate/f2.pkl', 'rb'))

# FIGURE D2_part2_topic3_opener.gif
#        D2, part 2 "Copying a teacher" | topic D2.3 Copying a teacher
#        only this one: python3 D2/D2_part2_opener_animations.py o1
if do('o1'):
    j = next(i for i, q in enumerate(F1['copy']) if 100 < q[3] < 150)
    q = F1['copy'][j]
    tr = q[0]
    off = q[3]
    te = F1['teacher'][j][0]
    fr = []
    S = 760
    sc = 330
    k0 = off - 46
    for k in range(k0, off + 22):
        c = Cv(S, S, BG)
        i = min(k, len(tr) - 1, off + 6)
        m = te[min(k, 199)]
        cx, cy = 0.5 * tr[i, 0] + 0.5 * m[0], 0.5 * tr[i, 1] + 0.5 * m[1]
        X = lambda a: S / 2 + (a - cx) * sc
        Y = lambda b: S / 2 - (b - cy) * sc
        P = [(X(a), Y(b)) for a, b in zip(RD.CX[::6], RD.CY[::6])]
        P.append(P[0])
        c.line(P, (0.75, 0.80, 0.83), RD.W * 2 * sc + 8)
        c.line(P, (0.23, 0.31, 0.38), RD.W * 2 * sc)
        for D, e, col in ((te, min(k, 199), SENSE), (tr, i, ACT)):
            c.line([(X(a), Y(b)) for a, b in D[max(0, e - 60) : e + 1, :2]], col, 7, 0.9)
            car(c, X(D[e, 0]), Y(D[e, 1]), D[e, 2], 58, col)
        yy, xx = np.mgrid[0:S, 0:S]
        e = np.minimum(np.minimum(xx, S - 1 - xx), np.minimum(yy, S - 1 - yy))
        f = np.clip(e / 70, 0, 1)[..., None]
        fr.append((c.arr() * f + np.array(DKB) * (1 - f)).round().astype(np.uint8))
    write_gif(fr, GIF + 'D2_part2_topic3_opener.gif', 11, 64, dither='none', hold_last=8)

# FIGURE D2_part2_topic4_opener.gif
#        D2, part 2 "From noise to movement" | topic D2.4 Copying movements of hands
#        only this one: python3 D2/D2_part2_opener_animations.py o2
if do('o2'):
    O = F2['one']
    fr = []
    S = 800
    xs = np.linspace(0, 1, 16)
    for k in list(range(0, 50)) + [49] * 3:
        c = Cv(S, S, BG)
        A = 230
        c.circ(S / 2, S / 2, 0.33 * A - 6, fill=(0.20, 0.42, 0.27))
        c.circ(S / 2 - 18, S / 2 - 18, 42, fill=(0.28, 0.52, 0.35))
        for y in O:
            yy = np.clip(y[k], -1.6, 1.6)
            c.line(
                [(S / 2 + A * b, S - 40 - (S - 80) * a) for a, b in zip(np.linspace(0, 1, 50), np.interp(np.linspace(0, 1, 50), xs, yy))],
                (0.55, 0.50, 0.95) if y[-1][8] > 0 else AMB,
                3.5,
                0.75,
            )
        fr.append(cv2.resize(c.arr(), (700, 700), interpolation=cv2.INTER_AREA))
    write_gif(fr, GIF + 'D2_part2_topic4_opener.gif', 10, 48, dither='none', hold_last=8)

# FIGURE D2_part2_topic9_opener.gif
#        D2, part 2 "Does it really work?" | topic D2.9 Does it really work?
#        only this one: python3 D2/D2_part2_opener_animations.py o4
if do('o4'):
    rng = np.random.default_rng(4)
    R = rng.random(100) < 0.7
    fr = []
    S = 760
    for k in list(range(0, 101, 2)) + [100] * 8:
        c = Cv(S, S, BG)
        n = max(1, k)
        g = int(R[:k].sum())
        for i in range(100):
            x, y = 40 + (i % 10) * 68, 30 + (i // 10) * 56
            c.rrect(x, y, 60, 48, 8, fill=PB2 if i >= k else (GRN if R[i] else ACT))
        z = 1.96
        p = g / n
        mid = (p + z * z / 2 / n) / (1 + z * z / n)
        hw = z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / (1 + z * z / n)
        X = lambda v: 40 + 672 * v
        c.line([(40, 650), (712, 650)], GRd, 4)
        c.line([(X(max(0, mid - hw)), 650), (X(min(1, mid + hw)), 650)], AMB, 20)
        c.circ(X(p), 650, 14, fill=WHITE)
        c.text(40, 706, '0%', 26, GRd)
        c.text(712, 706, '100%', 26, GRd, False, 'r')
        c.text(376, 712, f'{g} of {k}', 36, WHITE, True, 'c')
        fr.append(c.arr())
    print('last', g)
    write_gif(fr, GIF + 'D2_part2_topic9_opener.gif', 9, 48, dither='none', hold_last=6)
