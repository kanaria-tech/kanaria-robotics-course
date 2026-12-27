"""Factor graphs (C3.9). python3 C3/C3_part2_factor_graphs.py spring smooth sparse robust o9"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import json

do = do_(sys.argv[1:])
PF = ROOT + '/C3/C3_part2_factor_graphs.json'
J = json.load(open(PF)) if os.path.exists(PF) else {}
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
V_ = (0.60, 0.55, 0.92)
GR = (0.55, 0.63, 0.70)
wr = lambda n, c: cv2.imwrite(AS + n, (c if isinstance(c, np.ndarray) else c.arr())[..., ::-1])
wrap = lambda a: (a + pi) % (2 * pi) - pi


def rel(a, b):
    c, s = math.cos(a[2]), math.sin(a[2])
    d = b[:2] - a[:2]
    return np.array([c * d[0] + s * d[1], -s * d[0] + c * d[1], wrap(b[2] - a[2])])


def add(a, z):
    c, s = math.cos(a[2]), math.sin(a[2])
    return np.array([a[0] + c * z[0] - s * z[1], a[1] + s * z[0] + c * z[1], wrap(a[2] + z[2])])


def tables(X, E, robust=False):
    """E: (i,j,z,info[3]). The tables H and b of the least squares problem at X, and its loss. robust: Cauchy weights on the loops"""
    n = len(X)
    H = np.zeros((3 * n, 3 * n))
    b = np.zeros(3 * n)
    F = 0
    for i, j, z, I in E:
        e = rel(X[i], X[j]) - z
        e[2] = wrap(e[2])
        c, s = math.cos(X[i, 2]), math.sin(X[i, 2])
        d = X[j, :2] - X[i, :2]
        A = np.array([[-c, -s, -s * d[0] + c * d[1]], [s, -c, -c * d[0] - s * d[1]], [0, 0, -1.0]])
        B = np.array([[c, s, 0], [-s, c, 0], [0, 0, 1.0]])
        r2 = e @ (I * e)
        w = 1.0
        if robust and abs(i - j) > 1:
            w = 1 / (1 + r2 / 4.0)
            F += 4 * math.log(1 + r2 / 4.0)
        else:
            F += r2
        W = np.diag(I * w)
        a_, b_ = slice(3 * i, 3 * i + 3), slice(3 * j, 3 * j + 3)
        H[a_, a_] += A.T @ W @ A
        H[a_, b_] += A.T @ W @ B
        H[b_, a_] += B.T @ W @ A
        H[b_, b_] += B.T @ W @ B
        b[a_] += A.T @ W @ e
        b[b_] += B.T @ W @ e
    H[:3, :3] += np.eye(3) * 1e8
    return H, b, F


def moved(X, dx):
    X = X + dx.reshape(-1, 3)
    X[:, 2] = wrap(X[:, 2])
    return X


def solve(X, E, it=8, keep=None):
    """a fixed number of Gauss-Newton steps"""
    err = []
    for q in range(it):
        H, b, F = tables(X, E)
        err.append(F)
        if keep is not None:
            keep.append(X.copy())
        X = moved(X, np.linalg.solve(H, -b))
    return X, err, H


def settle(X, E, robust=False):
    """Levenberg-Marquardt until the loss does not fall any more. Needed when the measurements contradict each other: plain Gauss-Newton then jumps around"""
    H, b, F = tables(X, E, robust)
    lam = 1e-3
    for q in range(400):
        Y = moved(X, np.linalg.solve(H + lam * np.diag(np.diag(H)), -b))
        T = tables(Y, E, robust)
        if T[2] < F:
            done = F - T[2] < 1e-7 * F
            X, (H, b, F), lam = Y, T, lam / 5
            if done:
                break
        elif lam > 1e9:
            break
        else:
            lam *= 4
    return X, F


def loop(n=72, laps=1.12):
    """rounded rectangle 9 x 5 m, start at the lower left"""
    P = []
    L = [(0, 0), (9, 0), (9, 5), (0, 5)]
    pts = []
    R = 1.0
    seg = [((R, 0), (9 - R, 0)), ((9, R), (9, 5 - R)), ((9 - R, 5), (R, 5)), ((0, 5 - R), (0, R))]
    cen = [(9 - R, R), (9 - R, 5 - R), (R, 5 - R), (R, R)]
    path = []
    for i in range(4):
        a, b = np.array(seg[i][0]), np.array(seg[i][1])
        m = int(np.hypot(*(b - a)) / 0.05)
        path += [tuple(a + (b - a) * k / m) for k in range(m)]
        c = cen[i]
        a0 = -pi / 2 + i * pi / 2
        path += [(c[0] + R * math.cos(a0 + q), c[1] + R * math.sin(a0 + q)) for q in np.linspace(0, pi / 2, 31)[:-1]]
    p = np.array(path)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(np.vstack([p, p[:1]]), axis=0).T))])
    T = d[-1]
    o = []
    for k in range(n):
        s = k / (n - 1) * laps * T
        q = s % T
        i = np.searchsorted(d, q) - 1
        i = max(0, min(i, len(p) - 1))
        nx = p[(i + 1) % len(p)]
        f = (q - d[i]) / (d[i + 1] - d[i])
        xy = p[i] + (nx - p[i]) * f
        o.append((xy[0], xy[1], math.atan2(*(nx - p[i])[::-1])))
    return np.array(o), T


TRU, LAP = loop()
r = np.random.default_rng(8)
n = len(TRU)
SO = np.array([0.015, 0.015, math.radians(0.9)])
BIAS = np.array([0.004, 0, math.radians(0.55)])
IO = 1 / np.array([0.02, 0.02, math.radians(1.1)]) ** 2
IL = 1 / np.array([0.05, 0.05, math.radians(1.5)]) ** 2
E = [(i, i + 1, rel(TRU[i], TRU[i + 1]) + BIAS + r.normal(size=3) * SO, IO) for i in range(n - 1)]
X0 = [TRU[0]]
for e in E:
    X0.append(add(X0[-1], e[2]))
X0 = np.array(X0)
near = [(i, j) for j in range(n) for i in range(j - 20) if np.hypot(*(TRU[i, :2] - TRU[j, :2])) < 0.30]
seen = set()
LC = []
for i, j in near:
    if j not in seen:
        seen.add(j)
        LC.append((i, j, rel(TRU[i], TRU[j]) + r.normal(size=3) * np.array([0.03, 0.03, math.radians(1)]), IL))
mean_error = lambda X: float(np.hypot(*(X - TRU)[:, :2].T).mean())  # average distance from the true places
print('poses', n, 'loops', [(i, j) for i, j, _, _ in LC], 'odometry end error', np.hypot(*(X0[-1] - TRU[-1])[:2]), 'average error', mean_error(X0))
XS, er, H = solve(X0, E + LC, 8)
J['loop'] = dict(
    n=n,
    loops=len(LC),
    end=float(np.hypot(*(X0[-1] - TRU[-1])[:2])),
    error0=mean_error(X0),
    error1=mean_error(XS),
    max1=float(np.hypot(*(XS - TRU)[:, :2].T).max()),
    err=[float(q) for q in er],
    lap=float(LAP),
    way=float(LAP * 1.12),
)
print(J['loop'])
WL = lambda X: [(add(x, np.array([0, 0.75, 0]))[:2], add(x, np.array([0, -0.75, 0]))[:2]) for x in X]

# FIGURE C3_part2_slide45_topic9_spring.gif
#        C3, part 2, topic C3.9 Factor graphs
#        only this one: python3 C3/C3_part2_factor_graphs.py spring
if do('spring'):
    W, H_ = 1240, 560
    z = [(0, 1, 1.0), (1, 2, 1.0), (0, 2, 2.3)]
    x = np.array([0, 1.0, 2.0])
    xs = [x.copy()]
    for k in range(60):
        g = np.zeros(3)
        [(g.__setitem__(j, g[j] + (x[j] - x[i] - m)), g.__setitem__(i, g[i] - (x[j] - x[i] - m))) for i, j, m in z]
        g[0] = 0
        x = x - 0.12 * g
        xs.append(x.copy())
    J['spring'] = dict(x=xs[-1].tolist(), e0=0.09, e1=float(sum((xs[-1][j] - xs[-1][i] - m) ** 2 for i, j, m in z)))
    print(J['spring'])
    fr = []
    X = lambda v: 130 + v * 430
    y = 330

    def spr(c, x0, x1, y, col, m, above):
        k = 14
        pts = [(x0, y), (x0 + 26, y)] + [(x0 + 26 + (x1 - x0 - 52) * (i + 0.5) / k, y + (16 if i % 2 else -16)) for i in range(k)] + [(x1 - 26, y), (x1, y)]
        c.line(pts, col, 5)

    for k in [0] * 10 + list(range(0, 45)) + [59] * 3:
        x = xs[k]
        c = Cv(W, H_, PBf)
        f = [x[j] - x[i] - m for i, j, m in z]
        en = sum(q * q for q in f)
        spr(c, X(x[0]) + 30, X(x[1]) - 30, y, SENSE, 1, 0)
        spr(c, X(x[1]) + 30, X(x[2]) - 30, y, SENSE, 1, 0)
        c.line([(X(x[0]), y - 30), (X(x[0]), 150)], ACT, 4, 0.7)
        c.line([(X(x[2]), y - 30), (X(x[2]), 150)], ACT, 4, 0.7)
        spr(c, X(x[0]), X(x[2]), 150, ACT, 2.3, 1)
        for i in range(3):
            c.circ(X(x[i]), y, 30, fill=INK)
            c.text(X(x[i]), y + 11, f'x{i}', 30, WHITE, True, 'c')
            c.text(X(x[i]), y + 84, f'{x[i]:.2f} m', 36, INK, True, 'c')
        c.text((X(x[0]) + X(x[1])) / 2, y - 34, 'wheels: 1.0 m', 30, SENSE, True, 'c')
        c.text((X(x[1]) + X(x[2])) / 2, y - 34, 'wheels: 1.0 m', 30, SENSE, True, 'c')
        c.rrect((X(x[0]) + X(x[2])) / 2 - 190, 66, 380, 46, 10, fill=PBf)
        c.text((X(x[0]) + X(x[2])) / 2, 100, 'camera: 2.3 m from the start', 30, ACT, True, 'c')
        c.text(40, H_ - 34, 'tension in the springs', 30, GRY)
        c.rrect(360, H_ - 60, 800 * en / 0.09, 30, 6, fill=THINK)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C3_part2_slide45_topic9_spring.gif', 12, 64, dither='none', hold_last=16)

# FIGURE C3_part2_slide44_topic9_smooth.gif
#        C3, part 2, topic C3.9 Factor graphs
#        only this one: python3 C3/C3_part2_factor_graphs.py smooth
if do('smooth'):
    W, H_ = 1240, 560
    s = 49
    fr = []
    ks = []
    solve(X0, E + LC[:1], 7, keep=ks)
    first = LC[0][1]
    full = []
    solve(X0[: first + 1], [e for e in E if e[1] <= first] + [LC[0]], 8, keep=full)
    fin = full[-1]
    zl = LC[0]
    Xf = X0[: first + 1].copy()
    jump = add(Xf[zl[0]], zl[2])

    def pan(c, j, X, m, nm, sub, link=None, bad=True):
        x0 = j * 625
        panel(c, x0, 612, H_, nm, '', INK)
        T = lambda p: (x0 + 90 + s * p[0], 392 - s * p[1])
        w = WL(X[: m + 1])
        [(c.circ(*T(a), 5, fill=(0.55, 0.62, 0.68)), c.circ(*T(b), 5, fill=(0.55, 0.62, 0.68))) for a, b in w]
        c.line([T(p) for p in X[: m + 1]], ACT if j == 0 else SENSE, 6) if m > 0 else None
        [c.circ(*T(p), 6, fill=INK) for p in X[: m + 1 : 3]]
        if link is not None:
            c.line([T(link[0]), T(link[1])], THINK, 7, 1, [14, 10])
        p = X[m]
        c.bot(*T(p), -p[2], 16)
        c.text(x0 + 306, H_ - 22, sub, 29, GRY, al='c')

    for k in list(range(2, first, 2)) + [first] * 6:
        c = Cv(W, H_, PBf)
        lk = None
        if k == first:
            lk = (Xf[k], Xf[zl[0]])
        pan(c, 0, Xf, k, 'a filter: only the present', 'I know this place!' if k == first else 'driving')
        pan(c, 1, Xf, k, 'a graph: the whole path', 'I know this place!' if k == first else 'driving', lk)
        fr.append(c.arr())
    for u in list(np.linspace(0, 1, 16)) + [1] * 2:
        u = ease(u)
        c = Cv(W, H_, PBf)
        XF = np.vstack([Xf, [Xf[-1] + (np.array([*jump[:2], Xf[-1, 2] + wrap(jump[2] - Xf[-1, 2])]) - Xf[-1]) * min(1, u * 3)]])
        XG = Xf + (fin - Xf) * u
        pan(c, 0, XF, first + 1, 'a filter: only the present', 'it jumps, the old mistakes stay')
        pan(c, 1, XG, first, 'a graph: the whole path', 'everything moves a little', (XG[-1], XG[zl[0]]))
        fr.append(c.arr())
    write_gif(fr, GIF + 'C3_part2_slide44_topic9_smooth.gif', 11, 96, dither='none', hold_last=18)
    J['smooth'] = dict(
        jump=float(np.hypot(*(jump - Xf[-1])[:2])),
        r0=float(np.hypot(*(Xf - TRU[: first + 1])[:, :2].T).mean()),
        r1=float(np.hypot(*(fin - TRU[: first + 1])[:, :2].T).mean()),
    )
    print(J['smooth'])

# FIGURE C3_part2_slide46_topic9_sparse.png
#        C3, part 2, topic C3.9 Factor graphs
#        only this one: python3 C3/C3_part2_factor_graphs.py sparse
if do('sparse'):
    m = n
    B = np.array([[np.abs(H[3 * i : 3 * i + 3, 3 * j : 3 * j + 3]).max() > 1e-6 for j in range(m)] for i in range(m)])
    J['sparse'] = dict(n=m, nz=int(B.sum()), share=float(B.mean()), big_nodes=10000, big=3 * 10000 + 2 * 300)
    s = 8
    a = np.full((m * s, m * s, 3), 255, np.uint8)
    for i in range(m):
        for j in range(m):
            if B[i, j]:
                a[i * s : i * s + s - 1, j * s : j * s + s - 1] = [int(255 * v) for v in (SENSE if abs(i - j) <= 1 else ACT)]
    a = cv2.copyMakeBorder(a, 3, 3, 3, 3, cv2.BORDER_CONSTANT, value=(95, 110, 123))
    wr('C3_part2_slide46_topic9_sparse.png', a)
    print(J['sparse'], a.shape)

# FIGURE C3_part2_slide48_topic9_robust.png
#        C3, part 2, topic C3.9 Factor graphs
#        only this one: python3 C3/C3_part2_factor_graphs.py robust
if do('robust'):
    i, j = 20, 52
    bad = (i, j, np.array([0.1, 0.1, 0.0]), IL)
    A_, F_ = settle(X0, E + LC + [bad])
    B_, _ = settle(X0, E + LC + [bad], robust=True)
    J['robust'] = dict(ok=mean_error(XS), bad=mean_error(A_), rob=mean_error(B_), bad_loss=F_, bad_gap=float(np.hypot(*(A_[i] - A_[j])[:2])), true_gap=float(np.hypot(*(TRU[i] - TRU[j])[:2])))
    print(J['robust'])
    W, H_ = 1240, 430
    c = Cv(W, H_, PBf)
    size = max(np.ptp(np.vstack([np.vstack(w) for w in WL(X)])[:, 0]) for X in (XS, A_, B_))
    s = 376 / size  # one scale for all three
    for q, (X, nm, col) in enumerate(((XS, 'only true loops', SENSE), (A_, 'one wrong loop', ACT), (B_, 'the same, but careful', GREEN))):
        x0 = q * 417
        panel(c, x0, 406, H_, nm, f'error {100*mean_error(X):.0f} cm', INK, sz=33)
        w = np.vstack([np.vstack(w) for w in WL(X)])
        mid = (w.max(0) + w.min(0)) / 2
        T = lambda p: (x0 + 203 + s * (p[0] - mid[0]), 262 - s * (p[1] - mid[1]))
        c.c.save()
        c.c.rectangle(x0 + 4, 96, 398, H_ - 102)
        c.c.clip()
        [(c.circ(*T(a), 3.5, fill=(0.60, 0.66, 0.72)), c.circ(*T(b), 3.5, fill=(0.60, 0.66, 0.72))) for a, b in WL(X)]
        c.line([T(p) for p in X], col, 5)
        if q:
            c.line([T(X[i]), T(X[j])], THINK, 5, 1, [10, 8])
        c.c.restore()
    wr('C3_part2_slide48_topic9_robust.png', c)
# FIGURE C3_part2_slide43_topic9_opener.gif
#        C3, part 2, topic C3.9 Factor graphs
#        only this one: python3 C3/C3_part2_factor_graphs.py o9
if do('o9'):
    S = 760
    fr = []
    N = 64
    ks = []
    solve(X0, E + LC, 3, keep=ks)
    s = 66

    def zig(c, a, b, col, w, k=5, h=7):
        a, b = np.array(a), np.array(b)
        d = b - a
        L = np.hypot(*d)
        u = d / max(L, 1e-6)
        m = np.array([-u[1], u[0]])
        c.line([tuple(a)] + [tuple(a + d * (i + 0.5) / k + m * (h if i % 2 else -h)) for i in range(k)] + [tuple(b)], col, w)

    for k in range(N):
        u = k / N
        f = ease(u * 2.4) if u < 0.7 else 1 - ease((u - 0.7) * 3.6)
        wob = math.exp(-max(0, (u - 0.42)) * 22) * math.sin((u - 0.42) * 60) * 0.05 if 0.42 < u < 0.7 else 0
        X = X0 + (XS - X0) * (f + wob)
        c = Cv(S, S, DK)
        T = lambda p: (86 + s * p[0], 560 - s * p[1])
        for i in range(n - 1):
            c.line([T(X[i]), T(X[i + 1])], T_, 5, 0.85)
        for i, j, _, _ in LC:
            zig(c, T(X[i]), T(X[j]), O_, 4)
        for i in range(0, n):
            c.circ(*T(X[i]), 8, fill=(0.94, 0.96, 0.97))
        fr.append(c.arr())
    j = int(N * 0.3)
    write_gif(fr[j:] + fr[:j], GIF + 'C3_part2_slide43_topic9_opener.gif', 14, 64, dither='none')
if __name__ == '__main__':  # other programs import this file, and several at once must not write
    json.dump(J, open(PF, 'w'))
