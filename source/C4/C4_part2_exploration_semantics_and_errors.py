import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_shared_drawing_helpers import *
import cv2, json, heapq
from C4_part1_pictures_map_types import fpoly
from scipy import ndimage as nd

do = do_(sys.argv[1:])

# FIGURE C4_part2_topic8_fridge.gif
#        C4, part 2 | topic C4.8 Navigating by language and meaning
#        only this one: python3 C4/C4_part2_exploration_semantics_and_errors.py front
if do('front'):
    seg = rect(0, 0, 24, 9.5)
    w = lambda x0, y0, x1, y1: rect(min(x0, x1) - 0.05, min(y0, y1) - 0.05, max(x0, x1) + 0.05, max(y0, y1) + 0.05)
    LO = [0, 4.6, 9.2, 13.8, 18.4, 24]
    UP = [0, 5.2, 10, 14.6, 19.2, 24]
    dl = [2.2, 6.6, 11.6, 16.2, 20.2]
    du = [3.0, 7.4, 12.4, 16.8, 21.8]
    for X_l, dr, y in ((LO, dl, 4.0), (UP, du, 5.5)):
        q = 0
        for d in dr:
            seg += w(q, y, d - 0.5, y)
            q = d + 0.5
        seg += w(q, y, 24, y)
        for x in X_l[1:-1]:
            seg += w(x, 0, x, 4.0) if y < 5 else w(x, 5.5, x, 9.5)
    TH = {
        'bed': (1.1, 1.2, 1.3, 1.9, 0.10),
        'bed ': (5.6, 1.1, 1.3, 1.9, 0.10),
        'bath': (10.1, 1.0, 0.8, 1.7, 0.10),
        'dining table': (16.1, 1.3, 1.8, 0.9, 0.62),
        'fridge': (23.5, 1.0, 0.7, 0.8, 1.0),
        'stove': (19.0, 0.45, 0.9, 0.7, 0.85),
        'wardrobe': (0.5, 8.6, 0.7, 1.5, 0.10),
        'desk': (8.9, 8.8, 1.6, 0.8, 0.15),
        'sofa': (12.4, 8.8, 2.0, 0.8, 0.33),
        'laundry': (15.2, 8.9, 0.8, 0.8, 0.40),
        'plant': (23.3, 8.8, 0.5, 0.5, 0.22),
    }
    for n, (x, y, a, b, _) in TH.items():
        seg += rbox(x, y, a, b, 0)
    box = (-0.25, -0.25, 24.25, 9.75)
    cell = 0.125
    ang = np.radians(np.arange(-180, 180, 2.0))
    inside = lambda p, q: q[0] - q[2] / 2 - 0.12 < p[0] < q[0] + q[2] / 2 + 0.12 and q[1] - q[3] / 2 - 0.12 < p[1] < q[1] + q[3] / 2 + 0.12

    def run(mode, st=(0.8, 4.5, 0.0), wd=0.03):
        G = Grid(cell, box)
        nx, ny = G.nx, G.ny
        Vm = np.zeros((ny, nx))
        Cf = np.zeros((ny, nx))
        p = np.array(st)
        L = 0
        log = []
        seen = {}
        X_, Y_ = np.meshgrid(box[0] + (np.arange(nx) + 0.5) * cell, box[1] + (np.arange(ny) + 0.5) * cell)
        goal = None
        pathq = []
        for it in range(400):
            z = cast(p, ang, seg, 4.0)
            G.add(p, z, ang, 4.0)
            E = pts(z, ang, p)
            val = None
            for n, q in TH.items():
                k = sum(inside(e, q) for e in E)
                if k >= 3:
                    seen[n] = 1
                if k >= 3:
                    val = max(val or 0, q[4])
            val = 0.30 if val is None else val
            free = G.L < -0.2
            occ = G.L > 0.2
            d = nd.distance_transform_edt(~occ) * cell
            dist = np.hypot(X_ - p[0], Y_ - p[1])
            # paint the value of this view into the cells that are visible now
            vis = np.zeros_like(free)
            for t, zz in zip(ang, z):
                zz = 4.0 if zz != zz else zz
                s = np.arange(0, zz, 0.08)
                i = ((p[0] + s * np.cos(t + p[2]) - box[0]) / cell).astype(int)
                j = ((p[1] + s * np.sin(t + p[2]) - box[1]) / cell).astype(int)
                vis[np.clip(j, 0, ny - 1), np.clip(i, 0, nx - 1)] = True
            c = np.where(vis, np.exp(-dist / 2.5), 0)
            Vm = np.where(c > 0, (Vm * Cf + val * c) / (Cf + c + 1e-9), Vm)
            Cf = np.where(c > 0, np.minimum(Cf + c, 1.2), Cf)
            log.append((p.copy(), G.L.copy(), Vm.copy(), L, goal, list(pathq), dict(seen)))
            if 'fridge' in seen:
                break
            unk = np.abs(G.L) < 0.2
            fr_ = free & nd.binary_dilation(unk, iterations=1) & (d > 0.25)
            lab, n = nd.label(fr_, np.ones((3, 3)))
            pass_ = free & (d > 0.22)
            # Dijkstra from the robot
            g = np.full((ny, nx), 1e9)
            si, sj = int((p[0] - box[0]) / cell), int((p[1] - box[1]) / cell)
            g[sj, si] = 0
            h = [(0, si, sj)]
            pr = {}
            while h:
                q, i, j = heapq.heappop(h)
                if q > g[j, i]:
                    continue
                for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                    a, b = i + di, j + dj
                    if 0 <= a < nx and 0 <= b < ny and pass_[b, a]:
                        e = q + math.hypot(di, dj) * cell * (1 + 0.6 * max(0, 0.5 - d[b, a]))
                        if e < g[b, a]:
                            g[b, a] = e
                            pr[(a, b)] = (i, j)
                            heapq.heappush(h, (e, a, b))
            C = []
            for m in range(1, n + 1):
                jj, ii = np.where(lab == m)
                if len(jj) < 4:
                    continue
                k = np.argmin(g[jj, ii])
                if g[jj[k], ii[k]] > 1e8:
                    continue
                k2 = np.argsort(np.hypot(ii - ii.mean(), jj - jj.mean()))[0]
                k = k2 if g[jj[k2], ii[k2]] < 1e8 else k
                C.append((ii[k], jj[k], g[jj[k], ii[k]], Vm[jj, ii].mean(), len(jj)))
            if not C:
                break
            C.sort(key=(lambda q: q[2]) if mode == 'near' else (lambda q: -q[3] + wd * q[2]))
            t = C[0]
            goal = (box[0] + (t[0] + 0.5) * cell, box[1] + (t[1] + 0.5) * cell)
            q = (t[0], t[1])
            path_ = [q]
            while q in pr and q != (si, sj):
                q = pr[q]
                path_.append(q)
            path_ = path_[::-1]
            pathq = [(box[0] + (a + 0.5) * cell, box[1] + (b + 0.5) * cell) for a, b in path_]
            k = min(4, len(pathq) - 1)
            if k <= 0:
                break
            for u in range(k):
                L += math.dist(pathq[u], pathq[u + 1])
            a = pathq[k]
            p = np.array([a[0], a[1], math.atan2(a[1] - pathq[k - 1][1], a[0] - pathq[k - 1][0])])
        return log, L, seen

    if 'scan' in sys.argv:
        for wd in (0.02, 0.035, 0.05, 0.07):
            print(wd, np.round([run('value', (x, 4.75, 0.0), wd)[1] for x in (1.0, 2.5, 4.0, 5.5, 7.0, 8.5, 10.0, 11.5, 13.0, 14.5)], 0))
            sys.stdout.flush()
        sys.exit()
    if 'stat' in sys.argv:
        r = np.random.default_rng(0)
        R_ = []
        for st in [(x, 4.75, 0.0) for x in (1.0, 2.5, 4.0, 5.5, 7.0, 8.5, 10.0, 11.5, 13.0, 14.5)]:
            a, b = run('near', st), run('value', st)
            R_.append((a[1], b[1], 'fridge' in a[2], 'fridge' in b[2]))
            print(st, np.round(R_[-1], 1))
        print('mean', np.mean(R_, 0))
        json.dump(np.array(R_).tolist(), open('C4/C4_part2_exploration_10_runs.json', 'w'))
    A = run('near', (8.5, 4.75, 0.0))
    B = run('value', (8.5, 4.75, 0.0), 0.035)
    print('nearest', round(A[1], 1), 'm', len(A[0]), list(A[2]))
    print('value', round(B[1], 1), 'm', len(B[0]), list(B[2]))
    json.dump(dict(near=A[1], value=B[1]), open('C4/C4_part2_exploration.json', 'w'))
    W, H = 1240, 930
    V = [View(20, 64, 860, box), View(20, 64 + 462, 860, box)]
    n = max(len(A[0]), len(B[0]))
    fr = []
    step = max(1, n // 75)
    for k in range(0, n + step, step):
        c = Cv(W, H)
        [c.rrect(1, 1 + 465 * q, 1238, 460, 18, fill=LT) for q in (0, 1)]
        c.text(24, 46, 'Drives to the nearest unknown place', 36, INK, True)
        c.text(24, 511, 'Drives where a fridge is likely', 36, INK, True)
        a = c.arr()
        for (lg, L, sn), v, m in ((A, V[0], 0), (B, V[1], 1)):
            p, Lg, Vm, l, goal, pq, se = lg[min(k, len(lg) - 1)]
            im = np.empty(Lg.shape + (3,))
            im[:] = (205, 212, 219)
            f = np.clip(-Lg / 0.8, 0, 1)[..., None]
            col = np.array([255, 255, 255.0])
            if m:
                q = np.clip(Vm, 0, 1)[..., None]
                col = 255 * (1 - q) + np.array([240, 150, 60]) * q
            im = im * (1 - f) + col * f
            o = np.clip(Lg / 0.8, 0, 1)[..., None]
            im = im * (1 - o) + np.array([23, 33, 43]) * o
            a[int(v.y) : int(v.y) + v.h, int(v.x) : int(v.x) + 860] = cv2.resize(im[::-1].astype(np.uint8), (860, v.h), interpolation=cv2.INTER_AREA)
        c = from_arr(a)
        for (lg, L, sn), v, m in ((A, V[0], 0), (B, V[1], 1)):
            i = min(k, len(lg) - 1)
            p, Lg, Vm, l, goal, pq, se = lg[i]
            c.line([v(q[0]) for q in lg[: i + 1]] + ([v(p)] if i == 0 else []), INK, 4, 0.75)
            if goal is not None and i < len(lg) - 1:
                c.line([v(q) for q in pq], SENSE, 3, 0.8, dash=[3, 9])
                c.circ(*v(goal), 9, stroke=SENSE, w=4)
            for t in se:
                x, y, _, _, s = TH[t]
                q = v((x, y))
                wd = c.text(-999, -999, t, 24, INK, True)
                xx = min(max(q[0] - wd / 2, v.x + 4), v.x + 856 - wd)
                c.rrect(xx - 6, q[1] - 15, wd + 12, 29, 6, fill=GRN if t == 'fridge' else THINK, a=0.92)
                c.text(xx, q[1] + 7, t, 24, WHITE, True)
            bot(c, v, p, 0.27)
            c.text(906, v.y + 70, f'{l:.0f} m', 70, GRN if i == len(lg) - 1 else INK, True)
            c.text(906, v.y + 108, 'driven', 30, GRY)
            if i == len(lg) - 1:
                c.text(906, v.y + 176, 'fridge found', 36, GRN, True)
        [c.text(906, 526 + 240 + 36 * q, t, 28, GRY) for q, t in enumerate(('orange: here the', 'picture looks like', '“close to a fridge”'))]
        fr.append(c.arr())
    write_gif(fr, GIF + 'C4_part2_topic8_fridge.gif', 12, 128, dither='none', hold_last=16)

# FIGURE C4_part2_topic8_ask.gif
#        C4, part 2 | topic C4.8 Navigating by language and meaning
#        only this one: python3 C4/C4_part2_exploration_semantics_and_errors.py ask
if do('ask'):
    from C4_part1_animations_localisation import true_grid

    G = true_grid(0.05)
    TH = {k: v for k, v in CENTER.items()}
    TH['extinguisher'] = (5.35, 9.7)
    names = ['dinosaur', 'globe', 'rocket', 'vase', 'pyramid', 'statue', 'bench', 'extinguisher']
    Q = [
        ('something to sit on', [0.22, 0.21, 0.20, 0.21, 0.24, 0.23, 0.31, 0.20]),
        ('it can fly to the moon', [0.21, 0.25, 0.32, 0.19, 0.20, 0.21, 0.19, 0.21]),
        ('help, there is a fire!', [0.20, 0.18, 0.23, 0.20, 0.19, 0.20, 0.19, 0.30]),
        ('the big green animal', [0.33, 0.23, 0.19, 0.19, 0.20, 0.24, 0.18, 0.18]),
    ]
    W, H = 1240, 640
    V = View(17, 92, 820)
    fr = []
    X_, Y_ = np.meshgrid(np.linspace(BOXV[0], BOXV[2], 820), np.linspace(BOXV[3], BOXV[1], V.h))
    base = canvas(W, H, [(0, 854, '', ''), (870, 370, 'Similarity', '')])
    a0 = base.arr()
    V.paste(a0, G)

    def draw(txt, s, al):
        a = a0.copy().astype(np.float32)
        h = np.zeros((V.h, 820))
        for n, v in zip(names, s):
            h = np.maximum(h, np.exp(-((X_ - TH[n][0]) ** 2 + (Y_ - TH[n][1]) ** 2) / (2 * 0.62**2)) * np.clip((v - 0.21) / 0.09, 0, 1) * al)
        z = a[92 : 92 + V.h, 17 : 17 + 820]
        a[92 : 92 + V.h, 17 : 17 + 820] = z * (1 - h[..., None] * 0.85) + np.array([242, 130, 40.0]) * h[..., None] * 0.85
        c = from_arr(a.astype(np.uint8))
        c.rrect(18, 14, 834, 62, 14, fill=INK)
        c.text(42, 56, '“' + txt + ('”' if al >= 0 else ''), 36, WHITE, True)
        o = np.argsort(s)[::-1]
        for r_, i in enumerate(range(8)):
            y = 104 + 63 * r_
            b = s[i] * al
            top = s[i] > 0.28
            c.text(894, y + 4, names[i], 28, ACT if top and al > 0.5 else INK, top)
            c.rrect(894, y + 14, 320, 14, 6, fill=LINE)
            c.rrect(894, y + 14, max(14, 320 * b / 0.4), 14, 6, fill=ACT if top else GRY)  # a full bar is 0.4
            c.text(1214, y + 4, f'{b:.2f}', 28, ACT if top and al > 0.5 else GRY, top, 'r')
        return c.arr()

    for t, s in Q:
        for k in range(2, len(t) + 1, 3):
            fr.append(draw(t[:k], s, 0.0))
        for u in (0.25, 0.5, 0.75):
            fr.append(draw(t, s, u))
        fr += [draw(t, s, 1.0)] * 12
    fr = [draw(*Q[0], 1.0)] * 8 + fr
    write_gif(fr, GIF + 'C4_part2_topic8_ask.gif', 9, 128, dither='none')
import C4_part1_animations_localisation as PB


def fit(P, Q, scale=False):
    a, b = P - P.mean(0), Q - Q.mean(0)
    U, S_, Vt = np.linalg.svd(a.T @ b)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, d]) @ U.T
    s = (S_ * [1, d]).sum() / (a**2).sum() if scale else 1.0
    return s * P @ R.T - s * P.mean(0) @ R.T + Q.mean(0), s, math.degrees(math.atan2(R[1, 0], R[0, 0]))


