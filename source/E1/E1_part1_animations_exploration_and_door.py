import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

exec(open((ROOT + '/E1/E1_part1_animations_2d.py')).read().split('# ------------------------------------------------------------ film or flock')[0])
import E1_part1_exploration_simulation as ex

FREE = (0.86, 0.93, 0.93)
RC = [SENSE, ACT, THINK, AMB]


def tint(col):
    return mix((1, 1, 1), col, 0.33)


def drawmap(c, x0, y0, s, own, g, cols, al=1):
    H_, W_ = g.shape
    for y in range(H_):
        for x in range(W_):
            o = own[y, x]
            if o < 0:
                continue
            c.c.rectangle(x0 + x * s, y0 + y * s, s + 0.6, s + 0.6)
            c.col(INK if g[y, x] else tint(cols[o % 4]), al)
            c.c.fill()


# FIGURE E1_part1_topic5_explore.gif
#        E1, part 1, "Four robots explore an office" | topic E1.5 One map for all | also a picture in the book
#        only this one: python3 E1/E1_part1_animations_exploration_and_door.py explore
#        The simulation is E1_part1_exploration_offices.py, office number 0. Two robots cannot stand in the same place.
if do('explore'):
    import E1_part1_exploration_offices as off

    H = 560
    g = off.office(0)
    s = 9.15
    D = {}
    for n in (1, 4):
        D[n] = []
        print(n, 'robots:', off.explore(g, n, rec=D[n]))
    T = {n: len(D[n]) - 1 for n in D}
    fr = []
    for k in [*range(0, T[1], 4), T[1]]:
        c = Cv(W, H)
        for q, n in enumerate((1, 4)):
            x0 = 640 * q
            panel(c, x0, 600, H, 'One robot' if n == 1 else 'Four robots, one common map', sz=33)
            j = min(k, T[n])
            c.rrect(x0 + 7, 112, 586, 38 * s + 4, 2, fill=(0.78, 0.82, 0.85))
            drawmap(c, x0 + 7, 114, s, D[n][j][1], g, RC)
            for i in range(n):
                pts = [(x0 + 7 + (z[0][i][0] + 0.5) * s, 114 + (z[0][i][1] + 0.5) * s) for z in D[n][max(0, j - 60) : j + 1]]
                c.line(pts, RC[i], 3, 0.8) if len(pts) > 1 else None
                c.circ(*pts[-1], 11, fill=WHITE, stroke=RC[i], w=5)
            c.text(x0 + 26, H - 26, f'step {j}' + ('' if j < T[n] else ':  finished'), 32, INK if j < T[n] else GRN, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E1_part1_topic5_explore.gif', 11, 128, dither='none', hold_last=20)

# FIGURE E1_part1_slide30_topic5_meet.gif
#        E1, part 1, slide 30 "Where is your zero?" | topic E1.5 One map for all
#        only this one: python3 E1/E1_part1_animations_exploration_and_door.py meet
if do('meet'):
    # two robots started at different doors; each one calls its own start "zero". Real pieces from the exploration program
    g = ex.plan()
    t, P1, h1 = ex.run([(3, 18)], Tm=95, stop=2)
    t, P2, h2 = ex.run([(60, 18)], Tm=120, stop=2)
    A = h1[-1]
    B = h2[-1]
    H = 720
    s = 12.0
    fr = []
    ov = ((A >= 0) & (B >= 0)).sum()
    print('cells', (A >= 0).sum(), (B >= 0).sum(), 'common', ov)

    def layer(own, col, p, free):
        c = C.ImageSurface(C.FORMAT_ARGB32, int(64 * s), int(38 * s))
        k = Cv.__new__(Cv)
        k.s = c
        k.c = C.Context(c)
        k.w, k.h = int(64 * s), int(38 * s)
        k.c.set_line_cap(C.LINE_CAP_ROUND)
        for y in range(38):
            for x in range(64):
                if own[y, x] >= 0:
                    k.c.rectangle(x * s, y * s, s + 0.6, s + 0.6)
                    k.col(INK if g[y, x] else tint(col))
                    k.c.fill()
        return c

    LA, LB = layer(A, SENSE, 0, 0), layer(B, ACT, 0, 0)
    a0, b0 = P1[0], P2[0]
    pa, pb = a0[0], b0[0]
    pa = P1[0][0]
    ca = (3, 18)
    cb = (60, 18)

    def frame(ang, off, txt, link):
        c = Cv(W, H)
        panel(c, 0, W, H, txt)
        X0, Y0 = 236, 178
        c.c.save()
        c.c.translate(X0 + off[0] * -0.0 - 0, Y0)
        c.c.set_source_surface(LA, 0, 0)
        c.c.paint_with_alpha(0.95)
        c.c.restore()
        px = lambda q: (X0 + (q[0] + 0.5) * s, Y0 + (q[1] + 0.5) * s)
        o = px(cb)
        c.c.save()
        c.c.translate(o[0] + off[0], o[1] + off[1])
        c.c.rotate(ang)
        c.c.translate(-o[0], -o[1])
        c.c.set_source_surface(LB, X0, Y0)
        c.c.paint_with_alpha(0.80)
        c.c.restore()
        f = lambda q: (lambda v: (o[0] + off[0] + v[0], o[1] + off[1] + v[1]))(rot((px(q)[0] - o[0], px(q)[1] - o[1]), ang))
        for q, ff, col, th in ((ca, px, SENSE, 0), (cb, f, ACT, ang + pi)):
            z = ff(q)
            c.arrow(z[0], z[1], z[0] + 62 * c_(th), z[1] + 62 * s_(th), RED, 6, 18)
            c.arrow(z[0], z[1], z[0] + 62 * s_(th), z[1] - 62 * c_(th), GREEN, 6, 18)
            c.circ(*z, 11, fill=WHITE, stroke=col, w=6)
        ea, eb = px(P1[-1][0] if 0 else MA), f(MB)
        for e, col in ((ea, SENSE), (eb, ACT)):
            c.circ(*e, 14, fill=WHITE, stroke=col, w=7)
        if link:
            c.line([ea, eb], THINK, 5, dash=[12, 9])
            c.rrect(405, 632, 430, 56, 14, fill=WHITE, stroke=THINK, lw=3)
            c.text(620, 671, 'I see you 4.5 m in front of me', 31, THINK, True, 'c')
            c.line([((ea[0] + eb[0]) / 2, ea[1] + 8), ((ea[0] + eb[0]) / 2, 632)], THINK, 2.5, 0.6)
        return c.arr()

    MA = (23, 18)
    MB = (41, 18)
    st = (-0.36, (-70, -112))
    for k in range(76):
        if k < 16:
            fr.append(frame(st[0], st[1], 'Two maps. Where is the second one?', False)) if k == 0 else fr.append(fr[-1])
        elif k < 44:
            u = ease((k - 16) / 27)
            fr.append(frame(st[0] * (1 - u), (st[1][0] * (1 - u), st[1][1] * (1 - u)), 'They meet. One measurement turns the map into place', False))
        else:
            fr.append(frame(0, (0, 0), 'One map', True)) if k == 44 else fr.append(fr[-1])
    write_gif(fr, GIF + 'E1_part1_slide30_topic5_meet.gif', 12, 128, dither='none')


def corridor(rows, name, m, H1=276, hold=14):
    """rows: title, places step by step, both arrived?, text at the end. One row of the picture for each.
    A fifth value True: both try to enter the middle cell, bump and stay where they are. The picture shows each try"""
    H = (H1 + 14) * len(rows) - 14
    F, cw, fr = 4, 150, []
    XY = lambda s: (170 + s * cw, 0) if s < 7 else (170 + 3 * cw, 1)
    for k in range(m):
        for v in range(F):
            u = ease((v + 1) / F)
            c = Cv(W, H)
            for q, (t1, tr, okk, end, *more) in enumerate(rows):
                y0 = (H1 + 14) * q
                panel(c, 0, W, H1, t1, y=y0, sz=33)
                y = y0 + 124
                c.rrect(170 - 60, y - 46, 6 * cw + 120, 92, 12, fill=WHITE, stroke=LINE, lw=3)
                c.rrect(170 + 3 * cw - 60, y + 30, 120, 104, 12, fill=WHITE, stroke=LINE, lw=3)
                c.c.rectangle(170 + 3 * cw - 57, y + 20, 114, 28)
                c.col(WHITE)
                c.c.fill()
                [c.line([(170 + (i + 0.5) * cw, y - 40), (170 + (i + 0.5) * cw, y + 40)], LINE, 2) for i in range(6)]
                c.text(170 + 3 * cw + 78, y + 100, 'niche', 28, GRY)
                a, b = tr[min(k, len(tr) - 1)], tr[min(k + 1, len(tr) - 1)]
                for z, col, gl in ((0, SENSE, 6), (1, ACT, 0)):
                    g_ = XY(gl)
                    c.circ(g_[0], y, 36, stroke=col, w=5, a=0.75)
                    p, n = XY(a[z]), XY(b[z])
                    X = p[0] + (n[0] - p[0]) * u
                    Y = y + (p[1] + (n[1] - p[1]) * u) * 84
                    if more and more[0] and a == b:  # there and back: they meet in the middle cell. In the last picture they stay there
                        X += (1 - 2 * z) * 0.8 * cw * np.sin(np.pi * min(u, 0.5 if k == m - 1 else 1))
                    c.circ(X, Y, 27, fill=col)
                    c.text(X, Y + 11, 'AB'[z], 31, WHITE, True, 'c')
                dn = min(k + 1, len(tr) - 1)
                fin = okk and dn == len(tr) - 1
                late = not okk and k >= m - 5 and end
                c.text(W - 28, y0 + 46, f'both arrived after {dn} steps' if fin else end if late else f'step {k+1}', 31, GRN if fin else ACT if late else GRY, bool(fin or late), 'r')
            fr.append(c.arr())
    write_gif(fr, GIF + name, 8, 96, dither='none', hold_last=hold)


if do('door') or do('strangers'):
    import E1_part1_corridor_learning as marl

    T = [marl.train(s, 3000, marl.NX, marl.REWARD) for s in range(40)]
    meet = lambda i, j: marl.meet(T[i][0], T[j][1])
    w = [marl.gives_way(meet(i, i)[3]) for i in range(40)]

# FIGURE E1_part1_topic7_door.gif
#        E1, part 1, "Two robots, one narrow corridor" | topic E1.7 Learning together | also a picture in the book
#        only this one: python3 E1/E1_part1_animations_exploration_and_door.py door
if do('door'):
    r0 = np.random.default_rng(1)
    raw, st = [(0, 6)], (0, 6)
    for k in range(14):
        st = marl.step(*st, *r0.integers(0, 4, 2), marl.NX, marl.REWARD)[:2]
        raw.append(tuple(map(int, st)))
    good = w.index('A')
    corridor([('Before training: random moves', raw, False, ''), ('After 3,000 rounds of practice', meet(good, good)[3], True, '')], 'E1_part1_topic7_door.gif', 13, hold=16)

# FIGURE E1_part1_topic7_strangers.gif
#        E1, part 1, "Perfect partners that never met" | topic E1.7 Learning together | also a picture in the book
#        only this one: python3 E1/E1_part1_animations_exploration_and_door.py strangers
if do('strangers'):
    pairs = [(i, j, meet(i, j)) for i in range(40) for j in range(40) if i != j and w[i] != w[j] and not meet(i, j)[0]]
    wait = next(z for z in pairs if len(set(z[2][3][-11:])) == 1 and z[2][2] == 0)
    bump = next(z for z in pairs if z[2][2] >= 10 and z[0] != wait[0])
    print('waits', wait[:2], wait[2][3][:14], '\nbumps', bump[:2], bump[2][3][:14], bump[2][2])
    # custom 'B' = B gives way. A robot A from such a training goes first. A robot B from a training with custom 'A' also goes first
    kind = lambda z: 'Both have learned to go first' if w[z[0]] == 'B' and w[z[1]] == 'A' else 'Both have learned to give way'
    print(kind(wait), '|', kind(bump))
    corridor([(kind(wait), wait[2][3], False, 'both stand still'), (kind(bump), bump[2][3], False, 'both bump again and again', True)], 'E1_part1_topic7_strangers.gif', 14, hold=16)
