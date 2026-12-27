"""Pictures of topic B3.2.   .venv/bin/python B3/B3_figures_pushing.py name ...      without a name: all of them
edge question answer votes same hidden fingers wall closing"""
from B3_draw import *
from B3_model import push, three_feet

SIZE = np.array([120.0, 80.0])
rt = lambda t: np.array([[c_(t), -s_(t)], [s_(t), c_(t)]])


def track(q0, w, x, way, mu=0.3, step=1.0):
    """the finger moves straight up in the picture; gives place and angle of the block and place of the finger, for every millimetre"""
    p, a, at, out = np.zeros(2), 0.0, np.array([x, -40.0]), []
    out.append((*p, a, *(p + rt(a) @ at)))
    for _ in range(int(way / step)):
        u, t, _how = push(q0 @ rt(a).T, w, rt(a) @ at, rt(a) @ [0, 1], [0, 1.0], mu)
        c0 = p + rt(a) @ at
        a2 = a + t * step
        p = c0 + np.array(u) * step - rt(a2) @ at
        a = a2
        at = rt(a).T @ (c0 + np.array([0, step]) - p)
        at[1] = -40.0
        out.append((*p, a, *(p + rt(a) @ at)))
    return np.array(out)


def finger(c, x, y, n, k, r=9):
    """round finger that touches at (x, y) pixels; n: direction of the push (pixels)"""
    n = np.array(n, float) / np.linalg.norm(n)
    c.circ(x - n[0] * r * k, y - n[1] * r * k, r * k, fill=SENSE)


# FIGURE B3_topic2_key_to_edge.gif
if do('edge'):
    W, H = 1240, 600
    fr = []
    k = 6.2
    yt = 330
    n1, n2, n3 = 30, 16, 26
    N = n1 + n2 + n3
    for i in range(N):
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        poly(c, [(24, yt), (820, yt), (820, yt + 44), (24, yt + 44)], WOOD)
        poly(c, [(60, yt + 44), (110, yt + 44), (110, H - 20), (60, H - 20)], WOOD2)
        s = ease(i / n1)
        lift = ease((i - n1 - n2) / (n3 - 6)) * 130
        g_ = ease((i - n1 - 3) / (n2 - 5))
        x0 = 330 + 330 * s                                        # left end of the key, seen from its thin side
        y = yt - lift
        c.rrect(x0, y - 13, 63 * k * 0.72, 13, 5, fill=BRASS, stroke=INK, lw=2)
        xe = x0 + 63 * k * 0.72
        # one finger pushes from above, then two fingers hold the free end
        if i < n1 + 3:
            c.rrect(x0 + 90, y - 13 - 170, 54, 170, 26, fill=SENSE)
            c.arrow(x0 + 200, y - 80, x0 + 310, y - 80, ACT, 9, 28)
        else:
            open_ = 60 * (1 - g_)
            for sg in (-1, 1):
                yy = y - 13 - open_ - 46 if sg < 0 else y + open_
                c.rrect(xe - 62, yy, 150, 46, 22, fill=SENSE)
            c.rrect(xe + 60, y - 13 - open_ - 58, 60, 129 + 2 * open_, 18, fill=INK)
        c.text(24, 52, 'Flat on the table: no room for a finger below' if i < n1 + 3 else 'Over the edge: two fingers can hold it', 38, INK, True)
        fr.append(c.arr())
    film('B3_topic2_key_to_edge.gif', fr, 14, 64, first=4)

# FIGURE B3_topic2_which_way_question.png, B3_topic2_which_way_answer.png
for nm, ans in (('question', 0), ('answer', 1)):
    if do(nm):
        W, H = 1240, 560
        c = Cv(W, H)
        k = 2.0
        q, w = three_feet(np.random.default_rng(4), SIZE)                  # one block: the weight rests on the same three spots in A, B and C
        for j, x in enumerate((20, -10, 0)):
            X = j * 416
            c.rrect(X + 1, 1, 406, H - 2, 18, fill=LT)
            c.text(X + 22, 50, 'ABC'[j], 44, INK, True)
            xm, ym = X + 204 + (26 if j == 0 and ans else 0), 290
            if ans:
                T = track(q, w, x, 60)[-1]
                print('ABC'[j], x, 'mm beside the middle, 60 mm:', round(math.degrees(T[2]), 1), 'degrees')
                top_block(c, xm, ym + 60, 0, k, fill=(0.95, 0.90, 0.83), al=0.55, mark=False)
                xx, yy, a = xm + T[0] * k, ym + 60 - T[1] * k, T[2]
                top_block(c, xx, yy, a, k)
                P = (xm + T[3] * k, ym + 60 - T[4] * k)
                finger(c, *P, (0, -1), k)
                c.arrow(xm + x * k, H - 60, P[0], P[1] + 18 * k + 14, ACT, 9, 28) if H - 60 - P[1] - 18 * k > 60 else None
                c.text(X + 384, 50, ('turns left', 'turns right', 'goes straight')[j], 37, (ACT, ACT, GRN)[j], True, 'r')
            else:
                top_block(c, xm, ym, 0, k)
                P = (xm + x * k, ym + 40 * k)
                finger(c, *P, (0, -1), k)
                c.arrow(P[0], H - 26, P[0], P[1] + 18 * k + 8, ACT, 11, 32)
        save(f'B3_topic2_which_way_{nm}.png', c)

