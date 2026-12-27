"""Two small models of lecture B3, written without any simulator, so that they can check Webots and draw the pictures.

search(...)    a pin on a block with a hole: Newton's law, a spring sideways, Coulomb friction that is the same in all directions
push(...)      a flat thing on a table is pushed at one point: which way does it move, for a given pressure under it?
"""
import numpy as np

PIN, HOLE, EDGE, MU = 10.0, 10.3, 1.0, 0.31            # mm: radius of pin and hole, rounded edge; friction


def capture(mu=MU, play=HOLE - PIN, edge=EDGE):
    """How far from the middle does a resting pin still slide into the hole (mm)? The slope of the rounded edge has to beat the friction."""
    return play + edge * (1 - np.sin(np.arctan(mu)))


def spiral(way, d):
    a = np.sqrt(4 * np.pi * np.maximum(way, 0) / d)
    return d * a / (2 * np.pi) * np.cos(a), d * a / (2 * np.pi) * np.sin(a)


def search(camera=2.0, pattern="spiral", line=1.5, speed=20, press=10, stiffness=5000, radius=5.0, mu=MU, tries=1000, seed=1, dt=2e-4, record=False, follow=0.0, away=None):
    """Returns for each try: is the hole found, and after what time (s). Lengths in mm, forces in N.
    follow: 0: the brake of the hand works against every movement, as in the exercise. 1: only against a movement that differs from the plan.
    away: put the hole this far (mm) from the start, to see the pin on a block without a hole."""
    rng = np.random.default_rng(seed)
    n = tries
    seen = rng.normal(0, camera, (n, 2)) if away is None else np.full((n, 2), float(away))   # where the camera believes the hole to be; the hole is at (0, 0)
    p, v = np.c_[seen, np.full(n, 0.02)], np.zeros((n, 3))   # tip of the pin: x, y, height (mm, mm/s)
    m, mz, brake = 5.0, 4.6, 1.6 * np.sqrt(stiffness * 5.0)              # kg, kg, Ns/m
    way, found, when = np.zeros(n), np.zeros(n, bool), np.full(n, np.nan)
    end = np.pi * radius ** 2 / line if pattern == "spiral" else 0.5 * speed
    path = []
    for step in range(int(end / speed / dt) + 1):
        t = step * dt
        plan = np.c_[spiral(np.full(n, speed * t), line)] if pattern == "spiral" else np.zeros((n, 2))
        goal = seen + plan
        plan_speed = (np.c_[spiral(np.full(n, speed * (t + dt)), line)] - plan) / dt if follow else 0.0
        e = np.maximum(np.hypot(p[:, 0], p[:, 1]), 1e-9)
        out = p[:, :2] / e[:, None]                    # direction from the hole to the pin
        a = HOLE - (PIN - EDGE) - e                    # how far the edge of the hole is outside the centre of the rounding
        h = p[:, 2] + EDGE
        far = np.hypot(np.maximum(a, 0), h)            # distance between this centre and the edge of the hole
        deep = np.where(h > 0, EDGE - far, PIN + e - HOLE)
        nr = np.where(h > 0, -np.maximum(a, 0) / np.maximum(far, 1e-9), -1.0)
        nz = np.where(h > 0, h / np.maximum(far, 1e-9), 0.0)
        normal = np.c_[out * nr[:, None], nz]
        N = np.where(deep > 0, np.maximum(1000 * deep - 1.0 * (v * normal).sum(1), 0), 0)       # N, stiffness 1,000 N/mm
        f = N[:, None] * normal
        f[:, :2] += -stiffness * (p[:, :2] - goal) / 1000 - brake * (v[:, :2] - follow * plan_speed) / 1000
        f[:, 2] += -press - 100 * v[:, 2] / 1000
        # friction: exactly as large as needed to stop the sliding in this step (the pin sticks), but at most mu * N (the pin slides)
        mass = np.array([m, m, mz])
        ahead = v + f / mass * 1000 * dt                               # speed after this step without friction
        side = ahead - (ahead * normal).sum(1)[:, None] * normal
        rub = -side * mass / (1000 * dt)
        f += rub * np.minimum(1, mu * N / np.maximum(np.linalg.norm(rub, axis=1), 1e-12))[:, None]
        v += f / mass * 1000 * dt
        p += v * dt
        new = (~found) & (p[:, 2] < -2)
        found |= new
        when[new] = t
        if record:
            path.append(np.c_[p, goal, f][0])
    return (found, when, seen) if not record else (found, when, seen, np.array(path))


# ---------------------------------------------------------------- pushing
def three_feet(rng, size, middle=(0.0, 0.0)):
    """A random pressure under a thing of this size (mm): it rests on three random points, and its weight is over 'middle'."""
    while True:
        q = rng.uniform(-0.5, 0.5, (3, 2)) * size
        w = np.linalg.solve(np.vstack([q.T, np.ones(3)]), [*middle, 1.0])
        if (w > 0.02).all():
            return q, w


def cross(w, r):
    return np.stack([-w * r[..., 1], w * r[..., 0]], -1)


def friction(q, w, at, v, turn):
    """Friction of the table on the thing (per newton of weight, friction number 1) if the point 'at' moves with v and the thing turns."""
    u = v + cross(turn, q - at)
    s = np.maximum(np.linalg.norm(u, axis=1), 1e-9)
    f = -(w / s)[:, None] * u
    return f.sum(0), ((q - at)[:, 0] * f[:, 1] - (q - at)[:, 1] * f[:, 0]).sum()


def turn_of(q, w, at, v):
    """The turning speed for which the friction of the table has no lever about the pushed point (bisection; it falls steadily)."""
    top = 50 * np.linalg.norm(v) / 10
    lo, hi = -top, top
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if friction(q, w, at, v, mid)[1] > 0 else (lo, mid)
    return (lo + hi) / 2


def push(q, w, at, inward, v, mu=0.3):
    """One moment of a push at the point 'at' of a thing. q, w: points of support and their share of the weight. v: speed of the finger.
    Returns speed of the pushed point of the thing, turning speed, and "sticks" or "slides"."""
    v, inward = np.array(v, float), np.array(inward, float)
    turn = turn_of(q, w, at, v)
    f = -friction(q, w, at, v, turn)[0]                       # what the finger has to give
    side = np.array([-inward[1], inward[0]])
    if abs(f @ side) <= mu * (f @ inward):
        return v, turn, "sticks"
    s = np.sign(f @ side)                                     # the finger slides: its force lies on the edge of the cone
    lo, hi = -5 * np.linalg.norm(v), 5 * np.linalg.norm(v)    # speed of the thing along its own side, relative to the finger
    for _ in range(50):
        mid = (lo + hi) / 2
        u = v + mid * side
        f = -friction(q, w, at, u, turn_of(q, w, at, u))[0]
        lo, hi = (mid, hi) if f @ side < s * mu * (f @ inward) else (lo, mid)
    u = v + (lo + hi) / 2 * side
    return u, turn_of(q, w, at, u), "slides"
