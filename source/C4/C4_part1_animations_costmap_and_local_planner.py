import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_part1_drawing import *

do = do_(sys.argv[1:])


# FIGURE C4_part1_topic4_layers.gif
#        C4.4, "Four sheets become one number per square" | also in the book
#        only this one: python3 C4/C4_part1_animations_costmap_and_local_planner.py layers
if do('layers'):
    # small piece of the museum: one gallery; four layers in an oblique view
    B = (-0.3, -0.3, 8.3, 5.3)
    cell = 0.05
    nx, ny = int((B[2] - B[0]) / cell), int((B[3] - B[1]) / cell)
    X_, Y_ = np.meshgrid(B[0] + (np.arange(nx) + 0.5) * cell, B[3] - (np.arange(ny) + 0.5) * cell)
    G = true_grid(0.05)
    gi = ((X_ - G.b[0]) / G.c).astype(int)
    gj = ((Y_ - G.b[1]) / G.c).astype(int)
    stat = G.L[gj, gi] > 0
    dyn = (np.hypot(X_ - 3.75, Y_ - 2.75) < 0.22) | (np.abs(X_ - 6.6) < 0.35) & (np.abs(Y_ - 2.7) < 0.25)
    occ = stat | dyn
    v, d = costs(occ, cell, 0.22, 0.9, 3.5)
    vi = np.where(occ, 0, v)
    keep = (np.abs(X_ - 1.2) < 1.15) & (np.abs(Y_ - 1.2) < 1.1)
    W, H = 1240, 700
    sx, sh, sy = 3.85, 1.0, 1.85

    def rgba(a, al):
        return np.dstack([a.astype(np.float32), al.astype(np.float32)])

    pl = lambda k, col: rgba(np.where(k[..., None], np.array(col), np.array([255, 255, 255])), np.where(k, 1.0, 0.72))
    L = [pl(stat, (23, 33, 43)), pl(dyn, (228, 87, 46)), rgba(heat(vi), np.where(vi > 0.02, 1.0, 0.72)), pl(keep, (91, 81, 184))]
    tot = np.maximum(v, keep * 1.0)
    T_ = heat(tot)
    T_[occ] = (23, 33, 43)
    T_ = rgba(T_, np.ones_like(tot))
    names = [
        ('Saved map', 'static layer', INK),
        ('What the laser sees', 'obstacle layer', ACT),
        ('Safety distance', 'inflation layer', (0.72, 0.45, 0.05)),
        ('Painted rule', 'filter: keep out', THINK),
        ('The result', 'one number per square', SENSE),
    ]

    def put(c, im, x0, y0, al):
        M = np.float32([[sx, -sh * 1.0, x0 + sh * ny], [0, sy * 0.62, y0]])
        w = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        a = c.arr().astype(np.float32)
        m = w[..., 3:] * al
        a = a * (1 - m) + w[..., :3] * m
        q = from_arr(np.clip(a, 0, 255).astype(np.uint8))
        P = [(M[0] @ [x, y, 1], M[1] @ [x, y, 1]) for x, y in ((0, 0), (nx, 0), (nx, ny), (0, ny))]
        q.line(P, GRY, 2, al, close=True)
        return q

    ys = [545, 378, 211, 44]
    fr = []

    def frame(tt):
        c = Cv(W, H)
        m = ease((tt - 4.6) / 1.2)
        for i in range(4):
            u = ease((tt - i * 1.05) / 0.6)
            if u <= 0:
                continue
            y = ys[i] * (1 - m) + 290 * m - 60 * (1 - u)
            al = u * (1 - m) if m < 1 else 0
            if al > 0.02:
                c = put(c, L[i], 24, y, al * 0.95)
                q = y + 58
                c.text(835, q, names[i][0], 36, names[i][2], True, a=al)
                c.text(835, q + 36, names[i][1], 31, GRY, a=al)
        if m > 0:
            c = put(c, T_, 24, 290, m)
            c.text(835, 345, names[4][0], 36, SENSE, True, a=m)
            c.text(835, 381, names[4][1], 31, GRY, a=m)
        return c.arr()

    fr = [frame(4.4)] * 20 + [frame(k / 11) for k in range(48, 68)] + [frame(6.1)] * 20 + [frame(k / 11) for k in range(0, 48)]
    write_gif(fr, GIF + 'C4_part1_topic4_layers.gif', 11, 190, dither='none')


