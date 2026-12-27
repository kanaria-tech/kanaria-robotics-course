"""New and redrawn figures of lecture D1, part 1.   python3 D1/D1_part1_new_figures.py name ...
names: numbers vote grow middle mask2 model starts opener6 table6 lists hidden6 printed6 place6 normals axes spread
Numbers in the pictures are calculated here or read from D1_part1_measured.json and D1_part1_open_words.json / .npz.
The pictures of the word detector need the rendered tables: python3 D1/D1_part1_open_words_model.py render (folder: variable D1_WORDS)."""

import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
_names, sys.argv = sys.argv[1:], [sys.argv[0], 'nothing']
import start
from D1_shared_table_scene import *
from scipy.spatial import cKDTree

do = lambda n: not _names or n in _names
WORDS = os.environ.get('D1_WORDS', ROOT + '/../work/tmp/D1_1/words/')
MJ = ROOT + '/D1/D1_part1_measured.json'
M = json.load(open(MJ))
AMB2 = (0.72, 0.46, 0.02)  # dark yellow, readable on white
rgb255 = lambda c: tuple(int(255 * v) for v in c)


def keep():
    """writes only what this script calculates: other scripts write the same file"""
    now = json.load(open(MJ))
    now.update({k: M[k] for k in ('normals', 'spread', 'grow_picture') if k in M})
    json.dump(now, open(MJ, 'w'), indent=1, default=float)


def save(n, c):
    a = c.arr() if hasattr(c, 'arr') else c
    cv2.imwrite(AS + n, a[..., ::-1], [1, 94] if n.endswith('jpg') else [])
    print(n, a.shape[1], 'x', a.shape[0])


def paste(c, im, x, y):
    a = c.arr()
    h, w = im.shape[:2]
    a[y : y + h, x : x + w] = im
    return from_arr(a)


def bg(w, h, c=PB):
    return np.zeros((h, w, 3), np.uint8) + np.array(c, np.uint8)


def measured(sp=None, seed=0, eye=EYE, tgt=TGT, noise=0.0015):
    """points above the table edge, body names, colours, plane, height above the plane"""
    S = Scene(640, 480, 44, ss=1, spec=sp)
    S.look(eye, tgt)
    P, B, C, uv = S.cloud(noise=noise, seed=seed)
    im, (z, bid, _) = S.rgb((198, 210, 219)), S.raw()
    k = P[:, 2] > -0.03
    ids = {S.bid(n): n for n in NAMES}
    S.R.r.close()
    P, B, C, uv = P[k], B[k], C[k], uv[k]
    n, d, _ = ransac(P)
    nm = np.array([ids.get(int(b), '') for b in B])
    return dict(P=P, B=B, C=C, uv=uv, n=n, d=d, h=P @ n - d, name=nm, im=im, z=z, bid=bid, ids=ids, cam=S.P)


