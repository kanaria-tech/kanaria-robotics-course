import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import heapq

do = do_(sys.argv[1:])
EX = ROOT + '/webots_exercises/C6_1_room_service/controllers/hotel'


def person(c, x, y, r, col=AMB, face=None):
    c.circ(x, y, r, fill=col)
    c.circ(x, y, r * 0.55, fill=INK)


# ---------------------------------------------------------------- three robots, one world

# FIGURE C6_part1_slide08_topic1_archi.gif
#        C6, part 1, slide 8 "Three robots, the same corridor" | topic C6.1 Architectures | book: Figure 24.2 (page 363)
#        only this one: python3 C6/C6_part1_animations_layers_and_behaviour_trees.py archi
if do('archi'):
    RECT = [(2.5, 6.0, 6.5, 6.3), (2.5, 3.7, 2.8, 6.3), (6.2, 3.7, 6.5, 6.3)]
    START = (4.5, 0.9)
    GOAL = (4.5, 9.7)
    WX, WY = 9.0, 10.5

    def near(p):
        b = (9, 0, 0)
        for x0, y0, x1, y1 in RECT + [(-1, -1, 0, 12), (9, -1, 10, 12)]:
            qx, qy = min(max(p[0], x0), x1), min(max(p[1], y0), y1)
            d = math.hypot(p[0] - qx, p[1] - qy)
            b = min(b, (d, p[0] - qx, p[1] - qy))
        return b

    def free(a, b, m=0.42):
        n = int(math.dist(a, b) / 0.05) + 1
        return all(near((a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n))[0] > m for i in range(n + 1))

    def astar(s, g, q=0.1):
        S = (round(s[0] / q), round(s[1] / q))
        Gg = (round(g[0] / q), round(g[1] / q))
        Q = [(0, S)]
        D = {S: 0}
        P = {}
        while Q:
            f, u = heapq.heappop(Q)
            if u == Gg:
                break
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    v = (u[0] + dx, u[1] + dy)
                    if v == u or not (0 < v[0] < WX / q and 0 < v[1] < WY / q) or near((v[0] * q, v[1] * q))[0] < 0.45:
                        continue
                    d = D[u] + math.hypot(dx, dy)
                    if d < D.get(v, 1e9):
                        D[v] = d
                        P[v] = u
                        heapq.heappush(Q, (d + math.dist(v, Gg), v))
        w = [Gg]
        while w[-1] != S:
            w.append(P[w[-1]])
        w = [(x * q, y * q) for x, y in w[::-1]]
        o = [w[0]]
        i = 0
        while i < len(w) - 1:
            j = len(w) - 1
            while j > i + 1 and not free(w[i], w[j]):
                j -= 1
            o.append(w[j])
            i = j
        return o

    path = astar(START, GOAL)
    print('path', path, sum(math.dist(a, b) for a, b in zip(path, path[1:])))
    dt = 0.05
    T = 16.0
    PX = lambda t: (3.37 - 0.72 * 8.9 + 0.72 * t, 8.25)  # the person crosses from left to right

    def sim(kind):
        p = list(START)
        tr = []
        w = 1
        end = None
        state = 'drives'
        wait = 0.0
        for k in range(int(T / dt)):
            t = k * dt
            q = PX(t)
            if end is None:
                if kind == 'react':
                    a = np.array(GOAL) - p
                    a = a / np.linalg.norm(a)
                    d, nx, ny = near(p)
                    v = a + (np.array([nx, ny]) / max(d, 0.05) * max(0, (1 / max(d, 0.1) - 1 / 1.1)) * 1.0 if d < 1.1 else 0)
                    dq = np.hypot(p[0] - q[0], p[1] - q[1])
                    v = v / max(1, np.linalg.norm(v))
                    p[0] += v[0] * dt
                    p[1] += v[1] * dt
                    if t > 8 and math.dist(p, tr[-60][0]) < 0.25:
                        end = ('stuck', t - 3)
                elif t >= wait:
                    g = path[w]
                    d = math.dist(p, g)
                    go = 1.0
                    if kind == 'both':
                        rel = (q[0] - p[0], q[1] - p[1])
                        u = ((g[0] - p[0]) / max(d, 1e-6), (g[1] - p[1]) / max(d, 1e-6))
                        al = rel[0] * u[0] + rel[1] * u[1]
                        la = abs(rel[0] * u[1] - rel[1] * u[0])
                        go = 0.0 if -0.2 < al < 1.5 and la < 0.75 else 1.0
                    s = min(d, go * dt)
                    p[0] += (g[0] - p[0]) / max(d, 1e-6) * s
                    p[1] += (g[1] - p[1]) / max(d, 1e-6) * s
                    state = 'waits for the person' if go == 0 else 'drives'
                    if d < 0.02:
                        w += 1
                    if w >= len(path):
                        end = ('goal', t)
                    if math.dist(p, q) < 0.58:
                        end = ('hit', t)
                else:
                    state = 'thinks'
            tr.append((tuple(p), state, end))
        return tr

    R = {k: sim(k) for k in ('react', 'plan', 'both')}
    print({k: v[-1][2] for k, v in R.items()})
    W, H = 1240, 640
    sc = 44.0
    fr = []
    step = 3
    ttl = [('Only reflexes', 'no map, no plan'), ('Only a plan', 'plans once, then drives'), ('Both', 'a plan and a reflex')]

    def draw(k):
        c = Cv(W, H)
        t = k * dt
        for i, kind in enumerate(('react', 'plan', 'both')):
            x = i * 420
            panel(c, x, 400, H, *ttl[i], sz=34)
            p, st, end = R[kind][k]
            f = lambda a: (x + 4 + a[0] * sc - 0, H - 66 - a[1] * sc + 0)
            k_ = c.c
            k_.save()
            k_.rectangle(x + 3, 98, 394, H - 160)
            k_.clip()
            for r in RECT:
                a = f((r[0], r[3]))
                c.rrect(a[0], a[1], (r[2] - r[0]) * sc, (r[3] - r[1]) * sc, 3, fill=INK)
            g = f(GOAL)
            c.circ(*g, 15, stroke=GRN, w=5)
            c.circ(*g, 5, fill=GRN)
            if kind != 'react' and t >= 0:
                c.line([f(a) for a in path], THINK, 4, 0.55, dash=[10, 10])
            tr = [f(a[0]) for a in R[kind][: k + 1 : 4]]
            if len(tr) > 1:
                c.line(tr, ACT, 4, 0.8)
            q = f(PX(t))
            person(c, *q, 14)
            u = f(p)
            c.circ(*u, 14, fill=WHITE, stroke=INK, w=3)
            c.circ(*u, 6, fill=ACT if kind != 'react' else SENSE)
            if end and end[0] == 'hit':
                [c.line([(u[0] + 26 * c_(a), u[1] + 26 * s_(a)), (u[0] + 44 * c_(a), u[1] + 44 * s_(a))], ACT, 6) for a in np.arange(0, 2 * pi, pi / 4)]
            k_.restore()
            m = (
                {
                    'stuck': ('stuck in the dead end', ACT),
                    'hit': (f'hits a person after {end[1]:.0f} s' if end else '', ACT),
                    'goal': (f'arrives after {end[1]:.0f} s' if end else '', GRN),
                }[end[0]]
                if end
                else (st, GRY)
            )
            c.text(x + 200, H - 22, m[0], 32, m[1], True, 'c')
        return c.arr()

    n = int(T / dt) - 1
    fr = [draw(k) for k in range(0, n, step)] + [draw(n)]
    write_gif(fr, GIF + 'C6_part1_slide08_topic1_archi.gif', 14, 64, dither='none', hold_last=26)
