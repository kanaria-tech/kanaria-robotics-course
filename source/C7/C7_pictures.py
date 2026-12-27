"""Pictures of the main part of lecture C7.   .venv/bin/python C7/C7_pictures.py [name ...]
All movements are calculated with the planner of the exercise (C7_exercise_without_webots.py). Numbers from C7_numbers.json and C7_webots_results.json."""
from C7_draw import *

which = sys.argv[1:]
do = lambda n: not which or n in which
N = data('C7_numbers')
BAR = (0.72, 0.68, 0.90)


def straight_xy(log):
    return [(q[1], q[2]) for q in log]


# FIGURE C7_opening_job.png   the café from above with everything that matters
if do('job'):
    c = Cv(W, 776)
    k = Cafe(c)
    k.waiter(*START)
    k.trolley(4.95, 4.3)
    c.arrow(*k(4.95, 3.9), *k(4.95, 3.0), AMBT, 7, 26)
    c.text(*k(4.55, 4.33), 'trolley', 32, AMBT, True, 'r')
    c.text(*k(1.12, 0.72), 'waiter with soup', 32, INK, True)
    c.text(*k(6.95, 4.55), 'table', 30, GRY, al='c')
    save(c, 'C7_opening_job.png')

# FIGURE C7_opening_many.png   sixty different movements that all bring the soup to the guest
if do('many'):
    c = Cv(W, 776)
    k = Cafe(c, names=False)
    _, log = logged(trolley='none')
    base = np.array(straight_xy(log))
    r = np.random.default_rng(3)
    u = np.linspace(0, 1, len(base))
    d = np.gradient(base, axis=0)
    nrm = np.stack([-d[:, 1], d[:, 0]], 1) / np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-3)[:, None]
    nrm[:3], nrm[-3:] = nrm[3], nrm[-4]
    from C7_draw import planner as P
    good = 0
    tries = 0
    while good < 60 and tries < 20000:
        tries += 1
        off = sum(r.normal(0, 0.55 / n) * np.sin(n * math.pi * u) for n in (1, 2, 3, 4))
        q = base + nrm * off[:, None]
        if min(t(x, y)[0] - 0.25 for x, y in q[::3] for t in FIXED) > 0.02:
            good += 1
            k.way(q, [SENSE, THINK, ACT, GRY][good % 4], 3, 0.55)
    k.waiter(*START)
    save(c, 'C7_opening_many.png')
    print(good, 'movements of', tries)

# FIGURE C7_topic1_three_movements.png   three complete movements, one dot for each half second
if do('three'):
    c = Cv(W, 776)
    k = Cafe(c, names=False)
    k.waiter(*START)
    for s, col, name, off in ((1.0, ACT, 'A', 0), (3.5, THINK, 'B', 0), (12.0, SENSE, 'C', 0)):
        _, log = logged(trolley='none', spilling=s)
        k.way(straight_xy(log), col, 5, 0.6)
        k.dots(straight_xy(log), col, 9, step=5)
    for i, (n, col, t) in enumerate((('A', ACT, '8 seconds'), ('B', THINK, '10 seconds'), ('C', SENSE, '17 seconds'))):
        x, y = 330 + i * 300, 736
        c.circ(x, y, 22, fill=col)
        c.text(x, y + 11, n, 32, WHITE, True, 'c')
        c.text(x + 34, y + 11, t, 32, INK)
    save(c, 'C7_topic1_three_movements.png')

# FIGURE C7_topic1_curve.png   time against tilt of the best movement for thirteen prices
if do('curve'):
    c = Cv(W, 690)
    x, y, w, h = 110, 70, 1080, 480
    f = scale(x, y, w, h, 5, 25, 0, 25)
    c.rrect(*f(5, 25), w, f(5, 15)[1] - f(5, 25)[1], 2, fill=(0.98, 0.90, 0.88))
    axes(c, x, y, w, h, 'time until the soup is served (s)', 'largest tilt of the soup (°)', [((t - 5) / 20, str(t)) for t in (5, 10, 15, 20, 25)], [(t / 25, str(t)) for t in (0, 5, 10, 15, 20, 25)], 32)
    p = [(v['time'], v['tilt'], s) for s, v in N['curve'].items()]
    c.line([f(a, b) for a, b, _ in p], THINK, 5)
    for a, b, s in p:
        c.circ(*f(a, b), 11, fill=THINK)
        if s in ('0.5', '3.5', '12', '20'):
            q = f(a, b)
            c.text(q[0] + 22, q[1] - 16, f'price {s}', 32, INK, True)
    c.text(*f(17.5, 20.8), 'the soup runs over', 34, RED, True)
    save(c, 'C7_topic1_curve.png')

