"""Two small driving examples for C6.4 (own simulation, simplified: no tyres, no delay, no measuring errors of the other car).

samples()  : a parked van on the own side, a car comes from the front. 30 possible drives, five times a second, the cheapest one is used
futures()  : a person at the kerb. Which of three futures fits the measured speeds?
"""
import math

import numpy as np

LANE, VAN, DT, HORIZON, N = 3.5, 38.0, 0.2, 5.0, 25
TS = np.linspace(0, HORIZON, N + 1)


def drives(x, y, v):
    """30 ideas: six accelerations times five positions across the road."""
    stop = -max(0.6, v * v / 2 / max(0.4, 23.0 - x)) if x < 23.0 else -3.0
    for a in (-6.0, max(-6.0, stop), -1.2, 0, 1.2, 2.2):
        for side in (0, 0.9, 1.8, 2.7, 3.5):
            vv = np.clip(v + a * TS, 0, 9.0)
            xs = x + np.concatenate([[0], np.cumsum((vv[1:] + vv[:-1]) / 2 * HORIZON / N)])
            ys = y + (side - y) * (1 - np.exp(-(xs - x) / (3.6 + 0.45 * v)))
            yield a, side, xs, ys, vv


def price(drive, other, w_slow=0.8, w_hard=0.04, w_lane=0.45, v_other=-8.0):
    a, _, xs, ys, vv = drive
    others = other + v_other * TS
    # too close: nearer than about 0.3 m beside the van, 0.8 m beside or 1.5 m in front of the other car, looked at every 0.2 s
    hit = np.any((abs(xs - VAN) < 6.6) & (ys < 2.35)) | np.any((abs(xs - others) < 6.0) & (ys > 0.9))
    return (1000 if hit else 0) + w_slow * (9 - vv.mean()) + w_hard * a * a + w_lane * np.mean(abs(ys))


def samples(horizon_time=13, **weights):
    x, y, v, other, log, k = 0.0, 0.0, 8.0, 74.0, [], 0
    while k * DT < horizon_time and x <= 66:
        ideas = list(drives(x, y, v))
        cost = [price(d, other, **weights) for d in ideas]
        best = int(np.argmin(cost))
        log.append((k * DT, x, y, v, other, ideas, cost, best))
        _, _, xs, ys, vv = ideas[best]
        x, y, v = np.interp(DT, TS, xs), np.interp(DT, TS, ys), np.interp(DT, TS, vv)
        other -= 8.0 * DT
        k += 1
    return log


def past(log):
    """The first moment at which the car is behind the van (in seconds), or None."""
    return next((round(float(l[0]), 1) for l in log if l[1] > VAN + 6.6), None)


def summary(log):
    gap = min(math.hypot(max(0, abs(l[1] - l[4]) - 4.5), max(0, abs(l[2] - LANE) - 1.8)) for l in log)
    brake = min((log[i + 1][3] - log[i][3]) / DT for i in range(len(log) - 1))
    return dict(seconds=round(log[-1][0], 1), slowest_kmh=round(3.6 * min(l[3] for l in log), 1), gap_m=round(gap, 2), hardest_brake=round(-brake, 2),
                ideas=len(log[0][5]), blocked=[sum(c > 900 for c in l[6]) for l in log], collision=any(min(l[6]) > 900 for l in log))


FUTURES = [("waits at the kerb", 0.0), ("walks across", 1.4), ("runs across", 3.0)]


def futures(seconds=8.4, dt=0.1, seed=5):
    """The person walks to the kerb and waits there. Returns (time, x of the car, speed, y of the person, probabilities)."""
    first = np.array([0.4, 0.4, 0.2])
    rng, b, x, v, py, log = np.random.default_rng(seed), first.copy(), 0.0, 10.0, -6.3, []
    for k in range(int(seconds / dt) + 1):
        t = k * dt
        vp = 1.3 if t < 2.7 else 0.0
        seen = vp + rng.normal() * 0.5
        b = b * np.array([math.exp(-0.5 * ((seen - s) / 1.5) ** 2) for _, s in FUTURES])
        b = b / b.sum() * 0.985 + 0.015 * first                         # people can change their mind
        risky, d = b[1] + b[2] > 0.25, 46.0 - x                         # 6 m before the place where the person would cross
        limit = math.sqrt(2 * 3.0 * d) if risky and d > 0 else 99
        want = min(10.0, limit, 5.0 if risky and d < 38 else 10.0)
        v = max(0, v + np.clip((want - v) / 0.3, -3.0, 1.5) * dt)
        log.append((t, x, v, py, b.copy()))
        x += v * dt
        py += vp * dt
    return log


if __name__ == "__main__":
    for name, w in {"as delivered": {}, "in a hurry": dict(w_slow=8.0), "very gentle": dict(w_hard=0.4), "never leave the lane": dict(w_lane=4.5)}.items():
        s = summary(samples(**w))
        print(name, {k: v for k, v in s.items() if k != "blocked"}, "most blocked", max(s["blocked"]))
    f = futures()
    print("slowest", 3.6 * min(l[2] for l in f), [(round(l[0], 1), np.round(l[4], 2).tolist(), round(3.6 * l[2])) for l in f[::7]])
