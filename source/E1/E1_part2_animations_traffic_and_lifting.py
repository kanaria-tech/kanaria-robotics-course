import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

exec(open((ROOT + '/E1/E1_part2_animations_2d.py')).read().split('# ------------------------------------------------------------ greedy against best')[0])
near = lambda r, b: T.steps(r.free_at, b.shelf)


# ------------------------------------------------------------ three halls, sixteen robots (the program of the exercise)
def hall(n, *a, steps_=400, seed=4):
    f = T.Fleet(n, 'nearest', *a, seed)
    out = []
    for _ in range(steps_):
        if f.stuck is None:
            f.give_jobs(near)
            f.move()
        out.append(
            (
                [r.cell for r in f.robots],
                [r.loaded for r in f.robots],
                [b.shelf for b in f.list] + [r.box.shelf for r in f.robots if r.box and not r.loaded],
                len(f.done),
                f.stuck,
            )
        )
    return out


def drawhall(c, x0, y0, s, cells, prev, u, loaded, boxes, stuck, r=0.40):
    c.rrect(x0 - s * 0.62, y0 - s * 0.62, 14.24 * s, 13.24 * s, 6, fill=(0.72, 0.77, 0.81))
    f = lambda q: (x0 + q[0] * s, y0 + (12 - q[1]) * s)
    for q in T.ROAD:
        X, Y = f(q)
        c.rrect(X - s * 0.51, Y - s * 0.51, s * 1.02, s * 1.02, 0, fill=(0.90, 0.93, 0.94))
    for q in T.STATIONS:
        X, Y = f(q)
        c.rrect(X - s * 0.46, Y - s * 0.46, s * 0.92, s * 0.92, 2, fill=AMB)
    for xs in ((2, 3), (5, 6), (8, 9), (11, 12)):
        for ys in ((2, 5), (7, 10)):
            X, Y = f((xs[0], ys[1]))
            c.rrect(X - s * 0.44, Y - s * 0.44, 1.88 * s, 3.88 * s, 3, fill=(0.48, 0.62, 0.80))
    for q in boxes:
        X, Y = f(q)
        c.rrect(X - s * 0.27, Y - s * 0.27, s * 0.54, s * 0.54, 2, fill=BOX)
    for i, (a, b) in enumerate(zip(prev, cells)):
        X, Y = f((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
        c.circ(X, Y, s * r, fill=ACT if stuck else INK)
        if loaded[i]:
            c.rrect(X - s * 0.24, Y - s * 0.24, s * 0.48, s * 0.48, 2, fill=BOX)
        else:
            c.circ(X, Y, s * 0.16, fill=(0.45, 0.86, 0.84))


# FIGURE E1_part2_slide20_topic4_jam.gif
#        E1, part 2, "Three halls, sixteen robots, the same orders" | topic E1.4 Passing each other
#        only this one: python3 E1/E1_part2_animations_traffic_and_lifting.py jam
if do('jam'):
    H = 600
    V = [
        ('Two-way traffic', 'all take the shortest way', ('blind', False)),
        ('One-way streets', 'fixed rules, nobody plans', ('blind', True)),
        ('Booked cells', 'every step is reserved', ('booked', False)),
    ]
    R = [hall(16, *v[2]) for v in V]
    print([(r[-1][3], r[-1][4]) for r in R])
    fr = []
    ks = list(range(0, 60)) + list(range(60, 170, 2)) + list(range(170, 398, 6))
    for k in ks:
        c = Cv(W, H)
        for q, (t1, t2, _) in enumerate(V):
            x0 = q * 420
            panel(c, x0, 400, H, t1, t2, sz=33)
            now, pr_ = R[q][k], R[q][max(0, k - 1)]
            sk = now[4] is not None and k >= now[4]
            drawhall(c, x0 + 34, 128, 25.4, now[0], pr_[0], 1, now[1], now[2], sk)
            c.text(x0 + 24, H - 92 + 18, f'{now[3]} boxes', 38, INK, True)
            c.text(x0 + 24, H - 28, f'stands still since step {now[4]}' if sk else f'step {k}', 30, ACT if sk else GRY, sk)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E1_part2_slide20_topic4_jam.gif', 12, 96, dither='none', hold_last=16)
# ------------------------------------------------------------ who goes first?

# FIGURE E1_part2_slide18_topic4_prio.gif
#        E1, part 2, "Who may plan first?" | topic E1.4 Passing each other
#        only this one: python3 E1/E1_part2_animations_traffic_and_lifting.py prio
if do('prio'):
    H = 560
    cw = 132
    fr = []
    F = 5
    rows = [
        ('First A, then B: B finds no way', [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0)], None),
        ('First B, then A: A waits in the niche', None, [(6, 0), (5, 0), (4, 0), (3, 0), (2, 0), (1, 0), (0, 0)]),
    ]
    pa2 = [(0, 0), (1, 0), (1, 1), (1, 1), (1, 1), (1, 1), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0)]
    XY = lambda q, y: (220 + q[0] * cw, y + q[1] * 88)
    m = 12
    # corridor of seven cells, niche below cell 1 (only A can reach it in time)
    for k in range(m):
        for v in range(F):
            u = ease((v + 1) / F)
            c = Cv(W, H)
            for q in (0, 1):
                y0 = q * 285
                panel(c, 0, W, 272, rows[q][0], y=y0, sz=33)
                y = y0 + 122
                c.rrect(220 - 60, y - 44, 6 * cw + 120, 88, 10, fill=WHITE, stroke=LINE, lw=3)
                c.rrect(220 + cw - 60, y + 30, 120, 100, 10, fill=WHITE, stroke=LINE, lw=3)
                c.c.rectangle(220 + cw - 57, y + 20, 114, 26)
                c.col(WHITE)
                c.c.fill()
                [c.line([(220 + (i + 0.5) * cw, y - 38), (220 + (i + 0.5) * cw, y + 38)], LINE, 2) for i in range(6)]
                if q == 0:
                    A = rows[0][1]
                    a, b = A[min(k, 6)], A[min(k + 1, 6)]
                    pa = (a[0] + (b[0] - a[0]) * u, 0)
                    pb = (6, 0)
                else:
                    a, b = pa2[min(k, 11)], pa2[min(k + 1, 11)]
                    pa = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
                    B = rows[1][2]
                    a, b = B[min(k, 6)], B[min(k + 1, 6)]
                    pb = (a[0] + (b[0] - a[0]) * u, 0)
                if q == 0 and pa[0] > 5:
                    pa = (5.0, 0)
                for z, g_, col in (('A', 6, SENSE), ('B', 0, ACT)):
                    c.circ(*XY((g_, 0), y), 36, stroke=col, w=5, a=0.7)
                hit = q == 0 and k >= 5
                for z, p, col in (('A', pa, SENSE), ('B', pb, ACT)):
                    X, Y = XY(p, y)
                    c.circ(X, Y, 28, fill=col)
                    c.text(X, Y + 11, z, 32, WHITE, True, 'c')
                fin = q == 1 and k >= 10
                c.text(
                    W - 26,
                    y0 + 46,
                    'no plan possible' if hit else 'both arrive after 11 steps' if fin else f'step {k+1}',
                    31,
                    ACT if hit else GRN if fin else GRY,
                    hit or fin,
                    'r',
                )
            fr.append(c.arr())
    write_gif(fr, GIF + 'E1_part2_slide18_topic4_prio.gif', 9, 96, dither='none', hold_last=14)
