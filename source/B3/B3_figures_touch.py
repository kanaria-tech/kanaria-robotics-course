"""Pictures of the opening and of topic B3.1.   .venv/bin/python B3/B3_figures_touch.py name ...      without a name: all of them
feelings free states cone_question cone_answer soft slipstick first ruler three events"""
from B3_draw import *

N_ = rd('B3_numbers.json')

# FIGURE B3_opening_three_feelings.png
if do('feelings'):
    W, H = 1240, 690
    c = Cv(W, H)
    k = 4.1
    for i, (dy, dx, t1, t2, col) in enumerate(((-26, 0, 'Beside the lock', 'hard and smooth, nothing gives way', ACT), (-9.0, 0, 'At the edge of the slot', 'the key catches on one side', AMB2), (0, 17, 'In the slot', 'it sinks in, and the sides hold it', GRN))):
        y = i * 232
        c.rrect(1, y + 1, W - 2, 218, 18, fill=LT)
        yy = y + 112
        x0 = 560
        # the lock, cut open: plate with a slot
        top, bot = 8.4, 3.7
        for a, b in ((y + 14, yy - top * k), (yy + bot * k, y + 206)):
            poly(c, [(40, a), (x0 - 330, a), (x0 - 330, b), (40, b)], STEEL2)
        poly(c, [(40, yy - top * k - 1), (70, yy - top * k - 1), (70, yy + bot * k + 1), (40, yy + bot * k + 1)], STEEL2)
        tip = (x0 - 330 - dx * k, yy + dy * k * (1 if i else 1))
        ky = tip[1] if i else y + 62
        key(c, tip[0], ky, pi, k)
        c.text(610, y + 100, t1, 40, col, True)
        c.text(610, y + 150, t2, 36, INK)
    save('B3_opening_three_feelings.png', c)

# FIGURE B3_topic1_free_or_touch.png
if do('free'):
    W, H = 1240, 600
    c = Cv(W, H)
    k = 5.0
    for j, (t1, t2, col) in enumerate((('In free air', 'nothing pushes back', INK), ('Touching', 'the block pushes back', ACT))):
        x = j * 628
        panel(c, x, 612, H, t1, t2, col)
        xm, y0 = x + 306, 470
        c.line([(x + 40, y0), (x + 572, y0)], INK, 3)
        poly(c, [(x + 40, y0), (x + 572, y0), (x + 572, H - 24), (x + 40, H - 24)], BLOCK)
        tip = (xm, y0 - (0 if j else 72))
        pin(c, tip, 0, k, long=52)
        fingers(c, tip, 0, k, z=30, h=22)
        if j == 0:
            c.arrow(xm + 170, y0 - 215, xm + 170, y0 - 45, INK, 8, 28)
            c.text(xm + 190, y0 - 140, 'moves', 34, INK)
            c.text(xm + 190, y0 - 100, 'freely', 34, INK)
        else:
            c.arrow(xm, y0 + 2 + 98, xm, y0 + 6, GRY, 12, 34)
            c.text(xm + 24, y0 + 74, 'pushes back', 34, INK, True)
            c.arrow(xm + 60, y0 - 26, xm + 190, y0 - 26, INK, 8, 26)
            c.arrow(xm - 60, y0 - 14, xm - 190, y0 - 14, GRY, 8, 26)
            c.text(xm + 80, y0 - 52, 'it moves', 34, INK)
            c.text(xm - 80, y0 - 40, 'friction', 34, INK, False, 'r')
    save('B3_topic1_free_or_touch.png', c)

