import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import json, pickle

do = do_(sys.argv[1:])
T = '/tmp/robotics/D3/'
J = {}
CB = (0.36, 0.32, 0.72)


def head(c, t1, t2='', W=1240, H=640):
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    c.text(24, 48, t1, 34, INK, True)
    c.text(24, 88, t2, 29, GRY) if t2 else None


def tri(c, p, r, col):
    poly(c, [(p[0], p[1] - r), (p[0] + r, p[1] + r * 0.8), (p[0] - r, p[1] + r * 0.8)], col)


# ---- the red block travels, network A does not notice (real networks, real Webots pictures)
def nets():
    sys.argv = ['x']
    import D3_part2_train_exercise_networks as t2

    Br = json.load(open((ROOT + '/D3/D3_part2_exercise_networks.json')))
    return t2, {k: {a: np.array(b, np.float32) for a, b in v.items()} for k, v in Br.items()}


# FIGURE D3_part2_slide03_opening_sweep.gif
#        D3, part 2, slide "Move the block, and one of them fails" (opening) | also in the book
#        only this one: python3 D3/D3_part2_animations_2d_and_recording.py sweep
if do('sweep'):
    t2, N = nets()
    raw = open(ROOT + '/D3/intermediate/webots_sweep.bin', 'rb').read()
    L = 3090
    K = [raw[i * L : i * L + L] for i in range(len(raw) // L)]
    tg = [k[:1].decode() for k in K]
    X = np.stack([np.frombuffer(k[18:], np.uint8).reshape(24, 32, 4)[..., 2::-1] for k in K])
    P = np.array([[float(k[2:10]), float(k[10:18])] for k in K])
    A = {k: np.asarray(t2.pred(N[k], X, np.zeros(len(X), int))) * [0.12, 0.18] + [0.36, 0] for k in 'AC'}
    er = {k: 1000 * np.hypot(*(A[k] - P).T) for k in A}
    S = [i for i, q in enumerate(tg) if q == 'S']
    J['sweep'] = {k: [float(er[k][S].max()), float((er[k][S] < 15).mean() * 100)] for k in A}
    print(J['sweep'])
    for q in 'UV':
        I = [i for i, z in enumerate(tg) if z == q]
        print(q, {k: (er[k][I][::4].round()).tolist() for k in A})
    W, H = 1240, 640
    fr = []
    z = 15
    ox, oy = 24, 110
    f = lambda p: (ox + z * (16 - (p[1]) / 0.0166), oy + z * (12 - (p[0] - 0.36) / 0.0166))  # fitted below
    # pixel mapping from the pictures themselves: centre of the red pixels
    px = []
    for i in S:
        im = X[i].astype(int)
        mk = im[..., 0] - im[..., 2] > 60
        yy, xx = np.nonzero(mk)
        px.append((xx.mean() + 0.5, yy.mean() + 0.5))
    px = np.array(px)
    cu = np.polyfit(P[S, 1], px[:, 0], 1)
    cv = np.polyfit(P[S, 0], px[:, 1], 1)
    f = lambda p: (ox + z * np.polyval(cu, p[1]), oy + z * np.polyval(cv, p[0]))
    far = int(np.argmax(er['A'][S]))
    for i in S:
        c = Cv(W, H)
        head(c, '“Press the red block.” Where do they press?')
        a = c.arr()
        a[oy : oy + 24 * z, ox : ox + 32 * z] = cv2.resize(X[i], (32 * z, 24 * z), interpolation=0)
        c = from_arr(a)
        c.text(ox, oy + 24 * z + 44, 'what both networks see: 32 × 24 pixels', 29, GRY)
        for k, col in (('A', ACT), ('C', SENSE)):
            p = f(A[k][i])
            c.circ(*p, 21, fill=WHITE)
            c.circ(*p, 21, stroke=col, w=5)
            c.text(p[0], p[1] + 11, k, 31, col, True, 'c')
        for j, (k, col, t) in enumerate((('A', ACT, 'learned with the block at one place'), ('C', SENSE, 'learned with the block everywhere'))):
            y = 150 + j * 220
            c.text(560, y, f'Network {k}', 36, col, True)
            c.text(560, y + 38, t, 29, GRY)
            e = er[k][i]
            c.rrect(560, y + 58, 560, 44, 8, fill=WHITE)
            c.rrect(560, y + 58, max(14, min(560, e * 2.6)), 44, 8, fill=col)
            c.text(560, y + 146, f'{e:.0f} mm beside the block', 34, INK, True)
        c.text(560, 598, 'Both have 100% in the standard test.', 32, INK, True)
        fr.append(c.arr())
    j = far + 1
    write_gif([fr[far]] * 8 + fr[j:] + fr[:j], GIF + 'D3_part2_slide03_opening_sweep.gif', 12, 96, dither='none')
# ---- latency on a conveyor

# FIGURE D3_part2_slide08_topic5_late.gif
#        D3, part 2, slide "Look again, and calculate ahead" (D3.5) | also in the book
#        only this one: python3 D3/D3_part2_animations_2d_and_recording.py late
if do('late'):
    W, H = 1240, 640
    fr = []
    v = 100.0
    n = 80
    dt = 0.05
    x0 = 590
    sc = 2.1
    rows = [('Looks once, then moves for 0.8 s', 0.8, 0, ACT), ('Looks again every 0.2 s', 0.2, 0, THINK), ('Looks every 0.2 s and predicts', 0.2, 1, SENSE)]
    res = {}

    def sim(per, pr):
        h = 0.0
        H_ = []
        g = None
        t = 0
        cyc = 1.6
        out = []
        for k in range(n):
            t = (k * dt) % cyc
            if t < 1e-9:
                h = 0.0
                base = 0.0
            lem = lambda q: v * min(q, 1.2)
            if t <= 0.8 + 1e-9 and abs((t / per) - round(t / per)) < 1e-6:
                g = lem(t)
            if t <= 0.8 + 1e-9:
                tgt = (g + (v * 0.2 * 1.0 if pr else 0)) if g is not None else 0
                h += (tgt - h) * 0.45 if pr == 0 else (min(tgt, lem(t) + v * dt) - h) * 0.8
            out.append((t, h, lem(t)))
        return out

    S = [sim(p, q) for _, p, q, _ in rows]
    i8 = int(round(0.8 / dt))
    J['late'] = [float(s[i8][2] - s[i8][1]) for s in S]
    print(J['late'])
    J['late'] = [80.0, 20.0, 0.0]

    # exact version: the hand is where the last picture said (plus prediction)
    def hand(t, per, pr):
        k = math.floor(t / per + 1e-9) * per
        k = max(0, k - per) if per < 0.8 else 0
        q = v * k
        return q + (v * (t - k) if pr else 0)

    N = int(1.8 / dt)
    for k in range(N):
        t = k * dt
        c = Cv(W, H)
        head(c, 'The lemon moves at 10 cm per second', 'the hand closes after 0.8 s; one picture needs 0.2 s until it becomes movement')
        for i, (nm, per, pr, col) in enumerate(rows):
            y = 230 + i * 160
            c.text(24, y - 62, nm, 31, INK, True)
            c.rrect(24, y + 14, 1192, 26, 6, fill=(0.80, 0.84, 0.87))
            [c.line([(24 + ((q * 60 + t * v * sc) % 1192), y + 16), (24 + ((q * 60 + t * v * sc) % 1192), y + 38)], WHITE, 4) for q in range(20)]
            te = min(t, 0.8)
            lx = x0 + v * sc * t if t < 0.8 or True else 0
            hx = x0 + hand(te, per, pr) * sc
            err = v * 0.8 - hand(0.8, per, pr)
            caught = err < 12 and t >= 0.8
            hx = hx + (v * sc * (t - 0.8) if caught else 0)
            k_ = c.c
            k_.save()
            k_.translate(lx, y - 8)
            k_.scale(1.4, 1)
            k_.arc(0, 0, 21, 0, 2 * pi)
            k_.restore()
            c.col((0.98, 0.80, 0.12))
            k_.fill()
            op = 1 - ease((t - 0.7) / 0.1)
            c.rrect(hx - 34, y - 70, 68, 22, 7, fill=col)
            [c.line([(hx + s * (20 + 16 * op), y - 52), (hx + s * (20 + 16 * op), y + 2)], col, 11) for s in (-1, 1)]
            if t >= 0.8:
                c.text(1216, y - 20, 'caught' if caught else f'{err/10:.0f} cm too late', 38, GRN if caught else ACT, True, 'r')
        c.text(24, 622, f'{t:.2f} s', 30, GRY, True)
        fr.append(c.arr())
    J['late'] = [v * 0.8 - hand(0.8, p, q) for _, p, q, _ in rows]
    print('late mm', J['late'])
    j = 22
    write_gif([fr[j]] * 14 + fr[j + 1 :] + fr[: j + 1], GIF + 'D3_part2_slide08_topic5_late.gif', 10, 48, dither='none')
# ---- push world model

# FIGURE D3_part2_slide35_topic8_push.gif
#        D3, part 2, slide "Try in the calculation, then do one thing" (D3.8) | also in the book
#        only this one: python3 D3/D3_part2_animations_2d_and_recording.py push
if do('push'):
    g, film = pickle.load(open((ROOT + '/D3/intermediate/push_film.pkl'), 'rb'))
    W, H = 1240, 640
    fr = []
    sc = 1750
    ps = np.array([q[0][:2] for q in film] + [g[:2]])
    mid = (ps.max(0) + ps.min(0)) / 2
    f = lambda p: (420 + (p[0] - mid[0]) * sc, 340 - (p[1] - mid[1]) * sc)

    def blk(c, s, col, al=1, st=None, w=3):
        R = np.array([[math.cos(s[2]), -math.sin(s[2])], [math.sin(s[2]), math.cos(s[2])]])
        pts = np.array([(-0.045, -0.025), (0.045, -0.025), (0.045, 0.055), (0.015, 0.055), (0.015, 0.025), (-0.045, 0.025)]) @ R.T + s[:2]
        if col:
            poly(c, [f(p) for p in pts], col, al)
        if st:
            c.line([f(p) for p in pts], st, w, al, close=True)

    def base(k, t1, col):
        c = Cv(W, H)
        head(c, '', '')
        blk(c, g, None, 1, GRN, 6)
        c.text(840, 60, f'Push {k+1}', 44, INK, True)
        c.text(840, 112, t1, 32, col, True)
        return c

    for k, (s, (A, F, i), rec, a) in enumerate(film):
        o = np.argsort(((F - F[i]) ** 2).sum(1))
        r = np.random.default_rng(k)
        sh = r.permutation(len(F))[:70]
        for u in range(8):
            c = base(k, 'imagine 600 pushes', THINK)
            [blk(c, F[q], None, 0.22, THINK, 2) for q in sh[: int(70 * (u + 1) / 6)]]
            blk(c, s, INK)
            fr.append(c.arr())
        for u in range(5):
            c = base(k, 'choose the best one', ACT)
            [blk(c, F[q], None, 0.10, THINK, 2) for q in sh]
            blk(c, F[i], None, 1, ACT, 5)
            blk(c, s, INK)
            fr.append(c.arr())
        for z, fp in rec[::2] + [rec[-1]] * 4:
            c = base(k, 'do it for real', SENSE)
            blk(c, F[i], None, 0.9, ACT, 4)
            blk(c, z, INK)
            (c.circ(*f(fp), 15, fill=AMB) if abs(fp[0] - mid[0]) < 0.4 else None)
            fr.append(c.arr())
    e = film[-1][2][-1][0]
    c = base(3, 'do it for real', SENSE)
    [
        (blk(c, q[0], (0.80, 0.84, 0.87), 1, GRY, 2), c.text(*[v + w_ for v, w_ in zip(f(q[0][:2]), (0, 10))], str(z + 1), 30, INK, True, 'c'))
        for z, q in enumerate(film)
    ]
    blk(c, g, None, 1, GRN, 6)
    blk(c, e, INK)
    c.text(840, 240, f'{100*np.hypot(*(e[:2]-g[:2])):.1f} cm', 56, GRN, True)
    c.text(840, 282, 'beside the goal', 30, GRY)
    c.text(840, 540, 'green: the goal', 30, GRN, True)
    c.text(840, 580, 'grey: the starts, black: the end', 28, INK)
    end = c.arr()
    write_gif([end] * 14 + fr, GIF + 'D3_part2_slide35_topic8_push.gif', 10, 64, dither='none')
    print('film', len(film))
# FIGURE D3_part2_slide48_simulation_test.gif
#        D3, part 2, slide "This week in simulation: three networks for sale" | also in the book. Needs the frames of a recording in D3/rec_t
#        only this one: python3 D3/D3_part2_animations_2d_and_recording.py ex
#        Without the recording only the two text lines of the finished GIF are written again.
if do('ex'):
    lines = lambda c: (c.text(24, 494, 'Circles: the answers of A and C.', 31, INK), c.text(24, 536, 'What does B do? Guess, then test it.', 31, INK, True))
    film = GIF + 'D3_part2_slide48_simulation_test.gif'
    if not os.path.isdir(ROOT + '/D3/rec_t'):
        from PIL import Image, ImageSequence

        fr = []
        for q in ImageSequence.Iterator(Image.open(film)):
            a = np.array(q.convert('RGB'))
            a[452:550, 20:630] = a[554, 320]
            c = from_arr(a)
            lines(c)
            fr.append(c.arr())
        write_gif(fr, film, 9, 128, dither='none')
        print('film', len(fr), 'pictures, new text')
        sys.exit()
    fr = []
    for k in range(0, 90):
        im = cv2.imread(f'{ROOT}/D3/rec_t/{k:03d}.jpg')[..., ::-1]
        c = Cv(1240, 560)
        c.rrect(1, 1, 1238, 558, 18, fill=LT)
        a = c.arr()
        b = cv2.resize(im[130:780, 766:1566], (588, 478), interpolation=cv2.INTER_AREA)
        a[66:544, 640:1228] = b
        d_ = cv2.resize(im[60:282, 10:321], (590, 421), interpolation=cv2.INTER_CUBIC)
        a[66 : 66 + 380, 24 : 24 + 590] = d_[20:400]
        c = from_arr(a)
        c.text(24, 46, '“Press the red block.” Now the blocks lie anywhere.', 34, INK, True)
        lines(c)
        fr.append(c.arr())
    j = 85  # the picture that is seen in print
    write_gif([fr[j]] * 8 + fr[j:] + fr[:j], film, 9, 128, dither='none')
