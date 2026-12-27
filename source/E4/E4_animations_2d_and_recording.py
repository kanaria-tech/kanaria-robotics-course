import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import json, hashlib

do = do_(sys.argv[1:] if __name__ == "__main__" else ["-"])
J = json.load(open((ROOT + '/E4/E4_chart_data.json')))
PLT = (0.93, 0.95, 0.96)
MID = (0.62, 0.68, 0.72)


def dog(c, x, y, s, bat, mot):
    """walking robot from the side; s: size, bat/mot: 0..1 share for colours"""
    L = 70 * s
    H = 30 * s
    for dx in (-0.38, -0.26, 0.26, 0.38):
        c.line(
            [
                (x + dx * L * 2 * 0.5, y - H * 0.2),
                (x + dx * L * 2 * 0.5 + (8 * s if dx in (-0.38, 0.26) else -6 * s), y + 20 * s),
                (x + dx * L * 2 * 0.5, y + 42 * s),
            ],
            INK,
            max(3, 7 * s),
        )
    c.rrect(x - L / 2, y - H / 2 - 6 * s, L, H, 7 * s, fill=SENSE)
    c.rrect(x - L / 2 + 6 * s, y - H / 2, L * bat, H - 12 * s, 3 * s, fill=AMB)
    c.rrect(x + L / 2 - 4 * s, y - H / 2 - 16 * s, 20 * s, 18 * s, 5 * s, fill=INK)


# The first picture of a GIF is what paper and PDF show. So every animation begins with its result.
_write_gif = write_gif


def write_gif(fr, *a, **k):
    _write_gif([fr[-1]] * 8 + list(fr), *a, **k)


# FIGURE E4_topic1_spiral.gif
#        deck E4, "Everything is connected: the spiral" | topic E4.1, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py spiral
if do('spiral'):
    W, H = 1240, 760
    fr = []
    R = 10
    Q = [(4, '4 hours of walking'), (18, '18 hours of walking')]
    Y0 = 610
    X = [(60, 560), (660, 1190)]
    S = 2.9

    def rounds(T):
        m = [10.0]
        for i in range(R):
            m.append(10 + 0.35 * m[-1] + 4 * T / 104 * m[-1])
        return m

    ms = [rounds(q[0]) for q in Q]
    print([[round(a, 1) for a in m] for m in ms])
    NODE = ['more mass', 'stronger motors', 'more power', 'bigger battery']
    for k in range(R * 8 + 14):
        r = min(R, k / 8)
        i = int(r)
        u = ease((r - i) * 1.6) if i < R else 1
        c = Cv(W, H)
        for j, (q, m) in enumerate(zip(Q, ms)):
            x0, x1 = X[j]
            c.rrect(j * 625 + 1, 1, 614, H - 2, 18, fill=LT)
            c.text(j * 625 + 26, 48, q[1], 38, INK, True)
            bw = (x1 - x0) / (R + 1)
            for n in range(min(i, R) + 1):
                p = 1 if n < i or i >= R else u
                prev = m[n - 1] if n else 10
                mm = m[n]
                pp = (m[n - 2] if n > 1 else 0) if n else 0
                b0, f0 = 4 * q[0] / 104 * pp, 0.35 * pp
                b = 4 * q[0] / 104 * prev if n else 0
                f = 0.35 * prev if n else 0
                b = b0 + (b - b0) * p
                f = f0 + (f - f0) * p
                x = x0 + n * bw
                y = Y0
                for v, cl in ((10, MID), (f, ACT), (b, AMB)):
                    h = v * S
                    c.rrect(x + 4, y - h, bw - 8, h + 0.1, 2, fill=cl) if h > 1 else 0
                    y -= h
                if n == i or (i >= R and n == R):
                    c.text(x + bw / 2 + (-6 if n > 8 else 0), y - 14, f'{10+b+f:.0f} kg', 36, INK, True, 'c')
            c.line([(x0 - 10, Y0), (x1 + 10, Y0)], GRY, 3)
            c.text((x0 + x1) / 2, Y0 + 38, 'round of calculation', 30, GRY, al='c')
        c.text(26, 96, 'It settles down at 20 kg', 33, GRN, True) if k > 40 else 0
        c.text(651, 96, 'It never settles down', 33, ACT, True) if k > 40 else 0
        x = 30
        for cl, t in ((MID, 'load, electronics'), (ACT, 'frame, motors'), (AMB, 'battery')):
            x = 660 if cl is AMB else x
            c.rrect(x, 694, 28, 28, 4, fill=cl)
            x += 40 + c.text(x + 38, 718, t, 31, INK) + 36
        fr.append(c.arr())
    write_gif(fr, GIF + 'E4_topic1_spiral.gif', 14, 64, dither='none', hold_last=26)

