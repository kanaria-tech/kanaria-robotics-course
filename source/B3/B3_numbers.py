"""Calculates the numbers of lecture B3 that do not come from Webots, and writes B3_numbers.json.     .venv/bin/python B3/B3_numbers.py [group ...]"""
import json
import sys
from math import asin, atan, atan2, cos, degrees, erf, exp, hypot, pi, radians, sin, sqrt, tan
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from B3_model import PIN, capture, push, search, spiral, three_feet  # noqa: E402

FILE = HERE / "B3_numbers.json"
OUT = json.loads(FILE.read_text()) if FILE.exists() else {}
G = 9.81


def keep(name, value, text=""):
    OUT[name] = json.loads(json.dumps(value, default=float))
    value = OUT[name]
    s = str(value)
    print(f"{name:28s} {s if len(s) < 150 else s[:150] + ' ...'}   {text}", flush=True)


def topic1():
    print("\nB3.1  touch")
    for mu in (0.2, 0.3, 0.5):
        keep(f"cone {mu}", round(degrees(atan(mu)), 1), "degrees, half angle of the friction cone")
    mu = 0.31
    for P in (3, 10, 50):
        for k in (500, 5000, 20000):
            keep(f"lag {P} N {k}", round(1000 * mu * P / k, 2), "mm that a hand with this stiffness stays behind while the pin slides")
    # a soft hand drags a pin: distance of the goal, place of the pin (stick, then slide); used for a picture
    # first touch: distance that a hand of 5 kg needs to stop when it feels 5 N, for three stiffnesses of the contact
    for v in (0.02, 0.1, 0.5):
        keep(f"touch {v}", round(v * sqrt(50000 * 5), 1), "N at first touch, 5 kg, 50,000 N/m (B2.3)")
    w = sqrt(50000 / 5)
    keep("touch peak", [round(1000 * pi / 2 / w, 1), round(1000 * 0.5 / w, 1)], "ms until the largest force, mm of the contact at 0.5 m/s (mass on a spring)")
    # contact as a measurement: a table height felt with 20 mm/s, 2 ms steps, threshold 3 N at 20,000 N/m
    keep("height error", round(1000 * (3 / 20000 + 0.02 * 0.02), 2), "mm: spring of a light arm at 3 N, plus the way in 20 ms at 20 mm/s")


def topic2():
    print("\nB3.2  pushing")
    size = np.array([120.0, 80.0])                      # mm: the block, seen from above. It is pushed from below in the picture (+y)
    rng = np.random.default_rng(1)
    out = {}
    for x in (0, 5, 10, 20, 30, 40, 55):
        turns = []
        slides = 0
        for _ in range(1000):
            q, w = three_feet(rng, size)
            _, t, how = push(q, w, np.array([x, -40.0]), [0, 1], [0, 1.0], 0.3)
            turns.append(degrees(t))                     # degrees per mm of push (at the start)
            slides += how == "slides"
        turns = np.array(turns)
        out[x] = [float(turns.min()), float(np.median(turns)), float(turns.max()), float((turns > 1e-6).mean()), slides / 1000]
        print(f"   pushed {x:2d} mm beside the middle: turn after 1 mm of push: {turns.min():.2f} to {turns.max():.2f} degrees, median {np.median(turns):.2f};"
              f" to the left in {100 * (turns > 1e-6).mean():.1f}%, finger slides in {slides / 10:.1f}%")
    keep("push turn rate", out, "x of the finger: least, median, most degrees per mm, share that turns left, share that slides")
    # a whole push of 60 mm, 20 mm beside the middle, with 300 random pressures
    ends, paths = [], []
    for i in range(300):
        q, w = three_feet(rng, size)
        ends.append(whole_push(q, w, 20.0, 60))
    a = np.array(ends)
    keep("push 60 mm angle", [round(float(v), 1) for v in np.percentile(a, [0, 5, 50, 95, 100])], "degrees after 60 mm: least, 5%, median, 95%, most")
    keep("push 60 mm all", [round(float(v), 2) for v in a])
    # the rule: three votes. Test it with random pushes: does the rule always tell the direction?
    good = n = quiet = split = slid = 0
    for _ in range(4000):
        q, w = three_feet(rng, size)
        x, tilt, mu = rng.uniform(-55, 55), radians(rng.uniform(-50, 50)), rng.uniform(0.1, 0.6)
        at = np.array([x, -40.0])
        v = np.array([sin(tilt), cos(tilt)])
        _, t, how = push(q, w, at, [0, 1], v, mu)
        votes = [np.sign(-(at[0] * d[1] - at[1] * d[0])) * -1 for d in (v, np.array([sin(atan(mu)), cos(atan(mu))]), np.array([-sin(atan(mu)), cos(atan(mu))]))]
        rule = np.sign(sum(votes))
        if abs(t) < 1e-7:
            quiet += 1
            continue
        n += 1
        good += rule == np.sign(t)
        split += votes[1] != votes[2]
        slid += votes[1] != votes[2] and how == "slides"
    keep("rule of the votes", [int(good), int(n), int(quiet)], "right, tested, no turning at all")
    keep("split votes", [int(split), int(slid)], "the two edges of the cone vote differently; in so many of these cases the finger slides")