def to_segment(p, line):
    """distance from the point p to a piece of a wall"""
    (ax, ay), (bx, by) = line
    dx, dy = bx - ax, by - ay
    t = np.clip(((p[0] - ax) * dx + (p[1] - ay) * dy) / (dx * dx + dy * dy), 0, 1)
    return math.hypot(p[0] - ax - t * dx, p[1] - ay - t * dy)


# FIGURE C4_part1_topic4_person.gif
#        C4.4, "A visitor leaves a wall of ghosts" | also in the book
#        only this one: python3 C4/C4_part1_animations_costmap_and_local_planner.py person
if do('person'):
    # a visitor walks past; the obstacle layer with and without ray clearing
    ang = np.radians(np.arange(-135, 135.1, 0.5))  # with 1 degree single squares far away lie between two beams and are never cleared
    box = (4.6, -0.3, 11.4, 4.0)
    cell = 0.05
    W, H = 1240, 560
    r = np.random.default_rng(2)
    A, Bg = Grid(cell, box), Grid(cell, box)
    st = true_grid(0.05)
    fr = []
    # the visitor comes through the door on the right, looks at the vase from the left, and leaves through the same door
    way = [(12.3, 1.55), (8.9, 1.55), (7.15, 1.3), (6.95, 0.6), (7.05, 1.9), (7.4, 3.1), (10.1, 3.05), (10.8, 2.2), (12.3, 2.0)]
    dt, body = 0.12, 0.24
    walk = path(way, v=1.4, dt=dt, r=0.3)  # 1.4 m/s: a normal walk
    N = int(10.0 / dt) + 2  # ten seconds
    V = [View(17, 104, 595, box), View(628, 104, 595, box)]
    gi = ((box[0] + (np.arange(A.nx) + 0.5) * cell - st.b[0]) / st.c).astype(int)
    gj = ((box[1] + (np.arange(A.ny) + 0.5) * cell - st.b[1]) / st.c).astype(int)
    S0 = st.L[np.ix_(gj, gi)] > 0
    gone, gap = None, 9
    for k in range(N):
        t = k * dt
        p = (5.5 + 0.05 * t, 1.75, 0.0)
        w = walk[min(k, len(walk) - 1)]
        here = w[0] < box[2] + body  # at least a part of him is on the picture
        gone = None if here else gone or t
        gap = min(gap, min(to_segment(w, q) for q in SEG) - body)
        z = cast(p, ang, SEG + poly(w[0], w[1], body, 14), 6.0)
        z = z + r.normal(size=len(z)) * 0.01
        q = pts(z, ang, p)
        i, j = ((q[:, 0] - box[0]) / cell).astype(int), ((q[:, 1] - box[1]) / cell).astype(int)
        o = (i >= 0) & (j >= 0) & (i < A.nx) & (j < A.ny)
        A.L[j[o], i[o]] = 4
        Bg.miss = -9
        Bg.hit = 4.0
        Bg.add(p, z, ang, 6.0)
        Bg.L = np.where(Bg.L > 0, 4, 0).astype(np.float32)
        c = canvas(W, H, [(2, 614, 'Marking only', 'every hit stays in the map'), (624, 614, 'Marking and clearing', 'a beam that passes deletes old hits')])
        a = c.arr()
        ways = []
        for g_, v in ((A, V[0]), (Bg, V[1])):
            occ = (g_.L > 0) | S0
            cc, _ = costs(occ, cell, 0.22, 0.75, 4.0)
            im = heat(np.where(occ, 0, cc))
            im[occ & ~S0] = (228, 87, 46)
            im[S0] = (23, 33, 43)
            im = cv2.resize(im[::-1], (595, v.h), interpolation=cv2.INTER_AREA)
            a[104 : 104 + v.h, int(v.x) : int(v.x) + 595] = im
            if k == N - 1:
                sq = lambda x, y: (int((x - box[0]) / cell), int((y - box[1]) / cell))
                ways.append((int((occ & ~S0).sum()), plan(cc, sq(p[0], p[1]), sq(10.4, 1.8)) is not None))
        c = from_arr(a.copy())
        for v in V:
            bot(c, v, p, 0.24)
            if here:
                x, y = v(w)
                c.circ(x, y, body * v.k, stroke=THINK, w=5)
                c.circ(x, y, 7, fill=THINK)
        for v in V:  # only the maps: he walks out of the picture, not onto the page
            a[104 : 104 + v.h, int(v.x) : int(v.x) + 595] = c.arr()[104 : 104 + v.h, int(v.x) : int(v.x) + 595]
        c = from_arr(a)
        c.circ(36, H - 32, 11, fill=INK)
        c.text(56, H - 22, 'robot', 31, INK, True)
        c.circ(170, H - 32, 10, stroke=THINK, w=4)
        c.text(192, H - 22, 'visitor', 31, THINK, True)
        c.text(330, H - 22, f'after {t:.0f} s', 31, INK, True)
        c.text(648, H - 22, 'behind the visitor no beam can delete', 31, GRY)
        fr.append(c.arr())
    print('person: %.1f s, the visitor has left the picture after %.1f s, at least %.0f cm from walls and things' % (t, gone, 100 * gap))
    print('  at the end: squares marked beside the walls, and is there a way to the door on the right? marking only', ways[0], 'with clearing', ways[1])
    write_gif(fr, GIF + 'C4_part1_topic4_person.gif', 12, 190, dither='none', hold_last=18)

