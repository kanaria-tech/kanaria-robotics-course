import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from D1_shared_table_scene import *
import json

do = do_(sys.argv[1:])
JP = ROOT + '/D1/D1_part1_numbers.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}


def dump():
    json.dump(J, open(JP, 'w'), default=float)


CP = '/tmp/robotics/D1/cloud_as_file.npz'


def getcloud():
    if not os.path.exists(CP):
        S = Scene(640, 480, 44, ss=2)  # the colour picture, with smooth edges
        S.look(EYE, TGT)
        im = S.rgb((198, 210, 219))
        S = Scene(640, 480, 44, ss=1)  # the points: the same cloud as in D1_part1_breakfast.pcd and D1_part1_numbers.py, 179,873 points
        S.look(EYE, TGT)
        z, bid, _ = S.raw()
        P, B, C, uv = S.cloud(noise=0.0015)
        names = {S.bid(n): n for n in NAMES}
        np.savez(CP, im=im, z=z, bid=bid, P=P, B=B, C=C, uv=uv, ids=np.array(list(names)), nm=np.array(list(names.values())))
    q = np.load(CP)
    return q


q = getcloud()
P, B, C, uv, im, z, bid = [q[k] for k in ('P', 'B', 'C', 'uv', 'im', 'z', 'bid')]
_k = P[:, 2] > -0.03
P, B, C, uv = P[_k], B[_k], C[_k], uv[_k]
ids = dict(zip(q['ids'].tolist(), q['nm'].tolist()))
n, dd, _ = ransac(P)
h = P @ n - dd
TOL = 0.006
T = h > TOL
lab, K = clusters(P[T], 0.010, 300)
GN = [ids.get(int(np.bincount(B[T][lab == i] + 1).argmax()) - 1, '?') for i in range(K)]
print('clusters', K, GN, [int((lab == i).sum()) for i in range(K)])
CC = np.array([PALC[x] for x in GN] + [(120, 130, 140)], np.uint8)
cl = np.full((len(P), 3), (188, 196, 203), np.uint8)
cl[T] = CC[lab]


def bgi(w, h_, c):
    return np.zeros((h_, w, 3), np.uint8) + np.array(c, np.uint8)


sub = np.random.default_rng(0).permutation(len(P))

# FIGURE D1_part1_title_picture.jpg
#        D1, part 1, slide 1 "Which points are the cup?" | Title picture
#        only this one: python3 D1/D1_part1_title_picture_and_point_clouds.py hero
if do('hero'):
    S = Scene(1000, 750, 44, ss=1)
    S.look(EYE, TGT)
    P2, B2, C2, _ = S.cloud(noise=0.0012)
    W, H = 2000, 1125
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    c0 = np.array([15, 23, 31.0])
    c1 = np.array([40, 56, 70.0])
    dw = np.clip(1 - np.hypot((xx - 1450) / 1000, (yy - 600) / 700), 0, 1)[..., None]
    bg = np.clip(c0 + (c1 - c0) * dw, 0, 255).astype(np.uint8)
    k9 = P2[:, 2] > -0.03
    P2, B2, C2 = P2[k9], B2[k9], C2[k9]
    n2, d2, _ = ransac(P2)
    t2 = P2 @ n2 - d2 > 0.006
    l2, k2 = clusters(P2[t2], 0.008, 400)
    g2 = [ids.get(int(np.bincount(B2[t2][l2 == i] + 1).argmax()) - 1, '?') for i in range(k2)]
    print(g2)
    V = cam((0.95, -0.78, 0.62), (-0.10, 0.02, 0.05), 29, W, H)
    V.w = 2 * 1330
    col = C2.astype(np.float32)
    mixx = np.clip((P2[:, 0] - 0.02) / 0.10, 0, 1) * 0
    cc = np.array([PALC[x] for x in g2] + [(120, 130, 140)], float)
    col[~t2] = col[~t2] * 0.30 + np.array([44, 58, 70]) * 0.45
    a = splat(bg, V, P2, np.clip(col, 0, 255).astype(np.uint8), 2.0)
    c = from_arr(a)
    for i in range(k2):
        p = P2[t2][l2 == i]
        u = np.array([0, 0, 1.0])
        q2 = p[:, :2]
        m = q2.mean(0)
        ev = np.linalg.eigh(np.cov((q2 - m).T))[1]
        loc = (q2 - m) @ ev
        lo, hi = loc.min(0) - 0.004, loc.max(0) + 0.004
        zz = (0, p[:, 2].max() + 0.004)
        cor = [[*(m + ev @ np.array([x, y])), zc] for zc in zz for x, y in ((lo[0], lo[1]), (hi[0], lo[1]), (hi[0], hi[1]), (lo[0], hi[1]))]
        cp = [V(x) for x in cor]
        k_ = tuple(np.array(PALC[g2[i]]) / 255 * 0.75 + 0.25)
        for x, y in [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]:
            c.line([cp[x], cp[y]], k_, 4, 0.95)
    a = c.arr()
    cv2.imwrite(AS + 'D1_part1_title_picture.jpg', a[..., ::-1], [1, 93])
    cv2.imwrite('/tmp/robotics/D1/h.jpg', cv2.resize(a[..., ::-1], (1000, 562)))