# ---------------------------------------------------------------- one second, three clocks

# FIGURE C6_part1_slide09_topic1_layers.gif
#        C6, part 1, slide 9 "The answer today: three layers, three clocks" | topic C6.1 Architectures | book: Figure 24.3 (page 364)
#        only this one: python3 C6/C6_part1_animations_layers_and_behaviour_trees.py layers
if do('layers'):
    W, H = 1240, 600
    x0, x1 = 330, 1200
    N = 1000
    v = 0.0
    I = 0.0
    act = []
    ref = []
    rng = np.random.default_rng(3)
    for i in range(N):
        t = i / 1000
        m = i // 50 * 50 / 1000
        r = 0.55 + 0.25 * s_(2 * pi * 0.8 * m) + 0.0
        ref.append(r)
        load = 0.9 if 0.560 < t < 0.600 else 0.0  # door sill
        e = r - v
        I += e * 0.001 * 60
        u = 6 * e + I
        v += 0.001 * (u * 6 - 6 * v - load * 18)
        act.append(v)
    print('largest dip', max(ref[i] - act[i] for i in range(555, 700)))
    fr = []
    Y = [(150, 'Where to?', '1 per second', THINK), (330, 'Which way round?', '20 per second', SENSE), (510, 'Turn the wheels', '1000 per second', ACT)]
    for k in range(101):
        n = min(N, k * 10)
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        X = lambda i: x0 + (x1 - x0) * i / N
        c.text(24, 46, 'One second in a delivery robot', 34, INK, True)
        c.text(x1, 46, f'{n} ms', 34, GRY, True, 'r')
        for (y, a, b, col), cnt in zip(Y, (1, min(20, n // 50 + 1), max(1, n))):
            c.rrect(24, y - 70, 1192, 150, 12, fill=WHITE)
            c.text(44, y - 20, a, 33, col, True)
            c.text(44, y + 16, b, 28, GRY)
            c.text(44, y + 60, f'{cnt}', 38, col, True)
        c.text(x0 + 30, 162, 'Room 202, along the left corridor', 34, THINK, True)
        c.circ(X(0) + 4, 150, 10, fill=THINK)
        f = lambda q, y: y + 62 - (q - 0.12) * 150
        pts = []
        for i in range(0, n + 1, 50):
            j = min(i, N - 1)
            pts += [(X(i), f(ref[j], Y[1][0])), (X(min(i + 50, n)), f(ref[j], Y[1][0]))]
        if len(pts) > 1:
            c.line(pts, SENSE, 5)
        [c.circ(X(i), f(ref[i], Y[1][0]), 6, fill=SENSE) for i in range(0, min(n, N - 1) + 1, 50)]
        if n > 2:
            c.line([(X(i), f(act[i], Y[2][0])) for i in range(0, n, 2)], ACT, 5)
        if n >= 560:
            c.text(X(612), Y[2][0] + 58, 'door sill', 28, INK, True)
            c.line([(X(560), Y[2][0] - 62), (X(560), Y[2][0] + 72)], INK, 2, dash=[6, 8])
        c.line([(X(n), 84), (X(n), 586)], GRY, 2)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C6_part1_slide09_topic1_layers.gif', 14, 64, dither='none', hold_last=24)
# ---------------------------------------------------------------- the tick

# FIGURE C6_part1_slide19_topic2_tick.gif
#        C6, part 1, slide 19 "The question comes again and again" | topic C6.2 State machines and behaviour trees | book: Figure 24.6 (page 367)
#        only this one: python3 C6/C6_part1_animations_layers_and_behaviour_trees.py tick
if do('tick'):
    sys.path.insert(0, EX)
    import trees as tr

    DT = 1.8  # seconds between two ticks: knocks at tick 4; tick 9 comes after 9.0 s, tick 10 after 10.8 s, so the limit of 10 s is over
    clock = [0.0]
    tr.Timeout.clock = lambda: clock[0]
    visits = []
    base = tr.Node.tick

    def tick(self):
        visits.append(('ask', self))
        a = base(self)
        visits.append((a, self))
        return a

    tr.Node.tick = tick
    st = {'go': 0, 'knock': 0}

    def go():
        st['go'] += 1
        return 'success' if st['go'] > 3 else 'running'

    def knock():
        return 'running'

    def hand():
        return 'success'

    def note():
        return 'success'

    A_ = tr.Do(go)
    K = tr.Do(knock)
    B = tr.Do(hand)
    T_ = tr.Timeout(10, K)
    S2 = tr.Sequence(T_, B)
    Nn = tr.Do(note)
    F = tr.Fallback(S2, Nn)
    Rr = tr.Sequence(A_, F)
    P = {
        Rr: (520, 150, 'Sequence'),
        A_: (190, 300, 'drive to 202'),
        F: (790, 300, 'Fallback'),
        S2: (560, 440, 'Sequence'),
        Nn: (1060, 440, 'leave a note'),
        T_: (400, 580, 'knock, 10 s at most'),
        B: (760, 580, 'hand over'),
    }
    E = [(Rr, A_), (Rr, F), (F, S2), (F, Nn), (S2, T_), (S2, B)]
    COL = {'running': ACT, 'success': GRN, 'failure': (0.75, 0.22, 0.17), None: (0.66, 0.71, 0.74)}
    W, H = 1240, 680
    fr = []
    stat = {n: None for n in P}
    story = ''

    def draw(cur=None, n=0):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        c.text(24, 46, f'Tick {n}', 36, INK, True)
        c.text(150, 46, story, 32, GRY)
        for i, (a, b) in enumerate((('running', 'running'), ('success', 'success'), ('failure', 'failure'))):
            c.circ(870 + i * 130 - 14, 84, 9, fill=COL[a])
            c.text(870 + i * 130, 93, b, 28, GRY)
        for a, b in E:
            pa, pb = P[a], P[b]
            c.line([(pa[0], pa[1] + 34), (pb[0], pb[1] - 34)], LINE, 5)
        for q, (x, y, t) in P.items():
            leaf = q in (A_, Nn, T_, B)
            w = 250 if not leaf else (320 if q is T_ else 240)
            s = stat[q]
            c.rrect(x - w / 2, y - 34, w, 68, 34 if not leaf else 10, fill=COL[s] if s else WHITE, stroke=COL[s], lw=3)
            c.text(x, y + 11, t, 32, WHITE if s else GRY, True, 'c')
            if q is cur:
                c.rrect(x - w / 2 - 8, y - 42, w + 16, 84, 40 if not leaf else 16, stroke=THINK, lw=6)
        return c.arr()

    ans = 'running'
    n = 0
    words = []
    while ans == 'running':
        n += 1
        visits.clear()
        ans = Rr.tick()
        clock[0] += DT
        story = (
            'drives'
            if visits[2][0] == 'running'
            else ('nobody opens after 10 s: failure, so plan B' if ans == 'success' else f'has knocked, waits: {(n-4)*DT:.0f} s')
        )
        stat = {q: None for q in P}
        for what, node in visits:
            if node is K:
                continue
            if what == 'ask':
                fr.append(draw(node, n))
            else:
                stat[node] = what
                fr.append(draw(node, n))
        fr += [draw(None, n)] * 2
    print('ticks', n, len(fr))
    write_gif(fr, GIF + 'C6_part1_slide19_topic2_tick.gif', 9, 64, dither='none', hold_last=14)


# ---------------------------------------------------------------- guard: asked once or at every tick (runs the code of the exercise)
def runex(key):
    import types, subprocess
    import C6_part1_webots_variants as v

    code = 'import tools\nL=[]\no=tools.Hotel.step\ndef st(s,t):\n    r=o(s,t); L.append((round(s.time,3),s.s,s.battery,len(s.delivered),dict(s.knocks),s.dead,[n for n in (201,202,203) if n in s.delivered],s.goal,s.speed)); return r\ntools.Hotel.step=st\n' + v.code(
        key
    ).replace(
        'panel.result(**hotel.report(answer))\nhotel.wait()', 'import pickle; pickle.dump((L,answer),open("/tmp/robotics/C6/log.pkl","wb"))'
    )
    open('/tmp/robotics/C6/runex.py', 'w').write(code)
    subprocess.run(['python3', '/tmp/robotics/C6/runex.py'], env=dict(os.environ, PYTHONPATH=f'{ROOT}/C6/C6_fake_webots:{EX}'), check=True)
    import pickle

    return pickle.load(open('/tmp/robotics/C6/log.pkl', 'rb'))


def ring(s):
    sys.path.insert(0, (ROOT + '/C6/C6_fake_webots'))
    sys.path.insert(0, EX)
    import tools

    return tools.on_ring(s)


# FIGURE C6_part1_slide20_topic2_guard.gif
#        C6, part 1, slide 20 "Some questions must be asked every time" | topic C6.2 State machines and behaviour trees | book: Figure 24.7 (page 367)
#        only this one: python3 C6/C6_part1_animations_layers_and_behaviour_trees.py guard
if do('guard'):
    A = [runex('3 bat base'), runex('3 bat done')]
    W, H = 1240, 640
    sc = 72.0
    T = 64.0
    fr = []
    PL = {201: 1.5, 202: 3.0, 203: 4.5}
    ttl = [('Asked once, in the morning', 'Sequence(battery_ok, work)'), ('Asked at every tick', 'ReactiveSequence(battery_ok, work)')]

    def draw(t):
        c = Cv(W, H)
        for i, (L, ans) in enumerate(A):
            x = i * 630
            panel(c, x, 610, H, *ttl[i], sz=34)
            k = min(len(L) - 1, int(t / 0.032))
            tm, s, b, nd, kn, dead, dl, goal, sp = L[k]
            b = max(b, 0)
            f = lambda p: (x + 90 + p[0] * sc, 430 - p[1] * sc)
            q = [f(p) for p in ((0, 0), (6, 0), (6, 2.6), (0, 2.6))]
            c.line(q, LINE, 44, close=True)
            c.circ(*f((1, 0)), 20, fill=GRN)
            c.text(f((1, 0))[0], f((1, 0))[1] + 56, 'reception', 28, GRN, True, 'c')
            for r, px in PL.items():
                u = f((px, 2.6))
                done = r in dl
                c.rrect(u[0] - 38, u[1] - 72, 76, 42, 8, fill=GRN if done else WHITE, stroke=GRN if done else GRY, lw=3)
                c.text(u[0], u[1] - 41, str(r), 30, WHITE if done else GRY, True, 'c')
            u = f(ring(s))
            c.circ(*u, 17, fill=INK if not dead else ACT)
            c.circ(*u, 7, fill=ACT if not dead else WHITE)
            col = GRN if b > 25 else (AMB if b > 10 else ACT)
            c.rrect(x + 24, 508, 340, 44, 8, fill=WHITE, stroke=GRY, lw=3)
            c.rrect(x + 28, 512, max(16, 332 * b / 100), 36, 6, fill=col)
            c.text(x + 380, 542, f'{b:.0f} %', 36, INK, True)
            done = t >= L[-1][0]
            hm = s < 0.03 or s > 17.17
            m = (
                'battery empty in the corridor'
                if dead and done
                else (
                    'all three rooms, and home'
                    if done
                    else (
                        'charges at the reception'
                        if hm and b < 99.5 and tm > 3 and i
                        else ('drives home to charge' if i and goal and goal[0] == 'reception' and nd < 3 else f'{nd} of 3 rooms done')
                    )
                )
            )
            c.text(x + 24, 606, m, 34, (ACT if dead else GRN) if done else INK, True)
            c.text(x + 586, 606, f'{min(t,L[-1][0]):.0f} s', 34, GRY, True, 'r')
        return c.arr()

    print([(l[0][-1][0], l[1]) for l in A])
    n = 100
    e = A[1][0][-1][0] + 0.5
    fr = [draw(e * k / n) for k in range(n + 1)]
    write_gif(fr, GIF + 'C6_part1_slide20_topic2_guard.gif', 12, 64, dither='none', hold_last=26)
# ---------------------------------------------------------------- state machine grows, tree grows

# FIGURE C6_part1_slide17_topic2_explode.gif
#        C6, part 1, slide 17 "What happens when faults are added" | topic C6.2 State machines and behaviour trees | book: Figure 24.5 (page 366)
#        only this one: python3 C6/C6_part1_animations_layers_and_behaviour_trees.py explode
if do('explode'):
    W, H = 1240, 660
    ST = ['drive', 'knock', 'wait', 'hand over', 'next room', 'go home']
    F = ['battery low', 'laser silent', 'stop button']
    fr = []
    Ce = (300, 340)
    Rr = 165
    ps = [(Ce[0] + Rr * 1.12 * c_(-pi / 2 + i * pi / 3), Ce[1] + Rr * s_(-pi / 2 + i * pi / 3)) for i in range(6)]
    Fp = [(98, 590, 'charge'), (300, 610, 'crawl'), (502, 590, 'stand still')]

    def draw(nf, u):
        c = Cv(W, H)
        panel(c, 0, 600, H, 'State machine', 'a new event needs an arrow from every state', sz=34)
        panel(c, 620, 620, H, 'Behaviour tree', 'a new event is one new branch on the left', sz=34)
        for f in range(nf + 1):
            if f == nf and u <= 0 or f >= 3:
                continue
            x, y, _ = Fp[f]
            a = 1 if f < nf else u
            for i, p in enumerate(ps):
                if a * 6 > i:
                    c.line([p, (x, y - 26)], [AMB, THINK, ACT][f], 3, 0.75)
        for i in range(6):
            a, b = ps[i], ps[(i + 1) % 6]
            d = math.dist(a, b)
            v = ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
            c.arrow(a[0] + v[0] * 66, a[1] + v[1] * 40, b[0] - v[0] * 70, b[1] - v[1] * 42, INK, 4, 16)
        for i, p in enumerate(ps):
            c.rrect(p[0] - 72, p[1] - 26, 144, 52, 26, fill=SENSE)
            c.text(p[0], p[1] + 10, ST[i], 29, WHITE, True, 'c')
        for f in range(3):
            if f < nf or (f == nf and u > 0.2):
                x, y, t = Fp[f]
                c.rrect(x - 74, y - 26, 148, 52, 26, fill=[AMB, THINK, ACT][f])
                c.text(x, y + 10, t, 29, INK if f == 0 else WHITE, True, 'c')
        n1 = 6 + 6 * nf + (int(6 * u + 0.01) if nf < 3 else 0)
        c.text(570, 140, f'{n1} arrows', 38, INK, True, 'r')
        # tree
        root = (930, 200)
        c.rrect(root[0] - 150, root[1] - 30, 300, 60, 30, fill=INK)
        c.text(root[0], root[1] + 10, 'ReactiveSequence', 30, WHITE, True, 'c')
        m = nf + (1 if u > 0.2 and nf < 3 else 0)
        xs = [1130] + []

        def br(x, y, t, col, fg=WHITE):
            c.line([(root[0], root[1] + 30), (x, y - 26)], LINE, 5)
            c.rrect(x - 68, y - 26, 136, 52, 10, fill=col)
            c.text(x, y + 10, t, 28, fg, True, 'c')

        br(1150, 340, 'work', SENSE)
        for i, p in enumerate(ST):
            y = 404 + i * 40
            c.text(1150, y + 4, p, 28, GRY, al='c')
        for f in range(m):
            x = [1000, 850, 700][f]
            br(x, 340, ['battery', 'laser', 'button'][f], [AMB, THINK, ACT][f], INK if f == 0 else WHITE)
            c.text(x, 404 + 4, ['charge', 'crawl', 'stand'][f], 28, GRY, al='c')
        c.text(1210, 140, f'{m} new branch' + ('es' if m != 1 else ''), 38, INK, True, 'r')
        return c.arr()

    fr = [draw(0, 0)] * 10
    for f in range(3):
        fr += [draw(f, (k + 1) / 12) for k in range(12)] + [draw(f + 1, 0)] * 12
    write_gif(fr, GIF + 'C6_part1_slide17_topic2_explode.gif', 12, 64, dither='none', hold_last=24)