# FIGURE C4_part1_topic4_motions.gif
#        C4.4, "Try many short motions, drive the best one" | also in the book
#        only this one: python3 C4/C4_part1_animations_costmap_and_local_planner.py dwa
if do('dwa'):
    # sampled motions: 0.1 s control step, 2.5 s look-ahead, constant v and w; scored with cost map, progress along the path, speed
    G = true_grid(0.05)
    cell = 0.05
    stat = G.L > 0
    X_ = G.b[0] + (np.arange(G.nx) + 0.5) * cell
    Y_ = G.b[1] + (np.arange(G.ny) + 0.5) * cell
    XX, YY = np.meshgrid(X_, Y_)
    P_ = path()
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_[:, :2], axis=0), axis=1))]
    k0 = np.argmin(np.hypot(P_[:, 0] - 4.0, P_[:, 1] - 1.85) + (np.arange(len(P_)) > 400) * 99)
    p = P_[k0].copy()
    v, w = 0.3, 0.0
    vis = [lambda t: (6.7, 1.55), lambda t: (9.6, 2.35)]
    B = (3.6, -0.3, 11.6, 4.2)
    VW = View(17, 100, 1206, B)
    H = 100 + VW.h + 80
    fr = []
    tr = [p.copy()]
    mind = 9

    def roll(p, v, w, n=25, dt=0.1):
        th = p[2] + w * dt * np.arange(1, n + 1)
        x = p[0] + np.cumsum(np.cos(th)) * v * dt
        y = p[1] + np.cumsum(np.sin(th)) * v * dt
        return np.stack([x, y, th], 1)

    for k in range(150):
        t = k * 0.1
        ob = [f(t) for f in vis]
        occ = stat.copy()
        for o in ob:
            occ |= np.hypot(XX - o[0], YY - o[1]) < 0.24
        cc, d = costs(occ, cell, RAD, 1.0, 3.0)
        best = None
        C_ = []
        for vv in np.linspace(max(0.0, v - 0.15), min(0.6, v + 0.10), 5):
            for ww in np.linspace(max(-1.2, w - 0.45), min(1.2, w + 0.45), 13):
                q = roll(p, vv, ww)
                i = ((q[:, 0] - G.b[0]) / cell).astype(int)
                j = ((q[:, 1] - G.b[1]) / cell).astype(int)
                dm = d[j, i].min()
                cm = cc[j, i]
                hit = dm < RAD + 0.05
                e = q[-1]
                kn = np.argmin(np.hypot(P_[:, 0] - e[0], P_[:, 1] - e[1]))
                off = np.hypot(P_[kn, 0] - e[0], P_[kn, 1] - e[1])
                prog = s[kn]
                he = abs(wrap(P_[kn, 2] - e[2]))
                J = 9e9 if hit else -2.2 * prog + 0.9 * off + 0.25 * he + 0.22 * cm.sum()
                C_.append((J, vv, ww, q, hit))
        C_.sort(key=lambda u: u[0])
        J, v, w, q, hit = C_[0]
        if hit:
            v, w = 0, 0.5
        n = roll(p, v, w, 1)[0]
        p = n
        tr.append(p.copy())
        mind = min(mind, min(np.hypot(p[0] - o[0], p[1] - o[1]) - 0.24 - RAD for o in ob))
        if k % 2 == 0:
            c = Cv(1240, H)
            c.text(24, 46, '65 possible motions, ten times per second', 36, INK, True)
            c.text(24, 84, 'each one is calculated 2.5 seconds ahead', 31, GRY)
            a = c.arr()
            i0, i1, j0, j1 = crop(G, B)
            im = heat(np.where(occ, 0, cc))[::-1].copy()
            im[stat[::-1]] = (23, 33, 43)
            im = im[j0:j1, i0:i1]
            a[100 : 100 + VW.h, 17 : 17 + 1206] = cv2.resize(im, (1206, VW.h), interpolation=cv2.INTER_AREA)
            c = from_arr(a)
            c.line([VW(u) for u in P_[k0 : k0 + 190]], SENSE, 4, 0.9, dash=[4, 12])
            for o in ob:
                x, y = VW(o)
                c.circ(x, y, 0.24 * VW.k, fill=THINK)
            C2 = sorted(C_, key=lambda u: -u[0])
            for u in C2:
                c.line([VW(p)] + [VW(z) for z in u[3]], (0.78, 0.16, 0.12) if u[4] else GRY, 2.5, 0.75 if u[4] else 0.55)
            c.line([VW(p)] + [VW(z) for z in q], GRN, 8)
            c.line([VW(z) for z in tr], INK, 4, 0.8)
            bot(c, VW, p, RAD)
            yb = H - 24
            x0 = 24
            for t_, co in (('too close: rejected', (0.78, 0.16, 0.12)), ('possible', GRY), ('chosen', GRN), ('planned path', SENSE)):
                c.line([(x0, yb - 9), (x0 + 44, yb - 9)], co, 7 if t_ == 'chosen' else 4, dash=[4, 12] if 'path' in t_ else None)
                x0 += 58
                x0 += c.text(x0, yb, t_, 31, INK) + 36
            fr.append(c.arr())
        if p[0] > 11.3:
            break
    print('motions: smallest gap between robot and visitor %.0f cm, %.1f s, %d pictures' % (mind * 100, k * 0.1, len(fr)))
    q = int(len(fr) * 0.42)
    write_gif(fr[q:] + fr[:q], GIF + 'C4_part1_topic4_motions.gif', 12, 180, dither='none')