# FIGURE B3_topic1_four_states.gif
if do('states'):
    W, H = 1240, 640
    fr = []
    n = 60
    for i in range(n):
        u = 0.5 - 0.5 * c_(2 * pi * i / n)
        c = Cv(W, H)
        for j, (t, sub, col) in enumerate((('It sticks', 'no movement where they touch', INK), ('It slides', 'friction holds back', ACT), ('It rolls', 'the place of contact wanders', THINK), ('It separates', 'no force any more', SENSE))):
            x, y = (j % 2) * 626, (j // 2) * 326
            c.rrect(x + 1, y + 1, 612, 312, 18, fill=LT)
            c.text(x + 24, y + 48, t, 38, col, True)
            c.text(x + 24, y + 88, sub, 33, GRY)
            yb = y + 270
            c.line([(x + 30, yb), (x + 584, yb)], INK, 4)
            r = 60
            if j == 2:
                d = (u - 0.5) * 300
                xc = x + 306 + d
                a = d / r
                c.circ(xc, yb - r - 2, r, fill=WOOD, stroke=INK, w=3)
                for q in (0, pi / 2):
                    e = np.array([c_(a + q), s_(a + q)]) * r * 0.86
                    c.line([(xc - e[0], yb - r - 2 - e[1]), (xc + e[0], yb - r - 2 + e[1] * -1 + 2 * e[1])], WOOD2, 4)
                c.circ(xc, yb, 8, fill=THINK)
            else:
                d = 0 if j != 1 else (u - 0.5) * 300
                up = 0 if j != 3 else max(0, u - 0.25) * 90
                lean = 0.10 * s_(2 * pi * i / n) if j == 0 else 0
                xc = x + 306 + d
                q = [(-70, 0), (70, 0), (70, -100), (-70, -100)]
                q = [(xc + a_ - b_ * lean, yb - 2 + b_ - up) for a_, b_ in q]
                c.line(q, INK, 3, close=True, fill=WOOD)
                if j == 0:
                    ar = s_(2 * pi * i / n)
                    if abs(ar) > 0.15:
                        c.arrow(xc - np.sign(ar) * (90 + 70 * abs(ar)), yb - 84, xc - np.sign(ar) * 84, yb - 84, ACT, 9, 26)
                        c.arrow(xc + 0, yb + 16, xc - ar * 90, yb + 16, GRY, 9, 26)
                if j == 1:
                    ar = s_(2 * pi * i / n)
                    if abs(ar) > 0.15:
                        c.arrow(xc, yb + 16, xc - np.sign(ar) * 95, yb + 16, GRY, 9, 26)
                if j == 3 and up > 2:
                    c.text(xc + 90, yb - up / 2 + 10, 'gap', 33, SENSE, True)
        fr.append(c.arr())
    film('B3_topic1_four_states.gif', fr[8:] + fr[:8], 14, 96)


def tilted_push(c, x, w, H, an, mu, answer):
    """a finger presses on a block, 'an' degrees away from straight down"""
    y0 = H - 130
    xm = x + w / 2 - 40
    c.rrect(x + 1, 1, w - 2, H - 2, 18, fill=LT)
    poly(c, [(x + 24, y0), (x + w - 24, y0), (x + w - 24, H - 24), (x + 24, H - 24)], BLOCK)
    c.line([(x + 24, y0), (x + w - 24, y0)], INK, 3)
    if answer:
        al = math.atan(mu)
        L = 235
        poly(c, [(xm, y0), (xm - L * math.tan(al), y0 - L), (xm + L * math.tan(al), y0 - L)], CONE, 0.55)
    a = math.radians(an)
    L = 262
    b = (xm + L * s_(a), y0 - L * c_(a))
    c.arrow(b[0], b[1], xm + 4 * s_(a), y0 - 4 * c_(a), ACT, 13, 38)
    c.line([(xm, y0 - 250), (xm, y0)], GRY, 2.5, dash=[9, 9])
    c.text(x + 24, 50, f'{an}°', 44, INK, True)
    if answer:
        ok = math.tan(a) <= mu
        c.text(x + w - 24, 50, 'sticks' if ok else 'slides', 40, GRN if ok else ACT, True, 'r')
        if not ok:
            c.arrow(xm - 10, y0 + 40, xm - 120, y0 + 40, ACT, 9, 28)


# FIGURE B3_topic1_cone_question.png, B3_topic1_cone_answer.png
for nm, ans in (('cone_question', False), ('cone_answer', True)):
    if do(nm):
        W, H = 1240, 560
        c = Cv(W, H)
        for j, an in enumerate((8, 15, 25)):
            tilted_push(c, j * 416, 408, H, an, 0.3, ans)
        save(f'B3_topic1_{nm}.png', c)

# FIGURE B3_topic1_soft_hand.png
if do('soft'):
    W, H = 1240, 640
    c = Cv(W, H)
    k = 26.0
    for j, (K, t) in enumerate(((5000, 'Stiffness 5,000 N/m'), (500, 'Stiffness 500 N/m'))):
        y = j * 324
        c.rrect(1, y + 1, W - 2, 310, 18, fill=LT)
        c.text(24, y + 48, t, 38, INK, True)
        yb = y + 268
        lag = 1000 * 0.31 * 10 / K
        x0 = 260
        poly(c, [(24, yb), (W - 24, yb), (W - 24, yb + 28), (24, yb + 28)], BLOCK)
        c.line([(24, yb), (W - 24, yb)], INK, 3)
        # only the lower end of the pin, drawn to scale
        r = 95
        c.rrect(x0 - r, yb - 150, 2 * r, 150, 14, fill=STEEL, stroke=INK, lw=3)
        c.circ(x0, yb - 80, 9, fill=INK)
        gx = x0 + lag * k
        yy = yb - 80
        if lag * k > 60:
            n = 9
            pts = [(x0, yy)] + [(x0 + (gx - x0) * (i + 0.5) / n, yy + (26 if i % 2 else -26)) for i in range(n)] + [(gx, yy)]
        else:
            pts = [(x0, yy), (gx, yy)]
        c.line(pts, SENSE, 6)
        c.line([(gx, yy - 60), (gx, yb + 0)], ACT, 6)
        c.circ(gx, yy, 13, fill=ACT)
        c.text(max(gx + 26, x0 + 120), yy - 22, 'plan of the program', 34, ACT, True)
        c.text(max(gx + 26, x0 + 120), yy + 22, f'the pin is {lag:.1f} mm behind', 34, INK)
        c.arrow(W - 330, y + 40, W - 230, y + 40, INK, 6, 24)
        c.text(W - 210, y + 52, 'moving', 34, INK)
    save('B3_topic1_soft_hand.png', c)

# FIGURE B3_topic1_stick_slip.gif: a block on a string of springs; static friction 0.4, sliding friction 0.25
if do('slipstick'):
    m, K, v, mus, muk, dt = 1.0, 60.0, 0.02, 0.40, 0.25, 1e-4
    x = u_ = 0.0
    stick, T, X_, P_ = True, [], [], []
    t = 0.0
    g_ = 9.81
    while t < 13.0:
        F = K * (v * t - x)
        if stick and F > mus * m * g_:
            stick = False
        if not stick:
            u_ += (F - muk * m * g_ * (1 if u_ >= 0 else -1)) / m * dt
            if u_ < 0:
                u_, stick = 0.0, True
            x += u_ * dt
        t += dt
        T.append(t)
        X_.append(x)
        P_.append(F)
    T, X_, P_ = map(np.array, (T, X_, P_))
    print('stick-slip: jumps', np.round(np.unique(np.round(X_[np.r_[True, np.diff(X_) == 0]], 3)), 3), 'period', 2 * (mus - muk) * m * g_ / K / v)
    W, H = 1240, 640
    fr = []
    n = 80
    t0, t1 = 3.0, 13.0 - 0.01
    for i in range(n):
        tt = t0 + (t1 - t0) * i / (n - 1)
        j = np.searchsorted(T, tt) - 1
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, 250, 18, fill=LT)
        k_ = 3300
        off = X_[np.searchsorted(T, t0)]
        xb = 170 + (X_[j] - off) * k_
        xh = 470 + (v * tt - off - 0.065) * k_
        c.line([(24, 214), (W - 24, 214)], INK, 4)
        c.rrect(xb - 90, 104, 180, 110, 8, fill=WOOD, stroke=INK, lw=3)
        a, b = xb + 90, xh
        pts = [(a, 160)] + [(a + (b - a) * (q + 0.5) / 12, 160 + (20 if q % 2 else -20)) for q in range(12)] + [(b, 160)]
        c.line(pts, SENSE, 5)
        c.circ(xh, 160, 15, fill=ACT)
        moving = abs(X_[min(j + 10, len(X_) - 1)] - X_[j]) > 1e-9
        c.text(24, 52, 'slips' if moving else 'sticks', 42, ACT if moving else INK, True)
        c.arrow(xh, 112, xh + 70, 112, ACT, 6, 24) if xh < W - 110 else None
        ch = Chart(c, 130, 330, 1060, 200, 0, 10, 0, 5, 'time in seconds', 'pull of the spring in newtons', (0, 2, 4, 6, 8, 10), (0, 2, 4), 33)
        sel = (T >= t0) & (T <= tt)
        ch.line((T[sel] - t0)[::250], P_[sel][::250], SENSE, 5)
        fr.append(c.arr())
    film('B3_topic1_stick_slip.gif', fr, 12, 64, hold=1)

