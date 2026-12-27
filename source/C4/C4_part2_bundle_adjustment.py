import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_shared_drawing_helpers import *
import cv2

do = do_(sys.argv[1:])
r = np.random.default_rng(180)  # a typical case: close to the medians of 1,000 random starts, see C4_part2_numbers.py

# FIGURE C4_part2_topic5_adjust.gif
#        C4, part 2 | topic C4.5 Visual and visual-inertial SLAM
#        only this one: python3 C4/C4_part2_bundle_adjustment.py ba
if do('ba'):
    # bundle adjustment in the plane: cameras measure only directions (one-line pictures) of landmarks; everything is unknown but the first two cameras fix the scale
    LM = np.array(
        [(1.2, 3.6), (2.2, 4.3), (3.1, 3.7), (4.2, 4.4), (5.2, 3.8), (6.3, 4.3), (7.2, 3.7), (2.7, 5.0), (5.7, 5.0), (0.6, 4.6), (7.7, 4.7), (4.0, 5.2)]
    )
    C0 = np.array([(1.0 + 1.15 * k, 1.35 + 0.25 * math.sin(k * 1.1), pi / 2 + 0.18 * math.sin(k * 1.7)) for k in range(6)])
    f = 1.0

    def pr(c, l):
        d = l - c[:2]
        a = c[2]
        z = d @ np.array([c_(a), s_(a)])
        x = d @ np.array([s_(a), -c_(a)])
        return f * x / z, z

    obs = [(i, j, pr(c, l)[0] + r.normal() / 600) for i, c in enumerate(C0) for j, l in enumerate(LM) if abs(pr(c, l)[0]) < 0.95 and pr(c, l)[1] > 0.2]
    print(len(obs), 'observations', 6 * 3 + 24, 'unknowns')
    C = C0 + r.normal(size=C0.shape) * np.array([0.22, 0.22, 0.09])
    C[0] = C0[0]
    C[1] = C0[1]
    Lh = LM + r.normal(size=LM.shape) * 0.42
    hist = []

    def cost(C, Lh):
        return math.sqrt(np.mean([(pr(C[i], Lh[j])[0] - z) ** 2 for i, j, z in obs])) * 600

    lam = 0.3
    for it in range(14):
        hist.append((C.copy(), Lh.copy(), cost(C, Lh)))
        n = 18 + 24
        J = np.zeros((len(obs), n))
        e = np.zeros(len(obs))
        h = 1e-6
        for k, (i, j, z) in enumerate(obs):
            b = pr(C[i], Lh[j])[0]
            e[k] = b - z
            for q in range(3):
                c2 = C[i].copy()
                c2[q] += h
                J[k, 3 * i + q] = (pr(c2, Lh[j])[0] - b) / h
            for q in range(2):
                l2 = Lh[j].copy()
                l2[q] += h
                J[k, 18 + 2 * j + q] = (pr(C[i], l2)[0] - b) / h
        J[:, :6] = 0
        A = J.T @ J
        dx = np.linalg.solve(A + lam * np.diag(np.diag(A) + 1e-6), -J.T @ e)
        C2 = C + dx[:18].reshape(6, 3)
        L2 = Lh + dx[18:].reshape(-1, 2)
        if cost(C2, L2) < cost(C, Lh):
            C, Lh = C2, L2
            lam *= 0.35
        else:
            lam *= 4
    hist.append((C.copy(), Lh.copy(), cost(C, Lh)))
    print(
        [round(q[2], 2) for q in hist],
        'final landmark error cm',
        round(100 * np.sqrt(((Lh - LM) ** 2).sum(1).mean()), 1),
        'start',
        round(100 * np.sqrt(((hist[0][1] - LM) ** 2).sum(1).mean()), 1),
    )
    W, H = 1240, 640
    V = View(24, 70, 820, (-0.1, 0.6, 8.5, 5.75))
    fr = []

    def draw(C, Lh, e, q):
        c = canvas(W, H, [(0, 868, 'Move cameras and points together', ''), (884, 356, 'Do the rays fit?', '')])
        for i, j, z in obs:
            a = C[i][2]
            u = np.array([c_(a), s_(a)]) + z * np.array([s_(a), -c_(a)])
            u = u / np.linalg.norm(u)
            D = np.linalg.norm(Lh[j] - C[i][:2])
            c.line([V(C[i]), V(C[i][:2] + u * D)], SENSE, 1.6, 0.42)
            c.line([V(C[i][:2] + u * D), V(Lh[j])], ACT, 3, 0.8)
        for l in LM:
            x, y = V(l)
            c.line([(x - 7, y), (x + 7, y)], GRY, 2)
            c.line([(x, y - 7), (x, y + 7)], GRY, 2)
        for l in Lh:
            c.circ(*V(l), 8, fill=THINK)
        for c0 in C:
            a = c0[2]
            p = V(c0)
            q_ = [V((c0[0] + 0.34 * c_(a + s), c0[1] + 0.34 * s_(a + s))) for s in (-0.55, 0.55)]
            c.line([p, q_[0], q_[1]], INK, 4, 1, close=True, fill=WHITE)
            c.circ(*p, 6, fill=INK)
        c.text(908, 116, 'typical gap in the pictures', 28, GRY)
        c.text(908, 150, '(root mean square)', 28, GRY)
        c.text(908, 222, f'{e:.0f} pixels' if e >= 10 else f'{e:.1f} pixels', 52, ACT if e > 5 else GRN, True)
        x0, y0 = 920, 470
        c.line([(x0, y0 - 200), (x0, y0), (x0 + 290, y0)], LINE, 3)
        f_ = lambda k, v: (x0 + 290 * k / 14, y0 - 196 * min(1, v / hist[0][2]))
        P = [f_(k, hist[k][2]) for k in range(int(q) + 1)]
        k = int(q)
        P += [f_(q, hist[k][2] + (hist[min(k + 1, 14)][2] - hist[k][2]) * (q - k))]
        c.line(P, ACT, 5)
        c.circ(*P[-1], 7, fill=ACT)
        c.text(x0 + 290, y0 + 34, 'steps', 27, GRY, False, 'r')
        c.circ(918, 556, 8, fill=THINK)
        c.text(938, 566, 'estimated point', 29, THINK, True)
        c.line([(910, 602), (926, 602)], GRY, 2)
        c.line([(918, 594), (918, 610)], GRY, 2)
        c.text(938, 612, 'true point', 29, GRY)
        return c.arr()

    for k in range(9):
        for u in np.linspace(0, 1, 6, endpoint=False):
            w = ease(u)
            a, b = hist[k], hist[k + 1]
            fr.append(draw(a[0] * (1 - w) + b[0] * w, a[1] * (1 - w) + b[1] * w, cost(a[0] * (1 - w) + b[0] * w, a[1] * (1 - w) + b[1] * w), k + w))
    fr = [fr[0]] * 8 + fr
    fr.append(draw(*hist[-1], 14))
    write_gif(fr, GIF + 'C4_part2_topic5_adjust.gif', 10, 96, dither='none', hold_last=18)

