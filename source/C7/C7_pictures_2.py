"""Pictures of C7.3 to C7.6.   .venv/bin/python C7/C7_pictures_2.py [name ...]"""
from C7_draw import *
from C7_numbers import ROBOT, down_the_map, drive, improve, prices
from C7_webots_experiments import count, trips
from planner import MOTOR, TWIST, Plan, brake

which = sys.argv[1:]
do = lambda n: not which or n in which
N = data('C7_numbers')
result = lambda name: count(trips(name))


def bars(c, x, y, w, h, values, limit, col, step=0.1, size=30, words=''):
    """bars above and below a line"""
    mid, n = y + h / 2, len(values)
    c.line([(x, mid), (x + w, mid)], (0.62, 0.67, 0.71), 3)
    b = w / n
    for i, v in enumerate(values):
        q = v / limit * h / 2
        c.rrect(x + i * b + b * 0.14, mid - max(q, 0), b * 0.72, max(abs(q), 2), 1, fill=col)
    if words:
        c.text(x, y - 12, words, size, col, True)


# the first plan of the delivered robot
_, LOG = logged(trolley='none')
AT = LOG[0][1:6]
PL = prices()
PLAN = Plan(AT, PL, 0.6, 2.5)

# FIGURE C7_topic3_list.png   a plan as 25 pushes and 25 turns
if do('list'):
    c = Cv(W, 690)
    f = PLAN.pushes
    bars(c, 70, 90, 1130, 200, [q[0] for q in f], 1.1, ACT, words='push forwards (above) or brake (below)', size=34)
    bars(c, 70, 390, 1130, 200, [q[1] for q in f], 1.4, THINK, words='turn left (above) or right (below)', size=34)
    for i, t in enumerate(('now', 'in 1 s', 'in 2 s')):
        c.text(70 + (0, 452, 904)[i], 650, t, 34, GRY)
    c.text(1200, 650, 'in 2.5 s', 34, GRY, al='r')
    save(c, 'C7_topic3_list.png')

# FIGURE C7_topic3_run.png   the same list as places
if do('run'):
    c = Cv(W, 640)
    k = Cafe(c, x0=-40, y0=640 - 5 * 380 + 60, scale=380, names=False)
    k.waiter(*PLAN.places[-1][:3], a=0.25)
    k.dots(PLAN.places[1:], THINK, 13)
    k.waiter(*AT[:3])
    for i in (9, 24):
        p = PLAN.places[i + 1]
        q = k(p[0], p[1])
        c.line([(q[0], q[1] + 16), (q[0], q[1] + 120)], THINK, 3)
        c.text(q[0], q[1] + 158, f'after {(i + 1) / 10:g} s', 36, THINK, True, 'c')
    c.text(k(3.0, 0)[0], k(0, 1.685)[1], 'counter', 40, WHITE, True, 'c')
    save(c, 'C7_topic3_run.png')
    print('plan ends', [round(q, 2) for q in PLAN.places[-1]], 'after 1 s', [round(q, 2) for q in PLAN.places[10]])

# FIGURE C7_topic3_nudge.png   what is a little more push worth, early and late?
if do('nudge'):
    c = Cv(W, 690)
    s = N['improving']['nudge']['slopes']
    x, y, w, h = 110, 80, 1090, 470
    f = scale(x, y, w, h, 0, 2.5, -0.7, 0.1)
    axes(c, x, y, w, h, 'when the push happens (s)', 'points for 1 m/s² more push', [(t / 2.5, num(t)) for t in (0, 0.5, 1, 1.5, 2, 2.5)], [((v + 0.7) / 0.8, num(v)) for v in (-0.6, -0.4, -0.2, 0)], 32)
    z = f(0, 0)[1]
    for i, v in enumerate(s):
        a, b = f(0.1 * i + 0.015, v), f(0.1 * i + 0.085, v)
        c.rrect(a[0], min(z, a[1]), b[0] - a[0], max(2, abs(a[1] - z)), 1, fill=GRN if v < 0 else RED)
    c.text(f(0.75, 0)[0], f(0, -0.52)[1], 'an early push saves points', 36, GRN, True)
    c.text(f(2.5, 0)[0], f(0, 0.045)[1], 'a late push changes almost nothing', 34, INK, True, 'r')
    save(c, 'C7_topic3_nudge.png')