# FIGURE C4_part1_topic4_doors.png
#        C4.4, "Three descriptions of the same robot" | the same rooms, the same planner, three costmaps | also in the book
#        only this one: python3 C4/C4_part1_animations_costmap_and_local_planner.py doors
if do('doors'):
    seg = (
        rect(0, 0, 6, 4.2) + rect(2.6, 0, 3.0, 1.7) + rect(2.6, 2.5, 3.0, 4.2)
        + rbox(4.6, 1.2, 0.5, 0.5, 0.5) + rbox(1.2, 3.1, 0.5, 0.5, 0.2) + rbox(4.9, 3.2, 0.4, 0.4, 0.1)
    )
    cell = 0.05
    nx, ny = 120, 84
    X_, Y_ = np.meshgrid((np.arange(nx) + 0.5) * cell, (np.arange(ny) + 0.5) * cell)
    occ = np.zeros((ny, nx), bool)
    for p, q in seg:
        for u in np.linspace(0, 1, 400):
            x, y = p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u
            occ[min(ny - 1, int(y / cell + 1e-9)), min(nx - 1, int(x / cell + 1e-9))] = True
    occ |= (np.abs(X_ - 2.8) < 0.2) & ((Y_ < 1.7) | (Y_ > 2.5))
    door = (~occ[:, 56]).sum() * cell
    A, B = (8, 8), (110, 60)
    c = canvas(1240, 520, [(0, 406, 'Entered too small', 'radius 0.05 m'), (416, 406, 'Entered right', 'radius 0.22 m, soft distance'), (832, 406, 'Entered too large', 'radius 0.45 m')])
    a = c.arr()
    res = []
    for i, (rd, inf, k) in enumerate(((0.05, 0.05, 5.0), (RAD, 0.7, 3.0), (0.45, 0.7, 3.0))):
        v, d = costs(occ, cell, rd, inf, k)
        p = plan(v, A, B)
        im = heat(v)
        im[occ] = (23, 33, 43)
        a[104 : 104 + 267, 12 + 416 * i : 12 + 416 * i + 382] = cv2.resize(im[::-1], (382, 267), interpolation=cv2.INTER_NEAREST)
        res.append((p, d))
    c = from_arr(a)
    q = 382 / nx
    for i, (p, d) in enumerate(res):
        f_ = lambda s: (12 + 416 * i + (s[0] + 0.5) * q, 104 + 267 - (s[1] + 0.5) * q)
        if p:
            c.line([f_(s) for s in p], SENSE, 6)
            m = min(d[y, x] for x, y in p)
            k = min(range(len(p)), key=lambda j: d[p[j][1], p[j][0]])
            L = sum(math.hypot(s[0] - t[0], s[1] - t[1]) for s, t in zip(p[:-1], p[1:])) * cell
            print(f'doors: door {door:.2f} m, path {i}: smallest distance {m:.2f} m at {p[k]}, length {L:.2f} m')
            x, y = f_(p[k])
            c.circ(x, y, RAD / cell * q, stroke=RD if m < RAD else INK, w=4)
            c.text(24 + 416 * i, 424, f'distance to the wall: {m * 100:.0f} cm', 32, INK)
            c.text(24 + 416 * i, 476, 'the body hits the wall' if m < RAD else 'the body fits', 36, RD if m < RAD else GRN, True)
        else:
            print('doors: path', i, 'none')
            c.text(24 + 416 * i, 424, 'the door counts as closed', 32, INK)
            c.text(24 + 416 * i, 476, 'no path found', 36, RD, True)
        c.circ(*f_(A), 12, fill=INK)
        c.circ(*f_(B), 12, fill=ACT)
    save('C4_part1_topic4_doors.png', c)