# FIGURE E4_topic1_wish.gif
#        deck E4, "One small wish breaks three budgets" | topic E4.1, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py wish
if do('wish'):
    W, H = 1240, 880
    NM = ['time for one trip', 'way until it stands', 'energy for 8 hours', 'mass without the box', 'push on the ramp', 'price of the parts']
    ST = [
        ('Today', 'a small board, simple eyes, sees 2.2 m', [93, 74, 53, 62, 89, 64]),
        ('Wish: see people from 4 metres', 'a larger network on the same small board', [93, 389, 53, 62, 89, 64]),
        ('Repair 1: a desktop PC', 'the network is fast again', [93, 73, 414, 81, 110, 111]),
        ('Repair 2: extra battery, strong motors', 'now it can work and climb. Can it?', [93, 73, 105, 121, 91, 150]),
        ('Start again: a compressed network', 'on a robot computer of 25 watts', [93, 79, 89, 64, 91, 81]),
    ]
    fr = []
    X0, X1 = 430, 850
    Y0 = 205
    full = 1.40
    for s in range(len(ST)):
        for k in range(26 if s else 18):
            u = ease(k / 8) if s else 1
            a = ST[max(0, s - 1)][2]
            b = ST[s][2]
            v = [p + (q - p) * u for p, q in zip(a, b)]
            c = Cv(W, H)
            c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
            nb = sum(x > 100.5 for x in b)
            c.text(30, 62, ST[s][0], 46, INK, True)
            c.text(30, 110, ST[s][1], 33, GRY)
            c.rrect(975, 28, 236, 88, 14, fill=GRN if nb == 0 else ACT)
            c.text(1093, 86, f'{nb} broken', 40, WHITE, True, 'c')
            for i, (n, x) in enumerate(zip(NM, v)):
                y = Y0 + i * 106
                w = (X1 - X0) * min(x / 100, full + 0.12)
                bad = x > 100.5
                c.text(30, y + 42, n, 36, INK, True)
                c.rrect(X0, y, X1 - X0, 60, 6, fill=(0.86, 0.89, 0.91))
                c.rrect(X0, y, w, 60, 6, fill=ACT if bad else GRN)
                if x / 100 > full + 0.12:
                    poly(c, [(X0 + w - 26, y - 3), (X0 + w - 10, y - 3), (X0 + w - 24, y + 63), (X0 + w - 40, y + 63)], LT)
                c.text(1210, y + 43, f'{x:.0f}%', 40, ACT if bad else INK, True, 'r') if x / 100 < full + 0.12 or 1 else 0
            c.line([(X1, Y0 - 26), (X1, Y0 + 5 * 106 + 78)], INK, 5)
            c.text(X1, Y0 - 38, 'allowed', 30, INK, True, 'c')
            fr.append(c.arr())
    write_gif(fr, GIF + 'E4_topic1_wish.gif', 11, 64, dither='none')
    cv2.imwrite(AS + 'E4_topic1_wish_question.png', fr[43][..., ::-1])  # the second state as a still picture