# FIGURE C7_topic3_part.png   the whole advice can be too much, a part of it helps
if do('part'):
    c = Cv(W, 640)
    f = lambda u: 1.0 + 2.2 * (u - 0.36) ** 2 + (2.6 * (u - 0.72) ** 2 * 3 if u > 0.72 else 0)
    x, y, w, h = 60, 60, 1140, 480
    q = scale(x, y, w, h, -0.12, 1.12, 0.85, 2.7)
    axes(c, x, y, w, h, 'how much of the change', 'points', [((v + 0.12) / 1.24, t) for v, t in ((0, 'nothing'), (0.4, 'a part'), (1, 'all of it'))], [], 34)
    c.line([q(u, f(u)) for u in np.linspace(-0.05, 1.03, 120)], GRY, 7)
    for u, col, t in ((0, INK, 'old plan'), (1, RED, 'worse'), (0.4, GRN, 'better')):
        p = q(u, f(u))
        c.circ(*p, 17, fill=col)
        c.text(p[0] - (30 if u == 1 else 0) + (26 if u == 0 else 0), p[1] - (0 if u == 1 else 32), t, 36, col, True, 'r' if u == 1 else 'l' if u == 0 else 'c')
    save(c, 'C7_topic3_part.png')

# FIGURE C7_topic3_two_valleys.png   two first guesses, two answers
if do('valleys'):
    c = Cv(W, 640)
    c.rrect(0, 0, W, 640, 16, fill=FLOOR)
    s, o = 232, (80, 360)
    p = lambda a: (o[0] + a[0] * s, o[1] - a[1] * s)
    v = N['valleys']
    c.circ(*p((2.0, 0.10)), 0.45 * s, fill=(0.80, 0.83, 0.85), stroke=(0.62, 0.67, 0.71), w=3)
    c.text(p((2, 0.1))[0], p((2, 0.1))[1] + 12, 'table', 34, GRY, True, 'c')
    for name, col in (('left', ACT), ('right', THINK)):
        c.line([p(a) for a in v[name]['first'] if abs(a[1]) < 1.15], col, 4, 0.7, [4, 14])
        c.line([p(a) for a in v[name]['places']], col, 9)
    for name, col in (('left', ACT), ('right', THINK)):
        c.circ(*p(v[name]['places'][-1]), 13, fill=col)
    c.text(p(v['right']['places'][-1])[0] + 26, p(v['right']['places'][-1])[1] + 8, 'after 3.5 s', 34, GRY)
    c.bot(*p((0, 0)), 0, 54)
    c.circ(*p((4, 0)), 26, fill=(0.80, 0.92, 0.84), stroke=GRN, w=5)
    c.text(1215, 46, f"left: {v['left']['points']:.1f} points", 38, ACT, True, 'r')
    c.text(1215, 622, f"right: {v['right']['points']:.1f} points", 38, THINK, True, 'r')
    save(c, 'C7_topic3_two_valleys.png')

# FIGURE C7_topic3_guesses.png   three first guesses, and what becomes of them
if do('guesses'):
    c = Cv(W, 776)
    k = Cafe(c, names=False)
    robot = LOG[34][1:6]
    old = LOG[29]
    op = Plan(old[1:6], PL, 0.6, 2.5)
    g = [('the old plan', op.pushes[5:] + [(0.0, 0.0)] * 5, THINK), ('down the map', down_the_map(robot, 25, WAY), SENSE), ('brake', brake(robot, 25, 0.6), ACT)]
    k.waiter(*robot[:3])
    for i, (n, u, col) in enumerate(g):
        k.way(drive(robot, u), col, 8)
        k.dots([drive(robot, u)[-1]], col, 13)
        e = improve(robot, u, PL)
        print(n, round(PL.total(drive(robot, u), u), 2), '->', round(e[0], 2))
        c.circ(300 + i * 300, 736, 15, fill=col)
        c.text(326 + i * 300, 747, n, 34, col, True)
    save(c, 'C7_topic3_guesses.png')