# FIGURE B3_topic1_first_touch.png: height and force of a real run in Webots, one pin of the exercise
if do('first'):
    R = np.load(ROOT + '/B3/B3_webots_records.npz')['spiral']
    t, z, up = R[:, 0], R[:, 3] * 1000, R[:, 8]
    s0 = np.flatnonzero((up > 1) & (t > 0.1))[0]          # the first step of the simulator does not count
    sel = (t > t[s0] - 0.30) & (t < t[s0] + 0.20)
    tt = (t[sel] - t[s0]) * 1000
    W, H = 1240, 620
    c = Cv(W, H)
    a = Chart(c, 110, 70, 1080, 190, -300, 200, 0, 6, '', 'height of the pin above the block (mm)', (), (0, 3, 6), 33)
    a.line(tt[::3], np.clip(z[sel], 0, 6)[::3], INK)
    b = Chart(c, 110, 340, 1080, 180, -300, 200, 0, 16, 'milliseconds before and after the first touch', 'force of the block (N)', (-300, -200, -100, 0, 100, 200), (0, 5, 10, 15), 33)
    b.line(tt, np.maximum(up[sel], 0), SENSE)
    print('largest force', up[sel].max(), 'after', tt[up[sel].argmax()], 'ms; 10 N reached after', tt[np.flatnonzero(up[sel] >= 10)[0]], 'ms')
    for q in (a, b):
        c.line([q.f(0, 0), q.f(0, 6 if q is a else 16)], ACT, 3, dash=[10, 8])
    save('B3_topic1_first_touch.png', c)