# FIGURE B3_topic2_votes.png
if do('votes'):
    W, H = 1240, 640
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    k = 4.3
    xm, ym = 400, 300
    top_block(c, xm, ym, 0, k)
    c.text(xm - 24, ym + 12, 'middle', 34, INK, False, 'r')
    x, push_a = 14, math.radians(-22)       # the finger moves up and to the left, 22 degrees
    P = np.array([xm + x * k, ym + 40 * k])
    al = math.atan(0.3)
    L = 400
    for a, col, t in ((-al, AMB2, '1'), (al, AMB2, '2'), (push_a, ACT, '3')):
        d = np.array([s_(a), -c_(a)])
        c.line([tuple(P), tuple(P + d * L)], col, 5, 1, dash=[16, 10])
        e = P + d * L
        side = (xm - P[0]) * d[1] - (ym - P[1]) * d[0]          # sign tells on which side the middle lies
        c.circ(*e, 25, fill=col)
        c.text(e[0], e[1] + 12, t, 34, WHITE, True, 'c')
    poly(c, [tuple(P), tuple(P + 150 * np.array([s_(-al), -c_(al)])), tuple(P + 150 * np.array([s_(al), -c_(al)]))], CONE, 0.6)
    finger(c, *P, (s_(push_a), -c_(push_a)), k)
    d = np.array([s_(push_a), -c_(push_a)])
    b = P - d * (18 * k + 130)
    c.arrow(*b, *(P - d * (18 * k + 10)), ACT, 11, 32)
    # votes
    X = 790
    c.text(X, 80, 'Where does the line pass?', 38, INK, True)
    rows = []
    for a, t, col in ((-al, '1  left edge of the cone', AMB2), (al, '2  right edge of the cone', AMB2), (push_a, '3  direction of the push', ACT)):
        d = np.array([s_(a), -c_(a)])
        cr = (xm - P[0]) * d[1] - (ym - P[1]) * d[0]
        rows.append((t, 'right of the middle' if cr > 0 else 'left of the middle', col))
    for i, (t, r, col) in enumerate(rows):
        c.text(X, 150 + i * 104, t, 35, col, True)
        c.text(X + 34, 192 + i * 104, r, 35, INK)
    left = sum('right' in r[1] for r in rows)
    print('votes', rows)
    c.line([(X, 452), (W - 34, 452)], GRY, 2.5)
    c.text(X, 504, f'{max(left, 3 - left)} against {min(left, 3 - left)}:', 38, INK, True)
    c.text(X, 552, 'the block turns ' + ('left' if left > 1 else 'right'), 38, GRN, True)
    save('B3_topic2_votes.png', c)

# FIGURE B3_topic2_same_push.gif: the same push, three pressures under the block
if do('same'):
    W, H = 1240, 640
    k = 2.3
    # three supports that differ much: feet near the middle, feet at the corners, one long line
    cases = [(np.array([[-8, -6], [8, -6], [0, 12.0]]), 'weight near the middle'), (np.array([[-55, -35], [55, -35], [0, 36.0]]), 'weight at the corners'),
             (np.array([[-20, 34], [30, 30], [0, -36.0]]), 'weight front and back')]
    tr = []
    for q, _t in cases:
        w = np.linalg.solve(np.vstack([q.T, np.ones(3)]), [0, 0, 1.0])
        assert (w > 0).all()
        tr.append((q, w, track(q, w, 20, 70)))
    print('angles after 70 mm', [round(math.degrees(t[2][-1, 2])) for t in tr])
    fr = []
    for i in list(range(0, 71, 2)):
        c = Cv(W, H)
        for j, (q, w, T) in enumerate(tr):
            X = j * 416
            c.rrect(X + 1, 1, 406, H - 2, 18, fill=LT)
            xm, ym = X + 238, 400
            x, y, a, fx, fy = T[i]
            top_block(c, xm + x * k, ym - y * k, a, k, mark=False)
            for (u_, v_), ww in zip(q, w):
                e = rot((u_ * k, -v_ * k), -a)
                c.circ(xm + x * k + e[0], ym - y * k + e[1], 8 + 26 * math.sqrt(ww), fill=INK, a=0.35)
            finger(c, xm + fx * k, ym - fy * k, (0, -1), k)
            c.text(X + 22, 46, cases[j][1], 33, INK, True)
            c.text(X + 384, H - 26, f'{math.degrees(a):.0f}°', 46, ACT, True, 'r')
        fr.append(c.arr())
    film('B3_topic2_same_push.gif', fr, 14, 64, hold=10)