# FIGURE C7_topic3_dice.png   200 random plans and their weighted average
if do('dice'):
    c = Cv(W, 776)
    k = Cafe(c, names=False)
    r = np.random.default_rng(1)
    robot = LOG[30][1:6]
    n = 300
    base = np.array(down_the_map(robot, 25, WAY)) * 0.5
    U = np.clip(base + r.normal(size=(n, 25, 2)).cumsum(1) * (0.12, 0.45), (-MOTOR, -TWIST), (MOTOR, TWIST))
    P = [[tuple(q) for q in u] for u in U]
    cost = np.array([PL.total(drive(robot, u), u) for u in P])
    w = np.exp(-(cost - cost.min()) / 0.5)
    w /= w.sum()
    order = np.argsort(cost)
    for i in order[::-1]:
        best = np.where(order == i)[0][0] < 30
        k.way(drive(robot, P[i]), THINK if best else (0.72, 0.75, 0.80), 3, 0.65 if best else 0.45)
    mean_ = [tuple(q) for q in np.tensordot(w, U, 1)]
    k.way(drive(robot, mean_), ACT, 10)
    k.waiter(*robot[:3])
    print('dice: best', cost.min(), 'average', PL.total(drive(robot, mean_), mean_), 'slopes', improve(robot, mean_, PL)[0])
    save(c, 'C7_topic3_dice.png')

# FIGURE C7_topic4_map.png   the map of metres that are still to go
if do('map'):
    c = Cv(W, 776)
    k = Cafe(c, names=False)
    n = (int(8 / 0.05), int(5 / 0.05))
    a = np.array([[WAY(0.025 + 0.05 * i, 0.025 + 0.05 * j)[0] for i in range(n[0])] for j in range(n[1])])
    m = np.minimum(a / 8, 1)[..., None]
    img = (1 - m) * np.array((0.80, 0.93, 0.85)) + m * np.array((0.42, 0.38, 0.72))
    for j in range(n[1]):
        for i in range(n[0]):
            if a[j, i] < 15:
                x, y = k(0.05 * i, 0.05 * (j + 1))
                c.c.rectangle(x, y, 0.05 * k.k + 1, 0.05 * k.k + 1)
                c.col(tuple(img[j, i]))
                c.c.fill()
    q = k(0, 2.2)
    c.rrect(q[0], q[1], 4 * k.k, 0.6 * k.k, 5, fill=WOOD)
    for x, y, r in TABLES:
        c.circ(*k(x, y), r * k.k, fill=(0.80, 0.83, 0.85), stroke=(0.62, 0.67, 0.71), w=3)
    for x, y in ((0.7, 0.8), (2.4, 0.7), (4.3, 0.7), (4.75, 1.9), (4.2, 3.0), (3.2, 3.45), (7.2, 0.7), (7.5, 4.4), (7.4, 2.2)):
        v = WAY(x, y)
        p = k(x, y)
        c.arrow(*p, p[0] - 58 * v[1], p[1] + 58 * v[2], WHITE, 7, 24)
        c.text(p[0], p[1] + (52 if v[2] <= 0.2 else -22), f'{v[0]:.1f}', 34, WHITE, True, 'c')
    c.circ(*k(*GUEST), 0.17 * k.k, fill=WHITE, stroke=GRN, w=5)
    save(c, 'C7_topic4_map.png')

# FIGURE C7_topic4_loop.png   measure, plan, first step, again
if do('loop'):
    c = Cv(W, 690)
    items = [((260, 170), 'Measure', 'where am I now?', SENSE), ((980, 170), 'Plan', 'the next 2.5 seconds', THINK), ((620, 540), 'Drive', 'only the first 0.1 s', ACT)]
    c.arrow(470, 170, 760, 170, INK, 10, 34)
    c.arrow(910, 270, 780, 430, INK, 10, 34)
    c.arrow(460, 430, 330, 270, INK, 10, 34)
    for (x, y), a, b, col in items:
        c.rrect(x - 210, y - 95, 420, 190, 26, fill=col)
        c.text(x, y - 8, a, 52, WHITE, True, 'c')
        c.text(x, y + 48, b, 36, WHITE, al='c')
    c.text(620, 340, 'ten times', 40, INK, True, 'c')
    c.text(620, 386, 'per second', 40, INK, True, 'c')
    save(c, 'C7_topic4_loop.png')

# FIGURE C7_topic4_often.png   full bowls of 100, against the time between two plans
if do('often'):
    c = Cv(W, 640)
    names = [('every 0.1 s', 'hesitates'), ('every 0.5 s', 'hesitates every 0.5'), ('every 1 s', 'hesitates every 1'), ('every 2 s', 'hesitates every 2'), ('one plan only', 'hesitates once')]
    for i, (t, n) in enumerate(names):
        v = result(n)['full']
        x = 60 + i * 236
        c.rrect(x, 540 - 4.4 * v, 176, max(4.4 * v, 4), 8, fill=THINK if i == 0 else (0.66, 0.62, 0.86))
        c.text(x + 88, 520 - 4.4 * v, str(v), 46, THINK, True, 'c')
        c.text(x + 88, 588, t, 33, INK, al='c')
    c.line([(40, 540), (1220, 540)], (0.55, 0.61, 0.66), 3)
    c.text(40, 40, 'bowls served and full, of 100', 34, GRY)
    save(c, 'C7_topic4_often.png')