# ------------------------------------------------------------ one robot is late: a plan with times against a plan with an order

# FIGURE E1_part2_slide22_topic4_late.gif
#        E1, part 2, "The plan is perfect, the floor is not" | topic E1.4 Passing each other
#        only this one: python3 E1/E1_part2_animations_traffic_and_lifting.py late
if do('late'):
    H = 640
    cw = 94
    fr = []
    N = 26
    F = 5
    A = [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2)]
    B = [(3, 0), (3, 0), (3, 0), (3, 0), (3, 1), (3, 2), (3, 3), (3, 4)]  # A passes the crossing at step 3, B at step 5

    def sim(order):
        ia = 0
        ib = 0
        o = []
        crash = None
        ap = [A[0]]
        bp = [B[0]]
        for k in range(N):
            hold = 2 <= k < 4  # A stands still for two steps, somebody walks in front of it
            na = A[min(ia + (0 if hold or crash else 1), 5)]
            nb = B[min(ib + (0 if crash else 1), 7)]
            if not crash:
                go_b = True
                if order and nb == (3, 2) and not (ia >= 4):
                    go_b = False
                ia2 = min(ia + (0 if hold else 1), 5)
                ib2 = ib if not go_b else min(ib + 1, 7)
                if A[ia2] == B[ib2]:
                    crash = k + 1
                ia, ib = ia2, ib2
            ap.append(A[ia])
            bp.append(B[ib])
            o.append((hold, crash, order and nb == (3, 2) and B[ib] != (3, 2) and ia < 4))
        return ap, bp, o

    R = [sim(False), sim(True)]
    print([r[2][-1][1] for r in R])
    N = 15
    for k in range(N):
        for v in range(F):
            u = ease((v + 1) / F)
            c = Cv(W, H)
            for q, (t1, t2) in enumerate((('The plan says when', 'B crosses at step 5'), ('The plan says in which order', 'B crosses after A'))):
                x0 = 640 * q
                panel(c, x0, 600, H, t1, t2)
                gx, gy = x0 + 70, 130
                ap, bp, o = R[q]
                for i in range(6):
                    c.rrect(gx + i * cw - 40, gy + 2 * 84 - 38, 88, 78, 8, fill=WHITE, stroke=LINE, lw=3)
                for j in range(5):
                    c.rrect(gx + 3 * cw - 40, gy + j * 84 - 38, 88, 78, 8, fill=WHITE, stroke=LINE, lw=3)
                P = lambda a, b, s=1: (gx + 4 + (a[0] + (b[0] - a[0]) * u) * cw, gy + (a[1] + (b[1] - a[1]) * u) * 84)
                a = P(ap[k], ap[k + 1])
                b = P(bp[k], bp[k + 1])
                hold, cr, w = o[k]
                crashed = cr is not None and k + 1 >= cr
                if crashed:
                    a, b = (a[0] - 22, a[1] + 4), (b[0] + 6, b[1] - 24)
                for z, p, col in (('A', a, SENSE), ('B', b, ACT)):
                    c.circ(*p, 29, fill=col)
                    c.text(p[0], p[1] + 11, z, 32, WHITE, True, 'c')
                if hold:
                    X = a[0] + 66
                    c.circ(X, a[1] - 4, 16, fill=AMB)
                    c.circ(X, a[1] - 4, 9, fill=INK)
                if crashed:
                    o_ = (gx + 4 + 3 * cw, gy + 168)
                    [c.line([(o_[0] + 50 * c_(t), o_[1] + 50 * s_(t)), (o_[0] + 76 * c_(t), o_[1] + 76 * s_(t))], ACT, 7) for t in np.arange(0, 2 * pi, pi / 4)]
                fin = ap[k + 1] == A[-1] and bp[k + 1] == B[-1]
                c.text(
                    x0 + 26,
                    H - 28,
                    (
                        'collision'
                        if crashed
                        else (
                            'A is late. B does not know it'
                            if hold and q == 0
                            else 'A is late. B waits' if w and q else 'both arrived' if fin else f'step {k+1}'
                        )
                    ),
                    33,
                    ACT if crashed else GRN if fin else INK,
                    True,
                )
            fr.append(c.arr())
    write_gif(fr, GIF + 'E1_part2_slide22_topic4_late.gif', 9, 96, dither='none', hold_last=14)
