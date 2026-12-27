"""Finds a leg that walks: tries random lengths for its four bars, keeps the best ones and improves them with small changes.
Needs only Python 3 and numpy. Takes a few seconds.   python3 leg_search.py
The foot should be low (on the ground) as long as possible and move evenly there."""
import math
import numpy as np

SETS = 60000          # random sets of bars
CHANGES = 20000       # small random changes of the best ones
KEEP = 40
rng = np.random.default_rng(1)
turn = np.linspace(0, 2 * np.pi, 120, endpoint=False)       # one turn of the crank


def foot(crank, side, rocker, distance, angle, along, across, flip):
    """Positions of the pins and the foot during one turn. y points down. None: the bars cannot be put together."""
    a = np.stack([crank * np.cos(turn), crank * np.sin(turn)], 1)
    b = distance * np.array([math.cos(angle), math.sin(angle)])
    v = b - a
    d = np.hypot(*v.T)
    x = (side ** 2 - rocker ** 2 + d ** 2) / (2 * d)
    h2 = side ** 2 - x ** 2
    if h2.min() < 0.02:
        return None
    u = v / d[:, None]
    n = np.stack([-u[:, 1], u[:, 0]], 1)
    c = a + u * x[:, None] + flip * np.sqrt(h2)[:, None] * n
    w = (c - a) / side
    m = np.stack([-w[:, 1], w[:, 0]], 1)
    return a + w * along + m * across, a, b, c


def score(bars):
    """Larger is better. Negative: this leg cannot walk."""
    r = foot(*bars)
    if r is None:
        return -9
    path, a, b, c = r
    x, y = path.T
    step, lift, ground = np.ptp(x), np.ptp(y), y.max()
    highest = max(a[:, 1].max(), b[1], c[:, 1].max())        # the lowest point that a pin reaches (y points down)
    if step < 1.6 or not 0.2 * step < lift < step or ground < 2.6 or highest > ground - 1:
        return -9
    low = y > ground - 0.035 * step
    if np.sum(low != np.roll(low, 1)) != 2:                  # one single contact per turn
        return -9
    speed = np.gradient(x)[low]
    if (np.sign(speed) != np.sign(speed.mean())).mean() > 0.12:
        return -5
    return min(low.mean(), 0.54) * 1.6 - 0.35 * np.std(speed) / abs(speed.mean()) - 0.02 * max(0, sum(map(abs, bars[1:4])) - 9)


def step_and_lift(bars):
    """Length and height of the step, measured in cranks."""
    path = foot(*bars)[0]
    return f"step {np.ptp(path[:, 0]):.2f}, lift {np.ptp(path[:, 1]):.2f} (the crank is 1 long)"


found, walk = [], 0
for _ in range(SETS):
    bars = [1.0, rng.uniform(1.5, 4), rng.uniform(1.5, 4), rng.uniform(1.5, 4), rng.uniform(-np.pi, np.pi),
            rng.uniform(-4, 5), rng.uniform(-5, 5), rng.choice([-1, 1])]
    s = score(bars)
    walk += s > -5
    if s > 0:
        found.append((s, bars))
if not found:
    raise SystemExit("No leg has a score above 0. Try more SETS, or make score() less strict.")
found.sort(key=lambda q: -q[0])
print(walk, "of", SETS, "legs can walk,", len(found), "of them have a score above 0. Best score", round(found[0][0], 3))
print("  " + step_and_lift(found[0][1]))
found = found[:KEEP]
for i in range(CHANGES):
    k = rng.integers(len(found))
    old, bars = found[k]
    new = list(bars)
    for j in range(1, 7):
        new[j] += rng.normal() * (0.12 * 0.9998 ** i + 0.003)
    s = score(new)
    if s > old:
        found[k] = (s, new)
found.sort(key=lambda q: -q[0])
names = ("crank", "side", "rocker", "distance", "angle", "along", "across", "flip")
print("After the changes: best score", round(found[0][0], 3))
print("  " + step_and_lift(found[0][1]))
for n, v in zip(names, found[0][1]):
    print(f"  {n:9s}{v:7.3f}")
path = foot(*found[0][1])[0]
print("share of the time on the ground:", round(float((path[:, 1] > path[:, 1].max() - 0.035 * np.ptp(path[:, 0])).mean()), 2))
