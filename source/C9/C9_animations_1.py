"""Animations and pictures of the opening and of topics C9.1 to C9.3.
    .venv/bin/python C9/C9_animations_1.py [names]      without names: all"""

import math
import random
import sys

from C9_draw import *

V = 50 / 3.6


def smooth(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


# ------------------------------------------------------------------ opening: one ride, six moments
def ride():
    H = 860
    way = [(95, 760), (330, 760), (330, 560), (900, 560), (900, 330), (560, 330), (560, 130), (1130, 130)]
    spots = [(330, 640, 1), (560, 560, 2), (820, 560, 3), (900, 440, 4), (720, 330, 5), (860, 130, 6)]
    words = ['Join', 'Follow', 'Guess', 'Look', 'Pass', 'Cones']
    seg = [math.dist(a, b) for a, b in zip(way, way[1:])]
    total = sum(seg)

    def at(d):
        for (a, b), s in zip(zip(way, way[1:]), seg):
            if d <= s:
                return a[0] + (b[0] - a[0]) * d / s, a[1] + (b[1] - a[1]) * d / s, math.atan2(a[1] - b[1], b[0] - a[0])
            d -= s
        return *way[-1], 0.0

    rng = random.Random(4)
    houses = []
    for _ in range(900):
        x, y, w, h = rng.uniform(10, 1160), rng.uniform(20, 800), rng.uniform(50, 105), rng.uniform(40, 75)
        near = any(x - 34 < max(a[0], b[0]) and x + w + 34 > min(a[0], b[0]) and y - 34 < max(a[1], b[1]) and y + h + 34 > min(a[1], b[1]) for a, b in zip(way, way[1:]))
        cross = (x < 366 and x + w > 294 and True and y > 700) or any(abs(x + w / 2 - q) < w / 2 + 26 for q in (120, 1090))
        text = any(abs(x + w / 2 - sx) < w / 2 + 110 and abs(y + h / 2 - sy) < h / 2 + 62 for sx, sy, _ in spots) or (x < 330 and y > 640) or (x > 900 and y < 260)
        if not near and not cross and not text and all(x > a + c + 12 or x + w + 12 < a or y > b + d + 12 or y + h + 12 < b for a, b, c, d in houses):
            houses.append((x, y, w, h))
    frames, n = [], 150
    for i in range(n + 30):
        c = Cv(W, H, GRASS)
        for q in (120, 1090):
            c.line([(q, 0), (q, H)], ROAD, 26, 0.35)
        for x, y, w, h in houses:
            c.rrect(x, y, w, h, 6, fill=(0.83, 0.80, 0.75))
        c.line(way, KERB, 52)
        c.line(way, ROAD, 40)
        c.line(way, MARK, 3, 1, [16, 18])
        d = total * min(1, i / n)
        x, y, h = at(d)
        done = [at(total * k / 200)[:2] for k in range(int(200 * min(1, i / n)) + 1)]
        if len(done) > 1:
            c.line(done, SENSE, 9, 0.9)
        tag(c, 70, 822, 'Station', INK, 38, 'l')
        tag(c, 1190, 62, 'University', INK, 38, 'r')
        for (sx, sy, k), word in zip(spots, words):
            near = math.dist((sx, sy), (x, y)) < 60
            side = 1 if k in (1, 4) else 0
            c.circ(sx, sy, 33 if near else 27, fill=ACT if near else THINK, stroke=WHITE, w=4)
            c.text(sx, sy + 13, str(k), 38, WHITE, True, 'c')
            if side:
                c.text(sx + 48, sy + 13, word, 40, INK, True)
            else:
                c.text(sx, sy - 48, word, 40, INK, True, 'c')
        v = View(c, x, y, 13)
        v.car(0, 0, h, taxi=True)
        frames.append(c.arr())
    gif(frames, 'C9_opening_one_ride.gif', 15, colors=90)


# ------------------------------------------------------------------ C9.1
def opener1():
    H = 1180
    frames = []
    fps, T = 20, 0.5
    for i in range(130):
        t = i / fps
        c = Cv(1140, H)
        for k, (y, title, v, react, brake, col) in enumerate([(0, 'Hall: 1.5 m/s', 1.5, 0.3, 2.0, SENSE), (600, 'Road: 13.9 m/s (50 km/h)', V, 0.5, 7.0, ACT)]):
            panel(c, 0, y, 1140, 580, title, '', col, LT, 48)
            clip(c, 0, y + 80, 1140, 400)
            q = View(c, 90, y + 300, 34, 0, 0)
            t0 = 1.0
            if k == 0:
                c.rrect(0, y + 80, 1140, 400, 0.1, fill=(0.90, 0.89, 0.86))
                for xx in (1.5, 8, 14.5, 21):
                    q.box(xx, 3.6, xx + 4, 5.4, (0.72, 0.62, 0.50))
                    q.box(xx, -5.4, xx + 4, -3.6, (0.72, 0.62, 0.50))
            else:
                q.road(-5, 40, 2, 3.5, 0, 2.0)
            s = v * min(t, t0) if t < t0 else v * t0
            x0 = 1.6 if k == 0 else -v * t0 + 1.6
            tb = max(0, t - t0 - react)
            s = v * min(t, t0 + react) + (v * min(tb, v / brake) - brake * min(tb, v / brake) ** 2 / 2)
            x = x0 + s
            xs = x0 + v * t0
            nose = 0.3 if k == 0 else 2.25
            if t > t0:
                q.line([(xs + nose, -1.75), (x + nose, -1.75)], col, 14)
            if k == 0:
                a, b = q.p(x, 0)
                c.bot(a, b, 0, 15)
            else:
                q.car(x, 0, taxi=True, brake=t > t0 + react)
            unclip(c)
            stop = v * react + v * v / 2 / brake
            if t < t0:
                word = 'drives'
            elif tb < v / brake:
                word = 'sees something, reacts, brakes'
            else:
                word = f'stands after {stop:.1f} m'
            c.text(40, y + 545, word, 48, INK, tb >= v / brake)
        frames.append(c.arr())
    gif(frames, 'C9_topic1_opener.gif', fps, colors=80, hold_first=0)


def bus():
    """two cars behind a bus that brakes; everybody brakes with 7 m/s2, the person behind reacts after 1.5 s"""
    fps, H = 20, 760
    rows = [(1.0, 'Gap 1 second: 14 m', ACT), (2.0, 'Gap 2 seconds: 28 m', GRN)]
    frames = []
    sim = []
    for gap, *_ in rows:
        dt, xb, xc, vb, vc, t, hit, log = 0.0005, 0.0, -gap * V, V, V, 0.0, None, []
        while t < 6.6:
            if t > 1.0 and vb > 0:
                vb = max(0, vb - 7 * dt)
            if t > 2.5 and vc > 0:
                vc = max(0, vc - 7 * dt)
            xb += vb * dt
            xc += vc * dt
            if hit is None and xc >= xb:
                hit = (vc - vb) * 3.6
            if hit is not None:
                xc = xb
                vc = min(vc, vb)
            t += dt
            log.append((xb, xc, vb, vc, hit))
        sim.append(log)
    for i in range(int(6.5 * fps)):
        t = i / fps
        c = Cv(W, H)
        for k, ((gap, title, col), log) in enumerate(zip(rows, sim)):
            y = k * 385
            panel(c, 0, y, W, 370, title, '', col, LT, 42)
            xb, xc, vb, vc, hit = log[min(len(log) - 1, int(t / 0.0005))]
            clip(c, 0, y + 70, W, 215, 1)
            cam = min(xb, 13.9) if t < 1.0 else xb
            q = View(c, 640, y + 210, 17, xb - 8, 0)
            c.rrect(0, y + 70, W, 215, 0.1, fill=GRASS)
            q.road(xb - 60, xb + 60, 2, 3.5, 0, 1.2)
            q.car(xb + 6, 0, col=(0.86, 0.66, 0.30), length=12, width=2.5, brake=1.0 < t)
            q.car(xc - 2.25, 0, col=CARS[1], brake=t > 2.5)
            unclip(c)
            if t < 1.0:
                word, wc = 'Both drive 50 km/h.', INK
            elif t < 2.5:
                word, wc = 'The bus brakes. The driver behind has not reacted yet.', INK
            elif hit is not None:
                word, wc = f'Contact, still {hit:.0f} km/h faster than the bus', RED
            elif vc > 0:
                word, wc = 'Now the driver behind brakes, too.', INK
            else:
                word, wc = f'Both stand, {math.floor(10 * (xb - xc)) / 10:.1f} m apart.', GRN
            c.text(24, y + 340, word, 38, wc, wc != INK)
        frames.append(c.arr())
    print('bus: contact', [log[-1][4] for log in sim], 'rest', [log[-1][0] - log[-1][1] for log in sim])
    gif(frames, 'C9_topic1_bus.gif', fps, colors=90)


def still():
    H = 780
    c = Cv(W, H)
    w = 400
    for k, (t1, t2, a, b) in enumerate([('In the lane', '', 'Cars behind must brake', 'or change the lane.'), ('On the crossing', '', 'The side road and the', 'ambulance are blocked.'), ('On the motorway', '', 'Others come with a', 'difference of 120 km/h.')]):
        x = k * (w + 20)
        panel(c, x, 0, w, H, t1, '', ACT, LT, 42)
        clip(c, x, 76, w, 550, 1)
        c.rrect(x, 76, w, 550, 0.1, fill=GRASS)
        q = View(c, x + w / 2, 350, 24)
        if k == 0:
            q.box(-3.5, -15, 3.5, 15, ROAD)
            for y in range(-15, 15, 6):
                q.box(-0.1, y, 0.1, y + 3, MARK)
            q.car(1.75, 4, math.pi / 2, taxi=True, brake=True)
            q.car(1.75, -3.4, math.pi / 2, col=CARS[1], brake=True)
            q.car(1.75, -9.6, math.pi / 2, col=CARS[2], brake=True)
        elif k == 1:
            q.box(-3.5, -15, 3.5, 15, ROAD)
            q.box(-15, -3.5, 15, 3.5, ROAD)
            q.car(1.75, 0.6, math.pi / 2, taxi=True, brake=True)
            q.car(-5.6, -1.75, 0, col=(0.95, 0.95, 0.93), length=5.5, width=2.1)
            px, py = q.p(-6.2, -1.75)
            c.rrect(px - 14, py - 5, 28, 10, 2, fill=RED)
            c.rrect(px - 5, py - 14, 10, 28, 2, fill=RED)
            q.car(-1.75, 8.5, -math.pi / 2, col=CARS[3], brake=True)
        else:
            q.box(-5.25, -15, 7, 15, ROAD)
            for xx in (-1.75, 1.75):
                for y in range(-15, 15, 6):
                    q.box(xx - 0.1, y, xx + 0.1, y + 3, MARK)
            q.box(5.2, -15, 5.35, 15, MARK)
            q.car(0, 6, math.pi / 2, taxi=True, brake=True)
            q.car(0, -7.5, math.pi / 2, col=CARS[1])
            q.car(3.5, 1, math.pi / 2, col=CARS[2])
            px, py = q.p(0, -4.4)
            c.arrow(px, py, px, py - 95, RED, 9, 34)
        unclip(c)
        c.text(x + 22, 688, a, 36, INK)
        c.text(x + 22, 734, b, 36, INK)
    save(c, 'C9_topic1_standing_still.png')


# ------------------------------------------------------------------ C9.2
def face(c, x, y, r, col=THINK):
    """a person"""
    c.circ(x, y - r * 0.42, r * 0.42, fill=col)
    k = c.c
    k.new_sub_path()
    k.arc(x, y + r * 0.86, r * 0.80, math.pi, 2 * math.pi)
    k.close_path()
    c.col(col)
    k.fill()


def chip(c, x, y, r, col=SENSE):
    """the program of the car"""
    for d in (-0.45, 0, 0.45):
        for u, v in ((1, 0), (0, 1)):
            c.line([(x + (d * r if v else -r), y + (d * r if u else -r)), (x + (d * r if v else r), y + (d * r if u else r))], col, r * 0.13)
    c.rrect(x - r * 0.72, y - r * 0.72, r * 1.44, r * 1.44, r * 0.2, fill=col)
    c.circ(x, y, r * 0.3, fill=WHITE)


def opener2():
    H = 1180
    frames = []
    for i in range(150):
        u = i / 150
        c = Cv(1140, H, GRASS)
        q = View(c, 570, 760, 46, 0, 0)
        c.rrect(300, 0, 540, H, 0.1, fill=ROAD)
        off = (i * 26) % 414
        for k in range(-1, 4):
            c.rrect(566, k * 414 + off, 9, 190, 2, fill=MARK)
        auto = 0.25 < u < 0.75
        q.car(2.9, 0, math.pi / 2, taxi=True, length=6.6, width=2.8)
        for k in range(4):
            yy = (k * 420 + off * 420 / 414) % 1680 - 200
            c.circ(130 if k % 2 else 1010, yy, 74, fill=(0.60, 0.74, 0.58))
        c.rrect(40, 50, 1060, 250, 24, fill=WHITE)
        (chip if auto else face)(c, 165, 172, 78)
        c.text(290, 150, 'Motorway, dry, light traffic' if auto else 'Road works in the town' if u < 0.5 else 'Heavy snow', 54, INK, True)
        c.text(290, 225, 'The car drives.' if auto else 'The person drives.', 54, SENSE if auto else THINK, True)
        frames.append(c.arr())
    gif(frames, 'C9_topic2_opener.gif', 15, colors=64)


def roles():
    """six levels, three roles; own words after SAE J3016"""
    H = 850
    c = Cv(W, H)
    head = ['steers and brakes', 'watches the road', 'takes over']
    xs = [640, 865, 1090]
    for x, a, b in zip(xs, ('steers and', 'watches', 'helps when it'), ('brakes', 'the road', 'cannot go on')):
        c.text(x, 42, a, 36, INK, True, 'c')
        c.text(x, 82, b, 36, INK, True, 'c')
    rows = [('0', 'warns, helps briefly', 'ppp'), ('1', 'steers or brakes', 'bpp'), ('2', 'steers and brakes', 'cpp'), ('3', 'drives, asks for help', 'ccp'), ('4', 'drives in its area', 'ccc'), ('5', 'drives everywhere', 'ccc')]
    for k, (n, word, who) in enumerate(rows):
        y = 108 + k * 122
        c.rrect(0, y, W, 112, 16, fill=(0.925, 0.92, 0.965) if k < 3 else (0.90, 0.955, 0.96))
        c.text(48, y + 72, n, 54, THINK if k < 3 else SENSE, True, 'c')
        c.text(100, y + 68, word, 40, INK)
        for x, q in zip(xs, who):
            if q == 'b':
                face(c, x - 45, y + 54, 38)
                chip(c, x + 45, y + 54, 34)
            else:
                (face if q == 'p' else chip)(c, x, y + 54, 40)
    save(c, 'C9_topic2_roles.png')


def takeover():
    fps, H = 20, 700
    rows = [(1.97, 'fastest of 26 drivers', GRN), (10.0, 'earliest own stop, UN rule', SENSE), (25.75, 'slowest of 26 drivers', ACT)]
    v = 60 / 3.6
    frames = []
    for i in range(170):
        t = min(i / fps * 4.0, 26.5)
        c = Cv(W, H)
        c.text(24, 48, f'At 60 km/h, {min(t, 25.75):.1f} s after the car asked', 42, INK, True)
        for k, (T, word, col) in enumerate(rows):
            y = 80 + k * 208
            c.rrect(0, y, W, 194, 16, fill=LT)
            c.rrect(24, y + 90, W - 48, 78, 8, fill=ROAD)
            c.line([(40, y + 129), (W - 40, y + 129)], MARK, 3, 0.7, [22, 22])
            d = v * min(t, T)
            X = 70 + d / 440 * 1080
            c.rrect(40, y + 118, X - 40, 22, 6, fill=col)
            View(c, X, y + 129, 13).car(0, 0, taxi=True)
            c.text(24, y + 60, f'{T:g} s: {word}', 38, col, True)
            if t >= T:
                c.text(W - 30, y + 60, f'{v * T:.0f} m', 44, INK, True, 'r')
        frames.append(c.arr())
    gif(frames, 'C9_topic2_takeover.gif', fps, colors=70)


def stop_where():
    H = 800
    c = Cv(W, H)
    rows = [('Stop at once', 'short, but in the way', 0), ('Stop at the edge', 'less in the way, needs room', 1), ('Drive slowly to a bay', 'best place, but the car must still work', 2)]
    for k, (a, b, m) in enumerate(rows):
        y = k * 268
        panel(c, 0, y, W, 256, '', '', INK, LT)
        clip(c, 0, y + 74, W, 182, 18)
        q = View(c, 60, y + 196, 15, 0, 0)
        c.rrect(0, y + 74, W, 182, 0.1, fill=GRASS)
        q.box(-6, -1.9, 90, 5.4, ROAD)
        q.box(58, -4.2, 74, -1.8, ROAD)
        for xx in range(-4, 84, 9):
            q.box(xx, 1.75, xx + 3, 1.9, MARK)
        end = [(20, 0), (27, -0.75), (66, -2.9)][m]
        pts = [(4, 0), (end[0] - 14, 0)] + [(end[0] - 14 + 14 * u / 10, end[1] * smooth(u / 10)) for u in range(11)]
        q.line(pts, SENSE, 9, 0.9, [4, 16])
        q.car(4, 0, taxi=True, a=0.35)
        q.car(*end, taxi=True, brake=True, lamp='left')
        q.car(12.5 if m == 0 else 9.5 if m == 1 else 40, 0, col=CARS[1], brake=m == 0)
        unclip(c)
        c.text(24, y + 50, f'{k + 1}. {a}', 42, ACT if m == 0 else INK, True)
        c.text(W - 24, y + 50, b, 37, GRY, False, 'r')
    save(c, 'C9_topic2_where_to_stop.png')


# ------------------------------------------------------------------ C9.3
def fan(v, x, y, r, a0, a1, col, a=0.25):
    k = v.c.c
    px, py = v.p(x, y)
    k.move_to(px, py)
    k.arc(px, py, r * v.k, -math.radians(a1), -math.radians(a0))
    k.close_path()
    v.c.col(col, a)
    k.fill()


def opener3():
    H = 1180
    frames = []
    cars = [(1.75, 24, 0, CARS[1]), (-1.75, 38, -7, CARS[0]), (1.75, -20, 1.0, CARS[2])]
    for i in range(140):
        t = i / 20
        c = Cv(1140, H, GRASS)
        v = View(c, 570, 800, 15.5)
        v.box(-5.5, -40, 5.5, 60, KERB)
        v.box(-3.5, -40, 3.5, 60, ROAD)
        for y in range(-45, 60, 9):
            yy = y - (t * 9 / 7 * 3) % 9
            v.box(-0.09, yy, 0.09, yy + 3, MARK)
        for y in (-18, 4, 26, 44):
            v.tree(-13, y + 3, 2.5)
            v.tree(13, y, 2.5)
        phase = int(t / 7 * 4) % 4
        names = [('Camera: colours, lamps, signs', THINK), ('Laser: exact distance', SENSE), ('Radar: speed, also in rain', ACT), ('Ultrasound: the last metres', AMB)]
        name, col = names[phase]
        if phase == 0:
            for a in (90, 30, 150, 210, 270, 330):
                fan(v, 1.75, 0, 48 if a == 90 else 24, a - 26, a + 26, col, 0.26)
        elif phase == 1:
            fan(v, 1.75, 0, 40, 0, 360, col, 0.16)
            for k in range(3):
                a = t * 7 + k * 0.05
                v.line([(1.75, 0), (1.75 + 40 * math.cos(a), 40 * math.sin(a))], col, 4, 0.8)
        elif phase == 2:
            fan(v, 1.75, 0, 55, 80, 100, col, 0.32)
            for a in (45, 135, 225, 315):
                fan(v, 1.75, 0, 20, a - 35, a + 35, col, 0.24)
        else:
            fan(v, 1.75, 0, 5.5, 0, 360, col, 0.5)
        for x, y, s, cc in cars:
            v.car(x, y + s * t * 0.5, math.pi / 2 if x > 0 else -math.pi / 2, col=cc)
        v.person(6.3, 13 + 0.5 * math.sin(t * 0.9), math.pi, size=2.6)
        v.car(1.75, 0, math.pi / 2, taxi=True)
        c.rrect(50, 40, 1040, 110, 24, fill=WHITE)
        c.circ(110, 95, 26, fill=col)
        c.text(160, 113, name, 54, INK, True)
        frames.append(c.arr())
    gif(frames, 'C9_topic3_opener.gif', 20, colors=90)


def pixels():
    """a person 1.7 m tall, camera with 1,920 pixels for 60 degrees"""
    import numpy as np

    f = 960 / math.tan(math.radians(30))
    H = 700
    c = Cv(W, H)
    for k, d in enumerate((10, 25, 50, 100)):
        x = k * 312
        c.rrect(x, 0, 300, H, 16, fill=LT)
        nw, nh = max(2, round(0.62 / d * f)), max(4, round(1.7 / d * f))
        # person drawn large, then averaged down to the pixels of the camera
        big = Cv(int(300), int(300 * 1.7 / 0.62), (0.80, 0.84, 0.86))
        bw, bh = big.w, big.h
        big.circ(bw / 2, bh * 0.085, bh * 0.075, fill=(0.86, 0.66, 0.52))
        big.rrect(bw * 0.14, bh * 0.17, bw * 0.72, bh * 0.36, 40, fill=THINK)
        big.rrect(bw * 0.22, bh * 0.50, bw * 0.24, bh * 0.49, 20, fill=(0.20, 0.25, 0.32))
        big.rrect(bw * 0.54, bh * 0.50, bw * 0.24, bh * 0.49, 20, fill=(0.20, 0.25, 0.32))
        from PIL import Image

        small = np.asarray(Image.fromarray(big.arr()).resize((nw, nh), Image.BOX))
        s = 490 / nh
        for a in range(nh):
            for b in range(nw):
                c.c.rectangle(x + 150 - nw * s / 2 + b * s, 90 + a * s, s + 0.6, s + 0.6)
                c.col(tuple(small[a, b] / 255))
                c.c.fill()
        c.text(x + 150, 60, f'{d} m', 48, INK, True, 'c')
        c.text(x + 150, 650, f'{round(1.7 / d * f)} pixels tall', 38, INK if d < 100 else ACT, True, 'c')
    save(c, 'C9_topic3_pixels.png')


def position():
    frames, H = [], 780
    rng = random.Random(3)
    e1 = e2 = 0.0
    a1 = a2 = 0.0
    for i in range(160):
        t = i / 20
        c = Cv(W, H)
        w1, w2 = 2 * math.pi * i / 160, 2 * math.pi * 2 * i / 160
        errs = [(3.1 * math.sin(w1 + 0.7) + 0.9 * math.sin(3 * w1), 'Satellites alone: some metres', ACT, 3.5), (0.07 * math.sin(w2) + 0.03 * math.sin(5 * w1), 'Compared with the map: about 10 cm', SENSE, 0.10)]
        for k, (e, title, col, r) in enumerate(errs):
            y = k * 395
            panel(c, 0, y, W, 380, title, '', col, LT, 42)
            clip(c, 0, y + 74, W, 306, 18)
            c.rrect(0, y + 74, W, 306, 0.1, fill=GRASS)
            x = t * 6
            q = View(c, 420, y + 280, 23, x, 0)
            q.road(x - 30, x + 50, 3, 3.5, 0, 1.0)
            for xx in range(-36, 110, 12):
                q.box(xx, -3.6, xx + 0.5, -3.1, INK)
                q.box(xx + 5, 10.0, xx + 5.5, 10.5, INK)
            q.car(x, 3.5, taxi=True)
            px, py = q.p(x, 3.5 + e)
            c.circ(px, py, max(9, 1.0 * r * 23 * (0.9 if k == 0 else 1)), fill=col, a=0.22 if k == 0 else 0.9)
            c.circ(px, py, 9, fill=col)
            unclip(c)
            lane = 1 + min(2, max(0, int((3.5 + e + 1.75) // 3.5)))
            c.text(W - 24, y + 48, f'I am in lane {lane}', 40, GRN if lane == 2 else RED, True, 'r')
        frames.append(c.arr())
    gif(frames, 'C9_topic3_position.gif', 20, colors=80)


def layers():
    H = 860
    c = Cv(W, H)
    names = [('What the car sees now', ACT), ('Rules: speed, priority', THINK), ('Lanes and where they lead', SENSE), ('Exact shape of the ground', GRY)]
    k = c.c
    for i, (word, col) in enumerate(names):
        y = 120 + i * 200
        P = lambda x, z: (352 + x * 370 + z * 160, y - z * 105 + 60)
        quad = [P(-0.62, -0.7), P(0.62, -0.7), P(0.62, 0.7), P(-0.62, 0.7)]
        c.line(quad, col, 5, 1, None, True, (0.97, 0.975, 0.98))
        road = [P(-0.62, -0.3), P(0.62, -0.3), P(0.62, 0.3), P(-0.62, 0.3)]
        if i == 3:
            for z in (-0.5, -0.25, 0, 0.25, 0.5):
                c.line([P(x / 10, z + 0.05 * math.sin(x)) for x in range(-6, 7)], GRY, 2.5, 0.8)
            for x in range(-6, 7, 2):
                c.line([P(x / 10, z / 10) for z in range(-7, 8)], GRY, 2.5, 0.5)
        if i in (2,):
            for z, s in ((-0.17, 1), (0.17, -1)):
                a, b = P(-0.5 * s, z), P(0.5 * s, z)
                c.arrow(*a, *b, SENSE, 9, 28)
            c.line([P(-0.62, 0), P(0.62, 0)], GRY, 3, 1, [12, 12])
        if i == 1:
            c.line([P(-0.62, -0.32), P(0.62, -0.32)], THINK, 4)
            c.line([P(-0.62, 0.32), P(0.62, 0.32)], THINK, 4)
            for x, s in ((-0.3, '50'), (0.32, '30')):
                px, py = P(x, 0)
                c.circ(px, py, 34, fill=WHITE, stroke=RED, w=8)
                c.text(px, py + 13, s, 36, INK, True, 'c')
        if i == 0:
            v = View(c, *P(-0.3, -0.15), 24)
            v.car(0, 0, taxi=True)
            for x in range(5):
                px, py = P(0.12 + x * 0.09, -0.28 + x * 0.09)
                c.line([(px - 13, py), (px, py - 34), (px + 13, py)], ACT, 3, 1, None, True, ACT)
            View(c, *P(0.1, 0.45), 40).person(0, 0)
        c.text(730, y + 60, word, 40, col, True)
    save(c, 'C9_topic3_layers.png')


def indicator():
    H = 840
    frames = []
    steps = [(0.0, 0.2, 'Before: 1 in 5 turns here'), (2.0, 0.818, 'It signals'), (4.3, 0.984, 'It signals and slows down')]
    turn, fps = 0.2, 20
    for i in range(int(8.5 * fps)):
        t = i / fps
        c = Cv(W, H, GRASS)
        v = View(c, 520, 470, 18.5)
        v.box(-30, -3.5, 45, 3.5, ROAD)
        v.box(-9.5, -30, -2.5, -3.5, ROAD)
        for x in range(-30, 45, 9):
            if not -11 < x < -1:
                v.box(x, -0.09, x + 3, 0.09, MARK)
        k = max(j for j, q in enumerate(steps) if t >= q[0])
        turn += (steps[k][1] - turn) * 0.16
        turn = steps[k][1] if abs(turn - steps[k][1]) < 0.012 else turn
        x = 24 - 5.2 * min(t, 4.3) + (0 if t < 4.3 else -5.2 * (t - 4.3) + 0.55 * (t - 4.3) ** 2)
        x = max(x, -1.0)
        pt = [(x - 2.5, 1.75), (-1.5, 1.75), (-4.0, 0.7), (-5.7, -1.5), (-6, -5), (-6, -11)]
        v.line(pt, THINK, 4 + 26 * turn, 0.55)
        v.line([(x - 2.5, 1.75), (-29, 1.75)], THINK, 4 + 26 * (1 - turn), 0.55)
        v.car(x, 1.75, math.pi, col=CARS[1], lamp='left' if t >= 2.0 else None, blink=int(t * 3) % 2 == 0, brake=t > 4.3)
        v.car(-24, -1.75, 0, taxi=True)
        c.rrect(20, 20, W - 40, 150, 20, fill=WHITE)
        c.text(50, 76, steps[k][2], 44, INK, True)
        c.text(50, 138, 'Chance that it turns in front of us:', 40, GRY)
        c.text(W - 60, 128, f'{100 * turn:.0f}%', 84, THINK, True, 'r')
        frames.append(c.arr())
    gif(frames, 'C9_topic3_indicator.gif', fps, colors=90)


def wider():
    """places of a car after 1, 2 and 4 s: 400 random futures; braking up to 3 m/s2, pulling away up to 1.5, lane change 1 in 5"""
    H = 640
    rng = random.Random(5)
    cars = []
    for _ in range(400):
        cars.append((rng.gauss(-0.2, 0.9), rng.random() < 0.2, rng.gauss(0, 0.25), rng.uniform(0.2, 2.5)))
    frames = []
    for i in range(120):
        t = min(4.0, max(0, (i - 12) / 20))
        c = Cv(W, H)
        c.text(24, 50, f'Where will it be in {t:.1f} s?', 44, INK, True)
        clip(c, 0, 80, W, 380, 18)
        c.rrect(0, 80, W, 380, 0.1, fill=GRASS)
        v = View(c, 130, 340, 16.5)
        v.road(-10, 80, 2, 3.5, 0, 1.4)
        xs = []
        for a, change, y0, t0 in cars:
            a = max(-3, min(1.5, a))
            tb = min(t, V / -a) if a < 0 else t
            x = V * tb + a * tb * tb / 2
            y = y0 * min(1, t / 2) + (3.5 * smooth((t - t0) / 3) if change else 0)
            xs.append(x)
            px, py = v.p(x, y)
            c.circ(px, py, 6, fill=THINK, a=0.35)
        v.car(0, 0, col=CARS[1])
        unclip(c)
        xs.sort()
        lo, hi = xs[20], xs[379]
        a, b = v.p(lo, 0)[0], v.p(hi, 0)[0]
        if t > 0.2:
            c.line([(a, 500), (b, 500)], THINK, 8)
            for q in (a, b):
                c.line([(q, 482), (q, 518)], THINK, 8)
        c.text(24, 590, f'9 of 10 places lie within {math.ceil(10 * (hi - lo)) / 10:.1f} m' if t > 0.2 else 'Now we know the place exactly.', 42, THINK, True)
        if i in (32, 52, 92):
            print('t', t, 'width', round(hi - lo, 4))
        frames.append(c.arr())
    gif(frames, 'C9_topic3_wider.gif', 20, colors=70, hold_first=0)


ALL = dict(ride=ride, opener1=opener1, bus=bus, still=still, opener2=opener2, roles=roles, takeover=takeover, stop_where=stop_where, opener3=opener3, pixels=pixels,
           position=position, layers=layers, indicator=indicator, wider=wider)
if __name__ == '__main__':
    for n in sys.argv[1:] or ALL:
        ALL[n]()