# FIGURE D1_part1_slide04_topic1_opener.gif
#        D1, part 1, slide 4 "Every pixel is a place" | topic D1.1 From depth picture to object
#        only this one: python3 D1/D1_part1_title_picture_and_point_clouds.py o1
if do('o1'):
    fr = []
    N = 64
    s = sub[:90000]
    for k in range(N):
        a = 0.95 * s_(2 * pi * k / N)
        V = cam((1.25 * s_(a), 0.02 - 1.25 * c_(a), 0.72 + 0.10 * c_(2 * pi * k / N)), (0, 0.02, 0.05), 40, 760, 760)
        col = np.where(T[s][:, None], C[s], (C[s] * 0.45).astype(np.uint8))
        fr.append(splat(bgi(760, 760, DKB), V, P[s], col, 1.6))
    write_gif(fr, GIF + 'D1_part1_slide04_topic1_opener.gif', 16, 128, dither='none')

# FIGURE D1_part1_slide05_topic1_lift.gif
#        D1, part 1, slide 5 "From pixel to point" | topic D1.1 From depth picture to object | book: Figure 26.1 (page 394)
#        only this one: python3 D1/D1_part1_title_picture_and_point_clouds.py lift
if do('lift'):
    # left: the picture, line by line; right: points appear
    W, H = 1240, 560
    N = 56
    fr = []
    V = cam((0.95, -0.72, 0.62), (0.0, 0.02, 0.04), 42, 640, 470)
    zc = np.clip((z - 0.55) / (1.05 - 0.55), 0, 1)
    base = im
    order = uv[:, 1]
    Lp = cv2.resize(base, (560, 420), interpolation=cv2.INTER_AREA)
    for k in range(N):
        v = int(480 * min(1, (k + 1) / (N - 6)))
        c = Cv(W, H)
        a = c.arr()
        a[70:490, 0:560] = Lp
        s = order < v
        r3 = splat(bgi(640, 470, PB), V, P[s], C[s], 1.3)
        a[45:515, 600:1240] = r3
        c = from_arr(a)
        y = 70 + 420 * v / 480
        if k < N - 6:
            c.line([(0, y), (560, y)], ACT, 4)
        c.text(0, 44, 'Picture with depth', 34, INK, True)
        c.text(600, 36, 'Points in space', 34, INK, True)
        c.text(600, 546, f'{int(s.sum()):,} points', 32, INK, True)
        c.text(0, 540, f'line {min(v,480)} of 480', 30, GRY)
        fr.append(c.arr())
    write_gif([fr[-1]] * 20 + fr, GIF + 'D1_part1_slide05_topic1_lift.gif', 14, 160)