# FIGURE D1_part1_topic0_numbers.jpg
#        D1, part 1: "You see a cup. The robot gets distances" | Opening
if do('numbers'):
    q = measured()
    S = Scene(1280, 960, 44, ss=2)
    S.look(EYE, TGT)
    big_ = S.rgb((198, 210, 219))
    W, H = 1240, 600
    c = Cv(W, H)
    crop = big_[250:750, 330:1130]
    left = cv2.resize(crop, (560, 350), interpolation=cv2.INTER_AREA)
    c = paste(c, left, 0, 60)
    s = 560 / 800
    st, u0, v0, nu, nv = 9, 318, 232, 11, 10
    fx = lambda u: (2 * u - 330) * s
    fy = lambda v: 60 + (2 * v - 250) * s
    x0, y0, x1, y1 = fx(u0), fy(v0), fx(u0 + st * nu), fy(v0 + st * nv)
    c.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], ACT, 5, close=True)
    c.text(0, 40, 'What you see', 34, INK, True)
    c.text(610, 40, 'What the robot gets: distances in cm', 34, INK, True)
    cw, ch, X0, Y0 = 57, 53, 610, 60
    for i in range(nv):
        for j in range(nu):
            zz = float(q['z'][v0 + st * i + st // 2, u0 + st * j + st // 2]) * 100
            t = np.clip((zz - 68) / (95 - 68), 0, 1)
            col = tuple(np.array([0.60, 0.83, 0.84]) * (1 - t) + np.array([0.965, 0.975, 0.98]) * t)
            c.rrect(X0 + j * cw + 1, Y0 + i * ch + 1, cw - 2, ch - 2, 5, fill=col)
            c.text(X0 + (j + 0.5) * cw, Y0 + i * ch + 36, f'{zz:.0f}', 29, INK, False, 'c')
    c.line([(X0, Y0), (X0 + nu * cw, Y0), (X0 + nu * cw, Y0 + nv * ch), (X0, Y0 + nv * ch)], ACT, 5, close=True)
    c.line([(x1, y0), (X0, Y0)], ACT, 2, 0.7)
    c.line([(x1, y1), (X0, Y0 + nv * ch)], ACT, 2, 0.7)
    c.text(0, 470, 'The numbers come from', 29, GRY)
    c.text(0, 508, 'the orange frame. Only every', 29, GRY)
    c.text(0, 546, 'ninth pixel is written down.', 29, GRY)
    save('D1_part1_topic0_numbers.jpg', c)

# FIGURE D1_part1_topic1_vote.png
#        D1, part 1: "Why a vote is better than a mean" | topic D1.1
if do('vote'):
    q = measured()
    P = q['P']
    ce = P.mean(0)
    n3 = np.linalg.eigh(np.cov((P - ce).T))[1][:, 0]
    n3 = n3 if n3[2] > 0 else -n3
    # look along the table so that the tilt of the wrong plane is seen: side direction = horizontal part of the normal
    g2 = n3[:2] / np.linalg.norm(n3[:2])
    x = P[:, :2] @ g2
    tilt = math.degrees(math.acos(n3[2]))
    print('tilt', tilt, 'direction', g2, 'range', x.min(), x.max())
    W, H = 1240, 620
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k_ = 1050
    px = lambda a, z: (W / 2 + 40 + k_ * (a - (x.min() + x.max()) / 2), 470 - k_ * z)
    s = np.random.default_rng(0).permutation(len(P))[:26000]
    a = c.arr()
    t = np.abs(q['h']) < 0.006
    for lay, col in ((t, (140, 152, 162)), (~t, None)):
        i = s[lay[s]]
        u, v = px(x[i], P[i, 2])
        cc = np.array([PALC.get(n, (140, 152, 162)) for n in q['name'][i]], np.uint8) if col is None else np.tile(np.array(col, np.uint8), (len(i), 1))
        for dx in (0, 1, 2):
            for dy in (0, 1, 2):
                a[np.clip(v.astype(int) + dy, 0, H - 1), np.clip(u.astype(int) + dx, 0, W - 1)] = cc
    c = from_arr(a)
    e = np.array([x.min() - 0.03, x.max() + 0.03])
    zl = (n3 @ ce - e * np.linalg.norm(n3[:2])) / n3[2]
    c.line([px(e[0], zl[0]), px(e[1], zl[1])], ACT, 6)
    c.line([px(e[0], 0), px(e[1], 0)], GRN, 6)
    c.text(28, 48, 'The cloud from the side', 34, INK, True)
    c.text(28, 92, 'one fit through all points (least squares):', 31, ACT, True)
    c.text(28, 130, f'tilted by {tilt:.1f}°, up to {M["refit"]["all_points_mm"]:.0f} mm wrong', 31, ACT)
    c.text(28, 556, 'vote (RANSAC), then a fit through the points that agreed:', 31, GRN, True)
    c.text(28, 594, f'less than {M["refit"]["refit_mm"][1]:.2f} mm wrong in 9 of 10 searches', 31, GRN)
    save('D1_part1_topic1_vote.png', c)

# FIGURE D1_part1_topic1_groups.gif
#        D1, part 1: "Take the table away, islands remain" | topic D1.1
if do('grow'):
    q = measured()
    T_ = q['h'] > 0.006
    P = q['P'][T_]
    P = P[np.random.default_rng(1).permutation(len(P))[:14000]]
    from collections import deque

    def order(gap, small=120):
        """breadth first: every point asks all points closer than gap (true distance)"""
        t = cKDTree(P)
        nb = t.query_ball_point(P, gap)
        left = set(range(len(P)))
        ev, gi, small_ones = [], 0, []
        for s0 in np.argsort(P[:, 0]):
            if s0 not in left:
                continue
            todo, got = deque([s0]), []
            left.discard(s0)
            while todo:
                i = todo.popleft()
                got.append(i)
                for j in nb[i]:
                    if j in left:
                        left.discard(j)
                        todo.append(j)
            if len(got) >= small:
                ev += [(gi, i) for i in got]
                gi += 1
            elif len(got) > 3:
                small_ones.append(len(got))
        return ev, gi, small_ones

    G2 = (0.009, 0.070)
    E = [order(g_) for g_ in G2]
    print('groups', [e[1] for e in E], 'small pieces, grey in the picture', [e[2] for e in E], 'points', len(P))
    PCO = [(228, 87, 46), (11, 138, 143), (91, 81, 184), (242, 169, 59), (46, 158, 91), (194, 64, 122), (46, 112, 219), (138, 90, 43)]
    W, H, N = 1240, 580, 60
    XY = np.stack([300 + P[:, 0] * 640, 315 - P[:, 1] * 640], 1).astype(int)
    fr = []
    for k in range(N + 1):
        c = Cv(W, H)
        for j, (ev, gn, rest) in enumerate(E):
            x0 = j * 640
            c.rrect(x0 + 1, 1, 598, 578, 18, fill=LT)
            c.text(x0 + 24, 46, f'Neighbour = closer than {1000*G2[j]:.0f} mm', 32, INK, True)
            a = c.arr()
            u = int(len(ev) * k / N)
            col = np.full((len(P), 3), (176, 185, 193), np.uint8)
            for gg, i in ev[:u]:
                col[i] = PCO[gg % 8]
            for dx in (0, 1, 2):
                for dy in (0, 1, 2):
                    a[np.clip(XY[:, 1] + dy, 0, H - 1), np.clip(XY[:, 0] + dx + x0, 0, W - 1)] = col
            c = from_arr(a)
            ng = len({g_ for g_, _ in ev[:u]})
            tail = f' and {len(rest)} small piece' + 's' * (len(rest) > 1) if rest and k == N else ''
            c.text(x0 + 24, 556, (f'{ng} groups' if ng != 1 else '1 group') + tail, 36, INK, True)
        fr.append(c.arr())
    write_gif([fr[-1]] * 40 + fr, GIF + 'D1_part1_topic1_groups.gif', 12, 64, dither='none')
    M['grow_picture'] = dict(gap_mm=[9, 70], groups=[e[1] for e in E])
    keep()

# FIGURE D1_part1_topic1_middle.png
#        D1, part 1: "The middle of the points is not the middle of the thing" | topic D1.1, exercise
if do('middle'):
    q = measured()
    W, H = 1240, 600
    c = Cv(W, H)
    pos = {b.name: np.array(b.pos) for b in breakfast(mujoco.MjSpec()).bodies if b.name in NAMES}
    for j, (n_, tt, r_) in enumerate((('can', 'The can', 0.033), ('orange', 'The orange', 0.036))):
        x0 = j * 632
        c.rrect(x0 + 1, 1, 606, 598, 18, fill=LT)
        k = (q['name'] == n_) & (q['h'] > 0.006)
        p = q['P'][k][:, :2] - pos[n_][:2]
        s = 4300
        px = lambda a: (x0 + 304 + s * a[0], 290 - s * a[1])
        o = px((0, 0))
        c.circ(*o, s * r_, fill=WHITE, stroke=INK, w=4)
        a = c.arr()
        u = np.stack(px(p.T), 1).astype(int)
        for dx in range(4):
            for dy in range(4):
                a[np.clip(u[:, 1] + dy, 0, H - 1), np.clip(u[:, 0] + dx, 0, W - 1)] = PALC[n_]
        c = from_arr(a)
        c.circ(*o, s * r_, stroke=INK, w=4)
        mean = p.mean(0)
        ev = np.linalg.eigh(np.cov((p - mean).T))[1]
        loc = (p - mean) @ ev
        lo, hi = np.percentile(loc, 0.5, 0), np.percentile(loc, 99.5, 0)
        bx = mean + ev @ ((lo + hi) / 2)
        cor = [px(mean + ev @ np.array(v)) for v in ((lo[0], lo[1]), (hi[0], lo[1]), (hi[0], hi[1]), (lo[0], hi[1]))]
        c.line(cor, THINK, 4, close=True, dash=[14, 9])
        m_ = px(mean)
        b_ = px(bx)
        c.circ(*o, 9, fill=INK)
        c.circ(*m_, 12, fill=ACT, stroke=WHITE, w=3)
        c.circ(*b_, 12, fill=THINK, stroke=WHITE, w=3)
        c.text(x0 + 24, 46, tt + ' from above', 34, INK, True)
        c.text(x0 + 24, 540, f'mean of the points: {1000*np.linalg.norm(mean):.0f} mm beside the middle', 29, ACT, True)
        c.text(x0 + 24, 578, f'middle of the box: {1000*np.linalg.norm(bx):.0f} mm', 29, THINK, True)
        print(n_, 'mean', 1000 * np.linalg.norm(mean), 'box', 1000 * np.linalg.norm(bx))
        c.text(x0 + 582, 46, 'camera: below', 27, GRY, False, 'r')
    save('D1_part1_topic1_middle.png', c)

# FIGURE D1_part1_topic1_mask2.jpg
#        D1, part 1: "Two pixels too many" | topic D1.1
if do('mask2'):
    q = measured()
    z, bid, cam_ = q['z'], q['bid'], q['cam']
    mug = [b for b, n in q['ids'].items() if n == 'mug'][0]
    m0 = bid == mug
    e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    m2 = cv2.dilate(m0.astype(np.uint8), e, iterations=2).astype(bool)
    f = 240 / math.tan(math.radians(22))
    v, u = np.mgrid[0:480, 0:640]
    Zn = z + np.random.default_rng(0).normal(size=z.shape) * 0.0015 * z**2
    PT = cam_.c + ((u + 0.5 - 320) / f * Zn)[..., None] * cam_.r - ((v + 0.5 - 240) / f * Zn)[..., None] * cam_.u + Zn[..., None] * cam_.f
    W, H = 1240, 520
    c = Cv(W, H)
    # left: the mask, enlarged
    S = Scene(1280, 960, 44, ss=2)
    S.look(EYE, TGT)
    im = S.rgb((198, 210, 219))
    y0, y1, x0, x1 = 222, 332, 306, 426
    a = cv2.resize(im[2 * y0 : 2 * y1, 2 * x0 : 2 * x1], (480, 440), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    big0 = cv2.resize(m0[y0:y1, x0:x1].astype(np.uint8), (480, 440), interpolation=cv2.INTER_NEAREST).astype(bool)
    big2 = cv2.resize(m2[y0:y1, x0:x1].astype(np.uint8), (480, 440), interpolation=cv2.INTER_NEAREST).astype(bool)
    a[~big2] = a[~big2] * 0.55 + 70
    a[big2 & ~big0] = (91, 81, 184)
    c = paste(c, np.clip(a, 0, 255).astype(np.uint8), 0, 60)
    c.text(0, 42, 'Mask, 2 pixels too large', 33, INK, True)
    # right: from the side
    V = cam((0.62, -0.30, 0.16), (0.06, -0.03, 0.045), 20, 700, 440)
    b = bg(700, 440)
    ring = m2 & ~m0
    col = np.vstack([np.tile(np.array([[214, 60, 40]], np.uint8), (int(m0.sum()), 1)), np.tile(np.array([[91, 81, 184]], np.uint8), (int(ring.sum()), 1))])
    b = splat(b, V, np.vstack([PT[m0], PT[ring]]), col, 2.6)
    c = paste(c, b, 520, 60)
    c.text(520, 42, 'The same pixels as points, seen from the side', 33, INK, True)
    c.text(545, 480, 'red: the cup', 29, (0.80, 0.20, 0.12), True)
    c.text(1215, 480, 'violet: table behind the cup', 29, THINK, True, 'r')
    print('ring', int(ring.sum()), 'mask', int(m2.sum()))
    save('D1_part1_topic1_mask2.jpg', c)


def cupcloud(yaw, seed=0, n=5200):
    import D1_part1_pose_estimation_icp as I

    S = I.scan(yaw)
    return I, S[np.random.default_rng(seed).permutation(len(S))[:n]]


LG = np.array([-0.3, -0.7, 0.65])

# FIGURE D1_part1_topic5_model.jpg
#        D1, part 1: "What a model adds" | topic D1.5
if do('model'):
    import D1_part1_pose_estimation_icp as I

    I_, S9 = cupcloud(I.YV)
    Re = rz(-I.YV)
    ii = I.tree.query(S9 @ Re.T)[1]
    W, H = 1240, 520
    c = Cv(W, H)
    ims = []
    for j, a in enumerate((0.0, 2.2, 2.2)):
        V = cam((0.34 * s_(a), -0.34 * c_(a), 0.25), (0, 0, 0.042), 27, 400, 440)
        sS = np.clip(0.62 + 0.42 * (I.MN[ii] @ Re) @ np.array([LG[0] * c_(a) - LG[1] * s_(a), LG[0] * s_(a) + LG[1] * c_(a), LG[2]]) * (1.0 if j != 1 else 0.9) + (0.25 if j == 1 else 0), 0.62, 1.05)
        A, C_ = S9, np.array([228, 87, 46]) * sS[:, None]
        if j == 2:
            sh = np.clip(0.60 + 0.42 * (I.MN @ Re) @ np.array([LG[0] * c_(a) - LG[1] * s_(a), LG[0] * s_(a) + LG[1] * c_(a), LG[2]]), 0.4, 1.05)
            Mx, sh = I.MP @ Re, sh
            A, C_ = np.vstack([Mx, A]), np.vstack([np.array([40, 165, 170]) * sh[:, None], C_])
        ims.append(splat(bg(400, 440), V, A, np.clip(C_, 0, 255).astype(np.uint8), 2.2))
    for j, (im, t1) in enumerate(zip(ims, ('measured: from the camera', 'measured: from behind', 'with the model laid on it'))):
        c = paste(c, im, j * 420, 60)
        c.text(j * 420, 42, t1, 32, (SENSE if j == 2 else ACT), True)
    save('D1_part1_topic5_model.jpg', c)

# FIGURE D1_part1_topic5_starts.jpg
#        D1, part 1: "Start several times" | topic D1.5
if do('starts'):
    import D1_part1_pose_estimation_icp as I

    SP = I.spanner()
    TS = cKDTree(SP)
    W, H = 1240, 560
    c = Cv(W, H)
    S0, a0 = I.start(I.seen(SP, 18), 130, 10, np.random.default_rng(4), sg=1)
    ends = []
    for j in range(4):
        b = 2 * pi * j / 4
        Rj = np.array([[c_(b), -s_(b)], [s_(b), c_(b)]])
        mm = S0.mean(0)
        Q0 = (S0 - mm) @ Rj.T + mm
        Q, e, d, k = I.run2(Q0, a0 + b, SP, TS)
        ends.append((Q0, Q, d, math.degrees(e)))
    best = min(range(4), key=lambda j: ends[j][2])
    print('starts', [(round(e[2], 2), round(e[3], 1)) for e in ends])
    k_ = 1.0
    for j, (Q0, Q, d, e) in enumerate(ends):
        x0, y0 = (j % 2) * 632, (j // 2) * 284
        c.rrect(x0 + 1, y0 + 1, 606, 274, 16, fill=LT)
        if d < ends[best][2] + 0.1:
            c.rrect(x0 + 3, y0 + 3, 602, 270, 16, stroke=GRN, lw=6)
        px = lambda p: (x0 + 318 + k_ * p[0], y0 + 158 - k_ * p[1])
        poly(c, [px(p) for p in SP], SENSE, 0.16)
        c.line([px(p) for p in SP] + [px(SP[0])], SENSE, 4)
        c.c.save()
        c.c.rectangle(x0 + 4, y0 + 4, 600, 268)
        c.c.clip()
        [c.circ(*px(q), 3, fill=GRY) for q in Q0]
        [c.circ(*px(q), 6, fill=ACT, stroke=WHITE, w=2) for q in Q]
        c.c.restore()
        c.text(x0 + 20, y0 + 40, f'Start {j+1}', 31, INK, True)
        c.text(x0 + 586, y0 + 40, f'{d:.1f} mm', 33, GRN if d < ends[best][2] + 0.1 else ACT, True, 'r')
    save('D1_part1_topic5_starts.jpg', c)

# ── pictures of the word detector (real answers of the network, see D1_part1_open_words_model.py)
if any(do(n) for n in ('opener6', 'table6', 'lists', 'hidden6', 'printed6', 'place6')):
    OW = json.load(open(ROOT + '/D1/D1_part1_open_words.json'))
    OM = np.load(ROOT + '/D1/D1_part1_open_words.npz')
    pic = lambda n: cv2.imread(f'{WORDS}{n}.png')[..., ::-1].copy()
    msk = lambda k: np.unpackbits(OM[k])[: 1280 * 960].reshape(960, 1280).astype(bool)

    def glow(im, m, col, a=0.45):
        im = im.astype(np.float32)
        im[m] = im[m] * (1 - a) + np.array(col) * a
        ct, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        im = np.clip(im, 0, 255).astype(np.uint8).copy()
        cv2.drawContours(im, ct, -1, tuple(int(v) for v in col), 5, cv2.LINE_AA)
        return im

    def tag(c, x, y, t, col, sz=34, al='c'):
        c.c.select_font_face('Carlito', 0, 1)
        c.c.set_font_size(sz)
        w = c.c.text_extents(t)[4] + 26
        x = x - w / 2 if al == 'c' else x
        x = min(max(4, x), c.w - w - 4)
        c.rrect(x, y - sz, w, sz * 1.34, 9, fill=WHITE, stroke=col, lw=4)
        c.text(x + 13, y, t, sz, INK, True)

if do('opener6'):
    x0 = 166
    base = pic('table')
    fr = []
    asks = (('a red cup', 'mug'), ('a banana', 'banana'), ('a cup', 'mug2'), ('scissors', None))
    LOW = 0.30
    first = None
    for w, k in asks:
        ans = [a for a in OW['table']['answers'][w] if a[0] >= LOW]
        on = (base * 0.42 + np.array(DKB) * 0.30).astype(np.uint8)
        for j, (sc, b) in enumerate(ans):
            m = msk(f'table|{w}' + (f'|{j}' if j else ''))
            on[m] = base[m]
            on = glow(on, m, PALC[k], 0.0)
        for i in list(range(2, len(w) + 1, 2)) + [len(w)] * 15:
            full = i == len(w)
            c = from_arr((on if full else (base * 0.80).astype(np.uint8))[:, x0 : x0 + 960].copy())
            c.rrect(120, 34, 720, 88, 44, fill=WHITE)
            c.text(164, 94, w[:i], 52, INK, True)
            if full:
                for sc, b in ans:
                    tag(c, (b[0] + b[2]) / 2 - x0, b[1] - 16, f'{sc:.2f}', tuple(v / 255 for v in PALC[k]), 40)
                if not ans:
                    top = OW['table']['answers'][w]
                    tag(c, 480, 200, f'nothing above {LOW:.2f}', ACT, 44)
            fr.append(cv2.resize(c.arr(), (720, 720), interpolation=cv2.INTER_AREA))
        first = first or len(fr) - 1
    print('opener6', {w: [round(a[0], 2) for a in OW['table']['answers'][w][:4]] for w, _ in asks})
    write_gif(fr[first - 3 :] + fr[: first - 3], GIF + 'D1_part1_topic6_opener.gif', 9, 200)

if do('table6'):
    im = pic('table')
    c0 = im.copy()
    L = [('a red cup', 'mug'), ('a white cup', 'mug2'), ('an orange', 'orange'), ('a banana', 'banana'), ('a can', 'can'), ('a cereal box', 'cereal')]
    for w, k in L:
        c0 = glow(c0, msk('table|' + w), PALC[k], 0.35)
    c = from_arr(c0)
    for w, k in L:
        sc, b = OW['table']['answers'][w][0]
        tag(c, (b[0] + b[2]) / 2, b[1] - 16 if k != 'banana' else b[3] + 50, f'{w}  {sc:.2f}', tuple(v / 255 for v in PALC[k]), 34)
    save('D1_part1_topic6_table.jpg', c.arr()[100:760])

if do('lists'):
    FX = M['fixed']['table']
    W, H = 1240, 560
    c = Cv(W, H)
    im = pic('table')
    T = OW['table']['true']
    for j, tt in enumerate(('Fixed list of 80 names', 'Open words')):
        a = im.copy()
        c1 = from_arr(a)
        if j == 0:
            for n_, p, x in FX:
                b = T[x]['box']
                k_ = tuple(v / 255 for v in PALC[x])
                c1.line([(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])], k_, 7, close=True)
                tag(c1, (b[0] + b[2]) / 2, b[1] - 14 if x != 'banana' else b[3] + 60, f'{n_} {p:.2f}', k_, 44)
        else:
            for w, x in (('a red cup', 'mug'), ('a white cup', 'mug2'), ('an orange', 'orange'), ('a banana', 'banana'), ('a can', 'can'), ('a cereal box', 'cereal')):
                sc, _ = OW['table']['answers'][w][0]
                b = T[x]['box']
                k_ = tuple(v / 255 for v in PALC[x])
                c1.line([(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])], k_, 7, close=True)
                tag(c1, (b[0] + b[2]) / 2 + (30 if x == 'mug2' else 0), b[1] - 14 if x not in ('banana', 'mug') else b[3] + 60, f'{w} {sc:.2f}', k_, 44)
        p = cv2.resize(c1.arr()[96:816, 100:1240], (606, 383), interpolation=cv2.INTER_AREA)
        c = paste(c, p, j * 634, 58)
        c.text(j * 634, 42, tt, 35, INK, True)
    c.text(0, 486, 'The can is called a cup.', 31, ACT, True)
    c.text(0, 526, 'The two boxes get no name at all.', 31, ACT, True)
    c.text(634, 486, 'Each name was typed in.', 31, THINK, True)
    c.text(634, 526, 'The scores are lower.', 31, THINK, True)
    save('D1_part1_topic6_lists.jpg', c)

if do('hidden6'):
    W, H = 1240, 520
    c = Cv(W, H)
    for j, (n, t1) in enumerate((('random06', 'The red cup is on the table'), ('random28', 'The red cup is hidden behind the box'))):
        sc, b = OW[n]['answers']['a red cup'][0]
        c1 = from_arr(pic(n))
        col = GRN if j == 0 else ACT
        c1.line([(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])], col, 9, close=True)
        tag(c1, (b[0] + b[2]) / 2, b[1] - 18, f'a red cup {sc:.2f}', col, 50)
        c = paste(c, cv2.resize(c1.arr(), (606, 454), interpolation=cv2.INTER_AREA), j * 634, 58)
        c.text(j * 634, 42, t1, 34, col, True)
    save('D1_part1_topic6_hidden.jpg', c)

if do('printed6'):
    im = pic('printed')
    c = from_arr(im)
    for sc, b in OW['printed']['answers']['a mug'][:3]:
        x = max(NAMES, key=lambda n: (lambda t: max(0, min(b[2], t[2]) - max(b[0], t[0])) * max(0, min(b[3], t[3]) - max(b[1], t[1])))(OW['printed']['true'][n]['box']))
        col = ACT if x == 'cereal' else GRN
        c.line([(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])], col, 7, close=True)
        tag(c, (b[0] + b[2]) / 2 - (40 if x == 'cereal' else 0), b[1] - 14, f'a mug {sc:.2f}', col, 34)
    save('D1_part1_topic6_printed.jpg', c.arr()[90:760, 60:1220])
    # how flat is it? spread of the points of this mask across the front of the box
    q = np.load(WORDS + 'printed.npz')

