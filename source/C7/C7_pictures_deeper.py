"""Pictures of the Go deeper part of lecture C7.   .venv/bin/python C7/C7_pictures_deeper.py [name ...]"""
from C7_draw import *

which = sys.argv[1:]
do = lambda n: not which or n in which
D = data('C7_numbers_deeper')
N = data('C7_numbers')

# FIGURE C7_G1_limit.png   the best push over time with and without a limit, and the points against the limit
if do('limit'):
    L = D['limit']
    c = Cv(W, 640)
    x, y, w, h = 80, 80, 500, 440
    f = scale(x, y, w, h, 0, 6, -1.1, 1.1)
    axes(c, x, y, w, h, 'time (s)', 'best push (m/s²)', [(t / 6, str(t)) for t in (0, 2, 4, 6)], [((v + 1.1) / 2.2, num(v)) for v in (-1.0, -0.5, 0, 0.5, 1.0)], 32)
    for m, col in (('1', GRY), ('0.5', THINK)):
        q, a = L[m], float(m)
        c.line([f(0, a), f(q['t1'], a), f(q['T'] - q['t1'], -a), f(q['T'], -a)], col, 8)
    c.text(f(1.2, 0)[0], f(0, 0.86)[1], 'no limit', 34, GRY, True)
    c.text(f(2.35, 0)[0], f(0, 0.42)[1], 'limit 0.5', 34, THINK, True)
    x, w = 740, 460
    f = scale(x, y, w, h, 0.3, 1.05, 6, 8)
    axes(c, x, y, w, h, 'limit for the push (m/s²)', 'fewest points', [((v - 0.3) / 0.75, num(v)) for v in (0.4, 0.6, 0.8, 1.0)], [((v - 6) / 2, num(v)) for v in (6.0, 6.5, 7.0, 7.5, 8.0)], 32)
    c.line([f(float(m), q['points']) for m, q in L.items()], THINK, 8)
    for m in ('0.8', '0.5'):
        a, p, v = float(m), L[m]['price'], L[m]['points']
        c.line([f(a - 0.09, v + 0.09 * p), f(a + 0.12, v - 0.12 * p)], ACT, 6)
        c.circ(*f(a, v), 14, fill=THINK)
    c.text(f(0.53, 0)[0], f(0, 7.02)[1], f"price {L['0.5']['price']:.1f}", 34, ACT, True)
    c.text(f(0.76, 0)[0], f(0, 6.68)[1], f"price {L['0.8']['price']:.2f}", 34, ACT, True)
    print('G1:', {m: {k: round(v, 3) for k, v in q.items()} for m, q in L.items()})
    save(c, 'C7_G1_limit.png')

# FIGURE C7_G2_sweep.png   one run forwards, one backwards
if do('sweep'):
    c = Cv(W, 520)
    n = 6
    for i in range(n):
        x = 90 + i * 205
        c.circ(x, 250, 46, fill=SENSE)
        c.text(x, 262, f'x{i}' if i < n - 1 else 'end', 36, WHITE, True, 'c')
        if i < n - 1:
            c.arrow(x + 54, 235, x + 150, 235, INK, 7, 24)
            c.arrow(x + 150, 268, x + 54, 268, THINK, 7, 24)
            c.rrect(x + 58, 90, 90, 60, 10, fill=ACT)
            c.text(x + 103, 132, f'u{i}', 34, WHITE, True, 'c')
            c.arrow(x + 103, 154, x + 103, 222, ACT, 6, 20)
    c.text(620, 50, 'forwards: where does the robot go?', 36, INK, True, 'c')
    c.text(620, 372, 'backwards: what would one centimetre here change later?', 36, THINK, True, 'c')
    c.text(620, 440, f"1 run forwards + 1 run backwards ({D['slopes']['back_in_runs']:.1f} times as long)", 34, INK, al='c')
    c.text(620, 488, 'instead of 51 runs', 34, INK, al='c')
    save(c, 'C7_G2_sweep.png')