rm = lambda A, B: float(np.sqrt(((A - B) ** 2).sum(1).mean()))

# FIGURE C4_part2_topic9_absolute.gif
#        C4, part 2 | topic C4.9 Measuring SLAM quality
# FIGURE C4_part2_topic9_relative.png
#        C4, part 2 | topic C4.9 Measuring SLAM quality
#        only this one: python3 C4/C4_part2_exploration_semantics_and_errors.py ate
if do('ate'):
    F, K, O = PB.F, PB.K, PB.O
    P = F[:, :2]
    Q = K[:, :2]
    J = dict(start=rm(P, Q), se=rm(fit(P, Q)[0], Q), sim=rm(fit(P, Q, True)[0], Q), end=float(np.hypot(*(P[-1] - Q[-1]))), scale=fit(P, Q, True)[1])
    Fo = O[:, :2]
    J['wheels'] = dict(start=rm(Fo, Q), se=rm(fit(Fo, Q)[0], Q), sim=rm(fit(Fo, Q, True)[0], Q), scale=fit(Fo, Q, True)[1])

    def rpe(A, B, n):
        e = [rel(rel(B[i], B[i + n]), rel(A[i], A[i + n])) for i in range(len(A) - n)]
        return float(np.sqrt(np.mean([x[0] ** 2 + x[1] ** 2 for x in e])))

    turn = lambda A, B: math.degrees(float(np.sqrt(np.mean([rel(rel(B[i], B[i + 1]), rel(A[i], A[i + 1]))[2] ** 2 for i in range(len(A) - 1)]))))
    J['rpe'] = dict(scan=rpe(F, K, 1), wheels=rpe(O, K, 1), step=float(np.hypot(*(K[1] - K[0])[:2])))
    # two bad trajectories with different faces
    r = np.random.default_rng(0)
    A = [K[0].copy()]
    for i, (a, b) in enumerate(zip(K[:-1], K[1:])):
        d = rel(a, b)
        d[2] += math.radians(12) if i == 9 else 0  # on a straight piece of the way
        A.append(comp(A[-1], d))
    A = np.array(A)
    B = K.copy()
    B[1:, :2] += r.normal(size=(len(K) - 1, 2)) * 0.085
    J['kick'] = dict(ate=rm(fit(A[:, :2], Q)[0], Q), rpe=rpe(A, K, 1), rpe_deg=turn(A, K))
    J['shake'] = dict(ate=rm(fit(B[:, :2], Q)[0], Q), rpe=rpe(B, K, 1), rpe_deg=turn(B, K))
    print(json.dumps(J, indent=0))
    json.dump(J, open('C4/C4_part2_trajectory_error.json', 'w'))
    W, H = 1240, 620
    V = View(24, 34, 806, (0.2, -1.2, 17.4, 12.0))
    fr = []
    th = math.radians(14)
    R = np.array([[c_(th), -s_(th)], [s_(th), c_(th)]])
    P0 = (P - P.mean(0)) @ R.T + Q.mean(0) + np.array([1.3, 0.5])
    P1, _, deg = fit(P0, Q)

    def draw(P_, t, e, seg=0, step=1):
        c = canvas(W, H, [(0, 854, '', ''), (870, 370, '', '')])
        c.line([V(q) for q in Q], INK, 5)
        c.line([V(q) for q in P_], ACT, 5)
        if seg > 0:
            for a, b in list(zip(P_, Q))[::2]:
                c.line([V(a), V(b)], SENSE, 2.5, seg)
        c.circ(*V(Q[0]), 9, fill=INK)
        c.circ(*V(P_[0]), 9, fill=ACT)
        for i, (n, u) in enumerate(
            (('1  Two paths', 'each in its own frame'), ('2  Best fit', 'turn and slide, no stretch'), ('3  Measure', 'the gap at every moment'))
        ):
            y = 60 + 92 * i
            c.text(894, y, n, 34, ACT if step == i + 1 else INK, True)
            c.text(934, y + 36, u, 27, GRY)
        c.text(894, 400, 'root mean square', 28, GRY)
        c.text(894, 462, e, 54, ACT if step < 3 else SENSE, True)
        c.line([(894, 520), (940, 520)], INK, 6)
        c.text(952, 530, 'true path', 28, INK)
        c.line([(894, 562), (940, 562)], ACT, 6)
        c.text(952, 572, 'estimated path', 28, INK)
        return c.arr()

    f = lambda A: f'{rm(A,Q):.2f} m'
    fr = [draw(P0, '', f(P0), 0, 1)] * 12
    for k in range(1, 17):
        w = ease(k / 16)
        a = -th * w * 1.0
        # interpolate the rigid motion
    c0 = P0.mean(0)
    aa, bb = P0 - c0, P1 - P1.mean(0)
    ang = math.atan2((aa[:, 0] * bb[:, 1] - aa[:, 1] * bb[:, 0]).sum(), (aa * bb).sum())
    for k in range(1, 17):
        w = ease(k / 16)
        q = ang * w
        Rw = np.array([[c_(q), -s_(q)], [s_(q), c_(q)]])
        X = aa @ Rw.T + c0 * (1 - w) + P1.mean(0) * w
        fr.append(draw(X, '', f(X), 0, 2))
    fr += [draw(P1, '', f(P1), 0, 2)] * 5 + [draw(P1, '', f(P1), min(1, k / 5), 3) for k in range(1, 6)]
    write_gif(fr, GIF + 'C4_part2_topic9_absolute.gif', 9, 64, dither='none', hold_last=20)
    c = canvas(1240, 470, [(0, 612, 'One wrong turn, then perfect', ''), (628, 612, 'Trembles all the time', '')])
    for i, (X, j) in enumerate(((fit(A[:, :2], Q)[0], J['kick']), (B[:, :2], J['shake']))):
        v = View(30 + 628 * i, 64, 552, (0.8, 0.6, 14.8, 9.4))
        c.line([v(q) for q in Q], INK, 4)
        c.line([v(q) for q in X], ACT, 4)
        c.text(26 + 628 * i, 446, f'whole path: {j["ate"]*100:.0f} cm', 32, ACT if j['ate'] > 0.3 else GRN, True)
        c.text(296 + 628 * i, 446, f'per step: {j["rpe"]*100:.0f} cm', 32, ACT if j['rpe'] > 0.1 else GRN, True)
        c.text(520 + 628 * i, 446, f'{j["rpe_deg"]:.1f}°' if j['rpe_deg'] > 0.05 else '0°', 32, ACT if j['rpe_deg'] > 0.05 else GRN, True)
    cv2.imwrite(AS + 'C4_part2_topic9_relative.png', c.arr()[..., ::-1])
