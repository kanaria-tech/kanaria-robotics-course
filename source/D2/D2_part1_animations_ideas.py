"""Pictures and animations for the ideas of D2, part 1: a cell of the table, one step of learning, training a network, two loopholes, the imagined arm, sweeps.

    python3 D2/D2_part1_animations_ideas.py                 all
    python3 D2/D2_part1_animations_ideas.py cell step       only these: cell step fit boat hand imagined sweeps"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from D2_shared_drawing_helpers import *

W, H = 1240, 640
RWD = (0.72, 0.47, 0.05)
m2 = lambda v, d=2: f'{v:.{d}f}'.replace('-', '−')

# One real update from the practice of the exercise (SEED = 5), round 501, 0.80 seconds after the start of the round
ROUND, STEP = 500, 16


def example():
    rng = random.Random(5)
    T = Table(0.0)
    for n in range(ROUND + 1):
        a, w = -PI / 2 + rng.uniform(-0.1, 0.1), 0.0
        c = T.cell(a, w)
        rate = 0.35 - 0.3 * n / 1000
        for t in range(120):
            row = T.q[c]
            k = rng.randrange(3) if rng.random() < 0.1 else row.index(max(row))
            a2, w2 = move(a, w, MOVES[k], 1.2)
            d = T.cell(a2, w2)
            r = (math.sin(a2) - 1) / 2
            best = max(T.q[d])
            new = row[k] + rate * (r + 0.95 * best - row[k])
            if n == ROUND and t == STEP:
                return dict(a=a, w=w, a2=a2, w2=w2, cell=divmod(c, 25), next=divmod(d, 25), row=list(row), k=k, r=r, best=best, news=r + 0.95 * best, new=new, rate=rate, table=np.array(T.q))
            row[k] = new
            a, w, c = a2, w2, d


# FIGURE D2_part1_topic1_cell.png
#        D2, part 1 "A table with 2,700 numbers" | topic D2.1 Learning by trying
if do('cell'):
    X = example()
    print({k: v for k, v in X.items() if k != 'table'})
    px = 18
    c = Cv(W, H)
    c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
    c.text(50, 46, '900 cells: 36 angles, 25 speeds', 33, INK, True)
    x0, y0 = 60, 76
    for i in range(36):
        for j in range(25):
            hit = (i, j) == X['cell']
            c.rrect(x0 + i * px + 1, y0 + (24 - j) * px + 1, px - 2, px - 2, 3, fill=ACT if hit else (0.80, 0.85, 0.88))
    c.text(x0 + 18 * px, y0 + 25 * px + 34, 'hanging          leaning          standing          leaning          hanging', 26, GRY, False, 'c')
    c.c.save()
    c.c.translate(42, y0 + 12.5 * px)
    c.c.rotate(-PI / 2)
    c.text(0, 0, 'speed', 28, GRY, False, 'c')
    c.c.restore()
    ix, iy = x0 + (X['cell'][0] + 1) * px, y0 + (24 - X['cell'][1]) * px + px / 2
    c.arrow(ix + 4, iy, 806, iy, ACT, 6, 22)
    c.rrect(816, 60, 400, 556, 16, fill=WHITE, stroke=ACT, lw=5)
    c.text(840, 104, 'One cell', 32, ACT, True)
    c.text(840, 138, 'near the bottom, with speed', 26, GRY)
    arm(c, (1016, 186), 84, X['a'], ACT, None)
    r = 108
    arc(c, (1016, 186), r, X['a'] + 0.18, X['a'] + 0.62, SENSE, 7)
    e = X['a'] + 0.62
    P = (1016 + r * math.cos(e), 186 - r * math.sin(e))
    t = (-math.sin(e), -math.cos(e))
    poly(c, [(P[0] + t[0] * 16, P[1] + t[1] * 16), (P[0] + t[1] * 11, P[1] - t[0] * 11), (P[0] - t[1] * 11, P[1] + t[0] * 11)], SENSE)
    for i, nm in enumerate(('−2 Nm', 'let go', '+2 Nm')):
        y = 332 + i * 76
        b = i == int(np.argmax(X['row']))
        c.rrect(840, y, 352, 66, 10, fill=THINK if b else LT)
        c.text(862, y + 44, nm, 31, WHITE if b else INK, b)
        c.text(1172, y + 44, m2(X['row'][i]), 34, WHITE if b else INK, True, 'r')
    c.text(1016, 596, 'the largest number wins', 28, THINK, True, 'c')
    cv2.imwrite(AS + 'D2_part1_topic1_cell.png', c.arr()[..., ::-1])

# FIGURE D2_part1_topic1_step.gif
#        D2, part 1 "One step of learning" | topic D2.1 Learning by trying
if do('step'):
    X = example()
    old, news, new = X['row'][X['k']], X['news'], X['new']
    lo, hi = -8.05, -7.45
    XX = lambda v: 560 + 620 * (v - lo) / (hi - lo)

    def pic(ph, u=1.0):
        c = Cv(W, H)
        panel(c, 0, 440, H, 'The arm', 'passes the bottom')
        q = min(1, u) if ph == 1 else (0 if ph == 0 else 1)
        a = X['a'] + (X['a2'] - X['a']) * q
        arm(c, (220, 250), 160, a, ACT, 2.0 if ph <= 1 else None)
        c.text(24, H - 72, 'action: +2 Nm', 32, ACT, True)
        c.text(24, H - 30, '0.80 s' if ph == 0 else '0.85 s', 32, INK, True)
        panel(c, 460, 780, H, 'One number of the table', 'points that will follow this move')
        yl = 420
        c.line([(540, yl), (1200, yl)], GRY, 4)
        for v in (-8.0, -7.9, -7.8, -7.7, -7.6, -7.5):
            c.line([(XX(v), yl), (XX(v), yl + 12)], GRY, 3)
            c.text(XX(v), yl + 44, m2(v, 1), 26, GRY, False, 'c')
        cur = old if ph < 3 else old + (new - old) * min(1, u)
        # what the table says
        c.circ(XX(old), yl, 13, fill=(0.75, 0.73, 0.88) if ph >= 3 else THINK)
        if ph < 3:
            c.text(XX(old), yl - 78, 'the table said', 28, THINK, False, 'c')
            c.text(XX(old), yl - 34, m2(old), 40, THINK, True, 'c')
        if ph >= 2:
            c.circ(XX(news), yl, 13, fill=GRN)
            c.text(XX(news), yl - 78, 'what happened', 28, GRN, False, 'c')
            c.text(XX(news), yl - 34, m2(news), 40, GRN, True, 'c')
            c.rrect(500, 118, 700, 150, 14, fill=WHITE)
            c.text(524, 164, 'reward', 28, RWD)
            c.text(524, 214, m2(X['r']), 40, RWD, True)
            c.text(640, 212, '+', 40, GRY, True)
            c.text(686, 164, '0.95 × best number of the new cell', 28, INK)
            c.text(686, 214, '0.95 × (' + m2(X['best']) + ')', 40, INK, True)
            c.text(1010, 212, '=', 40, GRY, True)
            c.text(1174, 214, m2(news), 40, GRN, True, 'r')
        if ph >= 3:
            c.arrow(XX(old), yl, XX(cur) + 1, yl, THINK, 7, 20) if XX(cur) - XX(old) > 24 else None
            c.circ(XX(cur), yl, 15, fill=THINK)
            c.text(XX(cur), yl - 34, m2(cur), 40, THINK, True, 'c')
            c.text(XX(cur), yl - 78, 'the table now says', 28, THINK, False, 'c')
        T_ = ('1  Look up: how many points are expected?', '2  Do it. The arm swings on.', '3  Add up what really happened.', '4  Move the number one fifth of the way.')[ph]
        c.text(500, 560, T_, 34, INK, True)
        return c.arr()

    fr = [pic(0)] * 16 + [pic(1, k / 7) for k in range(8)] + [pic(2)] * 26 + [pic(3, k / 9) for k in range(10)]
    write_gif(fr, GIF + 'D2_part1_topic1_step.gif', 10, 96, dither='none', hold_last=28)

# FIGURE D2_part1_topic6_fit.gif
#        D2, part 1 "What is a network?" | topic D2.6 From table to network
if do('fit'):
    F = np.load(R2 + 'intermediate/picture_fit.npz')
    X = lambda d: 560 + 620 * (d + 180) / 360
    Y = lambda v: 140 - 380 * v / 13
    fr = []
    for k, (st, cu) in enumerate(zip(F['steps'], F['curves'])):
        c = Cv(W, H)
        panel(c, 0, 440, H, 'A network', 'numbers in, sums, numbers out')
        xs, ys = [70, 170, 270, 370], [[250, 370], [190, 270, 350, 430], [190, 270, 350, 430], [310]]
        rg = np.random.default_rng(1)
        for L in range(3):
            for a in ys[L]:
                for b in ys[L + 1]:
                    s = rg.normal() * (0.4 + 0.6 * min(1, st / 60))
                    c.line([(xs[L], a), (xs[L + 1], b)], ACT if s > 0 else THINK, 1.5 + 3 * min(1.5, abs(s)), 0.55)
        for L in range(4):
            for y in ys[L]:
                c.circ(xs[L], y, 21, fill=(SENSE, WHITE, WHITE, AMB)[L], stroke=INK, w=3)
        c.text(70, 490, 'angle', 28, SENSE, True, 'c')
        c.text(370, 490, 'points', 28, RWD, True, 'c')
        c.text(220, 540, 'every line is a weight,', 28, INK, False, 'c')
        c.text(220, 574, 'a number that training changes', 28, INK, False, 'c')
        panel(c, 460, 780, H, f'After {int(st):,} steps of training' if st else 'Before the training', 'points that will follow, arm at rest')
        for v in (0, -4, -8, -12):
            c.line([(560, Y(v)), (1200, Y(v))], LINE, 3)
            c.text(544, Y(v) + 9, m2(v, 0), 26, GRY, False, 'r')
        for d, t in ((-180, 'hanging'), (-90, 'level'), (0, 'standing'), (90, 'level'), (180, 'hanging')):
            c.text(min(1176, max(596, X(d))), 566, t, 26, GRY, False, 'c')
        seg = []
        for d, v in list(zip(F['fine'], cu)) + [(180, 99)]:  # a curve that leaves the picture is not drawn outside
            if -13.4 < v < 1.0:
                seg.append((X(d), Y(v)))
            else:
                if len(seg) > 1:
                    c.line(seg, THINK, 7)
                seg = []
        for d, v, u in zip(F['deg'], F['V'], F['use']):
            if u:
                c.circ(X(d), Y(v), 8, fill=INK)
            else:
                c.circ(X(d), Y(v), 8, fill=WHITE, stroke=INK, w=3)
        c.circ(500, 606, 8, fill=INK)
        c.text(518, 615, 'learned from these', 27, INK)
        c.circ(800, 606, 8, fill=WHITE, stroke=INK, w=3)
        c.text(818, 615, 'never shown to the network', 27, INK)
        fr += [c.arr()] * (6 if st == 0 else 2 if st <= 60 else 3)
    write_gif(fr, GIF + 'D2_part1_topic6_fit.gif', 10, 96, dither='none', hold_last=20)

# FIGURE D2_part1_topic7_boat.gif
#        D2, part 1 "A boat that never arrived" | topic D2.7 Rewards and old data
if do('boat'):
    WAT, LND, BUOY = (0.80, 0.90, 0.94), (0.87, 0.89, 0.83), AMB
    lag = (930, 300)
    R0 = 118
    tg = [PI / 2, PI / 2 + 2 * PI / 3, PI / 2 + 4 * PI / 3]
    fr = []
    N = 96

    def boat(c, x, y, h, col, s=30):
        d, n = (math.cos(h), -math.sin(h)), (math.sin(h), math.cos(h))
        pt = lambda a, b: (x + s * (a * d[0] + b * n[0]), y + s * (a * d[1] + b * n[1]))
        poly(c, [pt(1.3, 0), pt(0.5, 0.55), pt(-1, 0.5), pt(-1, -0.5), pt(0.5, -0.55)], col)
        c.circ(*pt(-0.25, 0), s * 0.26, fill=WHITE)

    for k in range(N):
        c = Cv(W, H)
        c.rrect(0, 0, W, H, 18, fill=LND)
        # the course: a river from the start to the finish, and a lagoon beside it
        c.line([(40, 480), (240, 480), (420, 400), (560, 360), (700, 420), (860, 520), (1060, 540), (1200, 540)], WAT, 150)
        c.circ(*lag, 190, fill=WAT)
        c.line([(800, 420), (870, 380)], WAT, 120)
        c.line([(1120, 466), (1120, 614)], INK, 12)
        for j in range(6):
            c.line([(1120, 466 + j * 25), (1120, 478 + j * 25)], WHITE, 12)
        c.text(1120, 448, 'finish', 30, INK, True, 'c')
        c.text(70, 448 - 60, 'start', 30, INK, True)
        for x, y in ((330, 445), (610, 372)):
            c.circ(x, y, 15, fill=BUOY, stroke=INK, w=3)
        turn = 2 * PI * k / (N / 3)  # three circles in the film
        p = -PI / 2 + turn
        n = 0
        for t in tg:
            dist = (p - t) % (2 * PI)
            gone = dist < 1.6
            c.circ(lag[0] + R0 * math.cos(t), lag[1] - R0 * math.sin(t), 15, fill=(0.93, 0.90, 0.80) if gone else BUOY, stroke=GRY if gone else INK, w=3)
        hits = sum(int(((p - t) + 4 * PI) // (2 * PI)) for t in tg)
        base = sum(int(((-PI / 2 - t) + 4 * PI) // (2 * PI)) for t in tg)
        for m in range(1, 9):
            q = p - m * 0.10
            c.circ(lag[0] + R0 * math.cos(q), lag[1] - R0 * math.sin(q), 9 - m * 0.7, fill=WHITE, a=0.8 - m * 0.08)
        boat(c, lag[0] + R0 * math.cos(p), lag[1] - R0 * math.sin(p), p + PI / 2, ACT)
        c.rrect(40, 36, 420, 150, 16, fill=WHITE)
        c.text(66, 84, 'targets hit', 30, GRY)
        c.text(434, 90, str(2 + hits - base), 54, GRN, True, 'r')
        c.text(66, 150, 'finish line crossed', 30, GRY)
        c.text(434, 156, '0', 54, ACT, True, 'r')
        c.text(40, 612, 'our own sketch', 26, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part1_topic7_boat.gif', 12, 64, dither='none')

# FIGURE D2_part1_topic7_hand.png
#        D2, part 1 "A hand that only looked like grasping" | topic D2.7 Rewards and old data
if do('hand'):
    c = Cv(W, H)
    panel(c, 0, 610, H, 'What the judge saw', 'the picture of the camera')
    panel(c, 630, 610, H, 'What was there', 'the same moment from the side')
    # left: a gripper from the front, the ball seems to be between the fingers
    c.rrect(60, 100, 490, 440, 12, fill=WHITE)
    c.line([(60, 470), (550, 470)], LINE, 5)
    c.circ(305, 408, 62, fill=GRN)
    c.rrect(281, 100, 48, 130, 8, fill=GRY)
    c.rrect(205, 222, 200, 44, 10, fill=INK)
    c.rrect(205, 250, 34, 170, 10, fill=INK)
    c.rrect(371, 250, 34, 170, 10, fill=INK)
    c.text(305, 588, 'answer: “It grasps the ball.”', 32, GRN, True, 'c')
    # right: from the side: camera, gripper, gap, ball
    c.line([(670, 470), (1200, 470)], LINE, 5)
    c.rrect(676, 336, 70, 52, 8, fill=SENSE)
    poly(c, [(746, 350), (770, 338), (770, 386), (746, 374)], SENSE)
    c.line([(710, 388), (690, 470)], GRY, 5)
    c.line([(710, 388), (732, 470)], GRY, 5)
    c.line([(772, 350), (1150, 250)], SENSE, 3, 1, [10, 10])
    c.line([(772, 374), (1150, 480)], SENSE, 3, 1, [10, 10])
    c.text(711, 318, 'camera', 28, SENSE, True, 'c')
    c.rrect(872, 100, 36, 130, 8, fill=GRY)
    c.rrect(866, 222, 48, 44, 8, fill=INK)
    c.rrect(873, 250, 34, 170, 10, fill=INK)
    c.text(890, 512, 'gripper', 28, INK, True, 'c')
    c.circ(1085, 408, 62, fill=GRN)
    c.text(1085, 512, 'ball', 28, GRN, True, 'c')
    c.arrow(1018, 408, 916, 408, ACT, 5, 18)
    c.arrow(916, 408, 1018, 408, ACT, 5, 18)
    c.text(967, 388, 'gap', 28, ACT, True, 'c')
    c.text(935, 588, 'It does not touch the ball.', 32, ACT, True, 'c')
    cv2.imwrite(AS + 'D2_part1_topic7_hand.png', c.arr()[..., ::-1])

# FIGURE D2_part1_topic8_imagined.gif
#        D2, part 1 "Learn how the world answers" | topic D2.8 Learning a model
if do('imagined'):
    import jax.numpy as jnp
    from D2_part1_world_model import dream, real

    M = {k: pickle.load(open(R2 + f'intermediate/picture_model{k}.pkl', 'rb')) for k in (3, 10)}
    med = json.load(open(R2 + 'D2_part1_world_model_many.json'))
    rng = np.random.default_rng(5)
    best = None
    for tr in range(400):  # a start and a plan whose errors are close to the middle of all tests
        s0 = (jnp.array(rng.uniform(-3, 3)), jnp.array(rng.uniform(-6, 6)))
        u = jnp.array(np.repeat(rng.integers(-1, 2, 10), 4) * 2.0)
        R = np.r_[float(s0[0]), np.array(real(s0, u)[0])]
        D = {k: np.r_[float(s0[0]), np.array(dream(M[k], s0, u)[0])] for k in M}
        e = {k: np.degrees(np.abs(D[k] - R)) for k in M}
        cost = sum(abs(math.log((e[k][i] + 0.3) / (med[str(k)]['err'][i - 1] + 0.3))) for k in M for i in (20, 30, 40))
        if best is None or cost < best[0]:
            best = (cost, R, D, e)
    _, R, D, e = best
    print('errors after 1 and 2 s', {k: (round(e[k][20], 1), round(e[k][40], 1)) for k in e}, 'middle of all tests', {k: (med[str(k)]['err'][19], med[str(k)]['err'][39]) for k in M})
    fr = []
    for t in np.arange(0, 40.01, 0.5):
        c = Cv(W, H)
        for j, k in enumerate((3, 10)):
            x = j * 630
            panel(c, x, 610, H, f'Learned from {k} seconds of practice', 'grey: the arm.  Violet: what the network predicts')
            i = min(39, int(t))
            f_ = t - i
            a = R[i] + (R[i + 1] - R[i]) * f_
            b = D[k][i] + (D[k][i + 1] - D[k][i]) * f_
            arm(c, (x + 305, 340), 185, a - PI / 2, GRY, None, 1, True, 0.12, (0.62, 0.68, 0.73))
            arm(c, (x + 305, 340), 185, b - PI / 2, THINK, None, 0.75, False, 0.05, (0.62, 0.57, 0.90))
            c.text(x + 24, H - 28, f'{t * 0.05:.1f} s ahead', 34, INK, True)
            c.text(x + 586, H - 28, f'{abs(math.degrees(a - b)):.0f}° apart', 34, ACT if abs(math.degrees(a - b)) >= 3 else GRN, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'D2_part1_topic8_imagined.gif', 12, 64, dither='none', hold_last=18)

# FIGURE D2_part1_G1_sweeps.png
#        D2, part 1, Go deeper D2.G1 "Solving it for the arm"
if do('sweeps'):
    from D2_part1_deeper_numbers import sweep

    NA, NW = 180, 121
    V = np.zeros((NA, NW))
    keep = {}
    for k in range(1, 101):
        V = sweep(V, NA, NW, 12.0)
        if k in (1, 10, 20, 100):
            keep[k] = V.copy()
    c = Cv(W, H)
    c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
    arr = c.arr()
    for i, k in enumerate((1, 10, 20, 100)):
        im = (heat((keep[k] + 20) / 20).transpose(1, 0, 2)[::-1] * 255).astype(np.uint8)
        im = cv2.resize(im, (520, 206), interpolation=cv2.INTER_LINEAR)
        paste(arr, im, 60 + (i % 2) * 600, 66 + (i // 2) * 304)
    c = from_arr(arr)
    for i, k in enumerate((1, 10, 20, 100)):
        x, y = 60 + (i % 2) * 600, 66 + (i // 2) * 304
        c.text(x, y - 14, f'after {k} sweep' + ('s' if k > 1 else ''), 30, INK, True)
        c.text(x + 520, y - 14, 'hanging still: ' + m2(keep[k][0, NW // 2], 1), 27, GRY, False, 'r')
        c.text(x, y + 232, 'hanging', 24, GRY)
        c.text(x + 260, y + 232, 'standing', 24, GRY, False, 'c')
        c.text(x + 520, y + 232, 'hanging', 24, GRY, False, 'r')
    print({k: round(v[0, NW // 2], 2) for k, v in keep.items()})
    cv2.imwrite(AS + 'D2_part1_G1_sweeps.png', c.arr()[..., ::-1])
