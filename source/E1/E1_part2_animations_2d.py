import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

exec(open((ROOT + '/E1/E1_part1_animations_2d.py')).read().split('# ------------------------------------------------------------ film or flock')[0])
sys.path.insert(0, (ROOT + '/webots_exercises/E1_2_small_warehouse/controllers/fleet'))
import tools as T
from scipy.optimize import linear_sum_assignment as lsa

J2 = json.load(open('E1/E1_part2_numbers.json'))
BOX = (0.93, 0.58, 0.24)


def crate(c, x, y, r, al=1, col=BOX):
    c.rrect(x - r, y - r, 2 * r, 2 * r, 3, fill=col, a=al)
    c.rrect(x - r * 0.2, y - r, r * 0.4, 2 * r, 0, fill=(0.99, 0.88, 0.66), a=al)


def rob(c, x, y, th, r=17, col=INK, al=1):
    c.bot(x, y, th, r, body=col, a=al)


# ------------------------------------------------------------ greedy against best

# FIGURE E1_part2_slide07_topic3_match.gif
#        E1, part 2, "The bill comes at the end" | topic E1.3 Who does what?
#        only this one: python3 E1/E1_part2_animations_2d.py match
if do('match'):
    g = np.random.default_rng(7)
    n = 11
    H = 700
    n = 9
    bst = 0
    for _ in range(60000):
        a_, b_ = g.random((n, 2)) * [510, 420] + [45, 125], g.random((n, 2)) * [510, 420] + [45, 125]
        q = np.vstack([a_, b_])
        if (np.linalg.norm(q[:, None] - q[None], axis=2) + np.eye(2 * n) * 999).min() < 50:
            continue
        D_ = np.linalg.norm(a_[:, None] - b_[None], axis=2) / 20
        C = D_.copy()
        o_ = []
        for _ in range(n):
            i, j = np.unravel_index(C.argmin(), C.shape)
            o_.append((int(i), int(j)))
            C[i] = 1e9
            C[:, j] = 1e9
        r_, c_c = lsa(D_)
        G_ = sum(D_[i, j] for i, j in o_)
        B_ = D_[r_, c_c].sum()
        if G_ / B_ > bst:
            bst = G_ / B_
            a, b, D, o, r, cc, G, B = a_, b_, D_, o_, r_, c_c, G_, B_
        if bst > 1.45:
            break
    print('match greedy', G, 'best', B, 'longest', max(D[i, j] for i, j in o), D[r, cc].max())
    best = sorted([(int(i), int(j)) for i, j in zip(r, cc)], key=lambda z: D[z])
    fr = []
    s = 0
    for k in range(n * 4 + 1):
        c = Cv(W, H)
        for q, (t1, lst, col) in enumerate((('Nearest pair first', o, ACT), ('Smallest total', best, SENSE))):
            x0 = 640 * q
            panel(c, x0, 600, H, t1)
            f = k / 4
            tot = 0
            for m, (i, j) in enumerate(lst):
                u = min(max(f - m, 0), 1)
                if u <= 0:
                    continue
                p, z = a[i], b[j]
                long = D[i, j] > 18
                c.line([(x0 + p[0], p[1]), (x0 + p[0] + (z[0] - p[0]) * u, p[1] + (z[1] - p[1]) * u)], col, 8 if long else 5, 0.9)
                tot += D[i, j] * u
            for p in b:
                crate(c, x0 + p[0], p[1], 17)
            for p in a:
                c.circ(x0 + p[0], p[1], 18, fill=INK)
                c.circ(x0 + p[0], p[1], 7, fill=(0.45, 0.86, 0.84))
            c.text(x0 + 26, H - 32, f'{tot:.0f} m driven together', 35, col, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E1_part2_slide07_topic3_match.gif', 9, 96, dither='none', hold_last=22)
# ------------------------------------------------------------ an auction, box by box

# FIGURE E1_part2_slide08_topic3_auction.gif
#        E1, part 2, "Or let them bid" | topic E1.3 Who does what?
#        only this one: python3 E1/E1_part2_animations_2d.py auction
if do('auction'):
    H = 760
    R = [(180, 250), (520, 610), (900, 300)]
    B = [(380, 210), (300, 430), (720, 560), (1080, 520), (700, 190), (1090, 200)]
    at = [list(p) for p in R]
    load = [0.0] * 3
    won = [[] for _ in R]
    fr = []
    sc = 50
    names = 'ABC'
    cols = [SENSE, ACT, THINK]
    total = 0
    log = []

    def base(c, k, cur, bids, win, u):
        panel(c, 0, W, H, 'Who takes box %d?' % (cur + 1) if cur is not None else 'Every box has a robot')
        for r in range(3):
            pts = [R[r]] + [B[j] for j in won[r]]
            c.line(pts, cols[r], 6, 0.75) if len(pts) > 1 else None
            c.circ(*R[r], 27, fill=cols[r])
            c.text(R[r][0], R[r][1] + 11, names[r], 32, WHITE, True, 'c')
        for j, b in enumerate(B):
            crate(c, *b, 24, 1 if j <= (cur if cur is not None else 9) else 0.35)
            c.text(b[0], b[1] + 76, str(j + 1), 28, INK if j <= (cur if cur is not None else 9) else GRY, True, 'c')
        if cur is not None:
            c.circ(*B[cur], 42 + 6 * s_(k * 0.9), stroke=AMB, w=7)
            for r in range(3):
                e = at[r]
                x = e[0] + (B[cur][0] - e[0]) * u
                y = e[1] + (B[cur][1] - e[1]) * u
                c.line([tuple(e), (x, y)], cols[r], 4 if win != r else 8, 0.9 if win in (None, r) else 0.18, dash=[10, 9] if win != r else None)
        c.c.set_dash([])
        for r in range(3):
            x = 640 + r * 196
            hl = win == r
            c.rrect(x, 16, 182, 66, 12, fill=cols[r] if hl else WHITE, stroke=cols[r], lw=4)
            t = f'{names[r]}:  {bids[r]:.0f} s' if bids else f'{names[r]}:  {load[r]:.0f} s'
            c.text(x + 91, 60, t, 34, WHITE if hl else cols[r], True, 'c')

    for j, b in enumerate(B):
        bids = [load[r] + math.dist(at[r], b) / sc for r in range(3)]
        w = int(np.argmin(bids))
        log.append((j + 1, [round(x, 1) for x in bids], names[w]))
        for k in range(4):
            c = Cv(W, H)
            base(c, k, j, None, None, 0)
            fr.append(c.arr())
        for k in range(8):
            c = Cv(W, H)
            base(c, k, j, bids, None, ease((k + 1) / 8))
            fr.append(c.arr())
        for k in range(7):
            c = Cv(W, H)
            base(c, k, j, bids, w, 1)
            fr.append(c.arr())
        load[w] = bids[w]
        won[w].append(j)
        at[w] = list(b)
    c = Cv(W, H)
    base(c, 0, None, None, None, 0)
    c.text(26, H - 22, f'last robot finished after {max(load):.0f} s', 33, INK, True)
    print(log, [round(x, 1) for x in load])
    fr = [c.arr()] * 18 + fr
    write_gif(fr, GIF + 'E1_part2_slide08_topic3_auction.gif', 11, 96, dither='none')
# ------------------------------------------------------------ smallest sum or earliest end

# FIGURE E1_part2_slide11_topic3_routes.gif
#        E1, part 2, "A small total, or an early finish?" | topic E1.3 Who does what?
#        only this one: python3 E1/E1_part2_animations_2d.py routes
if do('routes'):
    H = 690
    z = J2['routes']
    fr = []
    F = 60
    cols = [SENSE, ACT, THINK]
    f = lambda q, x0: (x0 + 22 + q[0] * 9.1, 120 + (33 - q[1]) * 13.6)
    for k in range(F + 1):
        c = Cv(W, H)
        for q, (t1, rt, L) in enumerate((('Smallest total', z['A'], z['La']), ('Earliest finish', z['B'], z['Lb']))):
            x0 = 640 * q
            panel(c, x0, 600, H, t1)
            go = k / F * 66
            for r in range(3):
                pts = [z['S'][r]] + [z['P'][i] for i in rt[r]]
                P = [f(p, x0) for p in pts]
                c.line(P, cols[r], 4, 0.35, dash=[8, 9]) if len(P) > 1 else None
                rem = go
                path = [P[0]]
                pos = P[0]
                for a, b, pa, pb in zip(pts, pts[1:], P, P[1:]):
                    d = math.dist(a, b)
                    u = min(1, rem / d)
                    pos = (pa[0] + (pb[0] - pa[0]) * u, pa[1] + (pb[1] - pa[1]) * u)
                    path.append(pos)
                    rem -= d
                    if rem <= 0:
                        break
                c.line(path, cols[r], 7) if len(path) > 1 else None
                rt[r] = rt[r]
                c._pos = getattr(c, '_pos', []) + [(pos, cols[r])]
            for i, p in enumerate(z['P']):
                crate(c, *f(p, x0), 16)
            for pos, col in c._pos:
                c.circ(*pos, 17, fill=col)
                c.circ(*pos, 6, fill=WHITE)
            c._pos = []
            m = max(L)
            c.text(x0 + 26, H - 62, f'together {sum(L):.0f} m', 32, INK, True)
            c.text(x0 + 26, H - 24, f'finished after {m:.0f} s' if go >= m else f'{go:.0f} s', 32, GRN if go >= m else GRY, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E1_part2_slide11_topic3_routes.gif', 11, 96, dither='none', hold_last=16)
# ------------------------------------------------------------ three ways to be in the way

# FIGURE E1_part2_slide14_topic4_conf.gif
#        E1, part 2, "Three ways to be in the way" | topic E1.4 Passing each other
#        only this one: python3 E1/E1_part2_animations_2d.py conf
if do('conf'):
    H = 470
    cw = 94
    fr = []
    F = 30
    for k in range(F + 10):
        u = ease(k / F)
        c = Cv(W, H)
        for q, (t1, g_) in enumerate((('One cell, two robots', 0), ('Changing places', 1), ('Waiting in a ring', 2))):
            x0 = q * 420
            panel(c, x0, 400, H, t1, sz=32)
            gx, gy = x0 + 200 - 1.5 * cw, 112
            for i in (0, 0.5, 1, 1.5, 2):
                for j in range(3):
                    on = (i, j) in (
                        [(0, 1), (1, 1), (1, 2), (2, 1), (1, 0)] if g_ == 0 else [(0.5, 1), (1.5, 1)] if g_ == 1 else [(0, 0), (1, 0), (0, 1), (1, 1)]
                    )
                    if g_ == 2:
                        X, Y = gx + i * cw * 1.25 + 25, gy + j * cw * 1.25 + 25
                    else:
                        X, Y = gx + i * cw, gy + j * cw
                    if on:
                        sz = cw * 1.25 if g_ == 2 else cw
                        c.rrect(X + 3, Y + 3, sz - 6, sz - 6, 8, fill=WHITE, stroke=LINE, lw=3)
            ce = lambda i, j, s=cw, o=0: (gx + o + (i + 0.5) * s, gy + o + (j + 0.5) * s)
            mv = [
                [((0, 1), (1, 1)), ((1, 2), (1, 1))],
                [((0.5, 1), (1.5, 1)), ((1.5, 1), (0.5, 1))],
                [((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0))],
            ][q]
            lim = [0.62, 0.2, 0.13 + 0.05 * s_(k * 1.1)][q]
            hit = q < 2 and u * 1.0 >= lim
            for n, (a, b) in enumerate(mv):
                s = cw * 1.25 if q == 2 else cw
                o = 25 if q == 2 else 0
                A, B_ = ce(*a, s, o), ce(*b, s, o)
                v = min(u, lim) if q < 2 else lim
                p = (A[0] + (B_[0] - A[0]) * v, A[1] + (B_[1] - A[1]) * v)
                th = math.atan2(B_[1] - A[1], B_[0] - A[0])
                if q == 2:
                    c.arrow(p[0] + 32 * c_(th), p[1] + 32 * s_(th), p[0] + 62 * c_(th), p[1] + 62 * s_(th), ACT, 6, 16)
                rob(c, *p, th, 30, [INK, THINK, SENSE, (0.45, 0.30, 0.15)][n])
            if hit:
                o = ce(1, 1)
                [c.line([(o[0] + 58 * c_(a), o[1] + 58 * s_(a)), (o[0] + 80 * c_(a), o[1] + 80 * s_(a))], ACT, 7) for a in np.arange(pi / 8, 2 * pi, pi / 4)]
            c.text(x0 + 200, H - 24, ['conflict in a cell', 'conflict on an edge', 'deadlock'][q], 30, ACT if (hit or q == 2) else GRY, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E1_part2_slide14_topic4_conf.gif', 10, 64, dither='none', hold_last=14)
# ------------------------------------------------------------ the third dimension is time

# FIGURE E1_part2_slide16_topic4_space.gif
#        E1, part 2, "Reserve cells like seats in a cinema" | topic E1.4 Passing each other
#        only this one: python3 E1/E1_part2_animations_2d.py space
if do('space'):
    H = 860
    tb = T
    tb.NET.clear()
    tb.FAR.clear()
    free = [(x, y) for x in range(9) for y in range(7) if not ((x in (2, 3, 5, 6)) and (y in (1, 2, 4, 5)))]
    for q in free:
        tb.NET[q] = [z for z in ((q[0] + 1, q[1]), (q[0] - 1, q[1]), (q[0], q[1] + 1), (q[0], q[1] - 1)) if z in free]
    tb.ROAD = set(free)
    bk = tb.Booking()
    from types import SimpleNamespace as NS

    jobs = [((0, 3), (8, 3), SENSE), ((8, 3), (0, 2), ACT), ((4, 0), (4, 6), THINK), ((7, 6), (1, 0), AMB)]
    P = []
    for i, (a, b, col) in enumerate(jobs):
        p = bk.search(a, 0, b, 1, True)
        bk.book(NS(number=i, booked=[]), 0, p)
        P.append(p)
        print(i, len(p) - 1, 'shortest', abs(a[0] - b[0]) + abs(a[1] - b[1]), p)
    M = max(len(p) for p in P)
    fr = []
    N = 100
    for k in range(N):
        az = 0.62 + 0.42 * s_(2 * pi * k / N)
        t = (k / N * 2 % 1) * (M + 1.5)
        t = min(t, M - 1)
        c = Cv(W, H)
        panel(c, 0, W, H, 'The floor is flat. The height is time.')

        def pr(x, y, z):
            X, Y = rot((x - 4.5, y - 3.5), az)
            return (560 + X * 92, 700 - Y * 31 - z * 37)

        for q in free:
            poly(c, [pr(q[0], q[1], 0), pr(q[0] + 0.96, q[1], 0), pr(q[0] + 0.96, q[1] + 0.96, 0), pr(q[0], q[1] + 0.96, 0)], WHITE)
        for bx in ((2, 1), (5, 1), (2, 4), (5, 4)):
            poly(c, [pr(bx[0], bx[1], 0), pr(bx[0] + 2, bx[1], 0), pr(bx[0] + 2, bx[1] + 2, 0), pr(bx[0], bx[1] + 2, 0)], (0.62, 0.68, 0.73))
        for p, (a, b, col) in zip(P, jobs):
            pts = [pr(q[0] + 0.5, q[1] + 0.5, z) for z, q in enumerate(p)] + [pr(p[-1][0] + 0.5, p[-1][1] + 0.5, M - 1)]
            c.line([pr(q[0] + 0.5, q[1] + 0.5, 0) for q in p], col, 4, 0.35)
            c.line(pts, col, 7, 0.35)
            m = int(t)
            cur = [pr(q[0] + 0.5, q[1] + 0.5, z) for z, q in enumerate(p[: m + 1])]
            q0 = p[min(m, len(p) - 1)]
            q1 = p[min(m + 1, len(p) - 1)]
            u = t - m
            pos = (q0[0] + (q1[0] - q0[0]) * u + 0.5, q0[1] + (q1[1] - q0[1]) * u + 0.5)
            cur += ([pr(p[-1][0] + 0.5, p[-1][1] + 0.5, z) for z in range(len(p), m + 1)]) + [pr(*pos, t)]
            c.line(cur, col, 9)
            e = pr(*pos, t)
            f = pr(*pos, 0)
            c.line([e, f], col, 2.5, 0.5, dash=[5, 8])
            c.circ(*f, 12, fill=col)
            c.circ(*e, 13, fill=col)
            c.circ(*e, 5, fill=WHITE)
        c.arrow(1150, 700, 1150, 700 - 37 * (M - 1), GRY, 5, 20)
        c.text(1128, 700 - 37 * (M - 1) + 6, 'time', 32, GRY, True, 'r')
        c.text(W - 26, 48, f'step {t:.0f}', 34, INK, True, 'r')
        fr.append(c.arr())
    k0 = 46
    fr = fr[k0:] + fr[:k0]
    write_gif(fr, GIF + 'E1_part2_slide16_topic4_space.gif', 11, 128, dither='none')