# FIGURE C7_topic1_wish_limit.png   the points of a wish and of a limit against the gap
if do('wish'):
    c = Cv(W, 640)
    for i, (head, sub, col) in enumerate((('A wish has a price', 'more is worse, but possible', THINK), ('A limit has none', 'here it ends', RED))):
        panel(c, i * 630, 0, 610, 640, head, sub, col, 38)
        x, y, w, h = i * 630 + 60, 150, 490, 380
        axes(c, x, y, w, h, 'gap to the counter', 'points' if i == 0 else 'allowed?', size=32)
        f = scale(x, y, w, h, 0, 0.8, 0, 1)
        if i == 0:
            c.line([f(g, (max(0, 0.6 - g) / 0.6) ** 2 * 0.85) for g in np.linspace(0, 0.8, 80)], col, 8)
        else:
            c.rrect(*f(0, 1), f(0.18, 0)[0] - x, h, 2, fill=(0.96, 0.80, 0.77))
            c.line([f(0.18, 0), f(0.18, 1)], col, 9)
            c.text(f(0.09, 0)[0], y + h / 2, 'no', 40, RED, True, 'c')
            c.text(f(0.50, 0)[0], y + h / 2, 'yes', 40, GRN, True, 'c')
    save(c, 'C7_topic1_wish_limit.png')

# FIGURE C7_topic1_stays.png   without a price for waiting the best movement is none
if do('stays'):
    c = Cv(W, 776)
    k = Cafe(c, names=False)
    k.waiter(*START)
    x, y = k(1.25, 0.95)
    c.rrect(x, y - 62, 330, 88, 14, fill=WHITE, stroke=THINK, lw=4)
    c.text(x + 165, y - 4, 'plan: 0 points', 38, THINK, True, 'c')
    x, y = k(2.75, 4.05)
    c.rrect(x, y - 52, 420, 88, 14, fill=WHITE, stroke=GRN, lw=4)
    c.text(x + 210, y + 6, 'still no soup, after 1 hour', 34, GRN, True, 'c')
    save(c, 'C7_topic1_stays.png')

# FIGURE C7_topic1_valley.png   4 m straight on: points for time, points for push, sum
if do('valley'):
    c = Cv(W, 690)
    x, y, w, h = 90, 70, 1110, 480
    f = scale(x, y, w, h, 2, 10, 0, 12)
    axes(c, x, y, w, h, 'time for the 4 m (s)', 'points', [((t - 2) / 8, str(t)) for t in range(2, 11)], [(t / 12, str(t)) for t in (0, 4, 8, 12)], 32)
    T = np.linspace(2.72, 10, 200)
    c.line([f(t, t) for t in np.linspace(2, 10, 9)], AMB, 6)
    c.line([f(t, 192 / t**3) for t in T], ACT, 6)
    T = np.linspace(2.72, 9.9, 200)
    c.line([f(t, t + 192 / t**3) for t in T], THINK, 9)
    c.circ(*f(4.9, 6.53), 14, fill=THINK)
    a = f(4.9, 6.53)
    c.line([a, f(4.9, 0)], THINK, 3, dash=[8, 10])
    c.text(a[0], a[1] - 38, 'best: 4.9 s', 38, THINK, True, 'c')
    c.text(*f(8.1, 6.6), 'waiting', 34, AMBT, True)
    c.text(*f(6.4, 1.25), 'pushing', 34, ACT, True)
    c.text(*f(7.0, 9.3), 'sum', 34, THINK, True)
    save(c, 'C7_topic1_valley.png')

# FIGURE C7_topic2_same_line.png   one line, three movements
if do('line'):
    c = Cv(W, 600)
    T = 4.9
    runs = [('8 s, even speed', lambda t: t / 8, 8, SENSE), ('4.9 s, gentle', lambda t: 3 * (t / 4.9) ** 2 - 2 * (t / 4.9) ** 3, 4.9, THINK), ('4 s, full push, full brake, no top speed', lambda t: 2 * (t / 4) ** 2 if t < 2 else 1 - 2 * (1 - t / 4) ** 2, 4, ACT)]
    for i, (t1, g, T, col) in enumerate(runs):
        y = 120 + i * 190
        c.text(50, y - 54, t1, 36, col, True)
        c.line([(60, y), (1180, y)], (0.75, 0.79, 0.82), 6)
        for j in range(int(T / 0.5) + 1):                              # one dot is half a second; the last piece of the 4.9 s is a little shorter
            c.circ(60 + 1120 * g(j * 0.5), y, 13, fill=col)
        c.circ(1180, y, 13, fill=col)
    save(c, 'C7_topic2_same_line.png')