# FIGURE D1_part1_slide06_topic1_half.gif
#        D1, part 1, slide 6 "A camera sees only the front" | topic D1.1 From depth picture to object | book: Figure 26.2 (page 395)
#        only this one: python3 D1/D1_part1_title_picture_and_point_clouds.py half
if do('half'):
    W, H = 1240, 560
    N = 60
    fr = []
    V0 = cam(tuple(EYE), (0.06, -0.08, 0.03), 24, 600, 470)
    s = (np.abs(P[:, 0] - 0.06) < 0.17) & (np.abs(P[:, 1] + 0.08) < 0.17)
    foc = np.array([0.06, -0.08, 0.03])
    A0 = splat(bgi(600, 470, PB), V0, P[s], np.where(T[s][:, None], C[s], (C[s] * 0.8 + 45).astype(np.uint8)), 1.8)
    for k in range(N):
        a = 2.5 * 0.5 * (1 - c_(2 * pi * k / N))
        r = 0.70
        V = cam((foc[0] + r * s_(a), foc[1] - r * c_(a), 0.42), tuple(foc), 27, 600, 470)
        b = splat(bgi(600, 470, PB), V, P[s], np.where(T[s][:, None], C[s], (C[s] * 0.8 + 45).astype(np.uint8)), 1.8)
        c = Cv(W, H)
        x = c.arr()
        x[60:530, 0:600] = A0
        x[60:530, 640:1240] = b
        c = from_arr(x)
        c.text(0, 42, 'From the place of the camera: complete', 32, INK, True)
        c.text(640, 42, f'The same points, {math.degrees(a):.0f}° to the side', 32, ACT, True)
        fr.append(c.arr())
    j = N // 2
    write_gif([fr[j]] * 10 + fr[j:] + fr[:j], GIF + 'D1_part1_slide06_topic1_half.gif', 14, 160)

