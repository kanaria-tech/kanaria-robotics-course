"""New and redrawn pictures and animations of D4, part 2 (rework of December 2026).

    .venv/bin/python D4/D4_part2_new_pictures.py               all
    .venv/bin/python D4/D4_part2_new_pictures.py ring amdahl   only these
If the drawing library cairo is not found on a Mac:  export DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
import json

do = do_(sys.argv[1:])
AMBT = (0.72, 0.46, 0.05)  # dark amber for text
read = lambda f: json.load(open(f'{ROOT}/D4/{f}.json'))


def mix(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


def bar(c, x, y, w, h, col, a=1):
    c.rrect(x, y, max(w, 0.5), h, min(6, h / 2, max(w, 0.5) / 2), fill=col, a=a)


def card(c, x, y, w, h, col=LT):
    c.rrect(x + 1, y + 1, w - 2, h - 2, 18, fill=col)


def png(c, name):
    cv2.imwrite(AS + name, c.arr()[..., ::-1])
    print(name, c.w, 'x', c.h)


# FIGURE D4_part2_topic3_trip.gif
#        D4, part 2, slide "How far away is the cloud?" | topic D4.3
#        The dots run with the measured median time of one trip (D4_part2_way_to_the_cloud.json), 40 times slower than in reality.
#        only this one: python3 D4/D4_part2_new_pictures.py trip
if do('trip'):
    J = read('D4_part2_way_to_the_cloud')
    L = [('Wi-Fi router', 'same building', J['Wi-Fi router']['median'], GRN), ('Frankfurt', '2,600 km', J['Frankfurt']['median'], SENSE), ('Virginia, USA', '9,100 km', J['Virginia (USA)']['median'], THINK)]
    W, H = 1240, 700
    TT = 200.0
    fr = []
    N = 100
    for f in range(N):
        t = min(TT, f * TT / (N - 12))
        c = Cv(W, H)
        for i, (nm, km, T, col) in enumerate(L):
            y0 = i * 158
            card(c, 0, y0, W, 148)
            c.text(24, y0 + 50, nm, 35, col, True)
            c.text(24, y0 + 88, km, 30, GRY)
            x0, x1, y = 330, 940, y0 + 78
            c.line([(x0, y), (x1, y)], LINE, 8)
            c.rrect(x0 - 26, y - 26, 52, 52, 10, fill=INK)
            c.text(x0, y + 60, 'robot', 27, GRY, al='c')
            c.rrect(x1 - 26, y - 30, 52, 60, 8, fill=col)
            n = int(t // T)
            u = (t % T) / T
            v = 2 * u if u < 0.5 else 2 - 2 * u
            if t < TT or i < 2:
                c.circ(x0 + (x1 - x0) * v, y, 17, fill=ACT if u < 0.5 else AMB)
            c.text(1210, y0 + 62, f'{n}', 56, INK, True, 'r')
            c.text(1210, y0 + 98, 'answers' if n != 1 else 'answer', 28, GRY, al='r')
        card(c, 0, 480, W, 220)
        c.text(24, 530, f'{t:.0f} ms', 44, INK, True)
        c.text(200, 530, 'have passed. A robot at 1 m/s has driven', 32, INK)
        c.text(1210, 530, f'{t/10:.0f} cm', 44, ACT, True, 'r')
        x = lambda q: 60 + q / 20 * 1110
        c.line([(x(0), 650), (x(20), 650)], GRY, 4)
        for q in range(0, 21, 5):
            c.line([(x(q), 650), (x(q), 664)], GRY, 4)
            c.text(x(q), 692, f'{q} cm', 26, GRY, al='c')
        c.rrect(x(t / 10) - 30, 588, 60, 44, 10, fill=ACT)
        c.circ(x(t / 10) - 16, 638, 11, fill=INK)
        c.circ(x(t / 10) + 16, 638, 11, fill=INK)
        fr.append(c.arr())
    fr = fr[36:] + [fr[-1]] * 8 + fr[:36]
    write_gif(fr, GIF + 'D4_part2_topic3_trip.gif', 12, 64, dither='none')


# ---- radio in a building: simple textbook model of the signal; the robot falls back to its own small network
class Building:
    sc, ox, oy, LX, LY = 36.0, 20, 20, 33.0, 13.0  # metres
    AP = [(4.0, 10.0), (17.0, 3.0)]
    WL = [((9, 0), (9, 8)), ((9, 10), (9, 13)), ((22, 0), (22, 5.2)), ((22, 7.4), (22, 13)), ((13, 8.5), (19.5, 8.5)), ((26.5, 4), (26.5, 13))]
    TH = [6, 6, 14, 14, 6, 9]
    PTS = [(2, 4), (7.5, 4), (7.5, 9), (11, 9), (11, 5.5), (19, 5.5), (20.5, 6.3), (24, 6.3), (24, 2), (30, 2), (30, 10.5), (30, 2), (24, 2), (24, 6.3), (20.5, 6.3)]

    def rssi(s, x, y):
        def cross(p, q, a, b):
            d = lambda u, v, w: (v[0] - u[0]) * (w[1] - u[1]) - (v[1] - u[1]) * (w[0] - u[0])
            return d(p, q, a) * d(p, q, b) < 0 and d(a, b, p) * d(a, b, q) < 0

        return max(-38 - 30 * math.log10(max(0.8, math.hypot(x - a, y - b))) - sum(t for (w, t) in zip(s.WL, s.TH) if cross((x, y), (a, b), *w)) for a, b in s.AP)

    def path(s):
        o = []
        for a, b in zip(s.PTS, s.PTS[1:]):
            n = max(1, int(math.dist(a, b) / 0.36))
            o += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n)]
        return o

    def drive(s, seed):
        r = np.random.default_rng(seed)
        lat = []
        for q in s.sig:
            p = 1 / (1 + math.exp((q + 78) / 2.2))
            k = 1
            while r.random() < p and k < 60:
                k += 1
            lat.append(min(999, 38 + r.exponential(6) + k * (9 + 4 * k)))
        return lat

    def __init__(s):
        s.p = s.path()
        s.sig = [s.rssi(*q) for q in s.p]


# FIGURE D4_part2_topic3_wifi.gif
#        D4, part 2, slide "When the answer does not come" | topic D4.3 | book
#        only this one: python3 D4/D4_part2_new_pictures.py wifi
if do('wifi'):
    B = Building()
    share = [np.mean([l < 150 for l in B.drive(k)]) for k in range(1000)]
    J = dict(drives=1000, mean=float(np.mean(share)), low=float(np.percentile(share, 2.5)), high=float(np.percentile(share, 97.5)))
    lat = B.drive(4)
    J['this drive'] = float(np.mean([l < 150 for l in lat]))
    print(J)
    json.dump(J, open(ROOT + '/D4/D4_part2_wifi.json', 'w'))
    W, H = 1240, 760
    sc, ox, oy, LX, LY = B.sc, B.ox, B.oy, B.LX, B.LY
    path, N = B.p, len(B.p)
    G_ = np.array([[B.rssi((i + 0.5) / 2.0, (j + 0.5) / 2.0) for i in range(66)] for j in range(26)])
    mode = [l < 150 for l in lat]
    fr = []
    X = lambda x: ox + x * sc
    Y = lambda y: oy + (LY - y) * sc
    base = Cv(W, H)
    base.rrect(1, 1, W - 2, 506, 14, fill=LT)
    for j in range(26):
        for i in range(66):
            u = float(np.clip((G_[j, i] + 92) / 52, 0, 1))
            k = base.c
            k.rectangle(X(i / 2), Y(j / 2 + 0.5), sc / 2 + 0.5, sc / 2 + 0.5)
            base.col(mix((0.96, 0.80, 0.76), (0.62, 0.87, 0.86), u))
            k.fill()
    for (a, b), t in zip(B.WL, B.TH):
        base.line([(X(a[0]), Y(a[1])), (X(b[0]), Y(b[1]))], INK, 9 if t < 10 else 15)
    base.line([(X(0), Y(0)), (X(LX), Y(0)), (X(LX), Y(LY)), (X(0), Y(LY))], INK, 9, close=True)
    for a, b in B.AP:
        base.circ(X(a), Y(b), 12, fill=THINK)
        [base.circ(X(a), Y(b), 12 + 13 * q, stroke=THINK, w=4, a=0.8 - 0.2 * q) for q in (1, 2, 3)]
    base.rrect(X(23.2), Y(12.4), 150, 40, 8, fill=WHITE, a=0.85)
    base.text(X(23.2) + 12, Y(12.4) + 30, 'weak radio', 28, INK)
    base.rrect(X(0.6), Y(12.4), 164, 40, 8, fill=WHITE, a=0.85)
    base.text(X(0.6) + 12, Y(12.4) + 30, 'strong radio', 28, INK)
    b0 = base.arr()
    XX = lambda k: 90 + 1110 * k / N
    YL = lambda v: 735 - min(v, 600) / 600 * 165
    for k in range(0, N, 2):
        c = from_arr(b0)
        x, y = path[k]
        x2, y2 = path[min(N - 1, k + 1)]
        m = mode[k]
        a = min(B.AP, key=lambda a_: math.dist(a_, (x, y)))
        if m:
            c.line([(X(x), Y(y)), (X(a[0]), Y(a[1]))], THINK, 4, 0.8, [3, 12])
        c.circ(X(x), Y(y), 34, fill=THINK if m else ACT, a=0.25)
        c.bot(X(x), Y(y), -math.atan2(y2 - y, x2 - x), 23)
        c.rrect(1, 516, W - 2, 242, 14, fill=LT)
        c.text(20, 552, 'time until the answer comes', 30, GRY)
        c.text(1215, 552, 'large network in the building' if m else 'small network on the robot', 33, THINK if m else ACT, True, 'r')
        c.line([(86, YL(150)), (1204, YL(150))], INK, 2.5, 0.8, [8, 8])
        c.text(80, YL(150) + 9, '150 ms', 25, INK, al='r')
        for q in range(k + 1):
            bar(c, XX(q), YL(lat[q]), max(2.5, 1110 / N - 1.5), 735 - YL(lat[q]), THINK if mode[q] else ACT)
        c.line([(86, 736), (1204, 736)], INK, 3)
        fr.append(c.arr())
    fr = fr[N // 3 :] + [fr[-1]] * 12 + fr[: N // 3]
    write_gif(fr, GIF + 'D4_part2_topic3_wifi.gif', 10, 96, dither='none')

# FIGURE D4_part2_topic5_amdahl.gif
#        D4, part 2, slide "The rest does not get faster" | topic D4.5 | the first profile of the laptop (D4_part2_pipeline_on_laptop.json)
#        only this one: python3 D4/D4_part2_new_pictures.py amdahl
if do('amdahl'):
    S5 = read('D4_part2_pipeline_on_laptop')['versions']['1 start']['stages']
    net, rest = S5[2], [S5[0], S5[1], S5[3], S5[4]]
    tot = sum(S5)
    W, H = 1240, 560
    fr = []
    ks = [1] * 10 + list(np.geomspace(1, 2, 12)) + [2] * 12 + list(np.geomspace(2, 10, 14)) + [10] * 12 + list(np.geomspace(10, 2000, 14)) + [1e9] * 22
    lab = [(GRY, 'other stages'), (ACT, 'network')]
    for k in ks:
        c = Cv(W, H)
        card(c, 0, 0, W, H)
        sx = 1130 / tot
        for q, (nm, kk) in enumerate((('Before', 1), ('After', k))):
            y = 120 + q * 170
            n = net / kk
            c.text(50, y - 18, nm, 34, INK, True)
            x = 50
            for v in rest[:2]:
                bar(c, x, y, v * sx - 2, 78, GRY)
                x += v * sx
            if n * sx > 1:
                bar(c, x, y, n * sx - 2, 78, ACT)
                (c.text(x + n * sx / 2, y + 51, f'network {n:.0f} ms' if n * sx > 230 else f'{n:.0f}', 32, WHITE, True, 'c') if n * sx > 60 else None)
            x += n * sx
            for v in rest[2:]:
                bar(c, x, y, v * sx - 2, 78, GRY)
                x += v * sx
            c.text(min(x + 16, 1200) if q else 1190, y + 51 if q and x < 950 else y - 18, f'{sum(rest)+n:.0f} ms', 38, INK, True, 'l' if q and x < 950 else 'r')
        c.text(50, 455, 'Network' + (f' {k:.0f} times faster' if k < 1e6 and k >= 1.5 else ' infinitely fast' if k > 1e6 else ' as before'), 38, ACT, True)
        c.text(50, 515, f'Whole program {tot/(sum(rest)+net/k):.1f} times faster', 38, INK, True)
        fr.append(c.arr())
    fr = fr[-20:] + fr[:-20]
    write_gif(fr, GIF + 'D4_part2_topic5_amdahl.gif', 12, 48, dither='none')

# FIGURE D4_part2_topic5_spread.png
#        D4, part 2, slide "One number is not enough" | topic D4.5 | 2,000 runs on the laptop (D4/intermediate/wall_laptop.npy)
#        only this one: python3 D4/D4_part2_new_pictures.py spread
if do('spread'):
    J = read('D4_part2_pipeline_on_laptop')['spread']['wall']
    w = np.load(ROOT + '/D4/intermediate/wall_laptop.npy')
    W, H = 1240, 620
    c = Cv(W, H)
    card(c, 0, 0, W, H)
    lo, hi = math.floor(J['best']) - 1, max(J['p99'] * 1.35, J['median'] * 2)
    X = lambda v: 60 + (v - lo) / (hi - lo) * 1120
    h, e = np.histogram(np.minimum(w, hi - 0.01), 60, (lo, hi))
    top = 150
    for n, a, b in zip(h, e, e[1:]):
        if n:
            y = max(4, (520 - top) * (n / h.max()) ** 0.5)
            bar(c, X(a) + 1, 520 - y, X(b) - X(a) - 2, y, SENSE if a < J['median'] else (AMB if a < J['p99'] else ACT))
    c.line([(60, 522), (1180, 522)], INK, 3)
    st = 5 if hi - lo < 50 else 10
    for v in range(int(math.ceil(lo / st) * st), int(hi) + 1, st):
        c.line([(X(v), 522), (X(v), 532)], INK, 3)
        c.text(X(v), 562, str(v), 28, INK, al='c')
    c.text(1180, 600, 'milliseconds for one picture (each bar: number of runs, height drawn as a square root)', 26, GRY, al='r')
    for v, t, y, col, al in ((J['median'], f"median {J['median']:.0f} ms", 60, INK, 'l'), (J['p99'], f"99 of 100 below {J['p99']:.0f} ms", 110, ACT, 'l' if X(J['p99']) < 760 else 'r')):
        c.line([(X(v), y - 26), (X(v), 520)], col, 4, 0.9, [10, 8])
        c.text(X(v) + (12 if al == 'l' else -12), y, t, 34, col, True, al)
    if J['worst'] > hi:
        c.text(1186, 505 - 60, f"worst {J['worst']:.0f} ms", 30, ACT, True, 'r')
        poly(c, [(1186, 470), (1210, 484), (1186, 498)], ACT)
        c.line([(1140, 484), (1190, 484)], ACT, 6)
    png(c, 'D4_part2_topic5_spread.png')

# FIGURE D4_part2_topic6_ab.gif
#        D4, part 2, slide "Every update needs a way back" | topic D4.6
#        only this one: python3 D4/D4_part2_new_pictures.py ab
if do('ab'):
    W, H = 1240, 640
    fr = []
    S_ = [
        ('Works', 'The robot runs from place A.', 'Place B holds an older version.', 0),
        ('Download', 'The new version goes to place B.', 'The robot goes on working from A.', 0),
        ('Restart', 'The start program tries B.', 'The robot has no guests at this moment.', 1),
        ('Check', 'Does it start? Does it see? Does it answer?', 'Version 8 has two minutes to say “all is well”.', 1),
        ('No message', 'Two minutes are over, no “all is well”.', 'Version 8 does not have to notice its own fault.', 1),
        ('Back', 'The start program returns to A by itself.', 'The robot was never without a working version.', 0),
    ]
    for i, (nm, sub, sub2, run) in enumerate(S_):
        for k in range(16):
            u = k / 15
            c = Cv(W, H)
            card(c, 0, 0, W, H)
            for j, (L, v) in enumerate((('A', 'version 7'), ('B', 'version 8' if i >= 1 else 'version 6'))):
                x = 60 + j * 420
                act = run == j
                bad = j == 1 and i >= 4
                c.rrect(x, 150, 370, 300, 22, fill=WHITE, stroke=ACT if bad else (SENSE if act else LINE), lw=12 if act or bad else 5)
                c.text(x + 40, 250, L, 96, ACT if bad else (SENSE if act else GRY), True)
                c.text(x + 130, 220, v, 38, INK, True)
                c.text(x + 130, 264, 'runs' if act and not bad else ('faulty' if bad else 'waits'), 34, ACT if bad else (SENSE if act else GRY))
                c.rrect(x + 34, 330, 302, 34, 17, fill=LINE)
                fill = 1.0 if (j == 0 or i != 1) else u
                c.rrect(x + 34, 330, max(34, 302 * fill), 34, 17, fill=ACT if bad else (SENSE if j == 0 else THINK))
                c.text(x + 34, 412, 'complete' if fill >= 1 else f'{100*fill:.0f}% loaded', 30, GRY)
            tx = 60 + 185 + (run * 420 if i not in (2, 5) else ((420 * ease(u)) if i == 2 else 420 * (1 - ease(u))))
            poly(c, [(tx - 26, 96), (tx + 26, 96), (tx, 136)], INK)
            c.text(tx, 82, 'start here', 31, INK, True, 'c')
            for q, st in enumerate(S_):
                y = 150 + q * 50
                c.circ(905, y + 12, 14, fill=(ACT if q == 4 and i == 4 else INK) if q == i else LINE)
                c.text(935, y + 24, st[0], 36, INK if q == i else GRY, q == i)
            c.text(60, 540, sub, 38, INK, True)
            c.text(60, 592, sub2, 31, GRY)
            fr.append(c.arr())
        fr += [fr[-1]] * 10
    fr = fr[-10:] + fr[:-10]                                           # the first frame: back in A, everything at rest
    write_gif(fr, GIF + 'D4_part2_topic6_ab.gif', 14, 64, dither='none')

# FIGURE D4_part2_topic6_waves.gif
#        D4, part 2, slide "In waves, not all at once" | topic D4.6 | book | one simulated release, the averages are in D4_part2_numbers.json
#        only this one: python3 D4/D4_part2_new_pictures.py waves
if do('waves'):
    W, H = 1240, 720
    r = np.random.default_rng(7)
    bad = np.zeros(1000, bool)
    while not (bad[:10].sum() == 0 and 2 <= bad[10:110].sum() <= 4 and bad.sum() == 30):
        bad = r.random(1000) < 0.03
    print('example', bad[10:110].sum(), bad.sum())
    fr = []
    for f in range(64):
        nA = int(np.interp(f, [2, 12], [0, 1000]))
        nB = int(np.interp(f, [2, 5, 18, 24], [0, 10, 10, 110]))
        c = Cv(W, H)
        for q, (nm, n) in enumerate((('All at once', nA), ('In waves: 10, 100, 890', nB))):
            x0 = q * 630
            card(c, x0, 0, 610, H)
            c.text(x0 + 24, 50, nm, 36, INK, True)
            seen = (f >= 16) if q == 0 else (f >= 28)
            kb = int((bad[:n]).sum()) if seen else 0
            for i in range(1000):
                a, b = divmod(i, 25)
                x, y = x0 + 34 + b * 22.6, 86 + a * 13.2
                up = i < n
                c.circ(x, y, 5.4 if not (bad[i] and up and seen) else 7.5, fill=LINE if not up else (ACT if bad[i] and seen else SENSE))
            busy = f < 14 if q == 0 else (f < 6 or 18 <= f < 26)
            c.text(x0 + 24, 668, f'{kb} robots stand still' if seen else ('installing' if busy else 'waiting for reports'), 42, ACT if kb else GRY, True)
            c.text(x0 + 24, 704, ('too late to stop' if q == 0 else 'stopped, 890 robots keep the old version') if seen else '', 29, GRY)
        fr.append(c.arr())
    fr = fr[-14:] + [fr[-1]] * 14 + fr[:-14]
    write_gif(fr, GIF + 'D4_part2_topic6_waves.gif', 8, 48, dither='none')

# FIGURE D4_part2_topic6_ring.gif
#        D4, part 2, slide "The last minute is always on board" | topic D4.6
#        only this one: python3 D4/D4_part2_new_pictures.py ring
if do('ring'):
    W, H = 1240, 700
    n = 30  # 30 places of 2 seconds = 60 seconds
    fr = []
    N, EV, STOP = 96, 52, 62
    for f in range(N):
        c = Cv(W, H)
        card(c, 0, 0, W, H)
        cx, cy, R1, R2 = 350, 350, 170, 290
        head = 26 + min(f, STOP)  # number of written pieces
        froz = f >= STOP
        for k in range(n):
            last = head - 1 - ((head - 1 - k) % n)  # newest piece in this place
            age = head - 1 - last
            a0 = -pi / 2 + 2 * pi * k / n + 0.02
            a1 = a0 + 2 * pi / n - 0.04
            ev = last == 26 + EV
            col = LINE if last < 0 else (ACT if ev else mix(SENSE, LT, 0.75 * age / n))
            pts = [(cx + R2 * c_(a0 + (a1 - a0) * u / 6), cy + R2 * s_(a0 + (a1 - a0) * u / 6)) for u in range(7)]
            pts += [(cx + R1 * c_(a1 - (a1 - a0) * u / 6), cy + R1 * s_(a1 - (a1 - a0) * u / 6)) for u in range(7)]
            poly(c, pts, col)
        a = -pi / 2 + 2 * pi * ((head - 0.5) % n) / n
        c.line([(cx + 104 * c_(a), cy + 104 * s_(a)), (cx + 158 * c_(a), cy + 158 * s_(a))], INK, 12)
        c.text(cx, cy + 4, 'stopped' if froz else 'writing', 34, INK, True, 'c')
        c.text(cx, cy + 38, '60 seconds', 28, GRY, al='c')
        x = 700
        c.text(x, 90, 'The memory is a ring', 38, INK, True)
        c.text(x, 134, 'New pictures replace the oldest ones.', 31, GRY)
        if f >= EV:
            c.rrect(x, 190, 500, 110, 14, fill=ACT)
            c.text(x + 24, 238, 'A guest presses “help”', 36, WHITE, True)
            c.text(x + 24, 278, 'or the robot hits something', 30, WHITE)
        if f >= STOP:
            u = min(1, (f - STOP) / 22)
            c.text(x, 372, 'Writing stops 20 seconds later', 33, INK, True)
            c.text(x, 412, '40 seconds before, 20 seconds after', 31, GRY)
            c.rrect(x, 470, 500, 40, 18, fill=LINE)
            c.rrect(x, 470, max(40, 500 * u), 40, 18, fill=THINK)
            c.text(x, 560, f'{75*u:.0f} of 75 MB sent to the workshop', 32, THINK, True)
        fr.append(c.arr())
    fr = fr[-10:] + [fr[-1]] * 14 + fr[:-10]
    write_gif(fr, GIF + 'D4_part2_topic6_ring.gif', 10, 64, dither='none')


def boxes(im, D, w=4, fs=25):
    """draws the answers of the detector: [(name, score, [x0, y0, x1, y1])]"""
    c = from_arr(im)
    for n, p, b in D:
        c.rrect(b[0], b[1], b[2] - b[0], b[3] - b[1], 4, stroke=ACT, lw=w)
    for n, p, b in D:
        t = {'dining table': 'table', 'potted plant': 'plant'}.get(n, n) + f' {100*p:.0f}'
        tw = len(t) * fs * 0.48 + 14
        x, y = min(b[0], im.shape[1] - tw), max(0, b[1] - fs - 3) if n != 'chair' else min(im.shape[0] - fs - 3, b[3])
        c.rrect(x, y, tw, fs + 3, 4, fill=ACT)
        c.text(x + 7, y + fs * 0.85, t, fs, WHITE, True)
    return c.arr()


# FIGURE D4_part2_topic6_views.jpg
#        D4, part 2, slide "The network stays the same, its pictures change" | topic D4.6 | real answers of YOLOX-tiny, one of the 300 random views
#        only this one: python3 D4/D4_part2_new_pictures.py views
if do('views') or do('blur'):
    sys.path.append(ROOT + '/C3')
    import D4_part2_watching as Wt

    net = Wt.Net(Wt.M + 'yolox_tiny.onnx')
    rr = np.random.default_rng(3)
    # a view with four things that are all found in the clean picture, and in which the blurred picture loses some of them
    best = None
    for i in range(Wt.N):
        if len(Wt.T[i]) != 4:
            continue
        ok = lambda im: sum(q[1] for q in Wt.match(net(im, 0.3), Wt.T[i]))
        if ok(Wt.IM[i]) == 4 and ok(Wt.blur(Wt.IM[i], 6)) in (1, 2) and all(b[0] > 8 and b[2] < 792 for _, b, _ in Wt.T[i]):
            best = i
            break
    print('view', best)
if do('views'):
    im = Wt.IM[best]
    P = [('Clean lens', im), ('Out of focus', Wt.blur(im, 6)), ('Dirty lens', Wt.dirty(im, Wt.lens(1004, 12))), ('Evening light', Wt.dark(im, 0.25, rr))]
    W, H = 1240, 868
    out = np.full((H, W, 3), 255, np.uint8)
    for k, (nm, p) in enumerate(P):
        D = [d for d in net(p, 0.3)]
        q = Wt.match(D, Wt.T[best])
        v = cv2.resize(boxes(p, D, 6, 34), (610, 381), interpolation=cv2.INTER_AREA)
        c = Cv(610, 424)
        c.rrect(0, 0, 610, 60, 10, fill=INK if k == 0 else GRY)
        c.text(16, 32, nm, 30, WHITE, True)
        c.text(594, 32, f'{sum(a[1] for a in q)} of 4 found', 30, WHITE, al='r')
        a = c.arr()
        a[43:424] = v
        y, x = (k // 2) * 444, (k % 2) * 630
        out[y : y + 424, x : x + 610] = a
        print(nm, D)
    cv2.imwrite(AS + 'D4_part2_topic6_views.jpg', out[..., ::-1], [1, 90])

# FIGURE D4_part2_topic6_blur.gif
#        D4, part 2, slide "It sees less and stays sure" | topic D4.6 | book | averages of 300 views (D4_part2_watching.json)
#        only this one: python3 D4/D4_part2_new_pictures.py blur
if do('blur'):
    M6 = read('D4_part2_watching')['blur']
    im = Wt.IM[best]
    W, H = 1240, 700
    fr = []
    sm = [m[0] for m in M6]
    val = lambda k: [m[1][k] for m in M6]
    for s in [0] * 6 + [x / 3 for x in range(1, 25)]:
        b = Wt.blur(im, s) if s > 0.2 else im
        D = net(b, 0.3)
        v = cv2.resize(boxes(b, D, 5, 27), (800, 500))
        c = Cv(W, H)
        card(c, 0, 0, W, H)
        a = c.arr()
        a[20:520, 20:820] = v
        c = from_arr(a)
        c.text(20, 575, f'Blur: {s:.1f} pixels', 38, INK, True)
        c.text(20, 625, 'Picture: one of 300 views, with the boxes of the robot', 29, GRY)
        c.text(20, 668, 'Bars: all 300 views, sharp pictures = 100%', 29, GRY)
        fo = 100 * np.interp(s, sm, val('found')) / val('found')[0]
        co = 100 * np.interp(s, sm, val('score')) / val('score')[0]
        sh = 100 * np.exp(np.interp(s, sm, np.log(val('sharp')))) / val('sharp')[0]
        for j, (nm, x, col) in enumerate((('things really found', fo, ACT), ('mean score', co, THINK), ('sharpness', sh, GRN))):
            y = 70 + j * 200
            c.text(860, y, nm, 34, INK, True)
            c.rrect(860, y + 22, 340, 46, 12, fill=LINE)
            c.rrect(860, y + 22, float(np.clip(340 * x / 105, 8, 340)), 46, 8, fill=col)
            c.text(1200, y + 116, f'{x:.0f}%' if x >= 1 else 'below 1%', 44, col, True, 'r')
        fr.append(c.arr())
    fr = fr[23:] + [fr[-1]] * 8 + fr[:23]                              # the first frame: blur 6
    write_gif(fr, GIF + 'D4_part2_topic6_blur.gif', 5, 128, dither='none')

# FIGURE D4_part2_topic6_signals.png
#        D4, part 2, slide "Which number notices which change?" | topic D4.6 | book | D4_part2_watching.json, part "nights", 50 pictures
#        only this one: python3 D4/D4_part2_new_pictures.py signals
if do('signals'):
    J = read('D4_part2_watching')['nights']
    F = [('Nothing has changed', 'healthy'), ('Out of focus', 'out of focus (6 pixels)'), ('Camera upside down', 'camera upside down'), ('Dirty lens', 'dirty lens (12 spots)'), ('Evening light', 'evening light (0.25)')]
    K = [('Mean', 'score', 'score'), ('Number', 'of boxes', 'boxes'), ('Sharpness', 'of the picture', 'sharp'), ('Brightness', 'of the picture', 'bright')]
    W, H = 1240, 800
    c = Cv(W, H)
    card(c, 0, 0, W, H)
    c.rrect(330, 14, 170, H - 28, 12, fill=WHITE)
    c.text(415, 62, 'Things', 30, INK, True, 'c')
    c.text(415, 98, 'found', 30, INK, True, 'c')
    X = lambda j: 602 + j * 178
    for j, (a, b, _) in enumerate(K):
        c.text(X(j), 62, a, 30, INK, True, 'c')
        c.text(X(j), 98, b, 27, GRY, al='c')
    for i, (nm, k) in enumerate(F):
        y = 196 + i * 128
        c.line([(20, y - 66), (W - 20, y - 66)], LINE, 3)
        c.text(24, y + 11, nm, 30, INK, True)
        v = 100 * J[k]['50']['found']
        c.text(415, y + 14, f'{v:.0f}%', 42, ACT if v < 60 else INK, True, 'c')
        for j, (_, _, q) in enumerate(K):
            p = J[k]['50'][q]
            c.circ(X(j), y, 52, stroke=LINE, w=4)
            c.circ(X(j), y, max(5, 52 * math.sqrt(p)), fill=THINK if p > 0.5 else LINE)
            c.text(X(j), y + 11, '99%' if 0.985 < p < 0.9995 else f'{100*p:.0f}%', 30, WHITE if p > 0.5 else INK, True, 'c')
    png(c, 'D4_part2_topic6_signals.png')

# FIGURE D4_part2_exercise_run.gif
#        D4, part 2, slide "This week in simulation: read the sign in time" | recorded with D4_part2_webots_recording.py
#        only this one: python3 D4/D4_part2_new_pictures.py run
if do('run'):
    import glob

    from PIL import Image

    fr = [Image.open(f).convert('RGB') for f in sorted(glob.glob('/tmp/robotics/recordings/D4_rec3/*.jpg'))]
    assert fr, 'first run D4_part2_webots_recording.py'
    fr = [np.array(f.crop((0, 0, f.width, round(f.width * 0.488))).resize((1000, 488), Image.LANCZOS)) for f in fr[35:95]]  # pictures 35 and 69 show an arrow: slide in print, and the book (0 and 34)
    write_gif(fr, GIF + 'D4_part2_exercise_run.gif', 6.5, 110, dither='none')