# FIGURE C4_part1_topic4_foot.png
#        C4.4, "A long robot in a narrow door"
#        only this one: python3 C4/C4_part1_animations_costmap_and_local_planner.py foot
if do('foot'):
    c = canvas(1240, 560, [(0, 612, 'Described by a circle', 'radius 0.54 m: does not fit'), (628, 612, 'Described by its outline', '0.90 × 0.60 m: fits')])
    k = 190
    for i in (0, 1):
        ox, dw = 306 + 628 * i, 0.80 * k
        c.rrect(ox - 280, 300, 280 - dw / 2, 50, 2, fill=INK)
        c.rrect(ox + dw / 2, 300, 280 - dw / 2, 50, 2, fill=INK)
        c.arrow(ox - dw / 2, 505, ox + dw / 2, 505, GRY, 3)
        c.arrow(ox + dw / 2, 505, ox - dw / 2, 505, GRY, 3)
        c.text(ox + dw / 2 + 14, 516, 'door 0.80 m', 32, GRY)
        if i == 0:
            c.circ(ox, 325, 0.5408 * k, fill=ACT, a=0.25)
            c.circ(ox, 325, 0.5408 * k, stroke=ACT, w=5)
        c.rrect(ox - 0.30 * k, 325 - 0.45 * k, 0.60 * k, 0.90 * k, 14, fill=(0.20, 0.27, 0.33), a=0.95)
        c.circ(ox, 325 - 0.30 * k, 14, fill=ACT)
        [c.rrect(ox + sx * 0.30 * k - (0 if sx < 0 else 16), 325 + 0.02 * k, 16, 58, 5, fill=(0.05, 0.08, 0.1)) for sx in (-1, 1)]
        if i:
            c.line([(ox + a * 0.30 * k, 325 + b * 0.45 * k) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], GRN, 6, close=True)
    save('C4_part1_topic4_foot.png', c)