def whole_push(q0, w, x, way, step=1.0, mu=0.3):
    """The finger moves straight (+y). q0: feet in the frame of the block. Returns the angle of the block at the end (degrees)."""
    p, a, at = np.zeros(2), 0.0, np.array([x, -40.0])     # place and angle of the block, contact in the frame of the block
    size = np.array([60.0, 40.0])
    for _ in range(int(way / step)):
        R = np.array([[cos(a), -sin(a)], [sin(a), cos(a)]])
        u, t, how = push(q0 @ R.T, w, R @ at, R @ [0, 1], [0, 1.0], mu)
        contact = p + R @ at
        # the pushed point of the block moves with u, the finger with (0, 1): the contact wanders along the side
        a2 = a + t * step
        R2 = np.array([[cos(a2), -sin(a2)], [sin(a2), cos(a2)]])
        p = contact + np.array(u) * step - R2 @ at
        a = a2
        finger = contact + np.array([0, 1.0]) * step
        at = R2.T @ (finger - p)
        at[1] = -40.0
        if abs(at[0]) > size[0]:
            break
    return degrees(a)


def topic3():
    print("\nB3.3  slip")
    for part in (0.25, 0.5, 0.75, 0.9, 0.99):
        r = (1 - part) ** (1 / 3)
        keep(f"stick zone {part}", [round(r, 3), round(100 * r * r)], "radius of the zone that still sticks / radius of the contact; its area in %")
    keep("fall in 74 ms", round(1000 * 0.5 * G * 0.074 ** 2, 1), "mm that a thing falls freely in 74 ms")
    keep("fall in 20 ms", round(1000 * 0.5 * G * 0.020 ** 2, 1), "mm in 20 ms")
    keep("grip 40 N", [2 * 0.5 * 40, 2 * 0.3 * 40], "N along the pads with 40 N and friction 0.5 or 0.3")
    F = 15.0                                              # N: a side force at the tip as it occurs in a run of the exercise
    keep("pin torque", [round(F * 0.050, 2), round(F * 0.010, 2)], "Nm: 15 N at the tip, 50 mm and 10 mm below the fingers")
    keep("twist left", round(0.1275 * sqrt(1 - (12 / 15) ** 2), 3), "Nm that two pads (15 N of grip, friction 0.5, 15 N along the pads at most) still hold while they carry 12 N (D1.G13)")
    # false alarms: a quiet signal with random noise, looked at 100 times per second
    for s in (3, 4, 5):
        p = 0.5 * (1 - erf(s / sqrt(2)))
        keep(f"false alarm {s} sigma", [p, round(1 / (100 * p), 1)], "chance for one look, seconds between two false alarms at 100 looks per second")
    p = 0.5 * (1 - erf(3 / sqrt(2)))
    keep("false alarm 3 of 3", round(1 / (100 * p ** 3) / 86400, 1), "days between two false alarms if three looks in a row must be above 3 sigma")
    for size in (3, 5, 6, 8):
        miss = 1 - 0.5 * (1 + erf((size - 3) / sqrt(2)))
        keep(f"slip of {size} sigma", [round(100 * (1 - miss) ** 3, 1), round(100 * (0.5 * (1 + erf((size - 5) / sqrt(2)))), 1)], "% found by three looks above 3 sigma; by one look above 5 sigma")


def two_contacts(tilt, r=10.0, R=10.3, edge=1.0):
    """Depth of the middle of the tip when the rounded edge touches one wall and the side touches the opposite rim."""
    a = radians(tilt)
    x = -R + edge + (r - edge) * cos(a) - edge * sin(a)
    return ((R - x) * cos(a) - r) / sin(a)