# FIGURE C7_topic4_look.png   look ahead against the time for the bowl (Webots, empty café)
if do('look'):
    c = Cv(W, 660)
    x, y, w, h = 100, 70, 1100, 450
    f = scale(x, y, w, h, 0, 4.2, 0, 40)
    axes(c, x, y, w, h, 'look ahead (s)', 'time until the soup is served (s)', [(t / 4.2, str(t)) for t in range(5)], [(t / 40, str(t)) for t in (0, 10, 20, 30, 40)], 32)
    p = [(a, result(n)['time']) for a, n in ((1.5, 'look 1.5'), (2.0, 'look 2'), (2.5, 'none'), (3.0, 'look 3'), (4.0, 'look 4'))]
    c.line([f(*q) for q in p], THINK, 7)
    for q in p:
        c.circ(*f(*q), 13, fill=THINK)
        c.text(f(*q)[0] + 4, f(*q)[1] - 28, f'{q[1]:.1f}', 36, THINK, True, 'c')
    assert all(trips(n)[0]['end'] == 'too late' for n in ('look 0.5', 'look 1'))
    for t in (0.5, 1.0):
        c.circ(*f(t, 38), 13, fill=RED)
    c.text(f(1.12, 0)[0], f(0, 38)[1] + 12, '0.5 s and 1 s: not there after 40 s', 36, RED, True, 'l')
    save(c, 'C7_topic4_look.png')

# FIGURE C7_topic4_pays.png   what does it bring to start, for a short and a long plan?
if do('pays'):
    c = Cv(W, 640)
    out = []
    for n in range(2, 41):
        still = PL.total(drive(ROBOT, [(0.0, 0.0)] * n), [(0.0, 0.0)] * n)
        go = [(1.0, 0.0)] * min(n, 12) + [(0.0, 0.0)] * max(0, n - 12)
        out.append((n / 10, still - PL.total(drive(ROBOT, go), go)))
    x, y, w, h = 110, 70, 1090, 440
    f = scale(x, y, w, h, 0, 4, -5, 15)
    axes(c, x, y, w, h, 'length of the plan (s)', 'points won by this start', [(t / 4, str(t)) for t in range(5)], [((v + 5) / 20, num(v, 0)) for v in (-5, 0, 5, 10, 15)], 32)
    c.line([f(0, 0), f(4, 0)], INK, 3)
    c.line([f(*q) for q in out if q[1] <= 15], THINK, 8)
    z = next(a for a, b in out if b > 0)
    c.circ(*f(z, 0), 14, fill=THINK)
    print('starting pays from', z, 's;', [(a, round(b, 2)) for a, b in out[::4]])
    c.text(f(0.15, 0)[0], f(0, -4.6)[1], 'too short: this start only costs', 36, RED, True)
    c.text(f(1.9, 0)[0], f(0, 12.5)[1], 'long enough: it pays', 36, GRN, True, 'r')
    save(c, 'C7_topic4_pays.png')

# FIGURE C7_topic4_warm.png   the old plan without its first step is the next first guess
if do('warm'):
    c = Cv(W, 560)
    u = [q[0] for q in PLAN.pushes]
    b = 40
    for i, (y, t, vals, off, col) in enumerate(((120, 'old plan', u, 0, THINK), (350, 'first guess for the next plan', u[1:] + [0], 1, SENSE))):
        c.text(60, y - 60, t, 36, col, True)
        for j, v in enumerate(vals):
            x = 60 + (j + off) * b
            q = v / 1.0 * 58
            c.rrect(x + 4, y + 40 - max(q, 0), b - 8, max(2, abs(q)), 1, fill=col if not (i == 0 and j == 0) else ACT)
        c.line([(60 + off * b, y + 40), (60 + (len(vals) + off) * b, y + 40)], (0.62, 0.67, 0.71), 3)
    c.text(60, 232, 'driven', 32, ACT, True)
    c.arrow(1120, 226, 1120, 300, INK, 7, 26)
    c.text(1150, 470, 'new: 0', 32, SENSE, True, 'r')
    save(c, 'C7_topic4_warm.png')