if do('place6'):
    n = 'table'
    q = np.load(f'{WORDS}{n}.npz')
    z, pos = q['z'], q['pos']
    nm = [str(x) for x in q['names']]
    cc, r_, u_, f_ = q['cam']
    k = 480 / math.tan(math.radians(22))
    m = msk('table|a red cup')
    m = cv2.erode(m.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=2).astype(bool)
    v, u = np.nonzero(m)
    Z = z[m] + np.random.default_rng(0).normal(size=len(u)) * 0.0015 * z[m] ** 2
    P = cc + ((u + 0.5 - 640) / k * Z)[:, None] * r_ - ((v + 0.5 - 480) / k * Z)[:, None] * u_ + Z[:, None] * f_
    P = P[P[:, 2] > 0.006]
    tr = pos[nm.index('mug')][:2]
    top = np.percentile(P[:, 2], 99)
    rim = (P[:, 2] > top - 0.006) & (P[:, 2] <= top)
    med = np.median(P, 0)[:2]
    (rx_, ry_), rr = cv2.minEnclosingCircle(P[rim][:, :2].astype(np.float32))
    e1, e2 = 1000 * np.linalg.norm(med - tr), 1000 * np.linalg.norm(np.array([rx_, ry_]) - tr)
    print('place table: median', e1, 'rim', e2, 'height', 1000 * top, 'place', rx_, ry_, 'radius', rr)
    W, H = 1240, 560
    c = Cv(W, H)
    a = glow((pic(n) * 0.75 + 40).astype(np.uint8), msk('table|a red cup'), (228, 87, 46), 0.25)
    c = paste(c, cv2.resize(a[440:680, 620:860], (460, 460), interpolation=cv2.INTER_CUBIC), 0, 60)
    c.text(0, 42, 'Mask from the words', 33, INK, True)
    c.rrect(492, 60, 746, 460, 16, fill=LT)
    c.text(492, 42, 'Its points from above', 33, INK, True)
    s = 3500
    px = lambda p: (715 + s * (p[0] - tr[0]), 268 - s * (p[1] - tr[1]))
    a = c.arr()
    pt = np.stack(px(P[:, :2].T), 1).astype(int)
    for sel, col in ((~rim, (236, 160, 140)), (rim, (200, 50, 30))):
        for dx in range(2):
            for dy in range(2):
                a[np.clip(pt[sel, 1] + dy, 62, 518), np.clip(pt[sel, 0] + dx, 494, 1234)] = col
    c = from_arr(a)
    c.circ(*px((rx_, ry_)), s * rr, stroke=GRN, w=5)
    c.circ(*px(tr), 10, fill=INK)
    c.circ(*px((rx_, ry_)), 10, stroke=GRN, w=5)
    c.circ(*px(med), 12, fill=ACT, stroke=WHITE, w=3)
    c.text(930, 130, 'dark: the rim', 30, (0.78, 0.2, 0.12), True)
    c.text(930, 210, 'median of', 30, ACT, True)
    c.text(930, 246, f'all points: {e1:.0f} mm', 30, ACT, True)
    c.text(930, 326, 'circle around', 30, GRN, True)
    c.text(930, 362, f'the rim: {e2:.0f} mm', 30, GRN, True)
    c.text(930, 442, 'black: the truth', 30, INK, True)
    c.text(0, 550, 'a red cup', 30, ACT, True)
    save('D1_part1_topic6_place.jpg', c)


