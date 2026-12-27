"""Tracking people (C3.8), EKF animation, some openers. python3 C3/C3_part2_ekf_and_tracking.py ekf track occ assocnum o2 o3 o8
The numbers of the slides come from C3_part2_numbers.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import json
from scipy.optimize import linear_sum_assignment

do = do_(sys.argv[1:])
PF = ROOT + '/C3/C3_part2_ekf_and_tracking.json'
J = json.load(open(PF)) if os.path.exists(PF) else {}
T_ = (0.27, 0.78, 0.80)
O_ = (0.96, 0.45, 0.28)
V_ = (0.60, 0.55, 0.92)
GR = (0.55, 0.63, 0.70)
PC = [SENSE, ACT, THINK, (0.85, 0.55, 0.05), GREEN, (0.18, 0.44, 0.86), (0.75, 0.25, 0.55), (0.45, 0.30, 0.18)]
wr = lambda n, c: cv2.imwrite(AS + n, (c if isinstance(c, np.ndarray) else c.arr())[..., ::-1])


def ell(c, o, big, small, tn, s, col, w=5, fill=0.16, flip=True):
    q = np.linspace(0, 2 * pi, 60)
    p = [
        (
            o[0] + s * (big * math.cos(a) * math.cos(tn) - small * math.sin(a) * math.sin(tn)),
            o[1] - s * (big * math.cos(a) * math.sin(tn) + small * math.sin(a) * math.cos(tn)),
        )
        for a in q
    ]
    poly(c, p, col, fill) if fill else None
    c.line(p, col, w, close=True)


BE = [(-3.0, -2.0), (3.0, -2.0), (3.0, 2.0), (-3.0, 2.0)]
if do('ekf') or do('o3'):
    import io, contextlib
    from C3_part2_exercise_without_webots import run as ek

    with contextlib.redirect_stdout(io.StringIO()):
        A_ = ek()
        B_ = ek(USE_BEACONS=True)

# FIGURE C3_part2_slide23_topic3_ekf.gif
#        C3, part 2, topic C3.3 The Kalman filter
#        only this one: python3 C3/C3_part2_ekf_and_tracking.py ekf
if do('ekf'):
    W, H = 1240, 560
    fr = []
    s = 82
    n = len(A_)
    idx = list(range(6, n, 6))
    for k in idx:
        c = Cv(W, H, PBf)
        for j, (tr, nm) in enumerate(((A_, 'only the wheels'), (B_, 'wheels and beacons'))):
            x0 = j * 625
            panel(c, x0, 612, H, nm, '', INK)
            T = lambda x, y: (x0 + 306 + s * x, 318 - s * y)
            c.c.save()
            c.c.rectangle(x0 + 3, 62, 606, H - 66)
            c.c.clip()
            if j:
                [(c.circ(*T(*b), 11, fill=THINK), c.circ(*T(*b), 19, stroke=THINK, w=3)) for b in BE]
            c.line([T(q[0], q[1]) for q in tr[max(0, k - 150) : k + 1]], SENSE, 4, 0.55)
            c.line([T(q[2], q[3]) for q in tr[max(0, k - 150) : k + 1]], ACT, 4, 0.55)
            q = tr[k]
            ell(c, T(q[2], q[3]), q[4], q[5], q[6], s, THINK)
            c.circ(*T(q[2], q[3]), 10, fill=ACT)
            a = tr[k - 1]
            c.bot(*T(q[0], q[1]), -math.atan2(q[1] - a[1], q[0] - a[0]), 16)
            c.c.restore()
            e = math.hypot(q[0] - q[2], q[1] - q[3])
            c.text(x0 + 588, 46, f'wrong by {100*e:.0f} cm', 32, ACT if e > 0.3 else GREEN, True, 'r')
        c.text(24, H - 18, f'{k*.096:.0f} s', 28, GRY)
        fr.append(c.arr())
    e = lambda tr: [math.hypot(q[0] - q[2], q[1] - q[3]) for q in tr]
    J['ekf'] = dict(a=float(np.mean(e(A_)[20:])), b=float(np.mean(e(B_)[20:])), amax=max(e(A_)), bmax=max(e(B_)), enda=e(A_)[-1])
    print(J['ekf'], len(fr))
    j = int(len(fr) * 0.72)
    write_gif(fr, GIF + 'C3_part2_slide23_topic3_ekf.gif', 12, 64, dither='none', hold_last=12)
# ---------- people
RW, RH = 10.0, 6.0
PIL = (5.0, 3.0, 0.55)


def world(T=30, n=5, seed=0, dt=0.1):
    r = np.random.default_rng(seed)
    N = int(T / dt)
    X = np.zeros((N, n, 2))
    for i in range(n):
        p = np.array([r.uniform(0.5, RW - 0.5), r.uniform(0.5, RH - 0.5)])
        g = np.array([r.uniform(0.4, RW - 0.4), r.uniform(0.4, RH - 0.4)])
        v = np.zeros(2)
        sp = r.uniform(0.8, 1.3)
        for k in range(N):
            d = g - p
            L = np.hypot(*d)
            if L < 0.35:
                g = np.array([r.uniform(0.4, RW - 0.4), r.uniform(0.4, RH - 0.4)])
            w = d / max(L, 0.01) * sp
            q = p - np.array(PIL[:2])
            D = np.hypot(*q)
            if D < PIL[2] + 0.45:
                w = w + q / D * 1.2 * (PIL[2] + 0.45 - D) / 0.45 + np.array([-q[1], q[0]]) / D * 0.6
            v += (w - v) * 0.15
            p = p + v * dt
            X[k, i] = p
    return X


CAM = np.array([5.0, -1.5])


def hidden(p, others):
    """seen from the camera below the room: behind the pillar or behind another person"""

    def blk(c, rad):
        d = p - CAM
        L = np.hypot(*d)
        u = d / L
        e = c - CAM
        a = e @ u
        return 0.1 < a < L - 0.15 and abs(e[0] * u[1] - e[1] * u[0]) < rad

    return blk(np.array(PIL[:2]), PIL[2]) or any(blk(o, 0.16) for o in others)


def detect(X, seed, miss=0.10, ghost=0.12, sig=0.08):
    r = np.random.default_rng(seed + 1000)
    O = []
    for k in range(len(X)):
        D = []
        for i in range(X.shape[1]):
            hid = hidden(X[k, i], [X[k, j] for j in range(X.shape[1]) if j != i])
            if hid or r.random() < miss:
                continue
            D.append((X[k, i] + r.normal(size=2) * sig, r.uniform(0.6, 0.95), i))
        if r.random() < ghost:
            D.append((np.array([r.uniform(0.3, RW - 0.3), r.uniform(0.3, RH - 0.3)]), r.uniform(0.3, 0.7), -1))
        O.append(D)
    return O


class Tk:
    n = 0

    def __init__(s, z):
        s.x = np.array([z[0], z[1], 0, 0])
        s.P = np.diag([0.02, 0.02, 1.0, 1.0])
        s.hit = 1
        s.miss = 0
        s.id = None
        s.tr = [z.copy()]

    def pred(s, dt=0.1, q=1.2):
        F = np.eye(4)
        F[0, 2] = F[1, 3] = dt
        s.x = F @ s.x
        G = np.array([[dt * dt / 2, 0], [0, dt * dt / 2], [dt, 0], [0, dt]])
        s.P = F @ s.P @ F.T + G @ G.T * q * q

    def upd(s, z, r=0.08):
        S = s.P[:2, :2] + np.eye(2) * r * r
        K = s.P[:, :2] @ np.linalg.inv(S)
        s.x = s.x + K @ (z - s.x[:2])
        s.P = s.P - K @ s.P[:2]
        s.hit += 1
        s.miss = 0


def track(O, mode='kf', keep=20, gate=1.1):
    """mode last: greedy to the last position; kf: Kalman + Hungarian"""
    T = []
    out = []
    nid = 0
    for D in O:
        for t in T:
            if mode == 'kf':
                t.pred()
        Z = [d[0] for d in D]
        pairs = []
        if T and Z:
            C = np.array([[np.hypot(*(t.x[:2] - z)) for z in Z] for t in T])
            lim = np.array([[min(1.6, 0.35 + 3 * math.sqrt(t.P[0, 0]))] for t in T]) if mode == 'kf' else np.full((len(T), 1), 0.6)
            if mode == 'kf':
                a, b = linear_sum_assignment(np.where(C < lim, C, 50.0))
                pairs = [(i, j) for i, j in zip(a, b) if C[i, j] < lim[i, 0]]
            else:
                C2 = C.copy()
                while C2.min() < 0.6:
                    i, j = np.unravel_index(C2.argmin(), C2.shape)
                    pairs.append((i, j))
                    C2[i] = 99
                    C2[:, j] = 99
        ui = {i for i, _ in pairs}
        uj = {j for _, j in pairs}
        for i, j in pairs:
            if mode == 'kf':
                T[i].upd(Z[j])
            else:
                T[i].x[:2] = Z[j]
                T[i].hit += 1
                T[i].miss = 0
        for i, t in enumerate(T):
            if i not in ui:
                t.miss += 1
        for j in range(len(Z)):
            if j not in uj:
                T.append(Tk(Z[j]))
        kp = keep if mode == 'kf' else 3
        T = [t for t in T if t.miss <= (kp if t.id is not None else 1)]
        for t in T:
            if t.id is None and t.hit >= 3:
                nid += 1
                t.id = nid
            t.tr.append(t.x[:2].copy())
        out.append([(t.id, t.x.copy(), t.P.copy(), t.miss) for t in T if t.id is not None])
    return out, nid


def score(X, out):
    """mistakes as in the CLEAR scores: a pair of the last picture stays together while it is closer than 50 cm, the rest is assigned anew"""
    sw = 0
    last = {}  # the last number of each person
    pair = {}  # the pairs of the last picture
    missd = 0
    gh = []  # tracks without a person of their own, for every picture
    tot = 0
    ids = set()
    for k in range(len(X)):
        L = out[k]
        tot += X.shape[1]
        C = np.array([[np.hypot(*(X[k, i] - l[1][:2])) for l in L] for i in range(X.shape[1])]) if L else np.zeros((X.shape[1], 0))
        ok = [(i, j) for i in range(X.shape[1]) for j, l in enumerate(L) if pair.get(i) == l[0] and C[i, j] < 0.5]
        ri = [i for i in range(X.shape[1]) if i not in {q[0] for q in ok}]
        rj = [j for j in range(len(L)) if j not in {q[1] for q in ok}]
        if ri and rj:
            D = C[np.ix_(ri, rj)]
            a, b = linear_sum_assignment(np.where(D < 0.5, D, 100.0))
            ok += [(ri[i], rj[j]) for i, j in zip(a, b) if D[i, j] < 0.5]
        pair = {i: L[j][0] for i, j in ok}
        missd += X.shape[1] - len(ok)
        gh.append(len(L) - len(ok))
        for i, j in ok:
            d = L[j][0]
            ids.add(d)
            if i in last and last[i] != d:
                sw += 1
            last[i] = d
    return dict(switch=sw, miss=missd / tot, ghost=sum(gh) / len(X), ids=len(ids), ghosts=gh)


def room(c, ox, oy, s, dark=False):
    T = lambda p: (ox + s * p[0], oy - s * p[1])
    c.rrect(ox, oy - s * RH, s * RW, s * RH, 12, fill=(0.17, 0.24, 0.30) if dark else WHITE, stroke=GR if dark else GRY, lw=4)
    c.circ(*T(PIL[:2]), PIL[2] * s, fill=(0.42, 0.50, 0.57) if dark else (0.55, 0.60, 0.65))
    return T


if do('track') or do('o8'):
    best = None
    for sd in range(20, 60):
        X = world(16, 5, sd)
        O = detect(X, sd)
        o1, n1 = track(O, 'last')
        o2, n2 = track(O, 'kf', 30)
        q1, q2 = score(X, o1), score(X, o2)
        v = (q2['switch'], -q1['switch'], n2)
        if best is None or v < best[0]:
            best = (v, sd, q1, q2, n1, n2)
    sd = best[1]
    print('track', best)
    J['track'] = dict(sd=sd, last={k: v for k, v in best[2].items() if k != 'ghosts'}, kf={k: v for k, v in best[3].items() if k != 'ghosts'}, n1=best[4], n2=best[5])
    X = world(16, 5, sd)
    O = detect(X, sd)
    o1, n1 = track(O, 'last')
    o2, n2 = track(O, 'kf', 30)

# FIGURE C3_part2_slide37_topic8_track.gif
#        C3, part 2, topic C3.8 Tracking people and objects
#        only this one: python3 C3/C3_part2_ekf_and_tracking.py track
if do('track'):
    W, H = 1240, 520
    s = 58
    fr = []
    seen1 = set()
    seen2 = set()
    h1 = {}
    h2 = {}
    for k in range(0, 160, 2):
        c = Cv(W, H, PBf)
        for j, (out, nm, seen, hist) in enumerate(((o1, 'nearest old position', seen1, h1), (o2, 'one filter per person', seen2, h2))):
            x0 = 20 + j * 620
            T = room(c, x0, 450, s)
            c.text(x0 + 4, 60, nm, 34, INK, True)
            for q in range(max(0, k - 1), k + 1):
                for l in out[q]:
                    seen.add(l[0])
                    hist.setdefault(l[0], []).append(tuple(l[1][:2]))
            for i in range(5):
                c.circ(*T(X[k, i]), 17, stroke=(0.70, 0.75, 0.79), w=4)
            for l in out[k]:
                col = PC[(l[0] - 1) % 8]
                p = T(l[1][:2])
                tr = [T(q) for q in hist[l[0]][-22:]]
                (c.line(tr, col, 5, 0.45) if len(tr) > 1 else None)
                c.circ(*p, 17, fill=col, a=1 if l[3] == 0 else 0.45)
                c.text(p[0], p[1] + 10, str(l[0]), 26, WHITE, True, 'c')
            c.text(x0 + 576, 60, f'numbers so far: {len(seen)}', 32, ACT if j == 0 else GREEN, True, 'r')
        c.text(24, 500, 'grey circles: the 5 real people.  colours and numbers: what the program says', 28, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C3_part2_slide37_topic8_track.gif', 9, 128, dither='none', hold_last=12)
    print('names', len(seen1), len(seen2))

# FIGURE C3_part2_slide40_topic8_occ.gif
#        C3, part 2, topic C3.8 Tracking people and objects
#        only this one: python3 C3/C3_part2_ekf_and_tracking.py occ
if do('occ'):
    W, H = 1240, 470
    r = np.random.default_rng(3)
    s = 118
    t = Tk(np.array([0.8, 1.75]))
    fr = []
    pv = np.array([1.15, 0.0])
    p = np.array([0.8, 1.75])
    lost = 0
    big = []
    J['occ'] = {}
    for k in range(74):
        p = p + pv * 0.1
        hid = 4.0 < p[0] < 6.1
        t.pred(q=0.6)
        z = None
        if not hid:
            z = p + r.normal(size=2) * 0.08
            t.upd(z)
            lost = 0
        else:
            lost += 1
        S = 2.448 * math.sqrt(t.P[0, 0])
        big.append((k, float(p[0]), lost, S, float(np.hypot(*(t.x[:2] - p)))))
        if k % 1 == 0:
            c = Cv(W, H, PBf)
            T = lambda q: (20 + s * q[0], H - 60 - s * q[1] + 30)
            c.rrect(20 + s * 4.0, 95, s * 2.1, 330, 10, fill=(0.55, 0.60, 0.65))
            c.text(20 + s * 5.05, 150, 'cupboard', 30, WHITE, True, 'c')
            q = T(t.x[:2])
            c.circ(q[0], q[1], S * s, fill=THINK, a=0.22)
            c.circ(q[0], q[1], S * s, stroke=THINK, w=5)
            c.circ(*T(p), 22, stroke=(0.35, 0.40, 0.45), w=5, a=0.9 if not hid else 0.35)
            c.circ(q[0], q[1], 15, fill=ACT)
            if z is not None:
                c.circ(*T(z), 8, fill=SENSE)
            c.text(30, 52, 'person number 7', 36, INK, True)
            c.text(W - 30, 52, ('not seen for %.1f s' % (lost * 0.1)) if hid else 'seen', 36, ACT if hid else GREEN, True, 'r')
            c.text(620, 52, f'95% circle: {100*S:.0f} cm', 36, THINK, True, 'c')
            fr.append(c.arr())
    m = max(big, key=lambda b: b[2])
    J['occ'] = dict(lost=m[2] * 0.1, pm=m[3], err=m[4])
    print('occ', J['occ'])
    i = [b[0] for b in big if b[2] == m[2]][0]
    write_gif(fr[i:] + fr[:i], GIF + 'C3_part2_slide40_topic8_occ.gif', 12, 96, dither='none')

# FIGURE C3_part2_slide39_topic8_assoc.png
#        C3, part 2, topic C3.8 Tracking people and objects
#        only this one: python3 C3/C3_part2_ekf_and_tracking.py assocnum
if do('assocnum'):
    C = np.array([[0.9, 2.1], [0.1, 1.1]])
    a = linear_sum_assignment(C)
    J['assoc'] = dict(greedy=2.2, best=float(C[a].sum()))
    print('assoc', a, C[a].sum())
    W, H = 1240, 360
    c = Cv(W, H, PBf)
    s = 330
    T = lambda x: 150 + s * x
    for j, (nm, pr, col, tot) in enumerate(
        (('nearest first', [(1, 0), (0, 1)], ACT, '0.1 + 2.1 = 2.2 m'), ('best together', [(0, 0), (1, 1)], GREEN, '0.9 + 1.1 = 2.0 m'))
    ):
        y = 112 + j * 160
        c.text(30, y - 52, nm, 32, col, True)
        c.text(W - 30, y - 52, tot, 32, col, True, 'r')
        tk = [0, 1.0]
        dt = [0.9, 2.1]
        for a, b in pr:
            x0, x1 = T(tk[a]), T(dt[b])
            d = 1 if x1 > x0 else -1
            yy = y + (-30 if (j == 0 and abs(x1 - x0) > 300) else 30 if j == 0 else 0)
            c.arrow(x0 + d * 26, yy if j == 0 and abs(x1 - x0) > 300 else y, x1 - d * 26, yy if j == 0 and abs(x1 - x0) > 300 else y, col, 6, 20)
        for q, x in enumerate(tk):
            c.circ(T(x), y, 24, fill=INK)
            c.text(T(x), y + 11, 'AB'[q], 30, WHITE, True, 'c')
        for x in dt:
            c.circ(T(x), y + 0, 24, stroke=SENSE, w=6)
    wr('C3_part2_slide39_topic8_assoc.png', c)
# FIGURE C3_part2_slide36_topic8_opener.gif
#        C3, part 2, topic C3.8 Tracking people and objects
#        only this one: python3 C3/C3_part2_ekf_and_tracking.py o8
if do('o8'):
    S = 760
    fr = []
    s = 68
    h = {}
    for k in range(0, 150, 3):
        c = Cv(S, S, DK)
        T = room(c, 40, 584, s, True)
        for q in range(max(0, k - 2), k + 1):
            for l in o2[q]:
                h.setdefault(l[0], []).append(tuple(l[1][:2]))
        for l in o2[k]:
            col = [T_, O_, V_, (0.95, 0.66, 0.23), (0.40, 0.76, 0.50), (0.45, 0.65, 0.98), (0.93, 0.50, 0.75), (0.8, 0.6, 0.45)][(l[0] - 1) % 8]
            tr = [T(q) for q in h[l[0]][-36:]]
            (c.line(tr, col, 6, 0.5) if len(tr) > 1 else None)
            p = T(l[1][:2])
            ell(c, p, 2.448 * math.sqrt(l[2][0, 0]), 2.448 * math.sqrt(l[2][1, 1]), 0, s, col, 3, 0.15)
            c.circ(*p, 19, fill=col)
            c.text(p[0], p[1] + 10, str(l[0]), 28, DK, True, 'c')
        fr.append(c.arr())
    fr = fr[24:] + fr[:24]
    write_gif(fr, GIF + 'C3_part2_slide36_topic8_opener.gif', 9, 96, dither='none')

# FIGURE C3_part2_slide12_topic3_opener.gif
#        C3, part 2, topic C3.3 The Kalman filter
#        only this one: python3 C3/C3_part2_ekf_and_tracking.py o3
if do('o3'):
    S = 760
    fr = []
    s = 104
    n = len(B_)
    for k in range(20, 20 + 254, 5):
        c = Cv(S, S, DK)
        T = lambda x, y: (380 + s * x, 380 - s * y)
        m = k % n
        [
            (c.circ(*T(*b), 11, fill=V_), c.circ(*T(*b), 20 + 9 * ((k / 5 + i * 3) % 12) / 2, stroke=V_, w=3, a=max(0, 1 - ((k / 5 + i * 3) % 12) / 12)))
            for i, b in enumerate(BE)
        ]
        q = A_[k]
        b = B_[k]
        c.line([T(z[0], z[1]) for z in B_[max(0, k - 90) : k + 1]], T_, 4, 0.5)
        ell(c, T(q[2], q[3]), q[4], q[5], q[6], s, O_, 4, 0.12)
        ell(c, T(b[2], b[3]), b[4] * 1.5, b[5] * 1.5, b[6], s, T_, 5, 0.25)
        a = B_[k - 1]
        c.bot(*T(b[0], b[1]), -math.atan2(b[1] - a[1], b[0] - a[0]), 19, body=(0.94, 0.96, 0.97), eye=T_)
        fr.append(c.arr())
    fr = fr[34:] + fr[:34]
    write_gif(fr, GIF + 'C3_part2_slide12_topic3_opener.gif', 11, 96, dither='none')

# FIGURE C3_part2_slide05_topic2_opener.gif
#        C3, part 2, topic C3.2 Uncertainty and the Bayes filter
#        only this one: python3 C3/C3_part2_ekf_and_tracking.py o2
if do('o2'):
    S = 760
    fr = []
    N = 64
    n = 36
    x = np.arange(n)
    g_ = lambda m, s: np.exp(-0.5 * ((x - m) / s) ** 2)
    K = [
        np.ones(n) * 0.24,
        g_(7, 1.6) * 0.55 + g_(15, 1.6) * 0.55 + g_(28, 1.6) * 0.55 + 0.05,
        g_(10, 2.6) * 0.38 + g_(18, 2.6) * 0.38 + g_(31, 2.6) * 0.38 + 0.05,
        g_(18, 1.5) * 1.0 + 0.03,
    ]
    for k in range(N):
        u = k / N * 4
        i = int(u)
        f = ease((u - i) * 1.7)
        b = K[i] * (1 - f) + K[(i + 1) % 4] * f
        c = Cv(S, S, DK)
        for q in range(n):
            h = b[q] * 400
            X_ = 50 + q * 18.4
            v = b[q] / 1.0
            col = tuple(np.array(T_) * (1 - v) + np.array(O_) * v)
            c.rrect(X_, 560 - h, 13, h + 2, 3, fill=col)
        c.line([(40, 566), (720, 566)], GR, 4)
        fr.append(c.arr())
    i = int(N * 0.41)
    write_gif(fr[i:] + fr[:i], GIF + 'C3_part2_slide05_topic2_opener.gif', 13, 96, dither='none')
if __name__ == '__main__':  # other programs import this file, and several at once must not write
    json.dump(J, open(PF, 'w'))