# FIGURE C7_G3_walls.png   a valley with straight walls, two unknowns
if do('walls'):
    c = Cv(W, 690)
    x, y, w, h = 90, 50, 1080, 560
    f = scale(x, y, w, h, -0.05, 4.15, -0.05, 2.45)
    # points = (u1-2.6)^2 + 2.2 (u2-1.35)^2 + 0.8 (u1-2.6)(u2-1.35)
    A = np.array([[1, 0.4], [0.4, 2.2]])
    m = np.array((2.6, 1.35))
    ev, V = np.linalg.eigh(A)
    poly = [(0.1, 0.1), (2.4, 0.1), (2.4, 0.5), (1.2, 1.55), (0.1, 1.55)]
    c.line([f(*p) for p in poly], GRN, 6, 1, None, True, (0.88, 0.95, 0.90))
    for L in (0.05, 0.2, 0.45, 0.8, 1.35, 2.1):
        t = np.linspace(0, 2 * math.pi, 120)
        q = m[:, None] + V @ np.stack([np.sqrt(L / ev[0]) * np.cos(t), np.sqrt(L / ev[1]) * np.sin(t)])
        c.line([f(*p) for p in q.T], THINK, 4, 0.65)
    c.circ(*f(*m), 14, fill=GRY)
    p0, d = np.array((2.4, 0.5)), np.array((-1.2, 1.05))
    s = -(d @ A @ (p0 - m)) / (d @ A @ d)
    best = p0 + np.clip(s, 0, 1) * d
    c.circ(*f(*best), 18, fill=THINK)
    c.text(x + w, f(0, 0.12)[1], 'cheapest, but not allowed', 36, GRY, True, 'r')
    c.line([(x + w - 90, f(0, 0.24)[1]), f(2.66, 1.29)], GRY, 4)
    c.text(f(0.2, 0)[0], f(0, 0.75)[1], 'allowed', 40, GRN, True)
    c.text(f(*best)[0] - 26, f(*best)[1] + 48, 'best', 40, THINK, True, 'r')
    c.arrow(x, y + h, x + w, y + h, GRY, 4, 20)
    c.arrow(x, y + h, x, y - 20, GRY, 4, 20)
    c.text(x + w, y + h + 48, 'first number of the plan', 34, INK, al='r')
    c.text(x + 16, y + 6, 'second number', 34, INK)
    save(c, 'C7_G3_walls.png')

# FIGURE C7_G3_profile.png   the 4 m with and without limits
if do('profile'):
    c = Cv(W, 700)
    q = D['qp']
    t = np.arange(49) * 0.1
    for i, (yt, key, lo, hi, ticks) in enumerate((('speed (m/s)', 'speed', 0, 1.4, (0, 0.5, 1)), ('push (m/s²)', 'push', -1.2, 1.2, (-1, 0, 1)))):
        x, y, w, h = 100, 56 + i * 330, 1100, 220
        f = scale(x, y, w, h, 0, 4.9, lo, hi)
        axes(c, x, y, w, h, '', yt, [(j / 4.9, str(j)) for j in range(5)] if i else [], [((v - lo) / (hi - lo), num(v, 1 if i == 0 else 0)) for v in ticks], 32)
        off = 0.1 if key == 'speed' else 0.05
        for name, col in (('free', GRY), ('with limits', THINK)):
            pts = [f(a + off, b) for a, b in zip(t, q[name][key])]
            c.line(([f(0, 0)] if key == 'speed' else []) + pts, col, 7)
    c.text(1200, 690, 'time (s)', 32, INK, al='r')
    c.text(620, 46, 'without limits', 34, GRY, True)
    c.text(900, 46, 'with limits', 34, THINK, True)
    save(c, 'C7_G3_profile.png')