# ─────────────────────────────── C7.5
def body_along(plan, floor, state, steps):
    """The body of the calculation carries out a finished plan without any correction."""
    from C7_exercise_without_webots import Body
    b = Body(floor)
    b.x, b.y, b.h = state[:3]
    b.vx, b.vy, b.w = state[3] * math.cos(state[2]), state[3] * math.sin(state[2]), state[4]
    out = [b.state()]
    for i in range(steps):
        v, w = plan.places[i][3:]
        for j in range(1, 11):
            b.step(v + plan.pushes[i][0] * j * 0.01, w + plan.pushes[i][1] * j * 0.01)
        out.append(b.state())
    return out


# the robot has gone round the counter, the trolley comes from above. Dry: 6 cm of room. Slippery: contact
AT2, TR = LOG[40][1:6], (4.95, 3.4, 0.0, -0.9)
BEND = Plan(AT2, prices(things=FIXED + [round_thing(TR[0], TR[1], TROLLEY, TR[2], TR[3], 0.1)]), 0.6, 2.5, None)

# FIGURE C7_topic5_promise.png   where the plan expects the robot, and where it is
if do('promise'):
    c = Cv(W, 700)
    k = Cafe(c, x0=-900, y0=-560, scale=330, names=False, slippery=True)
    real = body_along(BEND, 'slippery', AT2, 16)
    k.way(BEND.places[:17], THINK, 9, 0.6)
    k.dots(BEND.places[:17], THINK, 11)
    k.way(real[:11], ACT, 11)
    e, m = BEND.places[10], real[10]
    k.trolley(4.95, TR[1] - 0.9)
    k.waiter(*e[:3], a=0.35)
    k.waiter(*m[:3])
    miss = math.hypot(e[0] - m[0], e[1] - m[1])
    print('promise: miss after 1 s', round(miss, 3), 'places', [round(q, 2) for q in e[:2]], [round(q, 2) for q in m[:2]], 'speed', round(AT2[3], 2))
    c.text(30, 60, 'promised place after 1 s', 38, THINK, True)
    c.text(30, 660, f'real place: {100 * miss:.0f} cm away', 38, ACT, True)
    save(c, 'C7_topic5_promise.png')

# FIGURE C7_topic5_miss.png   the miss after a plan, dry and slippery floor (plan from the beginning of the bend, no new plan)
if do('miss'):
    c = Cv(W, 640)
    x, y, w, h = 110, 70, 1090, 440
    f = scale(x, y, w, h, 0, 1.6, 0, 60)
    axes(c, x, y, w, h, 'age of the plan (s)', 'distance to the promised place (cm)', [(t / 1.6, num(t)) for t in (0, 0.4, 0.8, 1.2, 1.6)], [(v / 60, str(v)) for v in (0, 10, 20, 30, 40, 50, 60)], 32)
    for fl, col, t in (('dry', GRN, 'dry floor'), ('slippery', RED, 'slippery floor')):
        real = body_along(BEND, fl, AT2, 16)
        q = [100 * math.hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(BEND.places, real)]
        room = [min([math.hypot(p[0] - TR[0], p[1] - TR[1] - TR[3] * 0.1 * i) - TROLLEY] + [th(p[0], p[1], i)[0] for th in FIXED]) - 0.25 for i, p in enumerate(real)]
        hit = next((i for i, r in enumerate(room) if r < 0), 16)          # from here on it has touched the trolley: only a calculation
        print('miss: room', fl, [round(100 * r, 1) for r in room], 'touch at', hit)
        c.line([f(0.1 * i, v) for i, v in enumerate(q)][:hit + 1], col, 8)
        if hit < 16:
            c.line([f(0.1 * i, v) for i, v in enumerate(q)][hit:], col, 5, 0.6, [12, 12])
            c.circ(*f(0.1 * hit, q[hit]), 15, fill=AMB)
            c.text(f(0.1 * hit, 0)[0] + 28, f(0, q[hit] - 2.5)[1], 'touches the trolley', 34, AMBT, True)
        print('miss', fl, [round(v, 1) for v in q])
    c.line([f(0, 5), f(1.6, 5)], INK, 3, 1, [10, 10])
    c.text(f(0.03, 0)[0], f(0, 7.5)[1], 'alarm at 5 cm', 32, INK, True)
    c.text(f(0.92, 0)[0], f(0, 32)[1], 'slippery floor', 38, RED, True, 'r')
    c.text(f(1.58, 0)[0], f(0, 7.5)[1], 'dry floor', 38, GRN, True, 'r')
    save(c, 'C7_topic5_miss.png')