# FIGURE C7_topic2_quickest.png   speed and push over time for the quickest and the cheapest 4 m
if do('quickest'):
    c = Cv(W, 700)
    t = np.linspace(0, 5, 501)
    fast_v = np.where(t < 1.5, t, np.where(t < 2.6667, 1.5, np.maximum(0, 4.1667 - t)))
    fast_a = np.where(t < 1.5, 1.0, np.where(t < 2.6667, 0, np.where(t < 4.1667, -1.0, 0)))
    soft_v = np.where(t < 4.899, 6 * 4 / 4.899**2 * t * (1 - t / 4.899), 0)
    soft_a = np.where(t < 4.899, 1 - 2 * t / 4.899, 0)
    for i, (yt, a, b, lo, hi, ticks) in enumerate((('speed (m/s)', fast_v, soft_v, 0, 1.6, (0, 0.5, 1, 1.5)), ('push (m/s²)', fast_a, soft_a, -1.2, 1.2, (-1, 0, 1)))):
        x, y, w, h = 100, 56 + i * 330, 1100, 220
        f = scale(x, y, w, h, 0, 5, lo, hi)
        axes(c, x, y, w, h, '', yt, [(j / 5, str(j)) for j in range(6)] if i else [], [((v - lo) / (hi - lo), num(v, 1 if i == 0 else 0)) for v in ticks], 32)
        c.line([f(p, q) for p, q in zip(t, b)], THINK, 7)
        c.line([f(p, q) for p, q in zip(t, a)], ACT, 7)
    c.text(1200, 690, 'time (s)', 32, INK, al='r')
    c.text(560, 48, 'quickest: 4.2 s', 34, ACT, True)
    c.text(850, 48, 'cheapest: 4.9 s', 34, THINK, True)
    save(c, 'C7_topic2_quickest.png')

# FIGURE C7_topic2_floor_pushes.png   motor turns the wheel, wheel pushes the floor back, floor pushes the robot
if do('floor'):
    c = Cv(W, 640)
    c.rrect(0, 470, W, 170, 0, fill=(0.88, 0.87, 0.83))
    c.line([(0, 470), (W, 470)], (0.55, 0.58, 0.60), 5)
    c.rrect(360, 210, 520, 170, 26, fill=INK)
    c.rrect(560, 178, 120, 34, 6, fill=GRY)
    c.line([(500, 118), (520, 170), (720, 170), (740, 118)], WHITE, 10)
    k_ = c.c
    c.line([(502, 122), (520, 172), (720, 172), (738, 122)], (0.70, 0.75, 0.78), 9)
    c.line([(505, 128), (735, 128)], SOUP, 12)
    c.circ(620, 372, 98, fill=(0.22, 0.28, 0.33))
    c.circ(620, 372, 34, fill=ACT)
    c.line([(620 + 66 * math.cos(q), 372 + 66 * math.sin(q)) for q in np.linspace(-2.9, -0.35, 30)], AMB, 10)
    c.arrow(676, 338, 690, 376, AMB, 10, 34)
    c.arrow(600, 500, 330, 500, GRY, 12, 38)
    c.arrow(650, 440, 1010, 440, GRN, 14, 44)
    c.text(310, 580, 'the wheel pushes the floor back', 34, GRY, True)
    c.text(1200, 352, 'the floor pushes', 36, GRN, True, 'r')
    c.text(1200, 394, 'the robot forwards', 36, GRN, True, 'r')
    c.text(40, 300, 'the motor turns', 34, AMBT, True)
    c.text(40, 342, 'the wheel', 34, AMBT, True)
    save(c, 'C7_topic2_floor_pushes.png')

# FIGURE C7_topic2_grip_circle.png   the push of the floor is limited in every direction
if do('circle'):
    c = Cv(W, 690)
    for i, (head, sub, g, col) in enumerate((('Dry floor', 'at most 5.9 m/s²', 5.886, GRN), ('Slippery floor', 'at most 0.5 m/s²', 0.4905, RED))):
        panel(c, i * 630, 0, 610, 690, head, sub, col, 38)
        o, s = (i * 630 + 300, 385), 33
        c.line([(o[0] - 280, o[1]), (o[0] + 280, o[1])], (0.78, 0.81, 0.84), 3)
        c.line([(o[0], o[1] - 262), (o[0], o[1] + 262)], (0.78, 0.81, 0.84), 3)
        c.circ(*o, g * s, fill=(0.85, 0.94, 0.88) if i == 0 else (0.98, 0.82, 0.79), stroke=col, w=6)
        a, b = 2.0, 1.2
        c.arrow(*o, o[0] - b * s, o[1] + a * s, ACT, 10, 30)
        c.circ(*o, 8, fill=INK)
        c.text(o[0] + 12, o[1] + 294, 'brake', 30, GRY)
        c.text(o[0] - 288, o[1] - 14, 'left', 30, GRY)
        c.text(o[0] + 288, o[1] - 14, 'right', 30, GRY, al='r')
    save(c, 'C7_topic2_grip_circle.png')