# FIGURE C4_part2_topic5_toy.png
#        C4, part 2 | topic C4.5 Visual and visual-inertial SLAM
#        only this one: python3 C4/C4_part2_bundle_adjustment.py scale
if do('scale'):
    W, H = 1240, 560
    c = canvas(W, H, [(0, 612, 'A big museum, far away', 'dinosaur 3 m, distance 6 m'), (628, 612, 'A model on your desk', 'dinosaur 15 cm, distance 30 cm')])
    from C4_shared_museum_scene import dino, Robot, mujoco, g, BX

    sp = mujoco.MjSpec()
    dino(sp.worldbody, 0, 0, 1.0)
    R = Robot(spec=sp, w=760, h=700, ss=2, fovy=26, amb=0.6)
    R.view([0, -0.1, 1.25], 7.2, 4, -3)
    im = trim(R.frame())
    R.r.close()
    a = c.arr().astype(np.float32)

    def put(im, cx, base, h):
        s = h / im.shape[0]
        q = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA).astype(np.float32)
        x, y = int(cx - q.shape[1] / 2), int(base - h)
        al = q[..., 3:] / 255
        a[y : y + q.shape[0], x : x + q.shape[1]] = a[y : y + q.shape[0], x : x + q.shape[1]] * (1 - al) + q[..., :3] * al

    put(im, 430, 470, 320)
    put(im, 820, 372, 57)
    c = from_arr(a.astype(np.uint8))
    for ox, X_, base, h in ((70, 430, 470, 320), (690, 820, 372, 57)):
        o = (ox, 350)
        sl = im.shape[1] / im.shape[0] * h / 2
        c.line([o, (X_ - 8, base - h)], SENSE, 3, 0.8, dash=[8, 8])
        c.line([o, (X_ - 8, base)], SENSE, 3, 0.8, dash=[8, 8])
        c.rrect(ox - 34, 330, 34, 40, 6, fill=INK)
        c.circ(ox, 350, 11, fill=SENSE)
    e = np.zeros(1)
    c.rrect(950, 170, 250, 190, 8, fill=WHITE, stroke=INK, lw=4)
    a = c.arr().astype(np.float32)
    put(im, 1075, 345, 150)
    c = from_arr(a.astype(np.uint8))
    c.text(1075, 400, 'both cameras see', 29, GRY, False, 'c')
    c.text(1075, 434, 'exactly this picture', 29, INK, True, 'c')
    c.text(24, 528, 'One camera measures only angles.', 30, GRY)
    c.text(652, 528, 'So it cannot tell the size of the world.', 30, GRY)
    cv2.imwrite(AS + 'C4_part2_topic5_toy.png', c.arr()[..., ::-1])