def topic4():
    print("\nB3.4  jamming")
    for t in (1, 2, 3, 4, 5, 6):
        keep(f"two contacts at {t} deg", [round(two_contacts(t), 1), round(two_contacts(t, edge=0), 1), round(0.6 / tan(radians(t)), 1)],
             "mm deep when a crooked pin touches both walls: edge rounded with 1 mm, sharp edge, short formula play / tan(tilt)")
    keep("largest tilt 30 mm", round(degrees(atan(0.6 / 30)), 2), "degrees that a pin can have at the bottom (0.6 mm play, 30 mm deep)")
    for play in (0.1, 0.6, 1.0):
        keep(f"tilt for play {play}", round(degrees(play / 30), 2))
    for mu in (0.2, 0.3, 0.5):
        keep(f"drawer {mu}", round(2 * mu * 200), "mm: a drawer pulled 200 mm beside the middle sticks if less than this is still in the guide")
    keep("wedging angle", [round(degrees((0.6 / 20.6) / mu), 1) for mu in (0.1, 0.24, 0.31, 0.5)], "degrees: above this a pin can wedge (play / D / friction)")
    F, h, K, Kr = 10, 0.1, 5000, 2.0
    keep("soft at the hand", [round(1000 * F / K, 1), round(degrees(F * h / Kr), 1), round(1000 * (F / K + F * h * h / Kr), 1)], "10 N at the tip: mm of the hand, degrees of the pin, mm of the tip")
    keep("soft at the tip", [round(1000 * F / K, 1), 0], "10 N at the tip")
    keep("stiffness of the tip", round(1 / (1 / K + h * h / Kr)), "N/m that the tip feels if the compliance centre is 100 mm above it")


def topic5():
    print("\nB3.5  search")
    c = capture()
    keep("capture", round(c, 2), "mm: a resting pin slides in from here")
    for s in (0.3, 0.5, 1, 2, 3, 4):
        keep(f"chance {s}", round(100 * (1 - exp(-1.0 ** 2 / (2 * s * s))), 1), "% for a camera with this typical error in each direction")
        keep(f"chance 5 mm {s}", round(100 * (1 - exp(-5.0 ** 2 / (2 * s * s))), 1), "% that the hole is less than 5 mm away")
    for d in (0.5, 1.0, 1.5, 2.0, 3.0):
        L = pi * 25 / d
        keep(f"spiral {d}", [round(L, 1), round(L / 20, 1)], "mm long, seconds at 20 mm/s, for 5 mm around the start")
    # how deep does the pin fall while it passes over the middle of the hole?
    for v in (10, 20, 40, 60, 80, 120):
        t = 2 * c / v
        tau = 4.6 / 100
        z = 1000 * (10 / 100) * (t - tau * (1 - exp(-t / tau)))
        keep(f"over the hole {v}", [round(1000 * t), round(z, 2)], "ms over the middle 2 mm; mm that it sinks with 10 N (4.6 kg, brake 100 Ns/m)")
    # the independent model against Webots
    for name, k in (("none", dict(pattern="none")), ("spiral", {}), ("line 0.5", dict(line=0.5)), ("line 3", dict(line=3.0)), ("speed 60", dict(speed=60)),
                    ("press 3", dict(press=3)), ("press 50", dict(press=50)), ("stiffness 500", dict(stiffness=500)), ("stiffness 20000", dict(stiffness=20000)),
                    ("camera 4", dict(camera=4.0)), ("camera 4 radius 10", dict(camera=4.0, radius=10.0))):
        found, when, _ = search(tries=2000, seed=7, **k)
        keep("model " + name, [round(20 * float(found.mean()), 1), round(float(np.nanmean(when)), 2)], "of 20 pins in; seconds of search")
    # what is the best radius? expected time until success if every look is new: (fixed time + search time) / chance
    best = {}
    for s in (1.0, 2.0, 4.0):
        row = []
        for R in np.arange(0.5, 16.01, 0.25):
            found = 1 - exp(-R * R / (2 * s * s))
            # mean time of a search that ends at the hole, or at R
            r = np.linspace(0, R, 400)
            f = r / (s * s) * np.exp(-r * r / (2 * s * s))
            mean = np.trapezoid(f * pi * r * r / 1.5 / 20, r) + (1 - found) * pi * R * R / 1.5 / 20
            row.append([float(R), float(found), float((1.3 + mean) / found)])
        k = min(row, key=lambda z: z[2])
        best[s] = row
        keep(f"best radius {s}", [k[0], round(k[1], 2), round(k[2], 2)], "mm; chance per look; seconds until the hole is found, on average (1.3 s for each look)")
    keep("radius curves", best)