# FIGURE E4_topic2_bang.gif
#        deck E4, "One after the other, not all at once" | topic E4.2, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py bang
if do('bang'):
    W, H = 1240, 760
    n = 12
    fr = []
    ctr = [(310, 410), (930, 410)]
    R = 230
    P = [[(cx + R * s_(2 * pi * i / n), cy - R * c_(2 * pi * i / n)) for i in range(n)] for cx, cy in ctr]
    rng = np.random.default_rng(3)
    for k in range(12 * 7 + 4):
        st = min(n - 1, k // 7)
        u = min(1, (k % 7) / 3)
        c = Cv(W, H)
        for j in (0, 1):
            c.rrect(j * 625 + 1, 1, 614, H - 2, 18, fill=LT)
        c.text(26, 48, 'Everything on the last day', 38, INK, True)
        c.text(651, 48, 'One part after the other', 38, INK, True)
        for a in range(n):
            for b in range(a):
                c.line([P[0][a], P[0][b]], ACT, 3, 0.35 + 0.4 * abs(s_(k * 0.35 + a * 1.7 + b * 2.3)))
        for a in range(st + 1):
            for b in range(a):
                new = a == st
                c.line([P[1][a], P[1][b]], THINK if new else GRN, 4 if new else 2.5, 1 if new else 0.45)
        for i in range(n):
            c.circ(*P[0][i], 25, fill=INK)
            c.text(P[0][i][0], P[0][i][1] + 11, str(i + 1), 32, WHITE, True, 'c')
        for i in range(n):
            on = i <= st
            c.circ(*P[1][i], 25, fill=(THINK if i == st else GRN) if on else PLT, stroke=None if on else LINE, w=3)
            c.text(P[1][i][0], P[1][i][1] + 11, str(i + 1), 32, WHITE if on else MID, True, 'c')
        c.text(26, 96, 'It does not work. Which pair is guilty?', 31, GRY)
        c.text(651, 96, 'Test after every new part.', 31, GRY)
        c.text(310, 722, '66 suspects at once', 40, ACT, True, 'c')
        c.text(930, 722, f'part {st+1}: {st} new suspects' if st != 1 else 'part 2: 1 new suspect', 40, THINK, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E4_topic2_bang.gif', 11, 64, dither='none', hold_last=16)

# FIGURE E4_topic2_drop.gif
#        deck E4, "It restarts when it starts to drive" | topic E4.2, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py drop
if do('drop'):
    W, H = 1240, 800
    dt = 1e-4
    N = 4800

    def sim(Rs, ramp, U0=25.0, I0=1.5, Rm=0.6, tm=0.11):
        """two motors (1.2 ohm each) behind a chopper with duty d. Battery current = d x motor current. Same model as in E4_numbers.py"""
        e, o = 0.0, []
        for i in range(N):
            t = i * dt - 0.06
            d = 0 if t < 0 else (min(1, t / ramp) if ramp else 1)
            Im = max(0.0, (d * (U0 - Rs * I0) - e) / (Rm + d * d * Rs))
            U = U0 - Rs * (d * Im + I0)
            e += (d * U - e) * dt / tm
            o.append((t, U, d * Im + I0))
        return np.array(o)

    A, B = sim(0.25, 0), sim(0.08, 0.30)
    LIM = 19
    print('min U', A[:, 1].min(), B[:, 1].min(), 'I', A[:, 2].max(), B[:, 2].max())
    k_off = np.argmax(A[:, 1] < LIM)
    print('below for ms', (A[:, 1] < LIM).sum() * dt * 1000)
    fr = []
    M = 74
    for k in range(M):
        n = int((k + 1) / M * N)
        c = Cv(W, H)
        for j, (D, t1, t2) in enumerate(
            (
                (A, 'Thin cable, full power at once', '0.25 ohm from the battery to the plug'),
                (B, 'Thick cable, soft start', '0.08 ohm, full power after 0.3 s'),
            )
        ):
            x0 = j * 625
            c.rrect(x0 + 1, 1, 614, H - 2, 18, fill=LT)
            c.text(x0 + 26, 48, t1, 37, (ACT, SENSE)[j], True)
            c.text(x0 + 26, 92, t2, 30, GRY)
            X = lambda t: x0 + 92 + (t + 0.06) / 0.48 * 490
            Y = lambda u: 590 - (u - 15) / 11 * 430
            for u in (16, 20, 24):
                c.line([(x0 + 92, Y(u)), (x0 + 585, Y(u))], LINE, 2)
                c.text(x0 + 80, Y(u) + 10, f'{u} V', 29, GRY, al='r')
            c.line([(x0 + 92, Y(LIM)), (x0 + 585, Y(LIM))], INK, 4, dash=[12, 10])
            c.text(x0 + 585, Y(LIM) + 34, 'the computer needs 19 V', 29, INK, True, 'r')
            q = D[:n:16]
            c.line([(X(a), Y(b)) for a, b, _ in q], (ACT, SENSE)[j], 7)
            c.circ(X(q[-1][0]), Y(q[-1][1]), 11, fill=(ACT, SENSE)[j])
            c.text(x0 + 340, 640, '0.5 seconds', 29, GRY, al='c')
            off = j == 0 and n > k_off
            c.rrect(x0 + 26, 672, 562, 98, 14, fill=INK if off else GRN)
            c.text(x0 + 307, 734, 'computer: restart, 40 s' if off else 'computer: running', 40, ACT if off else WHITE, True, 'c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E4_topic2_drop.gif', 16, 64, dither='none', hold_last=30)

# FIGURE E4_topic2_noise.gif
#        deck E4, "Noise jumps from cable to cable" | topic E4.2, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py noise
if do('noise'):
    W, H = 1240, 800
    rng = np.random.default_rng(8)
    N = 3000
    t = np.arange(N) / N
    per = 125
    sq = ((np.arange(N) // (per // 2 + 1)) % 2).astype(float)
    from scipy.ndimage import uniform_filter1d as uf

    nz = np.zeros(N)
    for i in range(0, N, 83):
        a = (1 if rng.random() < 0.5 else -1) * rng.uniform(1.5, 3.9)
        L = 26
        q = np.arange(min(L, N - i))
        nz[i : i + len(q)] += a * np.exp(-q / 7) * np.cos(q * 0.9)
    sg = uf(sq, 5) * 4.4 + 0.3
    one = sg + nz
    a = sg + nz
    b = (4.7 - sg + 0.3) + nz + rng.normal(0, 0.05, N)
    d = a - b

    def cnt(x, th):
        h = x > th
        return int((h[1:] & ~h[:-1]).sum())

    tr = cnt(sg, 2.5)
    c1 = cnt(one, 2.5)
    c2 = cnt(d, 0)
    print('true', tr, 'one wire', c1, 'pair', c2)
    fr = []
    WN = 760
    F = 86
    for k in range(F):
        o = int(k / F * (N - WN))
        c = Cv(W, H)
        I = np.arange(o, o + WN)
        for j, (t1, y) in enumerate((('One wire beside the motor cable', 0), ('Two twisted wires: only the difference counts', 402))):
            c.rrect(1, y + 1, W - 2, 392, 18, fill=LT)
            c.text(26, y + 48, t1, 37, (ACT, SENSE)[j], True)
        X = lambda i: 30 + (i - o) / WN * 900

        def wave(x, y0, sc, cl, w=4, th=None):
            c.line([(X(i), y0 - x[i] * sc) for i in I[::2]], cl, w)

        wave(one, 276, 24, ACT, 4)
        c.line([(30, 276 - 2.5 * 24), (930, 276 - 2.5 * 24)], INK, 3, dash=[10, 9])
        c.text(30, 368, 'above the dashed line = 1, below = 0', 29, GRY)
        wave(a, 548, 11, SENSE, 3)
        wave(b, 632, 11, THINK, 3)
        wave(d, 704, 7, GRN, 5)
        c.text(30, 781, 'teal minus violet: the noise is the same in both, so it is gone', 29, GRY)
        e = o + WN
        v1 = cnt(one[:e], 2.5)
        v2 = cnt(d[:e], 0)
        v0 = cnt(sg[:e], 2.5)
        for y, v, cl in ((0, v1, ACT if v1 != v0 else GRN), (402, v2, GRN)):
            c.text(1080, y + 150, str(v), 92, cl, True, 'c')
            c.text(1080, y + 190, 'pulses counted', 31, GRY, al='c')
            c.text(1080, y + 260, str(v0), 60, INK, True, 'c')
            c.text(1080, y + 298, 'pulses sent', 31, GRY, al='c')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E4_topic2_noise.gif', 12, 64, dither='none', hold_last=20)
    cv2.imwrite(AS + 'E4_topic2_spikes.png', fr[-1][0:401][..., ::-1])  # FIGURE E4_topic2_spikes.png: the upper half as a still picture

# FIGURE E4_topic2_halve.gif
#        deck E4, "Cut the problem in half" | topic E4.2, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py halve
if do('halve'):
    W, H = 1240, 700
    NM = [
        'button',
        'plug',
        'cable',
        'board',
        'driver',
        'message',
        'network',
        'computer',
        'planner',
        'control',
        'message',
        'converter',
        'amplifier',
        'cable',
        'motor',
        'wheel',
    ]
    F = 11
    fr = []
    a, b = 0, 15
    T = []
    lo, hi = -1, 15  # good up to lo, bad from hi
    while hi - lo > 1:
        m = (lo + hi) // 2
        ok = m < F
        T.append((m, ok))
        lo, hi = (m, hi) if ok else (lo, m)
    print('halving tests', T)
    w = 1180 / 16

    def row(c, y, st, cur):
        for i in range(16):
            x = 30 + i * w
            s = st.get(i)
            c.rrect(x + 3, y, w - 6, 84, 8, fill={None: WHITE, 'g': GRN, 'b': ACT, 'x': PLT}[s], stroke=LINE if s in (None, 'x') else None, lw=2)
            c.text(x + w / 2, y + 55, str(i + 1), 36, WHITE if s in ('g', 'b') else (MID if s == 'x' else INK), True, 'c')
            if cur == i:
                poly(c, [(x + w / 2 - 16, y - 30), (x + w / 2 + 16, y - 30), (x + w / 2, y - 8)], THINK)

    S = 8
    for k in range(12 * S + 18):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, 336, 18, fill=LT)
        c.rrect(1, 352, W - 2, 346, 18, fill=LT)
        n = min(F + 1, k // S + 1)
        st = {i: 'g' for i in range(min(n, F))}
        if n > F:
            st[F] = 'b'
        c.text(26, 50, 'One after the other', 38, INK, True)
        row(c, 130, st, min(n, F + 1) - 1)
        c.text(30, 292, f'{n} measurements', 44, ACT if n > 4 else INK, True)
        q = min(4, k // (S * 2) + 1) if k >= 0 else 0
        s2 = {}
        l, h = -1, 16
        for m, ok in T[:q]:
            if ok:
                l = max(l, m)
            else:
                h = min(h, m)
        for i in range(16):
            s2[i] = 'g' if i <= l else ('x' if i > h else ('b' if i == h else None))
        c.text(26, 402, 'Always in the middle', 38, INK, True)
        row(c, 482, s2, T[q - 1][0])
        c.text(30, 644, f'{q} measurements', 44, GRN if q == 4 else INK, True)
        c.text(
            1210, 644, 'number 12 is guilty: the converter' if q == 4 else 'the guilty one is among the white boxes', 34, ACT if q == 4 else GRY, q == 4, 'r'
        )
        c.text(1210, 292, 'green: here the signal is still good', 34, GRY, al='r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E4_topic2_halve.gif', 11, 64, dither='none', hold_last=10)

# FIGURE E4_topic4_avail.gif
#        deck E4, "The repair counts as much as the fault" | topic E4.4, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py avail
if do('avail'):
    W, H = 1240, 760
    rng = np.random.default_rng(26)  # chosen because its share of ready time is close to the calculation (88% and 99%)
    n = 8
    TT = 300
    fr = []
    ev = []
    for i in range(n):  # hours of work between two faults, the same list for both pictures
        ev.append(rng.exponential(60, 40))

    def down(e, rep):
        o = []
        x = 0
        for h in e:  # the robot works h hours, then it is broken and is repaired; a robot in repair cannot fail
            x += h
            if x >= TT:
                break
            o.append((x, min(TT, x + rep)))
            x += rep
        return o

    D = [[down(e, r) for e in ev] for r in (8, 0.5)]
    print('faults', [sum(map(len, q)) for q in D], [1 - sum(b - a for d in q for a, b in d) / (n * TT) for q in D])
    F = 70
    for k in range(F):
        t = (k + 1) / F * TT
        c = Cv(W, H)
        for j, (q, t1) in enumerate(zip(D, ('Repair takes 8 hours', 'Repair takes half an hour'))):
            y = j * 382
            c.rrect(1, y + 1, W - 2, 374, 18, fill=LT)
            c.text(26, y + 48, t1, 38, (ACT, GRN)[j], True)
            up = 1 - sum(max(0, min(b, t) - a) for d in q for a, b in d if a < t) / (n * t)
            c.text(1204, y + 50, f'ready {100*up:.0f}% of the time', 38, INK, True, 'r')
            for i in range(n):
                yy = y + 78 + i * 33
                c.text(30, yy + 22, f'robot {i+1}', 30, GRY)
                X = lambda v: 150 + v / TT * 1056
                c.rrect(150, yy, 1056, 24, 3, fill=(0.86, 0.89, 0.91))
                c.rrect(150, yy, max(3, X(t) - 150), 24, 3, fill=GRN, a=0.75)
                for a, b in q[i]:
                    if a < t:
                        c.rrect(X(a), yy - 1, max(5, X(min(b, t)) - X(a)), 26, 1.5, fill=ACT)
        c.text(1204, 382 + 366 - 8, '', 20)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E4_topic4_avail.gif', 14, 64, dither='none', hold_last=24)

# FIGURE E4_topic4_ring.gif
#        deck E4, "The flight recorder" | topic E4.4, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py ring
if do('ring'):
    W, H = 1240, 760
    N = 40
    fr = []
    cx, cy, R = 350, 400, 250
    EV = 62
    END = EV + 10
    M = 96
    for k in range(M):
        c = Cv(W, H)
        c.rrect(1, 1, 694, H - 2, 18, fill=LT)
        c.rrect(710, 1, W - 711, H - 2, 18, fill=LT)
        c.text(26, 48, 'Memory: the last 40 seconds', 36, INK, True)
        c.text(735, 48, 'Disk: only what matters', 36, INK, True)
        kk = min(k, END)
        fz = k >= END
        for i in range(N):
            a0 = -pi / 2 + 2 * pi * i / N
            age = (kk - i) % N
            t = kk - age
            full = t >= 0
            col = (ACT if t == EV and kk >= EV else (SENSE if not fz else THINK)) if full else (0.86, 0.89, 0.91)
            al = 1 if t == EV else (0.25 + 0.75 * (1 - age / N)) if full else 1
            k_ = c.c
            k_.new_sub_path()
            k_.arc(cx, cy, R, a0 + 0.012, a0 + 2 * pi / N - 0.012)
            k_.arc_negative(cx, cy, R - 72, a0 + 2 * pi / N - 0.012, a0 + 0.012)
            k_.close_path()
            c.col(col, al)
            k_.fill()
        a = -pi / 2 + 2 * pi * (kk % N + 0.5) / N
        c.arrow(cx + (R - 150) * c_(a), cy + (R - 150) * s_(a), cx + (R - 84) * c_(a), cy + (R - 84) * s_(a), INK, 8, 26) if not fz else 0
        c.text(cx, cy - 6, 'video, laser,' if not fz else 'frozen', 34, INK, True, 'c')
        c.text(cx, cy + 36, 'all messages' if not fz else 'and copied', 34, INK, True, 'c')
        c.text(
            cx,
            712,
            'new data overwrite the oldest' if k < EV else ('help! 10 seconds more ...' if not fz else '30 s before and 10 s after'),
            34,
            GRY if k < EV else ACT,
            k >= EV,
            'c',
        )
        y = 92
        for i in range(8):
            on = i <= k // 12
            c.rrect(735, y + i * 26, 480, 18, 3, fill=SENSE if on else (0.86, 0.89, 0.91), a=0.8)
        c.text(735, 340, 'Always: events, numbers, versions', 29, INK)
        c.text(735, 378, '5.8 megabytes in 8 hours', 31, SENSE, True)
        p = max(0, min(1, (k - END) / 12))
        c.rrect(735, 430, 480, 96, 10, fill=(0.86, 0.89, 0.91))
        c.rrect(735, 430, max(1, 480 * p), 96, 10, fill=THINK) if p > 0 else 0
        c.text(975, 492, 'clip 1' if p > 0 else 'no clip yet', 38, WHITE if p > 0.6 else GRY, True, 'c')
        c.text(735, 572, 'After an event: 40 s of everything', 29, INK)
        c.text(735, 610, '1.1 gigabytes', 31, THINK, True)
        c.text(735, 672, 'Always everything would be', 29, GRY)
        c.text(735, 710, '796 gigabytes in 8 hours', 31, GRY, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'E4_topic4_ring.gif', 11, 64, dither='none', hold_last=20)

# FIGURE E4_topic5_tree.gif
#        deck E4, "The fault tree: start with the disaster" | topic E4.5, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py tree
if do('tree'):
    W, H = 1240, 800
    rng = np.random.default_rng(6)
    L = [('the lid is', 'not closed', 0.02), ('stands for more', 'than 1 hour', 0.05), ('the ice pack', 'is too warm', 0.10)]
    N = 4000
    q = np.array([l[2] for l in L])
    U = rng.random((N, 3)) < q
    top = U[:, 0] | (U[:, 1] & U[:, 2])
    print('hits', top.sum(), top.mean() * 1000, (U[:, 1] & U[:, 2]).sum())
    fr = []
    F = 84
    per = N // F
    XL = [230, 640, 1010]
    YL = 620
    ga = (825, 440)
    go = (520, 250)

    def gate(x, y, t, on, cl):
        c.rrect(x - 92, y - 42, 184, 84, 16, fill=ACT if on else cl)
        c.text(x, y + 14, t, 42, WHITE, True, 'c')

    for k in range(F):
        i = (k + 1) * per - 1
        blk = U[k * per : (k + 1) * per]
        tb = top[k * per : (k + 1) * per]
        r = np.argmax(tb) if tb.any() and k % 2 == 0 else rng.integers(per)
        u = blk[r]
        tp = u[0] or (u[1] and u[2])
        an = u[1] and u[2]
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)

        def wire(p, q_, on):
            c.line([p, (p[0], (p[1] + q_[1]) / 2), (q_[0], (p[1] + q_[1]) / 2), q_], ACT if on else (0.70, 0.75, 0.79), 9 if on else 5)

        wire((XL[0], YL), (go[0] - 50, go[1] + 42), u[0])
        wire((ga[0], ga[1] - 42), (go[0] + 50, go[1] + 42), an)
        wire((XL[1], YL), (ga[0] - 50, ga[1] + 42), u[1])
        wire((XL[2], YL), (ga[0] + 50, ga[1] + 42), u[2])
        wire((go[0], go[1] - 42), (go[0], 130), tp)
        c.rrect(go[0] - 270, 34, 540, 96, 14, fill=ACT if tp else INK)
        c.text(go[0], 96, 'the samples arrive warm', 42, WHITE, True, 'c')
        gate(*go, 'OR', tp, THINK)
        gate(*ga, 'AND', an, THINK)
        for x, (a, b, p), on in zip(XL, L, u):
            c.rrect(x - 165, YL, 330, 146, 14, fill=ACT if on else WHITE, stroke=LINE, lw=2)
            cl = WHITE if on else INK
            c.text(x, YL + 44, a, 33, cl, al='c')
            c.text(x, YL + 82, b, 33, cl, al='c')
            c.text(x, YL + 126, f'{100*p:.0f} in 100 trips', 31, cl, True, 'c')
        h = top[: i + 1].sum()
        c.text(1204, 70, f'{i+1:,} trips', 36, GRY, al='r')
        c.text(1204, 130, f'warm: {h}', 42, ACT, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E4_topic5_tree.gif', 9, 64, dither='none', hold_last=10)

# FIGURE E4_topic6_calib.gif
#        deck E4, "The same program, two robots" | topic E4.6, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py calib
if do('calib'):
    W, H = 1240, 760
    fr = []
    F = 70
    x0, x1 = 26.0, 32.0
    XX = lambda x: 150 + (x - x0) / (x1 - x0) * 1060
    LN = [('robot 07', 'file 07', 0.1000, 0.1000, SENSE), ('robot 07', 'file 08', 0.1000, 0.0970, ACT), ('robot 08', 'file 07', 0.0970, 0.1000, ACT)]
    end = [30 * r / f for _, _, r, f, _ in LN]
    print('ends', end)
    for k in range(F):
        s = ease(k / (F - 8))
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        c.text(26, 50, 'The last metres of a trip of 30 metres', 38, INK, True)
        for i in range(27, 33):
            c.line([(XX(i), 92), (XX(i), 690)], LINE, 2)
            c.text(XX(i) if i < 32 else XX(i) - 20, 728, f'{i} m', 30, GRY, al='c')
        c.line([(XX(30), 84), (XX(30), 700)], INK, 5, dash=[14, 10])
        for j, ((a, b, r, f, cl), e) in enumerate(zip(LN, end)):
            y = 190 + j * 200
            x = 26.75 + (e - 26.75) * s
            X = XX(x)
            c.rrect(150, y + 42, 1060, 6, 2, fill=(0.86, 0.89, 0.91))
            L_ = 126
            c.rrect(X - L_, y - 34, L_, 60, 10, fill=cl)
            c.rrect(X - L_ + 22, y - 74, 72, 42, 5, fill=WHITE, stroke=INK, lw=3)
            for dx in (24, L_ - 24):
                rr = 20 * (r / 0.1)
                c.circ(X - dx, y + 26, rr, fill=INK)
                a0 = x / r
                c.line([(X - dx, y + 26), (X - dx + rr * c_(a0), y + 26 + rr * s_(a0))], WHITE, 4)
            c.text(26, y - 46 if 0 else y - 30, a, 33, INK, True)
            c.text(26, y + 8, b, 33, cl, True)
            if k > F - 12:
                d = e - 30
                t = 'on the mark' if abs(d) < 0.005 else (f'{100*d:.0f} cm too far' if d > 0 else f'{-100*d:.0f} cm too short')
                c.text(XX(30) + 20 if d <= 0.5 else XX(30) - 20, y - 4, t, 38, cl, True, 'l' if d <= 0.5 else 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'E4_topic6_calib.gif', 14, 64, dither='none', hold_last=26)

# FIGURE E4_topic6_hash.gif
#        deck E4, "A fingerprint for data and networks" | topic E4.6, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py hash
if do('hash'):
    W, H = 1240, 560
    g = 24
    rng = np.random.default_rng(3)
    im = np.zeros((g, g), np.uint8) + 225
    im[17:19, 3:21] = 90
    im[9:17, 6:18] = 60
    im[4:9, 8:16] = 170
    im[19:22, 5:8] = 30
    im[19:22, 16:19] = 30
    im[11:14, 14:17] = 235
    im[5:7, 9:15] = 120
    base = im.copy()
    hx = lambda a: hashlib.sha256(a.tobytes()).hexdigest()
    h0 = hx(base)
    fr = []
    seq = []
    for q in range(7):
        y, x = [(6, 20), (12, 3), (3, 4), (15, 20), (20, 12), (8, 18), (2, 14)][q]
        m = base.copy()
        m[y, x] = m[y, x] - 1
        seq.append((m, (y, x)))
    print(h0[:12], [sum(a != b for a, b in zip(h0, hx(m))) for m, _ in seq])
    S = 19
    for q, (m, (y, x)) in enumerate(seq):
        for k in range(12):
            ch = k >= 4
            a = m if ch else base
            h = hx(a)
            c = Cv(W, H)
            c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
            c.text(30, 48, 'One picture, 576 numbers', 34, INK, True)
            for i in range(g):
                for j in range(g):
                    v = base[i, j] / 255
                    c.rrect(30 + j * S, 68 + i * S, S - 1, S - 1, 1, fill=(v * 0.95 + 0.02, v * 0.98 + 0.02, v))
            if ch:
                c.rrect(30 + x * S - 6, 68 + y * S - 6, S + 11, S + 11, 4, stroke=ACT, lw=5)
            c.text(540, 48, 'its fingerprint', 34, INK, True)
            for i in range(64):
                df = h[i] != h0[i]
                c.text(552 + (i % 16) * 42, 118 + (i // 16) * 62, h[i], 44, ACT if df else SENSE, True, 'c')
            n = sum(p != r for p, r in zip(h, h0))
            c.text(540, 400, '1 number changed by 1' if ch else 'nothing changed', 38, INK, True)
            c.text(540, 452, f'{n} of 64 characters are different' if ch else 'the same data, always the same fingerprint', 36, ACT if ch else SENSE, True)
            fr.append(c.arr())
    j = 8
    write_gif(fr[j:] + fr[:j], GIF + 'E4_topic6_hash.gif', 8, 64, dither='none')

# FIGURE E4_topic6_roll.gif
#        deck E4, "First one robot, then three, then ten" | topic E4.6, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py roll
if do('roll'):
    W, H = 1240, 760
    fr = []
    PL = [[(10, 1), (0, 0)], [(1, 1)]]
    DAY = 6
    A = ['old'] * 10
    # day by day state: o old, n new and good, x new and broken
    L1 = ['oooooooooo', 'xxxxxxxxxx', 'oooooooooo', 'oooooooooo', 'nnnnnnnnnn', 'nnnnnnnnnn', 'nnnnnnnnnn']
    L2 = ['oooooooooo', 'xooooooooo', 'oooooooooo', 'nooooooooo', 'nnnooooooo', 'nnnooooooo', 'nnnnnnnnnn']
    TX1 = ['version 1', 'version 2 for all', 'back to version 1', 'repair', 'version 3 for all', '', '']
    TX2 = ['version 1', 'version 2 for one', 'back, repair', 'version 3 for one', 'for three', '', 'for all']

    def bot(x, y, st):
        cl = {'o': MID, 'n': GRN, 'x': ACT}[st]
        c.rrect(x - 40, y - 22, 80, 40, 8, fill=cl)
        c.rrect(x - 24, y - 54, 48, 30, 4, fill=WHITE, stroke=INK, lw=3)
        [c.circ(x + d, y + 20, 13, fill=INK) for d in (-24, 24)]
        if st == 'x':
            c.text(x, y - 66, '!', 52, ACT, True, 'c')

    for d in range(7):
        for k in range(12):
            c = Cv(W, H)
            for j, (L_, T_, t1) in enumerate(((L1, TX1, 'All ten at once'), (L2, TX2, 'One, then three, then ten'))):
                y = j * 382
                c.rrect(1, y + 1, W - 2, 374, 18, fill=LT)
                c.text(26, y + 50, t1, 38, INK, True)
                [bot(80 + i * 120, y + 190 + (-6 * abs(s_((k + i) * 0.8)) if L_[d][i] != 'x' else 0), L_[d][i]) for i in range(10)]
                lost = sum(s.count('x') for s in L_[: d + 1])
                c.text(1204, y + 50, f'lost: {lost} robot day{"s" if lost!=1 else ""}', 38, ACT if lost else GRY, True, 'r')
                c.text(26, y + 290, next(T_[q] for q in range(d, -1, -1) if T_[q]), 36, THINK, True)
                for q in range(7):
                    c.rrect(26 + q * 172, y + 318, 160, 14, 4, fill=THINK if q <= d else (0.86, 0.89, 0.91))
                c.text(1204, y + 290, f'day {d}', 34, GRY, al='r')
            fr.append(c.arr())
    # day 1 comes first: this picture is also used in print, and it shows the damage
    _write_gif(fr[12:] + [fr[-1]] * 14 + fr[:12], GIF + 'E4_topic6_roll.gif', 9, 64, dither='none')

# FIGURE E4_slide54_simulation_rec.gif
#        deck E4, "This week in simulation: one small wish" | exercise
#        only this one: python3 E4/E4_animations_2d_and_recording.py rec
if do('rec'):
    W, H = 1240, 792
    F = 96
    fr = []
    rd = lambda d, k: cv2.imread(f'{ROOT}/E4/{d}/{k:03d}.jpg')[..., ::-1]
    for k in range(F):
        a = np.full((H, W, 3), 255, np.uint8)
        for j, (d, n) in enumerate((('rec0', 99), ('rec1', 82))):
            im = rd(d, min(k, n))[172:660]
            im = cv2.resize(im, (W, int(488 * W / 1600)), interpolation=cv2.INTER_AREA)
            a[j * 400 : j * 400 + im.shape[0]] = im
        c = from_arr(a)
        for j, (t1, cl) in enumerate((('Desktop PC: three budgets broken', ACT), ('Compressed network: all budgets kept', GRN))):
            c.rrect(12, j * 400 + 12, 34 + c.text(-3000, 0, t1, 34, WHITE, True), 52, 8, fill=cl)
            c.text(29, j * 400 + 49, t1, 34, WHITE, True)
        t = k * 0.26
        j0 = 0
        if k > 70:
            c.rrect(12, 320, 430, 46, 8, fill=INK)
            c.text(29, 354, 'It cannot start on the ramp', 32, WHITE, True)
        fr.append(c.arr()[:778])
    write_gif(fr, GIF + 'E4_slide54_simulation_rec.gif', 9, 96, dither='none', hold_last=16)

# FIGURE E4_exercise_recording.gif
#        deck E4, "This week in simulation: one small wish" | exercise
#        only this one: python3 E4/E4_animations_2d_and_recording.py recsmall
#        The recorded frames are not in the package any more. This part makes a smaller file from E4_slide54_simulation_rec.gif.
if do('recsmall'):
    from PIL import Image

    im = Image.open(GIF + 'E4_slide54_simulation_rec.gif')
    fr = []
    for k in range(0, im.n_frames, 2):
        im.seek(k)
        c = from_arr(np.array(im.convert('RGB')))
        # neutral labels: the students shall predict the result first
        for j, t1 in enumerate(('Design A: excellent eyes, desktop PC', 'Design B: compressed eyes, robot computer')):
            c.rrect(12, j * 400 + 12, max(640, 34 + c.text(-3000, 0, t1, 34, WHITE, True)), 52, 8, fill=THINK)
            c.text(29, j * 400 + 49, t1, 34, WHITE, True)
        if abs(c.arr()[345, 440].astype(int) - np.array(INK) * 255).max() < 30:  # the old remark at the end of the upper film
            c.rrect(10, 318, 436, 50, 8, fill=INK)
            c.text(29, 354, 'Why does it stay there?', 32, WHITE, True)
        fr.append(np.array(Image.fromarray(c.arr()[..., :3]).resize((1040, 652), Image.LANCZOS)))
    _write_gif(fr, GIF + 'E4_exercise_recording.gif', 5, 80, dither='none')

# FIGURE E4_topic2_cables.png
#        deck E4, "Six details of a good cable" | topic E4.2, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py cables
if do('cables'):
    W, H = 1240, 860
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    PW = lambda p, w, cl: (c.line(p, cl, w))

    def bez(p, n=60):
        P_ = [np.array(q, float) for q in p]
        return [tuple((1 - t) ** 3 * P_[0] + 3 * (1 - t) ** 2 * t * P_[1] + 3 * (1 - t) * t * t * P_[2] + t**3 * P_[3]) for t in np.linspace(0, 1, n)]

    c.rrect(60, 430, 210, 240, 16, fill=AMB)
    c.text(165, 560, 'battery', 38, INK, True, 'c')
    c.rrect(560, 470, 250, 170, 14, fill=GRN)
    c.text(685, 568, 'motor board', 36, WHITE, True, 'c')
    c.rrect(560, 60, 250, 150, 14, fill=THINK)
    c.text(685, 148, 'computer', 38, WHITE, True, 'c')
    c.rrect(1010, 500, 120, 110, 12, fill=(0.60, 0.66, 0.70))
    c.rrect(1130, 535, 50, 40, 4, fill=INK)
    c.text(1070, 655, 'motor', 38, INK, True, 'c')
    c.line([(270, 520), (560, 520)], ACT, 15)
    c.line([(270, 590), (560, 590)], INK, 15)
    c.rrect(286, 488, 92, 64, 8, fill=WHITE, stroke=ACT, lw=5)  # as close to the battery as possible
    c.line([(300, 520), (318, 508), (346, 532), (364, 520)], ACT, 5)
    c.line(bez([(810, 530), (900, 530), (920, 530), (1010, 530)]), ACT, 13)
    c.line(bez([(810, 585), (900, 585), (920, 585), (1010, 585)]), INK, 13)
    # signal cable from the motor (encoder) to the computer: leaves at a right angle, loop, label
    q = [(1070, 500), (1070, 330)]
    c.line(q, SENSE, 7)
    c.line(bez([(1070, 330), (1070, 235), (1000, 235), (1000, 300)]), SENSE, 7)
    c.line(bez([(1000, 300), (1000, 380), (1100, 360), (1090, 270)]), SENSE, 7)
    c.line(bez([(1090, 270), (1080, 135), (980, 135), (836, 135)]), SENSE, 7)
    c.rrect(806, 112, 34, 46, 5, fill=INK)
    c.rrect(836, 122, 22, 26, 3, fill=(0.35, 0.42, 0.48))
    poly(c, [(806, 112), (824, 112), (806, 128)], LT)
    c.line([(896, 112), (896, 160)], INK, 10)
    c.rrect(884, 150, 24, 14, 3, fill=INK)
    for x, y in ((930, 100),):
        c.rrect(x, y, 86, 46, 5, fill=WHITE, stroke=INK, lw=3)
        c.text(x + 43, y + 34, 'M3', 32, INK, True, 'c')
    c.rrect(1028, 410, 84, 42, 5, fill=WHITE, stroke=INK, lw=3)
    c.text(1070, 442, 'M3', 32, INK, True, 'c')
    c.line(bez([(685, 210), (685, 300), (685, 380), (685, 470)]), THINK, 7)
    for n, (x, y) in enumerate(((332, 448), (822, 72), (896, 212), (973, 64), (955, 330), (1150, 465))):
        c.circ(x, y, 29, fill=INK)
        c.text(x, y + 14, str(n + 1), 42, WHITE, True, 'c')
    c.line([(1010, 560), (1010, 560)], INK, 1)
    c.text(60, 60, '', 10)
    c.text(60, 790, 'orange and black: strong currents', 34, GRY)
    c.text(640, 790, 'teal and violet: small signals', 34, GRY)
    cv2.imwrite(AS + 'E4_topic2_cables.png', c.arr()[..., ::-1])

# FIGURE E4_topic4_fleet0.png
#        deck E4, "Ten robots, four weeks: what do you see?" | topic E4.4, chapter E4 of the book
# FIGURE E4_topic4_fleet1.png
#        deck E4, "Three patterns, three causes" | topic E4.4, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py fleet
if do('fleet'):
    rng = np.random.default_rng(12)
    D = 28
    luck = rng.random((10, D)) < 0.035  # one mask for each cause. They come together only in F
    M = [0, 7, 14, 21]
    lo = np.zeros((10, D), bool)
    lo[6] = rng.random(D) < 0.62  # robot 7
    mon = np.zeros((10, D), bool)
    up = np.zeros((10, D), bool)
    for d in M:
        mon[:4, d] = rng.random(4) < 0.95
    up[:, 17:] = rng.random((10, D - 17)) < 0.36
    F = luck | lo | mon | up
    print('faults', F.sum(), 'robot 7', F[6].sum(), 'before', F[:, :17].sum(), 'after', F[:, 17:].sum())
    print('two causes on one day (robot, day, causes):', [(int(r) + 1, int(d) + 1, [n for n, m in (('luck', luck), ('robot 7', lo), ('Monday', mon), ('version', up)) if m[r, d]]) for r, d in zip(*np.nonzero(luck.astype(int) + lo + mon + up > 1))])
    for sol in (0, 1):
        W, H = 1240, 760
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        X = lambda d: 150 + d * 38.2
        Y = lambda r: 120 + r * 56
        c.text(26, 50, 'Every dot: a person had to help this robot on this day', 34, INK, True)
        if sol:
            c.rrect(X(-0.05), Y(6) - 24, 28 * 38.2 + 4, 48, 12, fill=AMB, a=0.45)
            c.rrect(X(17) - 3, Y(0) - 30, 11 * 38.2 + 4, 10 * 56 + 4, 12, fill=ACT, a=0.16)
            [c.rrect(X(d) - 1, Y(0) - 28, 38, 4 * 56, 12, fill=THINK, a=0.30) for d in M]
        for r in range(10):
            c.text(26, Y(r) + 10, f'robot {r+1}', 29, INK, sol and r == 6)
            c.line([(150, Y(r)), (150 + 28 * 38.2, Y(r))], (0.86, 0.89, 0.91), 2)
            for d in range(D):
                if F[r, d]:
                    why = [q for q, m in ((INK, luck), ((0.70, 0.45, 0.05), lo), (THINK, mon), (ACT, up)) if m[r, d]] if sol else [INK]
                    assert len(why) < 3
                    c.circ(X(d) + 18, Y(r), 13, fill=why[0])
                    if len(why) > 1:  # two causes on one day: the dot has two colours
                        a = np.linspace(-math.pi / 2, math.pi / 2, 16)
                        poly(c, [(X(d) + 18 + 13 * math.cos(q), Y(r) + 13 * math.sin(q)) for q in a], why[1])
        for d in range(D):
            if d % 7 == 0:
                c.text(X(d) + 18, Y(10) - 2, 'Mon', 28, THINK if sol else GRY, bool(sol), 'c')
                c.line([(X(d) - 1, Y(0) - 30), (X(d) - 1, Y(9) + 30)], (0.80, 0.84, 0.87), 2)
        c.text(150, Y(10) + 44, 'four weeks', 29, GRY)
        c.line([(X(17) - 1, Y(0) - 38), (X(17) - 1, Y(9) + 34)], ACT if sol else GRY, 4, dash=[10, 9])
        c.text(X(17) + 8, Y(10) + 44, 'version 2.4 on all robots', 29, ACT if sol else GRY, bool(sol))
        cv2.imwrite(AS + f'E4_topic4_fleet{sol}.png', c.arr()[..., ::-1])

# FIGURE E4_topic5_rpn.png
#        deck E4, "A product can hide the worst case" | topic E4.5, chapter E4 of the book
#        only this one: python3 E4/E4_animations_2d_and_recording.py rpn
if do('rpn'):
    W, H = 1240, 300
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    X = lambda v: 50 + v / 1000 * 1130
    c.text(26, 50, 'The 120 numbers that are possible', 36, INK, True)
    for v in J['rpn']:
        c.line([(X(v), 96), (X(v), 200)], ACT if v > 500 else SENSE, 3)
    c.line([(X(0), 200), (X(1000), 200)], INK, 3)
    [c.text(X(v), 240, str(v), 29, GRY, al='c') for v in (0, 200, 400, 600, 800, 1000)]
    c.text(X(1000), 282, 'three marks multiplied', 29, GRY, al='r')
    cv2.imwrite(AS + 'E4_topic5_rpn.png', c.arr()[..., ::-1])