# ------------------------------------------------------------ base and horizon

# FIGURE E1_part2_slide26_topic6_base.gif
#        E1, part 2, "VDA 5050: an order is a chain of points" | topic E1.6 Fleet management
#        only this one: python3 E1/E1_part2_animations_traffic_and_lifting.py base
if do('base'):
    H = 560
    pts = [(110, 400), (300, 400), (480, 300), (660, 300), (840, 400), (1030, 400), (1140, 270)]
    fr = []
    # the first update comes in time (the robot does not brake), the second one comes late (it waits at node 5)
    rel = [3] * 16 + [5] * 38 + [7] * 30
    N = 84
    pos = 0.0
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
    cum = [0] + list(np.cumsum(seg))
    s = 0
    msgs = {16: 'order update 1: two more nodes', 54: 'order update 2: the rest'}
    log = []
    wait = 0
    for k in range(N):
        lim = cum[rel[k] - 1]
        go = min(20, max(0, lim - s))
        s += go
        log.append((s, rel[k], go < 1))
    for k, (s, r, w) in enumerate(log):
        c = Cv(W, H)
        panel(c, 0, W, H, 'What the robot may do, and what it only knows')
        at = lambda s: next(
            (a[0] + (b[0] - a[0]) * (s - q) / l, a[1] + (b[1] - a[1]) * (s - q) / l, math.atan2(b[1] - a[1], b[0] - a[0]))
            for a, b, q, l in zip(pts, pts[1:], cum, seg)
            if s <= q + l + 1e-6
        )
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            c.line([a, b], GRN if i + 1 < r else GRY, 14 if i + 1 < r else 7, 1 if i + 1 < r else 0.55, dash=None if i + 1 < r else [4, 20])
        for i, p in enumerate(pts):
            c.circ(*p, 27, fill=GRN if i < r else WHITE, stroke=None if i < r else GRY, w=5)
            c.text(p[0], p[1] + 11, str(i + 1), 31, WHITE if i < r else GRY, True, 'c')
        x, y, th = at(s)
        rob(c, x, y - 0, th, 33)
        c.circ(*pts[r - 1], 41, stroke=ACT, w=5) if r < 7 else None
        c.rrect(38, 92, 24, 24, 5, fill=GRN)
        c.text(74, 114, 'base: released', 31, GRN, True)
        c.rrect(330, 92, 24, 24, 5, fill=WHITE, stroke=GRY, lw=4)
        c.text(366, 114, 'horizon: planned, not released', 31, GRY, True)
        m = [t for q, t in msgs.items() if 0 <= k - q < 14]
        end = s >= cum[-1] - 1
        if m:
            c.rrect(38, H - 72, 600, 50, 12, fill=THINK)
            c.text(56, H - 37, m[0], 31, WHITE, True)
        else:
            c.text(38, H - 36, 'arrived' if end else 'waits at the last released node' if w else 'drives', 33, GRN if end else ACT if w else INK, True)
        fr.append(c.arr())
    k0 = 46  # the first frame, also in print: the robot waits at node 5
    fr = fr[k0:] + fr[:k0]
    write_gif(fr, GIF + 'E1_part2_slide26_topic6_base.gif', 9, 96, dither='none', hold_first=12)