# FIGURE C7_G4_three.png   shooting, multiple shooting, collocation
if do('three'):
    c = Cv(W, 700)
    way = lambda u: 0.78 - 0.62 * (3 * u * u - 2 * u**3)
    rows = [('Shooting', 'unknown: only the pushes', ACT), ('Multiple shooting', 'unknown: pushes, and the start of each piece', THINK), ('Collocation', 'unknown: pushes and all places', SENSE)]
    for i, (a, b, col) in enumerate(rows):
        y0 = 20 + i * 228
        c.rrect(2, y0, 1236, 212, 16, fill=LT)
        c.text(28, y0 + 48, a, 38, col, True)
        c.text(28, y0 + 94, b, 30, INK)
        g = lambda u, d=0: (620 + 580 * u, y0 + 20 + 180 * (way(u) + d))
        if i == 0:
            c.line([g(u) for u in np.linspace(0, 1, 60)], col, 7)
            c.circ(*g(0), 13, fill=col)
        elif i == 1:
            for j, d in enumerate((0, 0.10, -0.09, 0.07)):
                s = np.linspace(j / 4, (j + 1) / 4, 20)
                c.line([g(u, d + 0.25 * (u - j / 4) * (-1) ** j) for u in s], col, 7)
                c.circ(*g(j / 4, d), 13, fill=col)
        else:
            u = np.linspace(0, 1, 13)
            c.line([g(v) for v in u], col, 3, 0.6)
            for v in u:
                c.circ(*g(v), 12, fill=col)
    save(c, 'C7_G4_three.png')

# FIGURE C7_G5_gains.png   the first gain for a plan of N steps
if do('gains'):
    A, B = np.array([[1, 0.1], [0, 1.0]]), np.array([[0.005], [0.1]])
    Q, R_ = np.diag([0.1, 0.0]), np.array([[0.05]])
    P, g = np.zeros((2, 2)), []                                     # no price at the end of the plan
    for _ in range(60):
        K = np.linalg.solve(R_ + B.T @ P @ B, B.T @ P @ A)
        P = Q + A.T @ P @ (A - B @ K)
        g.append(K.ravel())
    c = Cv(W, 640)
    x, y, w, h = 90, 70, 1110, 440
    f = scale(x, y, w, h, 0, 6, 0, 1.8)
    axes(c, x, y, w, h, 'length of the plan (s)', 'gain', [(t / 6, str(t)) for t in range(7)], [(v / 1.8, num(v)) for v in (0, 0.5, 1.0, 1.5)], 32)
    for j, (col, t) in enumerate(((ACT, 'for the place'), (THINK, 'for the speed'))):
        c.line([f(0.1 * (i + 1), q[j]) for i, q in enumerate(g)], col, 8)
        c.line([f(0, D['lqr']['gain'][j]), f(6, D['lqr']['gain'][j])], col, 3, 0.7, [8, 12])
    c.text(f(3.4, 0)[0], f(0, 1.67)[1], 'for the speed: 1.61', 34, THINK, True)
    c.text(f(3.4, 0)[0], f(0, 1.12)[1], 'for the place: 1.30', 34, ACT, True)
    save(c, 'C7_G5_gains.png')

# FIGURE C7_G5_line.png   braking before a line on a slippery floor: cut LQR against a plan with limits
if do('line'):
    c = Cv(W, 640)
    x, y, w, h = 110, 60, 1090, 450
    f = scale(x, y, w, h, 0, 7, -1.8, 0.5)
    c.rrect(x, y, w, f(0, 0)[1] - y, 2, fill=(0.98, 0.88, 0.86))
    axes(c, x, y, w, h, 'time (s)', 'place (m), the line is at 0', [(t / 7, str(t)) for t in range(8)], [((v + 1.8) / 2.3, num(v)) for v in (-1.5, -1.0, -0.5, 0)], 32)
    c.line([f(0, 0), f(7, 0)], RED, 5)
    for k, col in (('clipped', ACT), ('planned, only the floor', AMB), ('planned', THINK)):
        c.line([f(0.1 * i, v) for i, v in enumerate(D['lqr'][k]['path'][:71])], col, 8)
    past = lambda k: f"{100 * D['lqr'][k]['past']:.0f} cm too far"
    c.text(f(2.5, 0)[0], f(0, -0.55)[1], 'LQR: ' + past('clipped'), 36, ACT, True)
    c.text(f(2.5, 0)[0], f(0, -0.85)[1], 'plan that knows the floor: ' + past('planned, only the floor'), 36, AMBT, True)
    c.text(f(2.5, 0)[0], f(0, -1.15)[1], 'plan that knows the floor and the line: stops', 36, THINK, True)
    save(c, 'C7_G5_line.png')

