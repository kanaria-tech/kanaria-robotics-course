"""The room: counter, tables, the trolley, and the map 'how many metres are still to go'. You do not need to change this file."""
from heapq import heappop, heappush
from math import cos, hypot, pi, sin

WIDTH, DEPTH = 8.0, 5.0
COUNTER = (0.0, 1.6, 4.0, 2.2)                                                # left, front, right, back
GUEST_TABLE = (1.55, 4.7, 0.25)                                               # x, y, radius
TABLES = ((5.85, 1.05, 0.45), (6.9, 3.0, 0.45), (6.0, 4.45, 0.35), (0.9, 4.2, 0.45), GUEST_TABLE)
START, GUEST = (0.7, 0.8, 0.0), (2.4, 3.8)                                    # the kitchen door, and the place beside the guest
SLIPPERY = (3.3, 0.2, 5.4, 3.4)                                               # here something was spilled
DRY_GRIP, SLIPPERY_GRIP = 0.6, 0.05                                           # how well the wheels hold, dry and there
TROLLEY_X, TROLLEY_FROM, TROLLEY_TO, TROLLEY = 4.95, 4.4, 0.45, 0.30          # the line of the trolley, and its radius
CELL = 0.1
ROOM = "The café from above"                                                    # title of the map in the control panel


def wall(x, y, k=0):
    """Every thing answers with three numbers: metres to its edge, and the direction away from it."""
    return min((x, 1.0, 0.0), (WIDTH - x, -1.0, 0.0), (y, 0.0, 1.0), (DEPTH - y, 0.0, -1.0))


def counter(x, y, k=0):
    left, front, right, back = COUNTER
    dx, dy = x - min(max(x, left), right), y - min(max(y, front), back)
    gap = hypot(dx, dy)
    if gap > 1e-9:
        return gap, dx / gap, dy / gap
    inside = min((right - x, 1.0, 0.0), (y - front, 0.0, -1.0), (back - y, 0.0, 1.0))
    return -inside[0], inside[1], inside[2]


def round_thing(cx, cy, radius, vx=0.0, vy=0.0, step=0.1):
    """A round thing that may move. After k steps it is at cx + vx * k * step: it is expected to keep its speed."""
    def thing(x, y, k=0):
        dx, dy = x - cx - vx * k * step, y - cy - vy * k * step
        gap = hypot(dx, dy) or 1e-9
        return gap - radius, dx / gap, dy / gap
    return thing


FIXED = [wall, counter] + [round_thing(*t) for t in TABLES]                   # planner and measurement use the same list
NAMES = ["the wall", "the counter"] + ["a table"] * (len(TABLES) - 1) + ["the table of the guest"]