# FIGURE C7_topic2_stopping.png   the way until the robot stands, from 1 m/s
if do('stopping'):
    c = Cv(W, 600)
    for i, (t1, d, col) in enumerate((('Dry: 0.25 m', 0.25, GRN), ('Slippery: 1.02 m', 1.019, RED))):
        y = 170 + i * 260
        c.rrect(0, y + 44, W, 18, 0, fill=(0.86, 0.85, 0.81) if i == 0 else (0.72, 0.86, 0.93))
        x0, m = 210, 780
        for x, a in ((x0, 1.0), (x0 + d * m, 0.45)):
            c.rrect(x - 90, y - 54, 180, 66, 14, fill=INK, a=a)
            c.circ(x, y + 14, 30, fill=ACT, a=a)
            c.line([(x - 56, y - 92), (x - 44, y - 58), (x + 44, y - 58), (x + 56, y - 92)], GRY, 7, a)
            c.line([(x - 54, y - 86), (x + 54, y - 86)], SOUP, 8, a)
        c.arrow(x0, y + 84, x0 + d * m, y + 84, col, 9, 28)
        c.text(x0 + d * m + 24 if i == 0 else x0 + 250, y + 96 if i == 0 else y + 130, t1, 38, col, True)
    save(c, 'C7_topic2_stopping.png')

# FIGURE C7_topic2_bowl.png   the surface of the soup is at right angles to the sum of weight and push
if do('bowl'):
    c = Cv(W, 560)
    for i, (head, a, col) in enumerate((('Push 1 m/s²: 5.8°', 1.0, THINK), ('Push 2.6 m/s²: 15°', 2.63, RED))):
        panel(c, i * 630, 0, 610, 560, head, '', col, 40)
        cx, cy, R = i * 630 + 305, 250, 200
        th = math.atan(a / 9.81)
        import cairocffi
        k_ = c.c
        k_.save()
        k_.new_sub_path(); k_.arc(cx, cy, R, 0, math.pi); k_.close_path(); k_.clip()
        off = 54
        c.line([(cx - 300, cy + off - 300 * math.tan(th)), (cx + 300, cy + off + 300 * math.tan(th)), (cx + 300, 560), (cx - 300, 560)], SOUP, 1, 1, None, True, SOUP)
        k_.restore()
        k_.new_sub_path(); k_.arc(cx, cy, R, 0, math.pi); c.col(INK); k_.set_line_width(12); k_.stroke()
        c.arrow(cx - 100 * a / 2.63 - 40, 510, cx + 60 + 60 * a / 2.63, 510, ACT, 12, 36)
        c.line([(cx - 190, cy + off), (cx + 190, cy + off)], WHITE, 3, 1, [10, 10])
    save(c, 'C7_topic2_bowl.png')

# FIGURE C7_topic2_model.png   one step of the model with numbers
if do('model'):
    c = Cv(W, 560)
    y = 110
    for x, head, a, b, col in ((0, 'Now', 'place 1.00 m', 'speed 0.80 m/s', SENSE), (846, 'After 0.1 s', 'place 1.085 m', 'speed 0.90 m/s', THINK)):
        c.rrect(x + 2, y, 390, 230, 18, fill=LT, stroke=col, lw=5)
        c.text(x + 30, y + 56, head, 40, col, True)
        c.text(x + 30, y + 122, a, 38)
        c.text(x + 30, y + 184, b, 38)
    c.rrect(500, y, 240, 230, 18, fill=THINK)
    c.text(620, y + 128, 'model', 46, WHITE, True, 'c')
    c.arrow(400, y + 115, 490, y + 115, INK, 9, 30)
    c.arrow(748, y + 115, 838, y + 115, INK, 9, 30)
    c.arrow(620, 460, 620, y + 240, ACT, 10, 32)
    c.text(620, 510, 'push 1.0 m/s²', 40, ACT, True, 'c')
    save(c, 'C7_topic2_model.png')