# FIGURE C7_G7_dice.png   points against simulated movements
if do('dice'):
    c = Cv(W, 660)
    x, y, w, h = 110, 70, 1080, 460
    d = D['dice']
    f = lambda n, p: (x + w * math.log10(n) / 4, y + h * (1 - (p - 14.1) / 1.4))
    axes(c, x, y, w, h, 'simulated movements', 'points of the plan', [(q / 4, t) for q, t in ((0, '1'), (1, '10'), (2, '100'), (3, '1,000'), (4, '10,000'))], [((v - 14.1) / 1.4, num(v)) for v in (14.2, 14.6, 15.0, 15.4)], 32)
    cost = D['slopes']['rounds_in_runs']                            # the work of each round, counted in simulated movements
    sl = [(1 + n, v) for n, v in zip(cost, d['slopes'])]
    c.line([f(*q) for q in sl], THINK, 8)
    for q in sl[:4]:
        c.circ(*f(*q), 11, fill=THINK)
    for name, n, col, t in (('mppi 500', 500, ACT, 'MPPI'), ('cem 200', 200, SENSE, 'CEM')):
        q = d[name]
        X = [n * (k + 1) for k in range(len(q['mean']))]
        c.line([f(a, b) for a, b in zip(X, q['low'])] + [f(a, b) for a, b in list(zip(X, q['high']))[::-1]], col, 1, 0.2, None, True, col)
        c.line([f(a, b) for a, b in zip(X, q['mean'])], col, 7)
    c.text(f(14, 0)[0], f(1, 14.62)[1], 'slopes', 38, THINK, True)
    c.text(f(330, 0)[0], f(1, 14.22)[1], 'MPPI', 38, ACT, True, 'c')
    c.text(f(170, 0)[0], f(1, 14.60)[1], 'CEM', 38, SENSE, True, 'r')
    save(c, 'C7_G7_dice.png')
    print('wide', d['mppi wide']['mean'][0], d['mppi wide']['mean'][-1])
    print('dice: slopes after 3 rounds', d['slopes'][3], 'mppi', d['mppi 500']['mean'][0], d['mppi 500']['mean'][-1], 'cem', d['cem 200']['mean'][-1])

# FIGURE C7_G8_too_late.png   a short plan sees the wall when braking no longer helps
if do('late'):
    c = Cv(W, 620)
    v, a = 1.0, 0.4905
    for i, (T, t1, col) in enumerate(((0.8, 'plan of 0.8 s, slippery floor', RED), (2.5, 'plan of 2.5 s, slippery floor', GRN))):
        y = 150 + i * 300
        s = 330
        X = lambda m: 90 + m * s
        see, need = v * T, v * v / 2 / a
        wall = 0.0 + see
        c.text(60, y - 84, t1, 36, col, True)
        c.line([(X(0), y + 60), (X(2.5), y + 60)], (0.72, 0.86, 0.93), 16)
        c.bot(X(0), y, 0, 40)
        c.rrect(X(wall) + 26, y - 60, 26, 130, 3, fill=INK)
        c.arrow(X(0) + 50, y - 16, X(wall) + 20, y - 16, THINK, 8, 26)
        c.arrow(X(0) + 50, y + 24, X(need), y + 24, col, 8, 26)
        c.text(X(wall) + 70, y - 14, f'sees {see:.1f} m', 32, THINK, True)
        c.text(X(max(need, wall)) + 70, y + 36, f'stops after {need:.2f} m', 32, col, True)
    save(c, 'C7_G8_too_late.png')