# FIGURE B3_topic2_two_fingers.gif: one finger beside the middle, or a flat hand
if do('fingers'):
    W, H = 1240, 620
    k = 2.6
    q, w = three_feet(np.random.default_rng(8), SIZE)
    T = track(q, w, 12, 80)
    print('one finger, 12 mm beside the middle: angle after 80 mm', math.degrees(T[-1, 2]))
    fr = []
    for i in range(0, 81, 2):
        c = Cv(W, H)
        for j in range(2):
            X = j * 626
            c.rrect(X + 1, 1, 612, H - 2, 18, fill=LT)
            xm, ym = X + 318, 470
            c.text(X + 24, 50, ('One finger, 12 mm beside the middle', 'Two fingers, one on each side')[j], 35, INK, True)
            x, y, a, fx, fy = T[i] if j == 0 else (0, i, 0, 0, -40 + i)
            top_block(c, xm + x * k, ym - y * k, a, k)
            if j == 0:
                finger(c, xm + fx * k, ym - fy * k, (0, -1), k)
            else:
                for sx in (-28, 52):
                    finger(c, xm + sx * k, ym - fy * k, (0, -1), k)
            c.text(X + 588, H - 28, f'{math.degrees(a):.0f}°', 46, ACT if j == 0 else GRN, True, 'r')
        fr.append(c.arr())
    film('B3_topic2_two_fingers.gif', fr, 14, 64, hold=10)

# FIGURE B3_topic2_wall.gif: a wall turns the block straight
if do('wall'):
    W, H = 1240, 620
    k = 2.65
    fr = []
    starts = (0.42, -0.30, 0.18)
    n = 46
    for i in range(n):
        c = Cv(W, H)
        for j, a0 in enumerate(starts):
            X = j * 416
            c.rrect(X + 1, 1, 406, H - 2, 18, fill=LT)
            xm = X + 204
            yw = 96
            poly(c, [(X + 14, yw - 34), (X + 394, yw - 34), (X + 394, yw), (X + 14, yw)], BLOCK2)
            u = i / (n - 1)
            # the block goes up without turning until a corner touches, then it turns about this corner until its side lies flat
            hh = lambda a: 60 * abs(s_(a)) + 40 * abs(c_(a))
            travel = 62 * (1 - ease(u / 0.5))
            a = a0 if u < 0.5 else a0 * (1 - ease((u - 0.5) / 0.38))
            y = yw + (hh(a) + travel) * k
            top_block(c, xm, y, a, k)
            low = y + hh(a) * k
            for sx in (-26, 26):                                   # flat hand with two soft fingers
                e = 40 / c_(a) + sx * math.tan(a) * -1
                finger(c, xm + sx * k, y + e * k, (0, -1), k)
            c.text(X + 384, H - 28, f'{abs(math.degrees(a)):.0f}°', 46, GRN if abs(a) < 0.01 else ACT, True, 'r')
        fr.append(c.arr())
    film('B3_topic2_wall.gif', fr, 14, 64, hold=10)

# FIGURE B3_topic2_closing_fingers.gif: the first finger that touches pushes the thing to the second one
if do('closing'):
    W, H = 1240, 600
    k = 4.2
    fr = []
    n = 46
    for i in range(n):
        c = Cv(W, H)
        for j, off in enumerate((-16, 13)):
            X = j * 626
            c.rrect(X + 1, 1, 612, H - 2, 18, fill=LT)
            xm, ym = X + 306, 330
            r = 20
            gap = 42 - 22 * min(1, i / (n * 0.78))
            x = off
            if abs(off) + r > gap:
                x = np.sign(off) * (gap - r)
            c.line([(xm, 110), (xm, 540)], GRY, 2.5, dash=[9, 9])
            c.circ(xm + off * k, ym, r * k, stroke=LINE, w=3)
            c.circ(xm + x * k, ym, r * k, fill=BRASS, stroke=INK, w=3)
            for s in (-1, 1):
                x0, x1 = xm + s * gap * k, xm + s * (gap + 4) * k
                c.rrect(min(x0, x1), ym - 110, 4 * k, 220, 3, fill=SENSE)
                x2 = xm + s * (gap + 16) * k
                c.rrect(min(x1, x2), ym - 130, 12 * k, 260, 5, fill=INK)
            c.text(X + 24, 52, f'at first {abs(off)} mm beside the middle', 36, INK, True)
            c.text(X + 588, H - 24, f'now {abs(x):.0f} mm', 40, GRN if abs(x) < 0.5 else ACT, True, 'r')
        fr.append(c.arr())
    film('B3_topic2_closing_fingers.gif', fr, 14, 64, hold=10)