class WayLeft:
    """How many metres are still to go from every place, along a string that is pulled around the counter and the tables.
    Calculated once: a search with corner points (lecture C5), then a table with one number for each 10 cm."""

    def __init__(self, goal, clear):
        self.goal, self.clear = goal, clear
        corners = [(COUNTER[2] + clear * cos(a), COUNTER[side] + clear * sin(a)) for side, turn in ((1, -1), (3, 1)) for a in (turn * pi / 12 * i for i in range(7))]
        corners += [(x + (r + clear) * cos(i * pi / 8), y + (r + clear) * sin(i * pi / 8)) for x, y, r in TABLES for i in range(16)]
        points = [goal] + [p for p in corners if self.gap(*p) > clear - 0.02]
        metres, queue = {0: 0.0}, [(0.0, 0)]
        while queue:
            d, i = heappop(queue)
            if d > metres[i]:
                continue
            for j, p in enumerate(points):
                e = d + hypot(points[i][0] - p[0], points[i][1] - p[1])
                if e < metres.get(j, 99.0) and self.free(points[i], p):
                    metres[j] = e
                    heappush(queue, (e, j))
        self.points = [(metres[j], p) for j, p in enumerate(points) if j in metres]
        self.columns, self.rows = round(WIDTH / CELL) + 1, round(DEPTH / CELL) + 1
        table = [[self.exact(i * CELL, j * CELL) for j in range(self.rows)] for i in range(self.columns)]
        while any(v is None for column in table for v in column):              # inside of things: continue the numbers from outside
            old = [column[:] for column in table]
            for i in range(self.columns):
                for j in range(self.rows):
                    if old[i][j] is None:
                        around = [old[a][b] + CELL * hypot(a - i, b - j) for a in range(max(0, i - 1), min(self.columns, i + 2))
                                  for b in range(max(0, j - 1), min(self.rows, j + 2)) if old[a][b] is not None]
                        table[i][j] = min(around) if around else None
        self.table = table

    @staticmethod
    def gap(x, y):
        return min(thing(x, y)[0] for thing in FIXED)

    def free(self, p, q):
        length, s = hypot(p[0] - q[0], p[1] - q[1]), 0.0
        while s < length:
            gap = self.gap(p[0] + (q[0] - p[0]) * s / length, p[1] + (q[1] - p[1]) * s / length)
            if gap < self.clear - 0.03:
                return False
            s += max(0.02, gap - self.clear + 0.04)
        return True

    def exact(self, x, y):
        ways = sorted((d + hypot(p[0] - x, p[1] - y), p) for d, p in self.points)
        return next((d for d, p in ways if self.free((x, y), p)), None)

    def __call__(self, x, y):
        """Metres still to go, and the direction in which they grow fastest, with length 1: in a room this number grows by one metre
        per metre. The numbers between two points of the table grow a little unevenly, so the direction is not their exact slope. This
        does no harm: the search tests each change of a plan with the metres themselves."""
        gx, gy = x - self.goal[0], y - self.goal[1]
        near = (gx * gx + gy * gy + 0.04) ** 0.5                               # round at the bottom, so that the robot can come to rest
        if near < 0.8:
            return near - 0.2, gx / near, gy / near
        u, v = min(max(x / CELL, 0.0), self.columns - 1.001), min(max(y / CELL, 0.0), self.rows - 1.001)
        i, j = int(u), int(v)
        u, v = u - i, v - j
        a, b, c, d = self.table[i][j], self.table[i + 1][j], self.table[i][j + 1], self.table[i + 1][j + 1]
        dx, dy = (b - a) * (1 - v) + (d - c) * v, (c - a) * (1 - u) + (d - b) * u
        size = hypot(dx, dy) or 1.0
        return (a * (1 - u) + b * u) * (1 - v) + (c * (1 - u) + d * u) * v - 0.17, dx / size, dy / size


class Colleague:
    """Rolls the trolley along a line and does not look. "crosses": always at the same speed. "hesitates": stops now and then
    for a chat, and goes on at another speed. luck: where the random numbers come from."""

    def __init__(self, does, luck):
        t, y, speed = luck.uniform(0.0, 3.0), TROLLEY_FROM, luck.uniform(0.5, 0.9)
        self.does, self.pieces = does, [(0.0, t, y, 0.0)]                    # from, until, place at the beginning, speed
        while y > TROLLEY_TO and does != "none":
            way = min(y - TROLLEY_TO, luck.uniform(0.4, 1.6) if does == "hesitates" else 9.0)
            self.pieces.append((t, t + way / speed, y, speed))
            t, y = t + way / speed, y - way
            if does == "hesitates":
                pause = luck.uniform(0.5, 2.0)
                self.pieces.append((t, t + pause, y, 0.0))
                t, speed = t + pause, luck.uniform(0.4, 1.1)
        self.pieces.append((t, 1e9, max(y, TROLLEY_TO), 0.0))

    def now(self, t):
        """x, y and speed in both directions, t seconds after the start of the robot. None: there is no trolley."""
        if self.does == "none":
            return None
        begin, _, y, speed = next(p for p in self.pieces if t < p[1])
        return TROLLEY_X, y - speed * (t - begin), 0.0, -speed
