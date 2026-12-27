import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

exec(open((ROOT + '/E1/E1_part2_animations_traffic_and_lifting.py')).read().split('# FIGURE E1_part2_slide20')[0])
from E1_part2_ten_robots import Batch, near as near_
import E1_part2_paths as PA

PIC = 'pictures/'


def film(paths, one_way, seed, steps_):
    """Ten robots, forty boxes: what every robot does in every step."""
    f, out = Batch(10, 'nearest', paths, one_way, seed), []
    for k in range(steps_):
        out.append(([r.cell for r in f.robots], [r.loaded for r in f.robots], [b.shelf for b in f.list] + [r.box.shelf for r in f.robots if r.box and not r.loaded], len(f.done), f.stuck, f.t))
        if f.stuck is None and len(f.done) < 40:
            f.give_jobs(near_)
            f.move()
    return out


# FIGURE E1_part2_opening_hall.png
#        E1, part 2 | Opening, "The hall of today"
#        only this one: python3 E1/E1_part2_animations_halls.py hall
if do('hall'):
    H = 800
    z = film('booked', False, 5, 1)[0]
    c = Cv(W, H)
    panel(c, 0, W, H, '')
    s, x0, y0 = 54, 60, 74
    drawhall(c, x0, y0, s, z[0], z[0], 1, z[1], z[2], False)
    X = 800
    f = lambda q: (x0 + q[0] * s, y0 + (12 - q[1]) * s)
    rows = [
        ('56 places for boxes', 'forty of them are full', lambda x, y: (c.rrect(x - 28, y - 28, 56, 56, 4, fill=(0.48, 0.62, 0.80)), crate(c, x, y, 16))),
        ('5 packing tables', 'every box must get to one', lambda x, y: c.rrect(x - 27, y - 27, 54, 54, 3, fill=AMB)),
        ('10 robots', 'in their parking places', lambda x, y: (c.circ(x, y, 24, fill=INK), c.circ(x, y, 10, fill=(0.45, 0.86, 0.84)))),
        ('Aisles', 'as wide as one robot', lambda x, y: (c.rrect(x - 28, y - 28, 56, 56, 2, fill=(0.90, 0.93, 0.94)), c.arrow(x, y + 22, x, y - 22, GRY, 5, 14))),
        ('One cell = 0.5 m', 'one step = one second', lambda x, y: (c.line([(x - 27, y), (x + 27, y)], INK, 5), c.line([(x - 27, y - 14), (x - 27, y + 14)], INK, 5), c.line([(x + 27, y - 14), (x + 27, y + 14)], INK, 5))),
    ]
    for i, (a, b, d) in enumerate(rows):
        y = 110 + i * 142
        d(X + 45, y)
        c.text(X + 98, y - 4, a, 35, INK, True)
        c.text(X + 98, y + 34, b, 30, GRY)
    c.save(PIC + 'E1_part2_opening_hall.png') if hasattr(c, 'save') else c.s.write_to_png(PIC + 'E1_part2_opening_hall.png')

# FIGURE E1_part2_topic4_halls.gif
#        E1, part 2 | topic E1.4, "Three halls, ten robots, forty boxes" | book chapter E1_2
#        only this one: python3 E1/E1_part2_animations_halls.py halls
if do('halls'):
    H = 600
    seed = 5  # a typical one: the three results are close to the averages of 200 starts (E1_part2_ten_robots.json)
    V = [('Two-way traffic', 'all take the shortest way', ('blind', False)), ('One-way streets', 'signs, and no plan', ('blind', 'full')), ('Booked cells', 'every step is reserved', ('booked', False))]
    R = [film(*v[2], seed, 180) for v in V]
    print([(r[-1][3], r[-1][4], r[-1][5]) for r in R])
    fr = []
    for k in list(range(0, 60)) + list(range(60, 176, 2)):
        c = Cv(W, H)
        for q, (t1, t2, _) in enumerate(V):
            x0 = q * 420
            panel(c, x0, 400, H, t1, t2, sz=33)
            now, pr_ = R[q][k], R[q][max(0, k - 1)]
            sk, end = now[4] is not None and k >= now[4], now[3] == 40
            drawhall(c, x0 + 34, 128, 25.4, now[0], pr_[0], 1, now[1], now[2], sk)
            c.text(x0 + 24, H - 74, f'{now[3]} of 40 boxes', 38, INK, True)
            c.text(x0 + 24, H - 28, f'stands still since step {now[4]}' if sk else f'finished after {now[5]} steps' if end else f'step {k}', 30, ACT if sk else GRN if end else GRY, sk or end)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E1_part2_topic4_halls.gif', 12, 96, dither='none', hold_last=20)