# FIGURE D1_part1_G2_normals.jpg
#        D1, part 1: Go deeper D1.G2 "Which way does the surface look?"
if do('normals'):
    q = measured()
    P = q['P']
    k = np.random.default_rng(0).permutation(len(P))[:70000]
    t_ = cKDTree(P)
    _, nn = t_.query(P[k], 40)
    X_ = P[nn] - P[nn].mean(1, keepdims=True)
    w, V_ = np.linalg.eigh(np.einsum('nij,nik->njk', X_, X_))
    N = V_[:, :, 0]
    N *= np.sign(((EYE - P[k]) * N).sum(1))[:, None]  # towards the camera
    curv = w[:, 0] / w.sum(1)
    col = np.clip((N * 0.5 + 0.5) * 255, 0, 255).astype(np.uint8)
    V = cam((0.30, -0.80, 0.55), (0.0, 0.0, 0.05), 34, 1240, 560)
    a = splat(bg(1240, 560), V, P[k], col, 2.4)
    c = from_arr(a)
    for (x, y, t1), nv in zip(((560, 50, 'up'), (690, 50, 'to the camera'), (990, 50, 'to the right')), ((0, 0, 1), (0, -1, 0), (1, 0, 0))):
        cc = tuple(0.5 + 0.5 * v for v in nv)
        c.rrect(x, y - 27, 36, 36, 6, fill=cc, stroke=INK, lw=2)
        c.text(x + 50, y + 2, t1, 31, INK, True)
    save('D1_part1_G2_normals.jpg', c)
    # how exact are the normals of the table?  40 neighbours and 10 neighbours
    tb = np.abs(q['h'][k]) < 0.004
    for m_ in (10, 40, 160):
        _, nn = t_.query(P[k[tb][:4000]], m_)
        X_ = P[nn] - P[nn].mean(1, keepdims=True)
        n1 = np.linalg.eigh(np.einsum('nij,nik->njk', X_, X_))[1][:, :, 0]
        ang = np.degrees(np.arccos(np.clip(np.abs(n1[:, 2]), 0, 1)))
        print('neighbours', m_, 'table normals wrong by (median, 90%)', np.percentile(ang, [50, 90]).round(1))
        M.setdefault('normals', {})[str(m_)] = np.percentile(ang, [50, 90]).round(2).tolist()
    M2 = json.load(open(MJ))
    M2['normals'] = M['normals']
    json.dump(M2, open(MJ, 'w'), indent=1)