def brake():
    print("\nThe brake (damping) of the simulated hand also holds it back: how large is the lag, and does it explain the lost holes?")
    for name, k in (("20 mm/s", {}), ("60 mm/s", dict(speed=60)), ("500 N/m", dict(stiffness=500)), ("1000 N/m", dict(stiffness=1000)), ("50 N", dict(press=50))):
        row = []
        for follow in (0.0, 1.0):
            path = search(away=60, tries=1, record=True, follow=follow, **k)[3]      # a block without a hole
            lag = np.hypot(*(path[:, 3:5] - path[:, :2]).T)[len(path) // 2:].mean()
            far = np.hypot(*(path[:, :2] - 60).T).max()
            pins = 20 * float(search(tries=2000, seed=7, follow=follow, **k)[0].mean())
            row += [round(float(lag), 2), round(float(far), 2), round(pins, 1)]
        keep("lag with brake " + name, row, "mm behind, largest radius, pins of 20: brake as in the exercise; then without the lag of the brake")


def topic6():
    print("\nB3.6  try again")
    for p in (0.5, 0.8, 0.9):
        keep(f"tries {p}", [round(100 * (1 - (1 - p) ** n), 1) for n in (1, 2, 3, 4)], "% after 1 to 4 tries if every try is new")
    # 5% of the jobs are impossible (no hole): 80% chance on the others
    keep("with 5% impossible", [round(100 * 0.95 * (1 - 0.2 ** n), 1) for n in (1, 2, 3, 4)], "% after 1 to 4 tries that succeed with 80% each")
    # belief that the job is possible after n failures
    keep("belief possible", [round(100 * 0.95 * 0.2 ** n / (0.95 * 0.2 ** n + 0.05), 1) for n in (0, 1, 2, 3, 4)], "% after 0 to 4 failures (a try finds 80%)")
    keep("grip steps 1.2", [round(1.2 ** n, 2) for n in range(6)], "force after n tries if each is 1.2 times the last")


def deep():
    print("\nGo deeper")
    from B3_model import turn_of, friction
    rng = np.random.default_rng(3)
    size = np.array([120.0, 80.0])

    # G1: a block with two corners on the floor. Which combinations of contact states can a rigid movement give?
    seen = set()
    for vy, w, vx in [(a, b, c) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, -0.5, 0, 0.5, 1)]:
        modes, ok = [], True
        for x in (-1, 1):                                   # corners at (-1, 0) and (1, 0), turning about the middle of the block (0, 0.5)
            n, t = vy + w * x, vx + w * 0.5
            if n < -1e-9:
                ok = False
            modes.append("separates" if n > 1e-9 else "sticks" if abs(t) < 1e-9 else "slides left" if t < 0 else "slides right")
        if ok:
            seen.add(tuple(modes))
    keep("G1 combinations", [4 ** 2, len(seen)], f"possible words, possible movements: {sorted(seen)}")
    keep("G1 four contacts", 4 ** 4)

    # G3: stick and slip, 1 kg, spring 60 N/m, pulled with 20 mm/s, friction 0.40 and 0.25
    m, K, v, d = 1.0, 60.0, 0.02, 0.15
    A, w = d * m * G / K, sqrt(K / m)
    T = 2 * (pi - atan(A * w / v)) / w                    # exact time of the slip without damping, between half a swing and a whole one
    keep("G3 jump", [round(2000 * A, 1), round(T, 3), round(1000 * v * T, 1), round(1000 * (2 * A + v * T), 1)], "mm of the spring, s of slip, mm of the pulling end, mm together")
    keep("G3 period", round(2 * A / v + T, 2), "s: loading time plus slip")
    # the hand of the exercise: 5 kg, 5,000 N/m, 10 N, difference of friction 0.05, 20 mm/s, with its damping. Does it stop again?
    m, K, b = 5.0, 5000.0, 1.6 * sqrt(5000 * 5.0)
    goal, x, u, speeds = 0.33 * 10 / K, 0.0, 0.0, []
    for _ in range(100000):
        u = max(0.0, u + (K * (goal - x) - b * u - 0.28 * 10) / m * 1e-5)
        x, goal = x + u * 1e-5, goal + 0.02 * 1e-5
        speeds.append(1000 * u)
    keep("G3 exercise", [round(min(speeds[5000:]), 1), round(max(speeds), 1)], "mm/s: least speed after 0.05 s and largest one; it never stops again")

    # G4: the tip on a circle, goal on a circle of radius r: does the tip run on sqrt(r^2 - l^2)?
    for K in (1000, 5000):
        l = 1000 * 0.31 * 10 / K
        r, dt, v = 5.0, 1e-3, 20.0
        p = np.array([r, 0.0])
        for k in range(6000):
            a = v * k * dt / r
            g = r * np.array([cos(a), sin(a)])
            e = g - p
            n = hypot(*e)
            if n > l:
                p = p + e / n * (n - l)                     # the pin follows as soon as the spring is stretched by l
        keep(f"G4 radius {K}", [round(hypot(*p), 2), round(sqrt(r * r - l * l), 2)], f"mm, tip of the pin and formula, for a goal on 5 mm, lag {l:.2f} mm")

    # G4: which holes does the spiral find, seen from their distance to the start (second program, the brake as in the exercise)?
    for K in (500, 1000, 5000):
        found, _, seen = search(tries=4000, seed=7, stiffness=K)
        far = np.hypot(*seen.T)
        keep(f"G4 found by distance {K}", [round(100 * float(found[(far >= a) & (far < a + 1)].mean())) for a in range(5)], "% of the holes 0-1, 1-2, 2-3, 3-4, 4-5 mm from the start")
        if K == 5000:
            keep("beyond the radius", [int(found[far > 5].sum()), int((far > 5).sum())], "found, all: holes farther than 5 mm from the start")

    # G6: limit curves force against moment for three pressures, and the ellipse. Force along x, block 120 x 80 mm
    grid = np.array([[x, y] for x in np.linspace(-57.5, 57.5, 24) for y in np.linspace(-37.5, 37.5, 16)])
    cases = {"uniform": (grid, np.full(len(grid), 1 / len(grid))), "corners": (np.array([[s * 57, t * 37] for s in (-1, 1) for t in (-1, 1)], float), np.full(4, 0.25)),
             "middle": (np.array([[s * 8, t * 6] for s in (-1, 1) for t in (-1, 1)], float), np.full(4, 0.25))}
    curves = {}
    for name, (q, w) in cases.items():
        pts = []
        for a in np.linspace(0, pi / 2, 61):                 # movement: speed cos(a) along x, turning sin(a) (scaled with 40 mm)
            u = np.array([cos(a), 0.0]) + np.stack([-sin(a) / 40 * q[:, 1], sin(a) / 40 * q[:, 0]], 1)
            s = np.maximum(np.linalg.norm(u, axis=1), 1e-9)
            f = (w / s)[:, None] * u
            pts.append([float(f[:, 0].sum()), float((q[:, 0] * f[:, 1] - q[:, 1] * f[:, 0]).sum())])
        curves[name] = pts
        c = pts[-1][1]
        off = max(abs(hypot(p[0], p[1] / c) - 1) for p in pts)
        keep(f"G6 radius {name}", [round(c, 1), round(100 * off)], "mm: largest moment / largest force; % largest distance of the curve from the ellipse")
    keep("G6 curves", curves)

    # G7: ellipse model of a push against random pressures: turning per mm of push at x beside the middle, the side is 40 mm in front of the middle
    c = OUT["G6 radius uniform"][0]
    for x in (5, 10):
        ell = degrees(x / (c * c + x * x + 1600))
        t = [degrees(turn_of(*three_feet(rng, size), np.array([x, -40.0]), np.array([0, 1.0]))) for _ in range(500)]
        uni = degrees(turn_of(*cases["uniform"], np.array([x, -40.0]), np.array([0, 1.0])))
        keep(f"G7 turn {x}", [round(ell, 2), round(uni, 2), round(min(t), 2), round(max(t), 2)], "degrees per mm: ellipse, uniform pressure, least and most of 500 random pressures")

    # G9: two fingers 80 mm apart (x = -40 and 40 on the side y = -40), friction 0.3. The hand turns about a point (d, -40). How close may it be?
    al = atan(0.3)
    edges = np.array([[s * sin(al), cos(al)] for s in (-1, 1)])
    W = np.array([[e[0], e[1], x * e[1] + 40 * e[0]] for x in (-40.0, 40.0) for e in edges]).T       # force and moment about the middle
    from scipy.optimize import nnls
    feet = [three_feet(rng, size) for _ in range(400)]
    share, beside = {}, 0
    for d, side in [(d, -40.0) for d in (60, 80, 100, 120, 150, 200, 300, 400, 600)] + [(120, 0.0)]:
        good = 0
        for q, w in feet:
            u = np.stack([-(q[:, 1] - side), q[:, 0] - d], 1) * -1.0                                   # turning so that the fingers move to +y
            s = np.maximum(np.linalg.norm(u, axis=1), 1e-9)
            f = (w / s)[:, None] * u                                                                 # what the fingers have to give
            need = np.array([f[:, 0].sum(), f[:, 1].sum(), (q[:, 0] * f[:, 1] - q[:, 1] * f[:, 0]).sum() / 1.0])
            scale = np.array([1, 1, 1 / 40.0])
            good += nnls(W * scale[:, None], need * scale)[1] < 1e-6
        if side:
            share[d] = good / len(feet)
        else:
            beside = good
    keep("G9 beside the middle", [beside, len(feet)], "the same for a turning point 120 mm beside the centre of mass, not on the line of the fingers")
    keep("G9 stable share", share, "distance of the turning point (mm): share of 400 random pressures for which the block stays at both fingers")

    # G10: how far does a pad move before it slides, as a share of the movement at which it slides: 1 - (1 - q)^(2/3)
    keep("G10 creep", {q: round(1 - (1 - q) ** (2 / 3), 2) for q in (0.25, 0.5, 0.75, 0.9)}, "share of the sideways movement at full slip")

    # G13: does Whitney's diagram agree with a direct test? A push cannot move the pin if the walls can hold it in balance.
    # Below 2 r mu the pin can wedge: then the walls can also hold it against pushes that the diagram calls "moves".
    from scipy.optimize import linprog
    mu, r = 0.31, 10.0

    def held(fx, M, l):
        places = ((-r, l, 1), (r, l, -1), (-r, 0.0, 1), (r, 0.0, -1))                       # x, height above the tip, push of the wall
        for pair in ((1, 2), (0, 3), (0, 2), (1, 3)):                                       # rim and tip, on opposite sides or on the same side
            C = np.array([(s, t, x * t - z * s) for x, z, s in (places[i] for i in pair) for t in (-mu, mu)]).T
            if linprog(np.zeros(4), A_eq=C, b_eq=-np.array([fx, -1.0, M * r]), bounds=[(0, None)] * 4, method="highs").status == 0:
                return True
        return False

    points, out = [(fx, M) for fx in np.linspace(-4, 4, 33) for M in np.linspace(-5, 5, 41)], {}
    for l in (3, 5, 6, 6.3, 8, 10, 15, 25):
        lam = l / (2 * r * mu)
        both = [(abs(fx) < 1 / mu and abs(M + mu * (1 + lam) * fx) < lam, held(fx, M, l)) for fx, M in points]
        out[l] = [sum(moves != holds for moves, holds in both), sum(moves for moves, _ in both), sum(moves and holds for moves, holds in both)]
    keep("G13 test", out, f"depth (mm): of {len(points)} pushes: how many agree; how many should move the pin; how many of these can still be held")

    # G19: a flat round face that covers part of the hole: where is the middle of its support?
    a = np.linspace(-10, 10, 801)
    X, Y = np.meshgrid(a, a)
    face = X * X + Y * Y <= 100
    out = {}
    for e in (2, 4, 6, 10, 15, 20):
        on = face & ((X + e) ** 2 + Y ** 2 > 10.3 ** 2)      # the hole lies e mm to the left of the pin
        out[e] = [round(float(X[on].mean()), 2), round(100 * float(on.sum() / face.sum()))]
    keep("G19 support", out, "distance pin to hole (mm): middle of the support beside the axis of the pin (mm), supported part of the face (%)")
    keep("G19 torque", {e: round(10 * v[0] / 1000, 3) for e, v in out.items()}, "Nm with 10 N")

    # G21: a pencil of 8 mm between two fingertips that move 10 mm against each other
    keep("G21 pencil", round(degrees(10 / 8), 0), "degrees: way 2 x 5 mm at a radius of 4 mm: angle = 5 / 4 rad")
    # G5: error of a touch: threshold / stiffness + speed x delay
    for v in (5, 20, 100):
        keep(f"G5 {v} mm/s", [round(3 / 20000 * 1000, 2), round(v * 0.02, 2)], "mm: bending of a light arm at 3 N; way in 20 ms")


if __name__ == "__main__":
    names = sys.argv[1:] or ["topic1", "topic2", "topic3", "topic4", "topic5", "topic6", "brake", "deep"]
    for n in names:
        globals()[n]()
        FILE.write_text(json.dumps(OUT, indent=0))
