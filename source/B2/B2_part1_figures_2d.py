"""New 2D pictures and animations of deck B2_1. Needs B2_part1_numbers_all.py first.
python3 B2/B2_part1_figures_2d.py            all of them
python3 B2/B2_part1_figures_2d.py trees tri  only these"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

w_ = sys.argv[1:]
sys.argv = [sys.argv[0], '-']
import B2_part1_animations_2d as Z2
from B2_part1_animations_2d import *
import json, pickle

do = do_(w_)
N_ = json.load(open(ROOT + '/B2/B2_part1_numbers_all.json'))
IM = ROOT + '/B2/intermediate/'


def wr(c, fn):
    cv2.imwrite(AS + fn, c.arr()[..., ::-1])
    print(fn, c.w, c.h)


# FIGURE B2_part1_topic2_trees.gif
#        B2, part 1, "Two trees that grow towards each other" | topic B2.2 Motion planning with MoveIt 2
#        RRT-Connect in the joint map of the small arm of the exercise
#        only this one: python3 B2/B2_part1_figures_2d.py trees
if do('trees'):
    Z2.CM = cmap()
    free = lambda a, b: all(T.clearance(q) > 0.01 for q in steps(a, b, 2.0))
    STEP = 18

    def connect(seed):
        """RRT-Connect; E: every growth step (tree, from, to or None, random point)"""
        r = np.random.default_rng(seed)
        V, Pn, E = [[A_], [B_]], [[-1], [-1]], []

        def near(t, x):
            return min(range(len(V[t])), key=lambda k: math.dist(V[t][k], x))

        def step(t, i, x):
            a = V[t][i]
            L = math.dist(a, x)
            n = tuple(a[j] + (x[j] - a[j]) * min(1, STEP / max(L, 1e-9)) for j in (0, 1))
            if not free(a, n):
                return None
            V[t].append(n)
            Pn[t].append(i)
            return n

        for k in range(600):
            t = k % 2
            x = (r.uniform(-170, 170), r.uniform(-150, 150))
            i = near(t, x)
            n = step(t, i, x)
            E.append((t, V[t][i], n, x))
            if n is None:
                continue
            j = near(1 - t, n)
            while True:
                m = step(1 - t, j, n)
                E.append((1 - t, V[1 - t][j], m, n))
                if m is None:
                    break
                j = len(V[1 - t]) - 1
                if math.dist(m, n) < 1e-6:
                    back = lambda s, i_: [V[s][i_]] + (back(s, Pn[s][i_]) if Pn[s][i_] >= 0 else [])
                    ends = {t: back(t, len(V[t]) - 1), 1 - t: back(1 - t, j)}
                    return E, ends[0][::-1] + ends[1][1:], k + 1, V
        return E, None, 600, V

    ST = [connect(s) for s in range(100)]
    ks = [s[2] for s in ST]
    print('random points needed in 100 runs: median', np.median(ks), min(ks), max(ks), 'found', sum(s[1] is not None for s in ST))
    order = np.argsort([abs(len(s[0]) - 60) for s in ST])
    sd = next(int(i) for i in order if 25 <= ST[i][2] <= 45)
    E, path, tries, V = ST[sd]
    sh, i = [path[0]], 0
    while i < len(path) - 1:
        j = len(path) - 1
        while j > i + 1 and not free(path[i], path[j]):
            j -= 1
        i = j
        sh.append(path[i])
    J_ = dict(seed=sd, random_points=tries, growth_steps=len(E), points_in_trees=[len(V[0]), len(V[1])], path=len(path), short=len(sh), median_random_points=float(np.median(ks)))
    print(J_)
    N_['trees'] = J_
    json.dump(N_, open(ROOT + '/B2/B2_part1_numbers_all.json', 'w'), indent=0)
    CO = (SENSE, THINK)

    def draw(k, ph, q=None):
        n_ = len({e[3] for e in E[:k]} & {e[3] for e in E if e[3] not in V[0] and e[3] not in V[1]})
        t1, t2 = (('Two trees grow', 'one from the start, one from the goal'), ('They met', 'this way is free'), ('The arm takes the way', 'after cutting corners'))[ph]
        c = base(t1, t2, r2='red: collision')
        for t, a, b, x in E[:k]:
            if b:
                c.line([px(a), px(b)], CO[t], 5, 0.85)
                c.circ(*px(b), 5, fill=CO[t])
        if ph == 0 and k:
            t, a, b, x = E[k - 1]
            c.circ(*px(x), 9, fill=GRY)
            c.line([px(a), px(x)], GRY, 2, 0.7, [4, 9])
        if ph >= 1:
            c.line([px(z) for z in path], AMB, 9)
        if ph == 2:
            c.line([px(z) for z in sh], GRN, 9)
        c.circ(*px(A_), 14, fill=SENSE, stroke=INK, w=4)
        c.circ(*px(B_), 14, fill=THINK, stroke=INK, w=4)
        if ph < 2:
            arm2(c, A_, al=0.95)
            arm2(c, B_, al=0.4, full=False)
            c.text(24, 596, 'solid: start    pale: goal', 32, INK, True)
        else:
            arm2(c, q)
            c.circ(*px(q), 14, fill=GRN, stroke=INK, w=3)
            c.text(24, 596, 'yellow: found    green: shorter', 32, INK, True)
        return c.arr()

    fr = [draw(k, 0) for k in range(0, len(E) + 1)] + [draw(len(E), 1)] * 12
    den = [sh[0]] + [q for a, b in zip(sh, sh[1:]) for q in steps(a, b, 2.0)[1:]]
    n = 36
    qn = lambda u: u**3 * (10 - 15 * u + 6 * u * u)
    fr += [draw(len(E), 2, den[int(round(qn(k / (n - 1)) * (len(den) - 1)))]) for k in range(n)]
    fr = fr[len(E) + 1 :] + [fr[-1]] * 10 + fr[: len(E) + 1]  # first frame: both trees and the way
    write_gif(fr, GIF + 'B2_part1_topic2_trees.gif', 10, 64, dither='none')

# FIGURE B2_part1_topic4_triangle.png
#        B2, part 1, "Errors add up like the sides of a triangle" | topic B2.4 Pick and place
#        only this one: python3 B2/B2_part1_figures_2d.py tri
if do('tri'):
    W, H = 1240, 700
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k = 215
    o = (180, 560)
    a = (o[0] + 3 * k, o[1])
    b = (a[0], a[1] - 2 * k)
    c.line([o, a], SENSE, 14)
    c.line([a, b], THINK, 14)
    c.line([o, b], ACT, 14)
    c.line([(a[0] - 34, a[1]), (a[0] - 34, a[1] - 34), (a[0], a[1] - 34)], GRY, 4)
    c.text((o[0] + a[0]) / 2, o[1] + 58, 'camera: 3 mm', 40, SENSE, True, 'c')
    c.text(a[0] + 28, (a[1] + b[1]) / 2, 'camera on the', 40, THINK, True)
    c.text(a[0] + 28, (a[1] + b[1]) / 2 + 46, 'hand: 2 mm', 40, THINK, True)
    k_ = c.c
    k_.save()
    k_.translate((o[0] + b[0]) / 2 - 22, (o[1] + b[1]) / 2 - 24)
    k_.rotate(-math.atan2(2, 3))
    c.text(0, 0, 'together: 3.6 mm', 44, ACT, True, 'c')
    k_.restore()
    c.text(40, 60, 'Not 3 + 2 = 5 mm:', 40, INK, True)
    c.text(40, 108, 'the two rarely point the same way', 36, GRY)
    wr(c, 'B2_part1_topic4_triangle.png')

# FIGURE B2_part1_topic4_states.gif
#        B2, part 1, "The program is a set of states" | topic B2.4 Pick and place
#        only this one: python3 B2/B2_part1_figures_2d.py states
if do('states'):
    W, H = 1240, 620
    BXS = {'look': (150, 200), 'approach': (430, 200), 'grip': (710, 200), 'transport': (1000, 200), 'release': (1000, 440), 'ask for help': (290, 500)}
    bw, bh = 220, 92

    def frame(st, tries, note, col, arrow=None):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        c.text(28, 52, 'One block after another', 38, INK, True)
        c.text(W - 28, 52, f'attempt {tries} of 3', 38, ACT if tries > 1 else GRY, True, 'r')
        A = lambda p, q, on, cc=GRN: c.arrow(*p, *q, cc if on else (0.62, 0.68, 0.73), 9 if on else 5, 26 if on else 20)
        X = BXS
        A((X['look'][0] + 112, 200), (X['approach'][0] - 114, 200), arrow == 0)
        A((X['approach'][0] + 112, 200), (X['grip'][0] - 114, 200), arrow == 1)
        A((X['grip'][0] + 112, 200), (X['transport'][0] - 114, 200), arrow == 2)
        A((1000, 248), (1000, 392), arrow == 3)
        # back from grip (5) and from transport (7) to look, on one line
        back = arrow in (5, 7)
        c.line([(930, 248), (930, 330), (150, 330)], (0.62, 0.68, 0.73), 5)
        c.line([(660, 248), (660, 330)], (0.62, 0.68, 0.73), 5)
        if back:
            x0 = 660 if arrow == 5 else 930
            c.line([(x0, 248), (x0, 330), (150, 330)], ACT, 9)
        A((150, 330), (150, 250), back, ACT)
        c.text(405, 316, 'nothing in the hand', 32, ACT if back else GRY, back, 'c')
        c.line([(1000, 488), (1000, 548), (90, 548)], GRN if arrow == 4 else (0.62, 0.68, 0.73), 9 if arrow == 4 else 5)
        A((90, 548), (90, 250), arrow == 4)
        c.text(300, 532, 'next block', 32, GRN if arrow == 4 else GRY, arrow == 4, 'c')
        A((760, 330), (760, 392), arrow == 6, ACT)
        c.text(776, 372, 'after 3 failures', 28, GRY)
        for n, (x, y) in X.items():
            on = n == st
            f = (ACT if n == 'ask for help' else SENSE) if on else WHITE
            c.rrect(x - bw / 2, y - bh / 2, bw, bh, 18, fill=f, stroke=INK if on else (0.62, 0.68, 0.73), lw=5)
            c.text(x, y + 13, n, 38, WHITE if on else INK, True, 'c')
        c.text(W / 2, 600, note, 36, col, True, 'c')
        return c.arr()

    BXS['ask for help'] = (710, 440)
    S_ = [
        ('look', 1, 'where is the block?', INK, None, 7), ('look', 1, 'block found', GRN, 0, 3), ('approach', 1, 'the hand goes down', INK, None, 5), ('approach', 1, 'position reached', GRN, 1, 3),
        ('grip', 1, 'the fingers close', INK, None, 5), ('grip', 1, 'the fingers closed completely: no block', ACT, 5, 9),
        ('look', 2, 'look again', INK, None, 7), ('look', 2, 'block found', GRN, 0, 3), ('approach', 2, 'the hand goes down', INK, None, 5), ('approach', 2, 'position reached', GRN, 1, 3),
        ('grip', 2, 'the fingers close', INK, None, 5), ('grip', 2, 'the fingers stopped early: block held', GRN, 2, 7),
        ('transport', 2, 'to the box', INK, None, 6), ('transport', 2, 'above the box: the block has fallen', ACT, 7, 9),
        ('look', 3, 'look again', INK, None, 6), ('look', 3, 'block found', GRN, 0, 3), ('approach', 3, 'the hand goes down', INK, None, 4), ('approach', 3, 'position reached', GRN, 1, 3),
        ('grip', 3, 'the fingers close', INK, None, 4), ('grip', 3, 'block held', GRN, 2, 4),
        ('transport', 3, 'to the box', INK, None, 5), ('transport', 3, 'above the box, still held', GRN, 3, 4), ('release', 3, 'the fingers open', INK, None, 5), ('release', 3, 'done', GRN, 4, 6),
    ]
    fr = [f for s, t, n, c_o, a, k in S_ for f in [frame(s, t, n, c_o, a)] * k]
    j = sum(x[-1] for x in S_[:5])
    write_gif(fr[j:] + fr[:j], GIF + 'B2_part1_topic4_states.gif', 8, 48, dither='none')

# FIGURE B2_part1_topic6_switch.png
#        B2, part 1, "A switch with three positions" | topic B2.6 Industrial practice
#        only this one: python3 B2/B2_part1_figures_2d.py switch
if do('switch'):
    W, H = 1240, 560
    c = Cv(W, H)
    SKIN = (0.93, 0.76, 0.62)
    for i, (t, t2, d, col) in enumerate((('let go', 'robot stops', 0, ACT), ('half pressed', 'robot may move', 34, GRN), ('squeezed', 'robot stops', 66, ACT))):
        x = i * 416
        c.rrect(x + 1, 1, 406, H - 2, 18, fill=LT)
        # the panel from the side, with the switch on its back
        c.rrect(x + 90, 110, 96, 270, 18, fill=INK)
        c.rrect(x + 74, 136, 20, 150, 6, fill=(0.70, 0.86, 0.87))
        w = 84 - d
        c.rrect(x + 180, 180, w, 130, 12, fill=col)
        c.line([(x + 186, 200), (x + 186, 290)], WHITE, 3, 0.6)
        fx = x + 180 + w
        g_ = 22 if i == 0 else 0
        for j in range(4):
            c.rrect(fx + g_, 178 + j * 34, 110, 32, 15, fill=SKIN, stroke=(0.72, 0.52, 0.38), lw=3)
        if i:
            c.arrow(fx + 150 + (20 if i == 1 else 26), 246, fx + 124, 246, INK, 7 if i == 1 else 14, 22 if i == 1 else 34)
        c.rrect(x + 32, 404, 344, 76, 14, fill=col)
        c.text(x + 204, 456, t2, 40, WHITE, True, 'c')
        c.text(x + 204, 528, t, 38, INK, True, 'c')
        c.text(x + 204, 62, str(i + 1), 46, INK, True, 'c')
    wr(c, 'B2_part1_topic6_switch.png')

# FIGURE B2_part1_topic2_padding.png
#        B2, part 1, "Padding: a safety distance around the arm" | topic B2.2 Motion planning with MoveIt 2
#        only this one: python3 B2/B2_part1_figures_2d.py pad
if do('pad'):
    # Seen from the side, true to scale: 1 cm = 17 pixels. Forearm: 7.6 cm thick. Shelf board: 2.4 cm. At the goal 2.6 cm lie between them
    # (B2_part1_numbers_all.py, cm_to_the_boards_at_the_goal). The forearm goes down to the right by 26 degrees
    W, H, Y0, Y1, K = 1240, 470, 74, 394, 1700
    c = Cv(W, H)
    parts = []
    for i, (t, pad, col) in enumerate((('0 cm', 0, ACT), ('1 cm', 0.01, GRN), ('3 cm', 0.03, ACT))):
        x = i * 416
        c.rrect(x + 1, 1, 406, H - 2, 18, fill=LT)
        p = Cv(402, Y1 - Y0)  # an own small picture, so that the forearm ends at its border
        p.rrect(-20, -20, 460, Y1 - Y0 + 40, 0, fill=LT)
        dx, dy = c_(math.radians(26)), s_(math.radians(26))
        gap = (-0.004, 0.012, 0.026)[i]
        L = 0.038 * K + gap * K
        edge = (212, 84)  # the lower edge of the board that is next to the forearm
        m = (edge[0] - dy * L, edge[1] + dx * L)
        ends = [(m[0] - 420 * dx, m[1] - 420 * dy), (m[0] + 420 * dx, m[1] + 420 * dy)]
        if pad:
            p.line(ends, col, 2 * (0.038 + pad) * K, 0.25)
        p.rrect(edge[0], edge[1] - 0.024 * K, 260, 0.024 * K, 3, fill=(0.75, 0.45, 0.22))
        p.line(ends, (0.70, 0.75, 0.80), 2 * 0.038 * K)
        parts.append((x + 3, p.arr()))
        c.text(x + 24, 52, t, 44, col, True)
        c.text(x + 204, 446, ('touches between two tests', 'a gap stays', 'goal refused: too close')[i], 33, INK, True, 'c')
    im = c.arr()
    for x, p in parts:
        im[Y0:Y1, x : x + 402] = p
    wr(from_arr(im), 'B2_part1_topic2_padding.png')

# FIGURE B2_part1_G2_leg.png
#        B2, part 1, B2.G2 "One leg gives one angle" (Go deeper)
#        only this one: python3 B2/B2_part1_figures_2d.py leg
if do('leg'):
    W, H = 1240, 840
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k = 800
    o = (330, 130)
    X = lambda p: (o[0] + p[0] * k, o[1] - p[1] * k)
    Rb, Re, L, l = 0.17, 0.045, 0.30, 0.72
    M = (Rb, 0)
    P_ = (0.10, -0.75)
    # leg in the plane y = 0 (first leg)
    dx, dz = P_[0] + Re - Rb, P_[1]
    K = (dx * dx + dz * dz + L * L - l * l) / (2 * L)
    th = math.atan2(dz, dx) + math.acos(K / math.hypot(dx, dz))
    E = (Rb + L * c_(th), L * s_(th))
    Pe = (P_[0] + Re, P_[1])
    c.line([X((-0.30, 0)), X((0.30, 0))], INK, 16)
    c.line([X((0, 0.06)), X((0, -0.86))], GRY, 3, 1, [10, 10])
    c.line([X(M), X(E)], ACT, 24)
    c.line([X(E), X(Pe)], (0.52, 0.58, 0.64), 12)
    c.line([X((P_[0] - Re, P_[1])), X(Pe)], INK, 18)
    c.line([X(M), X((Rb + 0.36, 0))], GRY, 3, 1, [10, 10])
    arc(c, X(M), 150, 0, th, ACT, 6)
    for p, col in ((M, SENSE), (E, SENSE), (Pe, SENSE), (P_, THINK)):
        c.circ(*X(p), 17, fill=col, stroke=WHITE, w=4)
    c.arrow(X((0, 0))[0], X((0, 0.045))[1] - 12, X(M)[0], X((0, 0.045))[1] - 12, INK, 4, 18)
    c.text(X((0.085, 0))[0], X((0, 0.045))[1] - 26, 'R', 44, INK, True, 'c')
    m = lambda a, b: ((X(a)[0] + X(b)[0]) / 2, (X(a)[1] + X(b)[1]) / 2)
    c.text(m(M, E)[0] - 4, m(M, E)[1] + 66, 'L', 46, ACT, True, 'c')
    c.text(m(E, Pe)[0] + 34, m(E, Pe)[1] + 14, 'ℓ', 46, GRY, True)
    c.text(X(M)[0] + 172, X(M)[1] + 56, 'θ', 46, ACT, True)
    c.text(X((P_[0] - Re, 0))[0] - 16, X(P_)[1] + 14, 'P', 46, THINK, True, 'r')
    c.text(X((P_[0] + Re / 2, 0))[0], X(P_)[1] + 56, 'r', 44, INK, True, 'c')
    for i, (a, b, col) in enumerate((('R', 'centre to motor: 17 cm', INK), ('L', 'upper arm: 30 cm', ACT), ('ℓ', 'rods: 72 cm', GRY), ('r', 'plate: 4.5 cm', INK), ('θ', mi(f'motor angle: {math.degrees(th):.0f}°'), ACT))):
        y = 480 + i * 62
        c.text(770, y, a, 40, col, True)
        c.text(820, y, b, 36, INK)
    print('angle of the leg', math.degrees(th), 'elbow', E)
    wr(c, 'B2_part1_G2_leg.png')

# FIGURE B2_part1_G4_cloud.png
#        B2, part 1, B2.G4 "Thirty visits to one point" (Go deeper)
#        only this one: python3 B2/B2_part1_figures_2d.py cloud
if do('cloud'):
    D = pickle.load(open(IM + 'repeat30.pkl', 'rb'))['P']
    r = N_['iso_simulated']
    b = D.mean(0)
    # seen in the plane that holds the command (0) and the centre of the cloud
    e1 = b / np.linalg.norm(b)
    e2 = np.linalg.svd(D - b)[2]
    e2 = min(e2, key=lambda v: abs(v @ e1))
    e2 = e2 - (e2 @ e1) * e1
    e2 /= np.linalg.norm(e2)
    U = np.column_stack([D @ e1, D @ e2])
    W, H = 1240, 700
    c = Cv(W, H)
    c.rrect(1, 1, 608, H - 2, 18, fill=LT)
    c.rrect(628, 1, 610, H - 2, 18, fill=LT)
    c.text(24, 52, 'Command and stops', 38, INK, True)
    c.text(652, 52, 'The 30 stops, enlarged', 38, INK, True)
    k = 860
    o = (100, 380)
    X = lambda p: (o[0] + p[0] * k, o[1] - p[1] * k)
    c.arrow(*X((0, 0)), X(b @ e1 * np.array([1, 0]))[0] - 32, o[1], ACT, 7, 26)
    c.circ(*X((0, 0)), 14, stroke=INK, w=6)
    [c.circ(*X(u), 5, fill=SENSE) for u in U]
    c.circ(*X((b @ e1, 0)), r['repeatability_mm'] * k, stroke=THINK, w=4)
    c.text(o[0] - 60, o[1] + 66, 'point that', 34, INK, True)
    c.text(o[0] - 60, o[1] + 106, 'was asked for', 34, INK, True)
    c.text((o[0] + X((b @ e1, 0))[0]) / 2, o[1] - 34, f"{r['accuracy_mm']:.2f} mm: accuracy", 36, ACT, True, 'c')
    k = 210 / r['repeatability_mm']
    o2 = (933, 380)
    X2 = lambda p: (o2[0] + (p[0] - b @ e1) * k, o2[1] - (p[1] - b @ e2) * k)
    c.circ(*o2, 210, fill=WHITE, stroke=THINK, w=6)
    [c.circ(*X2(u), 11, fill=SENSE, stroke=WHITE, w=2) for u in U]
    c.line([(o2[0] - 16, o2[1]), (o2[0] + 16, o2[1])], INK, 6)
    c.line([(o2[0], o2[1] - 16), (o2[0], o2[1] + 16)], INK, 6)
    c.text(o2[0], 650, f"radius {r['repeatability_mm']:.3f} mm: repeatability", 36, THINK, True, 'c')
    wr(c, 'B2_part1_G4_cloud.png')

# FIGURE B2_part1_G5_step.png
#        B2, part 1, B2.G5 "Between two tests lies a gap" (Go deeper)
#        only this one: python3 B2/B2_part1_figures_2d.py step
if do('step'):
    W, H = 1240, 600
    c = Cv(W, H)
    for i, (t, n, col) in enumerate((('step 20°: contact missed', 20, ACT), ('step 5°: contact found', 5, GRN))):
        x = i * 628
        c.rrect(x + 1, 1, 608, H - 2, 18, fill=LT)
        c.text(x + 24, 52, t, 40, col, True)
        o = (x + 306, 560)
        L = 430
        pin = math.radians(120)
        P_ = (o[0] + 380 * c_(pin), o[1] - 380 * s_(pin))
        hit = None
        for a in np.arange(130, 49, -n):
            q = math.radians(a)
            e = (o[0] + L * c_(q), o[1] - L * s_(q))
            d = abs((P_[0] - o[0]) * s_(q) + (P_[1] - o[1]) * c_(q))
            tch = d < 14 + 13
            c.line([o, e], ACT if tch else (0.62, 0.69, 0.75), 28, 0.9 if tch or n > 10 else 0.45)
        c.circ(*o, 24, fill=INK)
        c.circ(*P_, 13, fill=INK)
    wr(c, 'B2_part1_G5_step.png')

# FIGURE B2_part1_G10_layout.png
#        B2, part 1, B2.G10 "Where should the arm stand?" (Go deeper)
#        only this one: python3 B2/B2_part1_figures_2d.py layout
if do('layout'):
    Z = pickle.load(open(IM + 'layout.pkl', 'rb'))
    gx, gy, V_ = Z['gx'], Z['gy'], Z['Z']
    W, H = 1240, 800
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k = 480
    # x of the map to the right, y up
    X = lambda x, y: (350 + x * k, 425 - y * k)
    lo, hi = np.nanmin(V_), np.nanmax(V_)
    s = 0.05 * k
    for i, y in enumerate(gy):
        for j, x in enumerate(gx):
            p = X(x, y)
            if np.isfinite(V_[i, j]):
                u = (V_[i, j] - lo) / (hi - lo)
                col = tuple(np.array(GRN) * (1 - u) + np.array(AMB) * u) if u < 0.5 else tuple(np.array(AMB) * (2 - 2 * u) + np.array(ACT) * (2 * u - 1)) if u > 0.5 else AMB
                if u < 0.5:
                    col = tuple(np.array(GRN) * (1 - 2 * u) + np.array(AMB) * 2 * u)
                c.rrect(p[0] - s / 2 + 1, p[1] - s / 2 + 1, s - 2, s - 2, 3, fill=col)
            else:
                c.circ(*p, 2.2, fill=(0.72, 0.77, 0.81))
    for (x, y), t, col in (((0.45, -0.30), 'block', INK), ((0.50, 0.27), 'box', INK)):
        p = X(x, y)
        c.rrect(p[0] - 46, p[1] - 28, 92, 56, 8, fill=WHITE, stroke=INK, lw=4)
        c.text(p[0], p[1] + 12, t, 34, col, True, 'c')
    b, w = N_['layout_best'], N_['layout_worst']
    for (x, y), t in (((0, 0), 'now'), (b[:2], 'best'), (w[:2], 'worst')):
        p = X(x, y)
        c.circ(*p, 21, fill=INK, stroke=WHITE, w=4)
        c.rrect(p[0] - 50, p[1] - 74, 100, 44, 8, fill=WHITE, a=0.9)
        c.text(p[0], p[1] - 40, t, 34, INK, True, 'c')
    x0 = 1010 + 40
    c.text(x0 - 14, 330, 'time of the', 34, INK, True)
    c.text(x0 - 14, 370, 'long move', 34, INK, True)
    for i in range(60):
        u = i / 59
        col = tuple(np.array(GRN) * (1 - 2 * u) + np.array(AMB) * 2 * u) if u < 0.5 else tuple(np.array(AMB) * (2 - 2 * u) + np.array(ACT) * (2 * u - 1))
        c.rrect(x0, 400 + i * 4.4, 44, 6, 1, fill=col)
    c.text(x0 + 60, 424, f'{lo:.2f} s', 34, INK)
    c.text(x0 + 60, 664, f'{hi:.2f} s', 34, INK)
    c.text(x0 - 14, 696, 'dots: out of', 30, GRY)
    c.text(x0 - 14, 732, 'reach or', 30, GRY)
    c.text(x0 - 14, 768, 'too close', 30, GRY)
    wr(c, 'B2_part1_G10_layout.png')