# FIGURE D1_part1_G4_axes.png
#        D1, part 1: Go deeper D1.G4 "Why one axis is not enough"
if do('axes'):
    W, H = 1240, 560
    c = Cv(W, H)

    def camera(x, y, ang, s=1.0, col=SENSE, a=1):
        k = c.c
        k.save()
        k.translate(x, y)
        k.rotate(ang)
        c.rrect(-26 * s, -20 * s, 52 * s, 40 * s, 7 * s, fill=col, a=a)
        poly(c, [(-12 * s, 20 * s), (12 * s, 20 * s), (20 * s, 38 * s), (-20 * s, 38 * s)], col, a)
        k.restore()

    for j, tt in enumerate(('Turn about the upright axis', 'Tilt about a lying axis')):
        x0 = j * 632
        c.rrect(x0 + 1, 1, 606, 558, 18, fill=LT)
        c.text(x0 + 24, 46, tt, 34, INK, True)
        cx = x0 + 250
        c.line([(x0 + 40, 500), (x0 + 566, 500)], INK, 5)
        for i in range(8):
            c.rrect(x0 + 150 + 26 * i, 488, 26, 12, 0.5, fill=INK if i % 2 else WHITE, stroke=INK, lw=1)
        hx, hy = cx, 150  # the hand
        for i, (dh, col, al) in enumerate(((60, SENSE, 1), (150, THINK, 1))):
            if j == 0:
                camera(hx + 70, hy + dh, 0, 1, col, al)
                c.line([(hx, hy + dh), (hx + 44, hy + dh)], col, 5)
            else:
                b = math.radians(28)
                R2 = lambda p: (hx + p[0] * c_(b) - p[1] * s_(b), hy + p[0] * s_(b) + p[1] * c_(b))
                camera(*R2((70, dh)), b, 1, col, al)
                c.line([R2((0, dh)), R2((44, dh))], col, 5)
        if j == 0:
            c.line([(hx, 78), (hx, 480)], ACT, 4, dash=[14, 10])
            c.line([(hx, hy), (hx, hy + 170)], INK, 12)
            k = c.c
            k.save()
            k.translate(hx, 100)
            k.scale(1, 0.32)
            arc(c, (0, 0), 62, math.radians(-160), math.radians(150), ACT, 6)
            k.restore()
            c.text(x0 + 372, 210, 'camera high', 29, SENSE, True)
            c.text(x0 + 372, 300, 'or camera low:', 29, THINK, True)
            c.text(x0 + 372, 356, 'both move on', 28, INK)
            c.text(x0 + 372, 390, 'the same circle', 28, INK)
        else:
            b = math.radians(28)
            c.line([(hx, hy), (hx - 170 * s_(b), hy + 170 * c_(b))], INK, 12)
            for dh, col in ((60, SENSE), (150, THINK)):
                r_ = math.hypot(70, dh)
                a0 = math.atan2(dh, 70)
                pts = [(hx + r_ * c_(a0 + t_ * b), hy + r_ * s_(a0 + t_ * b)) for t_ in np.linspace(-0.35, 1, 24)]
                c.line(pts, col, 4, dash=[8, 8])
            c.circ(hx, hy, 14, fill=ACT, stroke=WHITE, w=3)
            c.text(x0 + 372, 210, 'camera high:', 29, SENSE, True)
            c.text(x0 + 372, 244, 'short way', 28, INK)
            c.text(x0 + 372, 320, 'camera low:', 29, THINK, True)
            c.text(x0 + 372, 354, 'long way', 28, INK)
        c.text(x0 + 24, 540, ('the height of the camera stays unknown', 'the height of the camera can be seen')[j], 30, (ACT, GRN)[j], True)
    save('D1_part1_G4_axes.png', c)