# FIGURE C7_topic5_colleague.png   the plan expects the trolley to roll on, but it stops
if do('colleague'):
    c = Cv(W, 776)
    k = Cafe(c, names=False)
    P = Plan(LOG[22][1:6], prices(things=FIXED + [round_thing(4.95, 3.1, TROLLEY, 0.0, -0.8, 0.1)]), 0.6, 2.5)
    k.dots(P.places[1:], THINK, 9)
    k.waiter(*LOG[22][1:4])
    for j in (0.6, 1.2, 1.8, 2.4):
        k.trolley(4.95, 3.1 - 0.8 * j, a=0.28)
    k.trolley(4.95, 3.1 - 0.8 * 0.9)
    c.arrow(*k(4.95, 1.75), *k(4.95, 0.75), AMBT, 6, 24)
    c.text(*k(4.5, 2.62), 'it stopped here', 34, AMBT, True, 'r')
    c.text(*k(4.45, 0.32), 'expected here', 34, GRY, True, 'r')
    k.waiter(*P.places[-1][:3], a=0.3)
    save(c, 'C7_topic5_colleague.png')

# FIGURE C7_topic5_slippery.png   bowls served full on the slippery floor
if do('slippery'):
    c = Cv(W, 640)
    for i, (t1, t2, n, col) in enumerate((('plan assumes', '0.6', 'slippery assumes 0.6', RED), ('plan assumes', '0.05', 'slippery assumes 0.05', GRN))):
        v = result(n)['full']
        x = 230 + i * 450
        c.rrect(x, 510 - 4.1 * v, 330, max(4.1 * v, 4), 10, fill=col)
        c.text(x + 165, 490 - 4.1 * v, f'{v} of 100', 48, col, True, 'c')
        c.text(x + 165, 560, t1, 34, INK, al='c')
        c.text(x + 165, 606, f'a grip of {t2}', 34, INK, True, 'c')
    c.line([(120, 510), (1120, 510)], (0.55, 0.61, 0.66), 3)
    save(c, 'C7_topic5_slippery.png')

# FIGURE C7_topic5_late.png   the plan is ready 0.2 s after the measurement
if do('late'):
    c = Cv(W, 640)
    x0, m = 80, 520
    X = lambda t: x0 + t * m
    c.line([(X(0), 330), (X(2.15), 330)], INK, 5)
    for t in (0, 0.5, 1.0, 1.5, 2.0):
        c.line([(X(t), 316), (X(t), 344)], INK, 4)
    for t0, col in ((0, THINK), (1.0, SENSE)):
        c.circ(X(t0), 330, 15, fill=col)
        c.rrect(X(t0), 230, 0.5 * m, 62, 8, fill=col, a=0.35)
        c.text(X(t0 + 0.25), 272, 'thinking', 34, INK, al='c')
        c.arrow(X(t0 + 0.5), 230, X(t0 + 0.5), 316, col, 7, 24)
    c.text(X(0) - 10, 190, 'measured here', 34, THINK, True)
    c.text(X(0.5) + 20, 142, 'the plan starts here,', 34, INK, True)
    c.text(X(0.5) + 20, 186, 'but the robot has moved on', 34, INK, True)
    c.bot(X(0) + 40, 470, 0, 56, a=0.35)
    c.bot(X(0.5) + 40, 470, 0, 56)
    c.arrow(X(0.14) + 24, 470, X(0.5) - 34, 470, ACT, 8, 28)
    c.text(X(0.25) + 40, 570, '0.2 s at 1 m/s: 20 cm', 36, ACT, True, 'c')
    save(c, 'C7_topic5_late.png')