# FIGURE C4_part2_topic5_two_views.png
#        C4, part 2 | topic C4.5 Visual and visual-inertial SLAM
#        only this one: python3 C4/C4_part2_bundle_adjustment.py tri
if do('tri'):
    W, H = 1240, 560
    c = canvas(W, H, [(0, 1240, 'Two views, one point', '')])
    A = np.array([140, 470.0])
    P = np.array([620, 150.0])

    def cone(o, t, col, w):
        d = t - o
        d = d / np.linalg.norm(d)
        n = np.array([-d[1], d[0]])
        L = 760
        q = [o, o + d * L + n * L * w, o + d * L - n * L * w]
        return q

    from C4_part1_pictures_map_types import fpoly

    for ox, B, t in ((0, np.array([300, 470.0]), 'small step'), (620, np.array([500, 470.0]), 'large step')):
        a = A * np.array([0.62, 1]) + [ox + 10, 0]
        b = np.array([ox + (190 if ox == 0 else 470), 470.0])
        p = np.array([ox + 300, 175.0])
        w = 0.035
        for o, col in ((a, SENSE), (b, THINK)):
            d = p - o
            L = np.linalg.norm(d)
            d /= L
            n = np.array([-d[1], d[0]])
            e1 = o + d * (L + 90) + n * w * (L + 90)
            e2 = o + d * (L + 90) - n * w * (L + 90)
            fpoly(c, [tuple(o), tuple(e1), tuple(e2)], col, 0.20)
            c.line([tuple(o), tuple(o + d * (L + 90))], col, 3)
        # diamond of uncertainty
        Q = []
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                d1 = rot(tuple((p - a) / np.linalg.norm(p - a)), s1 * w)
                d2 = rot(tuple((p - b) / np.linalg.norm(p - b)), s2 * w)
                M = np.array([d1, (-d2[0], -d2[1])]).T
                k = np.linalg.solve(M, b - a)
                Q.append(tuple(a + np.array(d1) * k[0]))
        Q = [Q[0], Q[1], Q[3], Q[2]]
        print(t, 'height', max(q[1] for q in Q) - min(q[1] for q in Q))
        fpoly(c, Q, ACT, 0.75)
        c.circ(*p, 7, fill=INK)
        for o, col in ((a, SENSE), (b, THINK)):
            c.rrect(o[0] - 26, o[1] - 6, 52, 36, 7, fill=INK)
            c.circ(o[0], o[1] - 6, 13, fill=col)
        c.text(ox + 24, 112, t, 34, INK, True)
        c.text(ox + 345, 190, 'large doubt' if ox == 0 else 'small doubt', 30, ACT, True)
        (
            c.text((a[0] + b[0]) / 2, 535, 'distance between the two pictures', 28, GRY, False, 'c')
            if ox
            else c.text(a[0] - 30, 535, 'almost the same place', 28, GRY)
        )
    cv2.imwrite(AS + 'C4_part2_topic5_two_views.png', c.arr()[..., ::-1])
