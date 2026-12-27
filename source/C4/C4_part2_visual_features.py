import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_shared_museum_scene import *
import json, os

do = do_(sys.argv[1:])
NP = '/tmp/robotics/C4/tour.npz'


def tex(im, seed=0):
    """a little camera noise, like a real sensor"""
    r = np.random.default_rng(seed)
    return np.clip(im + r.normal(size=im.shape) * 3.0, 0, 255).astype(np.uint8)


def tour(step=2, n=None):
    if os.path.exists(NP):
        Z = np.load(NP)
        return Z['I'], Z['K']
    T = SL.path()
    K = T[::step]
    M = Mus(640, 400, 56, 1)
    I = np.stack([M.cam(p, 0.95, 0.03).rgb() for p in K])
    M.R.r.close()
    np.savez(NP, I=I, K=K)
    return I, K


if do('tour'):
    I, K = tour()
    print(I.shape)

# FIGURE C4_part2_topic5_corners.gif
#        C4, part 2 | topic C4.5 Visual and visual-inertial SLAM
#        only this one: python3 C4/C4_part2_visual_features.py feat
if do('feat'):
    I, K = tour()
    g = [cv2.cvtColor(tex(a, i), cv2.COLOR_RGB2GRAY) for i, a in enumerate(I)]
    s0, N = 150, 64
    orb = cv2.ORB_create(400)
    fr = []
    tr = []

    def new(gr, have):
        kp = sorted(orb.detect(gr), key=lambda k: -k.response)
        out = []
        for k in kp:
            if all((k.pt[0] - u[0]) ** 2 + (k.pt[1] - u[1]) ** 2 > 16**2 for u in have + out):
                out.append(k.pt)
            if len(out) + len(have) >= 130:
                break
        return out

    tr = [[p] for p in new(g[s0], [])]
    cnt = 0
    for i in range(s0, s0 + N):
        if i > s0:
            p0 = np.float32([t[-1] for t in tr]).reshape(-1, 1, 2)
            p1, st, _ = cv2.calcOpticalFlowPyrLK(g[i - 1], g[i], p0, None, winSize=(17, 17), maxLevel=3)
            p2, st2, _ = cv2.calcOpticalFlowPyrLK(g[i], g[i - 1], p1, None, winSize=(17, 17), maxLevel=3)
            ok = (st.ravel() > 0) & (st2.ravel() > 0) & (np.linalg.norm((p2 - p0).reshape(-1, 2), axis=1) < 1)
            q = p1.reshape(-1, 2)
            ok &= (q[:, 0] > 3) & (q[:, 0] < 637) & (q[:, 1] > 3) & (q[:, 1] < 397)
            tr = [t + [tuple(q[j])] for j, t in enumerate(tr) if ok[j]]
            if len(tr) < 110:
                a = new(g[i], [t[-1] for t in tr])
                tr += [[p] for p in a]
        big_ = cv2.resize(I[i], (1240, 775), interpolation=cv2.INTER_CUBIC)
        c = from_arr((big_ * 0.80 + 30).astype(np.uint8))
        k = 1240 / 640
        for t in tr:
            q = [(x * k, y * k) for x, y in t[-9:]]
            col = GRN if len(t) > 8 else AMB
            if len(q) > 1:
                c.line(q, col, 3, 0.9)
            c.circ(*q[-1], 6, stroke=col, w=3)
        c.rrect(16, 16, 560, 66, 14, fill=INK, a=0.82)
        c.text(38, 60, f'{len(tr)} points followed', 36, WHITE, True)
        c.circ(330 + 30, 48, 9, stroke=GRN, w=4) if 0 else None
        fr.append(c.arr())
    fr = fr[30:] + fr[:30]
    fr = [cv2.resize(f, (1040, 650), interpolation=cv2.INTER_AREA) for f in fr]
    write_gif(fr, GIF + 'C4_part2_topic5_corners.gif', 10, 160, dither='bayer:bayer_scale=4')