# FIGURE B3_topic1_ruler.png: a touch measures one number well and says nothing about the other two
if do('ruler'):
    W, H = 1240, 610
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    y0 = 430
    poly(c, [(24, y0), (W - 24, y0), (W - 24, H - 24), (24, H - 24)], WOOD)
    c.line([(24, y0), (W - 24, y0)], WOOD2, 5)
    k = 26
    # the camera: a cloud around the surface
    x = 300
    rng = np.random.default_rng(3)
    for _ in range(140):
        a, b = rng.normal(0, 3 * k / 1.0, 2) * 0.62
        c.circ(x + a, y0 + b * 1.0, 6, fill=SENSE, a=0.35)
    c.line([(x + 190, y0 - 3 * k), (x + 190, y0 + 3 * k)], SENSE, 7)
    for s in (-1, 1):
        c.line([(x + 172, y0 + s * 3 * k), (x + 208, y0 + s * 3 * k)], SENSE, 7)
    c.text(40, 60, 'Camera', 42, SENSE, True)
    c.text(40, 108, 'all directions, typically 3 mm wrong', 35, INK)
    x = 900
    pin(c, (x, y0), 0, 8.5, r=8, long=26, lines=False)
    c.line([(x - 200, y0 - 0.5 * k), (x - 200, y0 + 0.5 * k)], ACT, 7)
    for s in (-1, 1):
        c.line([(x - 218, y0 + s * 0.5 * k), (x - 182, y0 + s * 0.5 * k)], ACT, 7)
    c.arrow(x - 80, y0 - 60, x - 190, y0 - 60, GRY, 5, 22)
    c.arrow(x + 80, y0 - 60, x + 190, y0 - 60, GRY, 5, 22)
    c.text(x + 100, y0 - 84, 'unknown', 34, GRY)
    c.text(W - 40, 60, 'Touch', 42, ACT, True, 'r')
    c.text(W - 40, 108, 'one direction, about 0.5 mm wrong', 35, INK, False, 'r')
    save('B3_topic1_ruler.png', c)