# FIGURE C7_topic5_late_bars.png   100 bowls with late plans
if do('late_bars'):
    c = Cv(W, 640)
    L = N['lateness']
    for i, d in enumerate(('0', '0.1', '0.2', '0.3', '0.4')):
        x = 70 + i * 234
        for j, (key, col) in enumerate((('no', ACT), ('forecast', SENSE))):
            if d == '0' and j:
                continue
            v = L[f'{d} {key}']['full']
            xx = x + j * 96 + (48 if d == '0' else 0)
            c.rrect(xx, 510 - 4.0 * v, 86, max(4 * v, 4), 6, fill=THINK if d == '0' else col)
            c.text(xx + 43, 494 - 4.0 * v, str(v), 38, THINK if d == '0' else col, True, 'c')
        c.text(x + 91, 560, 'at once' if d == '0' else f'{d} s late', 34, INK, al='c')
    c.line([(50, 510), (1210, 510)], (0.55, 0.61, 0.66), 3)
    c.circ(70, 608, 13, fill=ACT)
    c.text(92, 619, 'plans from the old place', 34, ACT, True)
    c.circ(620, 608, 13, fill=SENSE)
    c.text(642, 619, 'plans from the place where it will be', 34, SENSE, True)
    save(c, 'C7_topic5_late_bars.png')

# FIGURE C7_topic5_plan_b.png   what the robot does if there is no good plan in time
if do('plan_b'):
    c = Cv(W, 660)
    def q(x, y, t1, t2, col, w=390, h=130):
        c.rrect(x, y, w, h, 20, fill=col)
        c.text(x + w / 2, y + 56, t1, 36, WHITE, True, 'c')
        c.text(x + w / 2, y + 98, t2, 32, WHITE, al='c')
    q(20, 30, 'Ready in time?', 'the clock decides', THINK)
    q(20, 265, 'Nothing touched?', 'check every place', THINK)
    q(20, 500, 'Drive the new plan', 'its first step', GRN)
    c.arrow(215, 164, 215, 258, INK, 8, 28)
    c.arrow(215, 399, 215, 493, INK, 8, 28)
    c.text(235, 222, 'yes', 34, INK, True)
    c.text(235, 457, 'yes', 34, INK, True)
    q(620, 30, 'Is the old plan still free?', 'then its next step', AMBT, 460)
    q(620, 265, 'Brake', 'as the floor allows', RED, 460)
    c.arrow(414, 95, 610, 95, INK, 8, 28)
    c.arrow(414, 330, 610, 330, INK, 8, 28)
    c.text(512, 78, 'no', 34, INK, True, 'c')
    c.text(512, 313, 'no', 34, INK, True, 'c')
    c.arrow(850, 164, 850, 258, INK, 8, 28)
    c.text(870, 222, 'no, or used up', 34, INK, True)
    save(c, 'C7_topic5_plan_b.png')

# FIGURE C7_topic6_bars.png   simple against planning again: seconds and full bowls
if do('bars'):
    c = Cv(W, 660)
    rows = [('empty café', 'simple none', 'none'), ('trolley crosses', 'simple crosses', 'crosses'), ('trolley stops now and then', 'simple hesitates', 'hesitates')]
    for i, (t, a, b) in enumerate(rows):
        y = 40 + i * 205
        c.text(30, y + 20, t, 36, INK, True)
        for j, (n, col, u) in enumerate(((a, SENSE, 'simple'), (b, THINK, 'plans again'))):
            v = result(n)
            c.rrect(230, y + 40 + j * 62, 34 * v['time'], 50, 6, fill=col)
            c.text(215, y + 77 + j * 62, u, 32, col, True, 'r')
            c.text(230 + 34 * v['time'] + 18, y + 77 + j * 62, f"{v['time']:.1f} s" + (f", {v['full']} of 100 full" if v['n'] > 1 else ''), 34, INK, True)
    save(c, 'C7_topic6_bars.png')

# FIGURE C7_topic6_layers.png   three loops, each with its own look ahead
if do('layers'):
    c = Cv(W, 690)
    for i, (t1, t2, t3, col, w) in enumerate((('The way on the map', 'the whole café', 'when something changes', GRY, 1180), ('The next piece', '2.5 s ahead', '10 times per second', THINK, 900), ('The wheels', 'this moment', '100 times per second', ACT, 560))):
        y = 20 + i * 225
        c.rrect(30, y, w, 170, 24, fill=col)
        c.text(70, y + 66, t1, 44, WHITE, True)
        c.text(70, y + 124, t2, 36, WHITE)
        if i < 2:
            c.text(w - 5, y + 124, t3, 36, WHITE, al='r')
            c.arrow(170, y + 172, 170, y + 220, INK, 9, 28)
    c.text(620, 20 + 450 + 100, '100 times per second', 36, ACT, True)
    save(c, 'C7_topic6_layers.png')