# FIGURE C7_G9_belief.png   slippery floor: bowls served full against the grip that the plan assumes
if do('belief'):
    c = Cv(W, 660)
    x, y, w, h = 110, 90, 1080, 440
    q = [(float(k), v['full'], v['time']) for k, v in D['belief'].items()]
    f = lambda g, v: (x + w * math.log(g / 0.025) / math.log(0.7 / 0.025), y + h * (1 - v / 112))
    axes(c, x, y, w, h, 'grip that the plan assumes', 'bowls served full, of 100', [(math.log(g / 0.025) / math.log(28), f'{g:g}') for g in (0.03, 0.05, 0.1, 0.2, 0.6)], [(v / 112, str(v)) for v in (0, 25, 50, 75, 100)], 32)
    c.line([f(0.05, 0), f(0.05, 100)], GRN, 4, 1, [10, 12])
    c.line([f(a, b) for a, b, _ in q], THINK, 7)
    for a, b, _ in q:
        c.circ(*f(a, b), 13, fill=THINK)
    c.text(f(0.052, 0)[0] + 8, f(0.05, 8)[1], 'the real grip', 34, GRN, True)
    save(c, 'C7_G9_belief.png')
    print('belief', q)

# FIGURE C7_G10_slope.png   without contact there is no slope
if do('slope'):
    c = Cv(W, 640)
    x, y, w, h = 90, 70, 1110, 440
    f = scale(x, y, w, h, 0, 20, 0, 30)
    axes(c, x, y, w, h, 'movement of the finger (cm)', 'points', [(t / 20, str(t)) for t in (0, 5, 10, 15, 20)], [], 32)
    u = np.linspace(0, 20, 200)
    hard = np.maximum(0, u - 10)
    soft = 2 * np.log1p(np.exp((u - 10) / 2))
    c.line([f(a, (b - 5) ** 2) for a, b in zip(u, soft)], SENSE, 7)
    c.line([f(a, (b - 5) ** 2) for a, b in zip(u, hard)], ACT, 7)
    c.line([f(10, 0), f(10, 30)], GRY, 3, 1, [10, 10])
    c.text(f(0.4, 0)[0], f(0, 26.4)[1], 'hard contact: flat until it touches', 34, ACT, True)
    c.text(f(0.4, 0)[0], f(0, 17.8)[1], 'soft contact: shows the way', 34, SENSE, True)
    c.text(f(9.8, 0)[0], f(0, 1.6)[1], 'the finger touches here', 32, GRY, True, 'r')
    save(c, 'C7_G10_slope.png')

# FIGURE C7_G11_rounds.png   one round per plan
if do('rounds'):
    c = Cv(W, 560)
    q = D['one_round']
    for i, (k, t) in enumerate((('1', '1 round'), ('2', '2 rounds'), ('8', 'up to 8 rounds'))):
        x = 60 + i * 400
        panel(c, x - 40, 0, 380, 560, t, '', THINK, 40)
        c.text(x + 150, 210, f"{q[k]['full']}", 96, GRN, True, 'c')
        c.text(x + 150, 262, 'of 100 bowls full', 34, INK, al='c')
        c.text(x + 150, 390, f"{q[k]['ms']:.1f} ms", 60, ACT, True, 'c')
        c.text(x + 150, 440, 'for one plan', 34, INK, al='c')
        c.text(x + 150, 500, f"longest {q[k]['longest']:.0f} ms", 32, GRY, al='c')
    save(c, 'C7_G11_rounds.png')