# FIGURE B3_topic1_three_touches.gif: three touches find a box
if do('three'):
    W, H = 1240, 640
    ang, k = 0.16, 4.4
    mid = np.array([640.0, 330.0])
    size = np.array([60.0, 40.0])
    Rm = np.array([[c_(ang), -s_(ang)], [s_(ang), c_(ang)]])
    toP = lambda p: mid + k * (Rm @ p) * [1, 1]
    touches = [((-38, 40), (0, -1)), ((36, 40), (0, -1)), ((-60, 8), (1, 0))]
    fr = []
    seq = 26
    for i in range(3 * seq + 34):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        done = min(3, i // seq)
        q = [toP(np.array([a * 60, b * 40])) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        known = done == 3
        c.line([tuple(p) for p in q], INK if known else LINE, 4 if known else 2, close=True, fill=WOOD if known else (0.93, 0.93, 0.92))
        for j in range(3):
            p, n = np.array(touches[j][0], float), np.array(touches[j][1], float)
            P = toP(p)
            nn = Rm @ n
            if j < done:
                if j == 1 or done > 1 and j == 0:
                    e = Rm @ np.array([1.0, 0])
                    c.line([tuple(toP(np.array([0, 40])) - e * 330), tuple(toP(np.array([0, 40])) + e * 330)], ACT, 4, 0.8, dash=[14, 10])
                if j == 2:
                    e = Rm @ np.array([0, 1.0])
                    c.line([tuple(toP(np.array([-60, 0])) - e * 230), tuple(toP(np.array([-60, 0])) + e * 230)], ACT, 4, 0.8, dash=[14, 10])
                c.circ(*P, 13, fill=ACT)
            if j == i // seq:
                far = 150 * (1 - ease((i % seq) / (seq * 0.6)))
                f = P - nn * (far + 24)
                c.circ(*f, 24, fill=SENSE)
                c.arrow(*(f - nn * 110), *(f - nn * 34), INK, 6, 22)
        c.text(30, 54, ('No touch yet: where is the box?', 'One touch: one point of the box', 'Two touches: one side and its angle', 'Three touches: place and angle')[done], 40, INK, True)
        fr.append(c.arr())
    film('B3_topic1_three_touches.gif', fr, 14, 64, first=0, hold=1)

# FIGURE B3_topic1_events.png: a glass is lifted, a pin goes in: phases that end with something felt
if do('events'):
    W, H = 1240, 560
    c = Cv(W, H)
    rows = (('A person lifts a glass', (('reach', 'touches'), ('grip', 'grip is firm'), ('lift', 'glass comes free'), ('put down', 'table is felt'))),
            ('Our robot puts a pin in', (('go down', 'touches'), ('search', 'pin sinks'), ('push in', 'bottom is felt'), ('let go', 'hand is free'))))
    for j, (t, ph) in enumerate(rows):
        y = j * 284
        c.rrect(1, y + 1, W - 2, 270, 18, fill=LT)
        c.text(24, y + 50, t, 40, INK, True)
        for i, (a, b) in enumerate(ph):
            x = 24 + i * 300
            c.rrect(x, y + 78, 262, 74, 12, fill=THINK if j else DK)
            c.text(x + 131, y + 128, a, 37, WHITE, True, 'c')
            xe = x + 281
            c.circ(xe - 1, y + 115, 15, fill=SENSE)
            c.line([(xe - 1, y + 130), (xe - 1, y + 176)], SENSE, 4)
            c.text(min(xe - 1, W - 28 - (0 if i < 3 else 0)), y + 214, b, 35, SENSE, True, 'c' if i < 3 else 'r')
    save('B3_topic1_events.png', c)