# FIGURE D1_part1_slide08_topic1_ransac.gif
#        D1, part 1, slide 8 "Guess the table" | topic D1.1 From depth picture to object
#        only this one: python3 D1/D1_part1_title_picture_and_point_clouds.py ransac
if do('ransac'):
    rec = []
    r = np.random.default_rng(5)
    W, H = 1240, 600
    V = cam((1.28, -0.10, 0.20), (0, 0.02, 0.07), 32, 800, 560)
    s = sub[:26000]
    fr = []
    best = 0
    Q = P[s]
    hist = []
    tries = []
    while len(tries) < 12:
        a = P[r.integers(0, len(P), 3)]
        nn = np.cross(a[1] - a[0], a[2] - a[0])
        L = np.linalg.norm(nn)
        if L < 2e-3:
            continue
        nn /= L
        nn = nn if nn[2] > 0 else -nn
        tries.append((a, nn))
    cnt = [float((np.abs((P - a[0]) @ nn) < 0.006).mean()) for a, nn in tries]
    print('ransac shares', np.round(cnt, 3))
    for t, ((a, nn), sh) in enumerate(zip(tries, cnt)):
        for ph in range(6):
            e = np.abs((Q - a[0]) @ nn) < 0.006
            col = (
                np.where(e[:, None], np.array([46, 158, 91], np.uint8), np.array([170, 179, 188], np.uint8)).astype(np.uint8)
                if ph > 1
                else np.full((len(Q), 3), (170, 179, 188), np.uint8)
            )
            c = Cv(W, H)
            x = c.arr()
            x[20:580, 0:800] = splat(bgi(800, 560, PB), V, Q, col, 1.5)
            c = from_arr(x)
            k = c.c
            k.save()
            k.rectangle(0, 20, 800, 560)
            k.clip()
            # the plane as a sheet around the table
            u = np.cross(nn, [0, 1.0, 0])
            u = u / np.linalg.norm(u) if np.linalg.norm(u) > 1e-3 else np.array([1.0, 0, 0])
            w_ = np.cross(nn, u)
            ce = np.array([0, 0.02, 0.02])
            ce = ce - ((ce - a[0]) @ nn) * nn
            po = [V(ce + 0.42 * sx * u + 0.34 * sy * w_) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            poly(c, [(p[0], p[1] + 20) for p in po], THINK, 0.22)
            c.line([(p[0], p[1] + 20) for p in po + po[:1]], THINK, 4, 0.8)
            for p in a:
                X_ = V(p)
                c.circ(X_[0], X_[1] + 20, 11, fill=ACT, stroke=WHITE, w=3)
            k.restore()
            win = sh > best
            c.text(830, 60, f'Try {t+1}', 40, INK, True)
            c.text(830, 104, 'three random points', 30, GRY)
            if ph > 1:
                c.text(830, 190, f'{100*sh:.0f}%', 72, GRN if win else GRY, True)
                c.text(830, 232, 'of all points agree', 30, GRY)
                c.text(830, 290, 'new best!' if win else 'not better', 34, GRN if win else GRY, True)
            b_ = max(best, sh) if ph > 1 else best
            c.text(830, 400, 'best so far', 30, GRY)
            c.rrect(830, 420, 370, 34, 8, fill=WHITE)
            c.rrect(830, 420, max(8, 370 * b_), 34, 8, fill=GRN)
            c.text(830, 500, f'{100*b_:.0f}%', 44, INK, True)
            fr.append(c.arr())
        best = max(best, sh)
    write_gif([fr[-1]] * 0 + [fr[int(np.argmax(cnt)) * 6 + 5]] * 16 + fr, GIF + 'D1_part1_slide08_topic1_ransac.gif', 7.5, 128)
    J['ransac'] = dict(share=cnt, table=float((np.abs(h) < 0.006).mean()))
    dump()

# FIGURE D1_part1_slide07_topic1_vox.jpg
#        D1, part 1, slide 7 "Fewer points, the same cup" | topic D1.1 From depth picture to object
#        only this one: python3 D1/D1_part1_title_picture_and_point_clouds.py vox
if do('vox'):
    s = P
    vs = 0.010
    key = np.floor(s / vs).astype(int)
    u_, inv = np.unique(key, axis=0, return_inverse=True)
    inv = inv.ravel()
    n_ = np.bincount(inv)
    cen = np.stack([np.bincount(inv, s[:, i]) / n_ for i in range(3)], 1)
    cc = np.stack([np.bincount(inv, C[:, i].astype(float)) / n_ for i in range(3)], 1).astype(np.uint8)
    print('voxel', len(s), '->', len(cen))
    J['vox'] = dict(n0=len(s), n1=len(cen))
    for v_ in (0.005, 0.02):
        J['vox'][str(v_)] = len(np.unique(np.floor(s / v_).astype(int), axis=0))
    print(J['vox'])
    V = cam((0.35, -0.75, 0.48), (-0.02, -0.02, 0.05), 30, 620, 470)
    a = splat(bgi(620, 470, PB), V, P, C, 1.6)
    b = splat(bgi(620, 470, PB), V, cen, cc, 3.4)
    cv2.imwrite(AS + 'D1_part1_slide07_topic1_vox.jpg', np.hstack([a, np.full((470, 20, 3), 255, np.uint8), b])[..., ::-1], [1, 93])
    dump()

# FIGURE D1_part1_slide10_topic1_grow.gif
#        D1, part 1, slide 10 "Take the table away, islands remain" | topic D1.1 From depth picture to object | book: Figure 26.5 (page 397)
#        only this one: python3 D1/D1_part1_title_picture_and_point_clouds.py grow
if do('grow'):
    # flood fill with voxel cells, seen from above
    W, H = 1240, 580
    Pt = P[T]
    s = np.random.default_rng(1).permutation(len(Pt))[:9000]
    Pt = Pt[s]
    fr = []
    res = {}
    from collections import deque

    def runs(gap):
        cell = [tuple(x) for x in np.floor(Pt / gap).astype(int)]
        grid = {}
        for i, x in enumerate(cell):
            grid.setdefault(x, []).append(i)
        ev = []
        gi = 0
        while grid:
            st = max(grid, key=lambda x: len(grid[x]))
            q_ = deque([st])
            pend = {st}
            got = []
            while q_:
                x = q_.popleft()
                if x not in grid:
                    continue
                got += grid.pop(x)
                for i in (-1, 0, 1):
                    for j in (-1, 0, 1):
                        for k in (-1, 0, 1):
                            y = (x[0] + i, x[1] + j, x[2] + k)
                            if y in grid and y not in pend:
                                pend.add(y)
                                q_.append(y)
            if len(got) >= 25:
                ev += [(gi, i) for i in got]
                gi += 1
        return ev, gi

    E = [runs(0.009), runs(0.035)]
    print('grow groups', [e[1] for e in E])
    J['grow'] = [e[1] for e in E]
    dump()
    X = lambda p: (300 + p[0] * 640, 325 - p[1] * 640)
    N = 64
    PC = [
        (228, 87, 46),
        (11, 138, 143),
        (91, 81, 184),
        (242, 169, 59),
        (46, 158, 91),
        (194, 64, 122),
        (46, 112, 219),
        (138, 90, 43),
        (111, 168, 220),
        (120, 120, 60),
    ]
    for k in range(N + 1):
        c = Cv(W, H)
        f_ = []
        for j, (ev, gn) in enumerate(E):
            x0 = j * 640
            c.rrect(x0 + 1, 1, 598, 578, 18, fill=LT)
            c.text(x0 + 24, 46, f'Neighbour = closer than {(9,35)[j]} mm', 32, INK, True)
            a = c.arr()
            u = int(len(ev) * k / N)
            xy = np.array([X(p) for p in Pt])
            xi = (xy[:, 0] + x0).astype(int)
            yi = (xy[:, 1]).astype(int)
            col = np.full((len(Pt), 3), (176, 185, 193), np.uint8)
            for gg, i in ev[:u]:
                col[i] = PC[gg % 10]
            for dx in (0, 1, 2):
                for dy in (0, 1, 2):
                    a[np.clip(yi + dy, 0, H - 1), np.clip(xi + dx, 0, W - 1)] = col
            c = from_arr(a)
            ng = len({g_ for g_, _ in ev[:u]})
            c.text(x0 + 24, 556, f'{ng} groups' if ng != 1 else '1 group', 36, INK, True)
        fr.append(c.arr())
    write_gif([fr[-1]] * 26 + fr, GIF + 'D1_part1_slide10_topic1_grow.gif', 14, 64, dither='none')

# FIGURE D1_part1_slide11_topic1_boxes.jpg
#        D1, part 1, slide 11 "A box around each island" | topic D1.1 From depth picture to object | book: Figure 26.6 (page 397)
#        only this one: python3 D1/D1_part1_title_picture_and_point_clouds.py boxes
if do('boxes'):
    V = cam(tuple(EYE), tuple(TGT), 44, 1280, 960)
    S = Scene(1280, 960, 44, ss=1)
    S.look(EYE, TGT)
    a = S.rgb((198, 210, 219))
    c = from_arr((a * 0.80 + 40).astype(np.uint8))
    out = []
    for i in range(K):
        p = P[T][lab == i]
        q2 = p[:, :2]
        m = q2.mean(0)
        ev = np.linalg.eigh(np.cov((q2 - m).T))[1]
        loc = (q2 - m) @ ev
        lo, hi = np.percentile(loc, 0.5, 0), np.percentile(loc, 99.5, 0)
        top = np.percentile(h[T][lab == i], 99.5)
        ctr = m + ev @ ((lo + hi) / 2)
        cor = [[*(m + ev @ np.array([x, y])), zc] for zc in (0, top) for x, y in ((lo[0], lo[1]), (hi[0], lo[1]), (hi[0], hi[1]), (lo[0], hi[1]))]
        cp = [V(x) for x in cor]
        k_ = tuple(np.array(PALC[GN[i]]) / 255)
        for x, y in [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]:
            c.line([cp[x], cp[y]], k_, 6, 0.95)
        out.append(dict(name=GN[i], n=int(len(p)), x=ctr[0] * 1000, y=ctr[1] * 1000, a=(hi - lo).max() * 1000, b=(hi - lo).min() * 1000, h=top * 1000))
    J['boxes'] = out
    dump()
    [print({k: (round(v) if not isinstance(v, str) else v) for k, v in o.items()}) for o in out]
    a = c.arr()
    cv2.imwrite(AS + 'D1_part1_slide11_topic1_boxes.jpg', a[90:800][..., ::-1], [1, 92])

# FIGURE D1_part1_slide14_topic1_mask.jpg
#        D1, part 1, slide 14 "A network cuts, geometry measures" | topic D1.1 From depth picture to object ; D1, part 1, slide 36 "From a word to a place" | topic D1.6 Finding things by name | book: Figure 26.7 (page 398)
#        only this one: python3 D1/D1_part1_title_picture_and_point_clouds.py mask
if do('mask'):
    m = np.isin(bid, [i for i, x in ids.items() if x == 'mug'])
    a = im.copy().astype(np.float32)
    a[~m] = a[~m] * 0.55 + 60
    a = a.astype(np.uint8)
    ct, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(a, ct, -1, (228, 87, 46), 4, cv2.LINE_AA)
    k = B == [i for i, x in ids.items() if x == 'mug'][0]
    V = cam((0.45, -0.62, 0.30), (0.055, -0.10, 0.045), 17, 640, 480)
    b = splat(bgi(640, 480, PB), V, P[k], C[k], 3.2)
    cv2.imwrite(AS + 'D1_part1_slide14_topic1_mask.jpg', np.hstack([a, np.full((480, 20, 3), 255, np.uint8), b])[..., ::-1], [1, 93])
    print('mask pixels', int(m.sum()), 'points', int(k.sum()))