# ------------------------------------------------------------ one lift, three fleets

# FIGURE E1_part2_slide30_topic6_lift.gif
#        E1, part 2, "The lift is the narrowest place" | topic E1.6 Fleet management
#        only this one: python3 E1/E1_part2_animations_traffic_and_lifting.py lift
if do('lift'):
    H = 800
    Y = [640, 470, 300, 130]
    fr = []
    g = random.Random(5)
    LX = 620
    ride = []
    Q = [[] for _ in Y]
    robots = []
    col = [SENSE, ACT, THINK]
    nm = ['deliveries', 'cleaning', 'laboratory']
    t_next = 0
    lift = dict(y=640.0, st='idle', who=None, to=None, t=0)
    done = 0
    W_ = []
    for k in range(560):
        if k >= t_next and k < 470:
            a, b = g.sample(range(4), 2)
            robots.append(dict(c=g.randrange(3), a=a, b=b, side=g.choice((-1, 1)), x=None, st='come', t0=k, u=0.0))
            t_next = k + g.randint(34, 56)
        for r in robots:
            s = r['side']
            if r['st'] == 'come':
                r['u'] += 9
                pos = sum(1 for z in Q[r['a']] if z['side'] == s)
                tx = 560 - 0 - s * 0
                r['x'] = LX + s * (560 - r['u'])
                lim = 95 + pos * 70
                if 560 - r['u'] <= lim:
                    r['x'] = LX + s * lim
                    r['st'] = 'wait'
                    Q[r['a']].append(r)
                    r['w0'] = k
            elif r['st'] == 'wait':
                pos = [z for z in Q[r['a']] if z['side'] == s].index(r)
                tgt = 95 + pos * 70
                r['x'] += max(-9, min(9, LX + s * tgt - r['x']))
            elif r['st'] == 'out':
                r['x'] += 9 * r['out']
                r['gone'] = abs(r['x'] - LX) > 600
        L = lift
        if L['st'] == 'idle':
            wa = [r for q in Q for r in q]
            if wa:
                L['who'] = min(wa, key=lambda r: r['w0'])
                L['st'] = 'call'
        elif L['st'] == 'call':
            ty = Y[L['who']['a']]
            L['y'] += max(-11, min(11, ty - L['y']))
            if abs(L['y'] - ty) < 1:
                L['st'] = 'in'
                L['t'] = 6
        elif L['st'] == 'in':
            r = L['who']
            if L['t'] > 0:
                L['t'] -= 1
            else:
                if r in Q[r['a']]:
                    Q[r['a']].remove(r)
                    r['st'] = 'lift'
                    W_.append(k - r['w0'])
                r['x'] += max(-9, min(9, LX - r['x']))
                if abs(r['x'] - LX) < 1:
                    L['st'] = 'go'
        elif L['st'] == 'go':
            ty = Y[L['who']['b']]
            L['y'] += max(-11, min(11, ty - L['y']))
            if abs(L['y'] - ty) < 1:
                L['st'] = 'out'
                L['t'] = 6
        elif L['st'] == 'out':
            L['t'] -= 1
            if L['t'] <= 0:
                r = L['who']
                r['st'] = 'out'
                r['out'] = g.choice((-1, 1))
                done += 1
                L['st'] = 'idle'
        if k % 4 == 0 and 60 <= k:
            c = Cv(W, H)
            panel(c, 0, W, H, 'Three fleets, one lift')
            for i, y in enumerate(Y):
                c.line([(30, y + 36), (LX - 52, y + 36)], (0.62, 0.68, 0.73), 8)
                c.line([(LX + 52, y + 36), (W - 30, y + 36)], (0.62, 0.68, 0.73), 8)
                c.text(34, y - 46, 'floor %d' % i, 27, GRY)
            c.rrect(LX - 50, 92, 100, 590, 6, fill=(0.80, 0.84, 0.87))
            op = L['st'] in ('in', 'out')
            c.rrect(LX - 44, L['y'] - 44, 88, 84, 6, fill=WHITE if op else AMB, stroke=AMB, lw=6)
            for r in robots:
                if r.get('gone') or r['x'] is None:
                    continue
                y = L['y'] if r['st'] == 'lift' else Y[r['b']] if r['st'] == 'out' else Y[r['a']]
                X = r['x']
                if not 20 < X < W - 20:
                    continue
                c.rrect(X - 28, y - 22, 56, 44, 10, fill=col[r['c']])
                [c.circ(X + e, y + 24, 8, fill=INK) for e in (-15, 15)]
                c.text(X, y + 10, '→' if 0 else str(r['b']), 30, WHITE, True, 'c')
            for i in range(3):
                c.rrect(690 + i * 185, H - 52, 26, 26, 6, fill=col[i])
                c.text(724 + i * 185, H - 29, nm[i], 29, INK)
            nw = sum(len(q) for q in Q)
            c.text(W - 26, 48, f'{nw} waiting' if nw != 1 else '1 waiting', 34, ACT if nw > 2 else INK, True, 'r')
            c.text(30, H - 29, 'the number is the floor where it wants to go', 27, GRY)
            fr.append((nw, c.arr()))
    print('rides', done, 'max wait', max(W_))
    k0 = max(range(len(fr) - 20), key=lambda i: fr[i][0])
    fr = [f for _, f in fr]
    fr = fr[k0:] + fr[:k0]
    write_gif(fr, GIF + 'E1_part2_slide30_topic6_lift.gif', 11, 96, dither='none')