# FIGURE C4_part2_topic5_four_pictures.png
#        C4, part 2 | topic C4.5 Visual and visual-inertial SLAM
#        only this one: python3 C4/C4_part2_visual_features.py kill
if do('kill'):
    T = SL.path()
    M = Mus(620, 430, 56, 2)
    p = T[int(np.argmin(np.hypot(T[:, 0] - 12.9, T[:, 1] - 3.8)))]
    a = M.cam((12.2, 3.0, 0.95), 0.95, 0.02).rgb()
    orb = cv2.ORB_create(1000, fastThreshold=20)
    im = []
    dark_ = np.clip(a * 0.09, 0, 255)
    k = np.zeros((61, 61), np.float32)
    k[30, :] = 1 / 61
    blur = cv2.filter2D(a, -1, k)
    wall = M.cam((7.6, 5.0 - 1.4 - 1.15, pi / 2 + 0.0), 0.62, -0.04).rgb()
    wall = M.cam((3.9, 5.0, 0.0), 0.45, -0.0).rgb()
    L = [('Good light, many corners', tex(a, 1)), ('Lamp off', tex(dark_, 2)), ('Turning fast', tex(blur, 3)), ('A white wall', None)]
    M.look(np.array([7.2, 7.0, 0.72]), np.array([7.2, 6.4, 0.72]))
    wall = M.rgb()
    L[3] = ('A white wall', tex(wall, 4))
    W, H = 1240, 1004
    c = Cv(W, H)
    out = c.arr()
    n_ = []
    for i, (t, b) in enumerate(L):
        gr = cv2.cvtColor(b, cv2.COLOR_RGB2GRAY)
        kp = orb.detect(gr)
        n_.append(len(kp))
        x, y = (i % 2) * 632, (i // 2) * 508
        q = b.copy()
        [cv2.circle(q, (int(z.pt[0]), int(z.pt[1])), 4, (46, 200, 110), 1, cv2.LINE_AA) for z in kp]
        out[y + 64 : y + 494, x : x + 608] = q[:, :608]
    c = from_arr(out)
    [
        (
            c.text((i % 2) * 632 + 4, (i // 2) * 508 + 44, t, 36, INK, True),
            c.text((i % 2) * 632 + 604, (i // 2) * 508 + 44, f'{n_[i]} corners', 34, GRN if n_[i] > 300 else ACT, True, 'r'),
        )
        for i, (t, b) in enumerate(L)
    ]
    print(n_)
    cv2.imwrite(AS + 'C4_part2_topic5_four_pictures.png', c.arr()[..., ::-1])

# FIGURE C4_part2_topic5_two_rounds.png
#        C4, part 2 | topic C4.5 Visual and visual-inertial SLAM
#        only this one: python3 C4/C4_part2_visual_features.py bow
if do('bow'):
    # two rounds through the museum: bag of words from ORB descriptors, k-means on the bits
    T = SL.path()
    I, K = tour()
    ii = np.arange(0, len(I), 4)
    n = len(ii)
    r = np.random.default_rng(0)
    orb = cv2.ORB_create(500)
    D1 = []
    f2 = '/tmp/robotics/C4/tour2.npz'
    if not os.path.exists(f2):
        M = Mus(640, 400, 56, 1)
        J2 = np.stack([M.cam((K[i][0] + r.normal() * 0.06, K[i][1] + r.normal() * 0.06, K[i][2] + r.normal() * 0.03), 0.95, 0.03).rgb() for i in ii])
        np.savez(f2, J=J2)
        M.R.r.close()
    J2 = np.load(f2)['J']
    A = [I[i] for i in ii] + list(J2)
    D = [orb.detectAndCompute(cv2.cvtColor(tex(a, k), cv2.COLOR_RGB2GRAY), None)[1] for k, a in enumerate(A)]
    B = [np.unpackbits(d, axis=1).astype(np.float32) for d in D]
    X = np.vstack(B[:n])
    s = X[r.permutation(len(X))[:6000]]
    _, _, C_ = cv2.kmeans(s, 220, None, (3, 18, 0.1), 1, cv2.KMEANS_PP_CENTERS)
    hist = []
    for b in B:
        q = ((b[:, None] - C_[None]) ** 2).sum(-1).argmin(1)
        hist.append(np.bincount(q, minlength=220))
    Hh = np.array(hist, float)
    idf = np.log(len(Hh) / (1 + (Hh > 0).sum(0)))
    V = Hh / Hh.sum(1, keepdims=True) * np.maximum(idf, 0)
    V /= np.linalg.norm(V, axis=1, keepdims=True)
    Sm = V @ V.T
    print(n, 'pictures per round; same place', np.median(np.diag(Sm, n)).round(2), 'others', np.median(Sm[n:, :n]).round(2))
    best = Sm[n:, :n].argmax(1)
    d = np.array([np.hypot(*(K[ii[b]][:2] - K[ii[k]][:2])) for k, b in enumerate(best)])
    print('right place within 1 m:', (d < 1.0).sum(), 'of', n)
    np.savez('/tmp/robotics/C4/bow.npz', S=Sm, n=n, ok=(d < 1.0).sum())
    k = 26
    j = int(best[k])
    print(k, j, Sm[n + k, j], np.sort(Sm[n + k, :n])[-6:])
    W, H = 1240, 652
    c = Cv(W, H)
    panel(c, 0, 640, H, 'How similar are two pictures?', '2 rounds, dark = many equal words')
    panel(c, 652, 588, H, 'The best partner')
    a = c.arr()
    lo, hi = np.percentile(Sm, 20), 0.95
    m = np.clip((Sm - lo) / (hi - lo), 0, 1) ** 1.3
    col = (np.array([255, 255, 255]) * (1 - m[..., None]) + np.array([64, 52, 150]) * m[..., None]).astype(np.uint8)
    z = int(560 // (2 * n))
    q = cv2.resize(col, (2 * n * z, 2 * n * z), interpolation=cv2.INTER_NEAREST)
    x0, y0 = 86, 108
    a[y0 : y0 + q.shape[0], x0 : x0 + q.shape[1]] = q
    w = 540
    h = int(w * 400 / 640 * 0.92)
    a[72 : 72 + int(h * 0.78), 676 : 676 + w] = cv2.resize(A[n + k], (w, int(w * 400 / 640)))[int(h * 0.11) : int(h * 0.11) + int(h * 0.78)]
    yb = 72 + int(h * 0.78) + 82
    a[yb : yb + int(h * 0.78), 676 : 676 + w] = cv2.resize(A[j], (w, int(w * 400 / 640)))[int(h * 0.11) : int(h * 0.11) + int(h * 0.78)]
    c = from_arr(a)
    L = 2 * n * z
    c.line([(x0 + n * z, y0), (x0 + n * z, y0 + L)], GRY, 2, 0.6)
    c.line([(x0, y0 + n * z), (x0 + L, y0 + n * z)], GRY, 2, 0.6)
    c.circ(x0 + (j + 0.5) * z, y0 + (n + k + 0.5) * z, 15, stroke=ACT, w=5)
    c.text(x0 + n * z / 2, y0 + L + 36, 'round 1', 28, GRY, False, 'c')
    c.text(x0 + 1.5 * n * z, y0 + L + 36, 'round 2', 28, GRY, False, 'c')
    c.c.save()
    c.c.translate(62, y0 + 1.5 * n * z)
    c.c.rotate(-pi / 2)
    c.text(0, 0, 'round 2', 28, GRY, False, 'c')
    c.c.restore()
    c.text(676, yb - 18, f'round 1, similarity {Sm[n+k,j]:.2f}', 30, INK, True)
    c.text(676 + w, 46, 'now, in round 2', 30, GRY, False, 'r')
    cv2.imwrite(AS + 'C4_part2_topic5_two_rounds.png', c.arr()[..., ::-1])