# FIGURE E1_part2_topic4_manners.gif
#        E1, part 2 | topic E1.4, "A rule with good manners" | book chapter E1_2
#        only this one: python3 E1/E1_part2_animations_halls.py manners
if do('manners'):
    H = 640
    cw = 108
    cells = {(x, y) for x in range(9) for y in (0, 2, 4)} | {(x, y) for x in (0, 8) for y in range(5)}
    net = {q: [z for z in ((q[0] + 1, q[1]), (q[0] - 1, q[1]), (q[0], q[1] + 1), (q[0], q[1] - 1)) if z in cells] for q in cells}
    S = [(0, 2), (5, 2), (6, 2)]
    Gs = [(8, 0), (0, 2), (0, 4)]
    F = [PA.far_from(g, net) for g in Gs]
    age = [30, 20, 10]
    d = random.Random(4)
    P, pushed = [S], []
    at = list(S)
    home = [False] * 3
    for t in range(30):
        order = sorted(range(3), key=lambda i: -age[i])
        new = PA.pibt(at, order, F, net, d)
        pushed.append([i for i in range(3) if F[i][new[i]] > F[i][at[i]]])
        at = new
        P.append(at)
        for i in range(3):
            age[i] += 1
            if at[i] == Gs[i]:
                age[i] = i  # arrived: now the least important one
        if all(at[i] == Gs[i] for i in range(3)):
            break
    print('steps', len(P) - 1, P, pushed)
    fr, E_ = [], 4
    col, nm = [SENSE, ACT, THINK], 'ABC'
    XY = lambda q: (110 + q[0] * cw + 0, 150 + (4 - q[1]) * 88)
    for k in range(len(P) - 1):
        for v in range(E_):
            u = ease((v + 1) / E_)
            c = Cv(W, H)
            panel(c, 0, W, H, 'A has waited longest, so A may push')
            for q in cells:
                X, Y = XY(q)
                c.rrect(X - cw / 2 + 2, Y - 42, cw - 4, 84, 8, fill=WHITE, stroke=LINE, lw=3)
            for i in range(3):
                X, Y = XY(Gs[i])
                c.circ(X, Y, 37, stroke=col[i], w=5, a=0.7)
            for i in (2, 1, 0):
                a, b = P[k][i], P[k + 1][i]
                X, Y = XY((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
                if i in pushed[k]:
                    c.circ(X, Y, 42, fill=AMB, a=0.75)
                c.circ(X, Y, 30, fill=col[i])
                c.text(X, Y + 12, nm[i], 34, WHITE, True, 'c')
            c.circ(60, H - 38, 20, fill=AMB, a=0.75)
            c.text(92, H - 27, 'is pushed back', 31, INK)
            c.circ(410, H - 38, 18, stroke=INK, w=5)
            c.text(442, H - 27, 'goal of the robot with the same colour', 31, INK)
            c.text(W - 26, 48, f'step {k + 1}', 34, INK, True, 'r')
            fr.append(c.arr())
    k0 = 5 * E_ - 1  # begins in the middle of the pushing, so that the printed frame shows it
    fr = fr[k0:] + [fr[-1]] * 12 + [fr[0]] * 6 + fr[:k0]
    write_gif(fr, GIF + 'E1_part2_topic4_manners.gif', 9, 96, dither='none')