# FIGURE D1_part1_G8_spread.png
#        D1, part 1: Go deeper D1.G8 "The same noise, two answers"
if do('spread'):
    W, H = 1240, 560
    c = Cv(W, H)
    for j, (nm, tt) in enumerate((('visible', 'Handle seen'), ('hidden', 'Handle hidden'))):
        s = M['sure'][nm]
        x0 = j * 632
        c.rrect(x0 + 1, 1, 606, 558, 18, fill=LT)
        c.text(x0 + 24, 46, tt + ': one scan, 60 starts', 34, INK, True)
        o = (x0 + 304, 300)
        c.circ(*o, 120, fill=WHITE, stroke=INK, w=5)
        dbest = min(f[2] for f in s['any_start'])
        n_ok = 0
        for a0, a1, d in s['any_start']:
            g_ = d < dbest + 0.1
            n_ok += g_
            th = math.radians(-90 + a1)
            c.line([(o[0] + 124 * c_(th), o[1] - 124 * s_(th)), (o[0] + (200 if g_ else 160) * c_(th), o[1] - (200 if g_ else 160) * s_(th))], GRN if g_ else GRY, 6 if g_ else 3, 1 if g_ else 0.6)
        ang = [f[1] for f in s['any_start'] if f[2] < dbest + 0.1]
        print(nm, 'fits as well as the best', n_ok, 'spread of these', np.min(ang), np.max(ang), 'best', dbest)
        c.text(x0 + 304, 294, f'{n_ok} of 60', 34, GRN, True, 'c')
        c.text(x0 + 304, 326, 'fit equally well', 26, GRN, False, 'c')
        c.text(x0 + 24, 540, ('and they agree about the handle', 'but they name many directions')[j], 30, (GRN, ACT)[j], True)
        M.setdefault('spread', {})[nm] = dict(fit=int(n_ok), turns=[float(np.min(ang)), float(np.max(ang))])
    M2 = json.load(open(MJ))
    M2['spread'] = M['spread']
    json.dump(M2, open(MJ, 'w'), indent=1)
    save('D1_part1_G8_spread.png', c)
