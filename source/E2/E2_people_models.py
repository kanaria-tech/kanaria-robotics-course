"""Small models of people who meet the library cart (E2.2, E2.G4). Invented rules, no measured people.

one_meeting(kind): a person walks through a corridor and meets the cart. The person looks at the cart 5 times per second,
expects it to go on as it did during the last 0.4 s, and walks sideways if the two would pass too close.
kind: 'straight' (the cart keeps its line), 'early' (it moves aside 6 m before the meeting), 'unsure' (it changes its mind 3 times)."""

import math

R = 0.28 + 0.25  # radius of the cart + radius of the person, metres
WANT = 0.95  # the person wants this distance between the two middles when passing (42 cm of air)


def clip(v, a, b):
    return max(a, min(b, v))


def cart_line(kind, d, t):
    """wanted sideways position of the cart when the person is d metres ahead"""
    if kind == 'straight':
        return 0.0
    if kind == 'early':
        return -0.55 if d < 6.0 else 0.0
    if kind == 'unsure':  # changes its mind: right, left, right
        return 0.0 if d > 4.6 else -0.45 if d > 3.6 else 0.45 if d > 2.4 else -0.45 if d > 1.5 else 0.0
    raise ValueError(kind)


def one_meeting(kind, dt=0.02, vc=0.8, vp=1.2, start=9.0, half=1.25):
    xc = yc = 0.0
    xp, yp, speed, aim = start, 0.0, vp, 0.0
    log, hist = [], []
    turns, last = 0, 0
    t = stood = 0.0
    while xp > xc - 2.0:
        d = xp - xc
        yc += clip(3 * (cart_line(kind, d, t) - yc), -0.6, 0.6) * dt
        go = 0.0 if 0 < d < 1.35 and abs(yp - yc) < 0.72 else vc  # the cart stops in front of the person
        xc += go * dt
        stood += dt if go == 0.0 else 0.0
        hist.append(yc)
        if int(t / 0.2 + 1e-9) != int((t - dt) / 0.2 + 1e-9):  # the person looks
            old = hist[max(0, len(hist) - 21)]
            slope = (yc - old) / 0.4
            closing = go + speed + 0.05
            if 0.0 < d < 3.6:
                left = d / closing  # seconds until they meet
                there = yc + clip(slope, -0.6, 0.6) * min(left, 1.0)  # expected line of the cart
                off = yp - there
                if abs(off) < WANT:
                    side = 1 if off > 0.05 else -1 if off < -0.05 else 1
                    new = clip(there + side * WANT, -half + 0.25, half - 0.25)
                    if abs(new - there) < 0.6:  # no room on this side: try the other one
                        new = clip(there - side * WANT, -half + 0.25, half - 0.25)
                    if last and (new > yp) != (last > 0) and abs(new - yp) > 0.15:
                        turns += 1
                    if abs(new - yp) > 0.05:
                        last = 1 if new > yp else -1
                    aim = new
                tight = max(0.0, 1 - abs(yp - yc) / 0.8) * max(0.0, 1 - d / 2.4)
                speed = vp * (1 - clip(tight * 2.2, 0, 1))
            else:
                speed = vp
                aim = aim if d > 0 else 0.0
        yp += clip(3 * (aim - yp), -0.7, 0.7) * dt
        xp -= speed * dt
        log.append((t, xc, yc, xp, yp, speed))
        t += dt
    side = max(abs(q[4]) for q in log)
    gap = min(math.hypot(q[3] - q[1], q[4] - q[2]) for q in log) - R
    # time that the person loses against walking straight on at the usual speed
    lost = len(log) * dt - (start - log[-1][3]) / vp
    way = sum(abs(b[4] - a[4]) for a, b in zip(log, log[1:]))
    return dict(log=log, side=side, gap=gap, lost=lost, way=way, turns=turns, stood=stood, slowest=min(q[5] for q in log))


if __name__ == '__main__':
    for k in ('straight', 'early', 'unsure'):
        r = one_meeting(k)
        print(k, {q: round(v, 3) for q, v in r.items() if q != 'log'})
