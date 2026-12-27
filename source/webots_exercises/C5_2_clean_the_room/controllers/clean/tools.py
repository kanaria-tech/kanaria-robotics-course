"""The room, the lanes, the cleaner, the floor display, the map on the panel and the report. You do not need to change this file."""
import random
import sys
from heapq import heappop, heappush
from math import atan2, ceil, cos, hypot, pi, radians, sin

from panel import box, line

SIZE = (5.0, 4.0)
THINGS = [(3.2, 2.5, 5.0, 4.0), (1.5, 1.4, 2.1, 1.9)]       # a cupboard in the corner and a chest: x and y of two corners
RADIUS, BRUSH, SPEED, TURN = 0.17, 0.30, 0.5, radians(120)  # m, m, m/s, rad/s
GAP = RADIUS + 0.01                                         # the centre stays this far away from everything
S = 0.01                                                    # the floor is counted in squares of 1 cm
MIDDLE = 0.32                                               # metres: farther than this from everything is "the middle of the room"
MAP = "The room from above. Orange, after the run: still dirty"


def clearance(x, y):
    """Distance from a point to the nearest wall or thing."""
    d = min(x, y, SIZE[0] - x, SIZE[1] - y)
    for x0, y0, x1, y1 in THINGS:
        d = min(d, hypot(max(x0 - x, 0, x - x1), max(y0 - y, 0, y - y1)))
    return d


def free_line(p, q):
    """Can the robot drive straight from p to q? Between two test points it may come up to half a millimetre closer."""
    n = int(hypot(q[0] - p[0], q[1] - p[1]) / 0.02) + 1
    return min(clearance(p[0] + k / n * (q[0] - p[0]), p[1] + k / n * (q[1] - p[1])) for k in range(n + 1)) >= RADIUS + 0.0005


def lanes(direction, spacing):
    """Parallel lanes over the room. A lane is cut wherever something stands in the way."""
    across, along = (0, 1) if direction == 90 else (1, 0)
    point = (lambda u, v: (round(u, 3), round(v, 3))) if direction == 90 else (lambda u, v: (round(v, 3), round(u, 3)))
    result, u, spacing = [], GAP, max(spacing, 0.05)
    while u < SIZE[across] - GAP + spacing - 0.02:
        w = min(u, SIZE[across] - GAP)                       # the last lane moves up to the wall
        v, start = GAP, None
        while v < SIZE[along] - GAP + 0.011:
            free = clearance(*point(w, v)) > GAP - 0.002
            if free and start is None:
                start = v
            if start is not None and (not free or v + 0.01 >= SIZE[along] - GAP + 0.011):
                if v - start > 0.05:
                    result.append((point(w, start), point(w, v - (0 if free else 0.01))))
                start = None
            v += 0.01
        u += spacing
    return result


def nearest_lane(todo, x, y):
    """Our solution of experiment 3: the lane whose nearest end is nearest to the robot, and this end first."""
    far = lambda p: hypot(p[0] - x, p[1] - y)
    lane = min(todo, key=lambda lane: min(far(lane[0]), far(lane[1])))
    return sorted(lane, key=far)


class Cleaner:
    def __init__(self, robot, panel, seconds, error, luck):
        self.robot, self.panel, self.dt = robot, panel, int(robot.getBasicTimeStep())
        node = robot.getFromDef("CLEANER")
        self.pos, self.rot = node.getField("translation"), node.getField("rotation")
        self.x, self.y, self.a, self.limit, self.error = 0.30, 0.30, pi / 2, seconds, error
        self.time = self.driven = 0.0
        self.turns, self.random, self.ninety, self.steps, self.new = 0, random.Random(luck), None, 0, {}
        self.floor = robot.getDevice("floor")
        self.free = {(i, j) for i in range(round(SIZE[0] / S)) for j in range(round(SIZE[1] / S))
                     if clearance((i + 0.5) * S, (j + 0.5) * S) > 0}
        self.count = {}
        self.floor.setColor(0x6B7885)
        self.floor.fillRectangle(0, 0, self.floor.getWidth(), self.floor.getHeight())
        self.step()

    def alive(self):
        return self.time < self.limit

    def step(self):
        self.pos.setSFVec3f([self.x, self.y, 0])
        self.rot.setSFRotation([0, 0, 1, self.a])
        if self.robot.step(self.dt) == -1:
            sys.exit()
        self.steps += 1
        self.time = self.steps * self.dt / 1000
        if self.steps % 6 == 0:
            self.paint()
        if self.steps % 25 == 0:                            # every second, and at every turn
            self.show()

    def clean(self):
        """How much of the floor is clean, in percent."""
        return 100 * len(self.count) / len(self.free)

    def show(self):
        self.panel.show(x=self.x, y=self.y, clean=self.clean(), driven=self.driven, turns=self.turns)

    def paint(self):
        """Show the new squares on the floor. Neighbours are joined to bars, this saves a lot of time."""
        h, flat = self.floor.getHeight(), abs(cos(self.a)) > abs(sin(self.a))
        for colour in set(self.new.values()):
            left = {q for q, c in self.new.items() if c == colour}
            self.floor.setColor(colour)
            for i, j in sorted(left, key=lambda q: q if flat else q[::-1]):
                n = 0
                while ((i + n, j) if flat else (i, j + n)) in left:
                    left.remove((i + n, j) if flat else (i, j + n))
                    n += 1
                if n:                                       # one square is one pixel of the display
                    w, k = (n, 1) if flat else (1, n)
                    self.floor.fillRectangle(i, h - j - k, w, k)
        self.new = {}

    def brush(self, d):
        """Count the squares whose centre was under the brush on the last d metres. Light = cleaned once, darker = again and again."""
        c, s = cos(self.a), sin(self.a)
        wide, high = BRUSH / 2 * abs(s) + d, BRUSH / 2 * abs(c) + d
        for i in range(int((self.x - wide) / S), int((self.x + wide) / S) + 1):
            for j in range(int((self.y - high) / S), int((self.y + high) / S) + 1):
                dx, dy = (i + 0.5) * S - self.x, (j + 0.5) * S - self.y
                if -d < dx * c + dy * s <= 0 and abs(dy * c - dx * s) <= BRUSH / 2 and (i, j) in self.free:
                    n = self.count[i, j] = self.count.get((i, j), 0) + 1
                    self.new[i, j] = (0x9ED3C6, 0x6FB6B0, 0x4793A0, 0x5F6FB5)[min(n, 4) - 1]
        if self.ninety is None and self.clean() >= 90:
            self.ninety = self.time

    def forward(self, left=1.0):
        """One step straight on, not farther than `left`. False: something is in the way."""
        d = min(SPEED * self.dt / 1000, left)
        nx, ny = self.x + d * cos(self.a), self.y + d * sin(self.a)
        if clearance(nx, ny) < RADIUS - 1e-6:
            return False
        self.x, self.y = nx, ny
        self.driven += d
        self.step()
        self.brush(d)
        return True

    def straight_on(self):
        while self.alive() and self.forward():
            pass

    def turn_to(self, a):
        if not self.alive():
            return
        d = (a - self.a + pi) % (2 * pi) - pi
        if abs(d) > radians(20):
            self.turns += 1
        self.show()
        n = ceil(abs(d) / TURN / (self.dt / 1000) - 1e-6)
        for _ in range(n):
            if not self.alive():
                return
            self.a += d / n
            self.step()
        self.a = a

    def turn_somewhere(self):
        for _ in range(50):
            a = self.random.uniform(0, 2 * pi)
            if clearance(self.x + 0.05 * cos(a), self.y + 0.05 * sin(a)) >= RADIUS + 0.01:
                break
        self.turn_to(a)

    def line(self, p):
        """Straight to a point."""
        left = hypot(p[0] - self.x, p[1] - self.y)
        if left > 1e-6:                                     # exactly to the point: a rest would push the next lane to the side
            self.turn_to(atan2(p[1] - self.y, p[0] - self.x))
        while left > 1e-6 and self.alive() and self.forward(left):
            left -= SPEED * self.dt / 1000

    def wrong_place(self, a, b):
        """With a position error the whole lane from a to b lies a little beside its place, but never inside of a wall or a thing."""
        e, d = self.random.uniform(-self.error, self.error), hypot(b[0] - a[0], b[1] - a[1])
        nx, ny = (a[1] - b[1]) / d, (b[0] - a[0]) / d
        while True:
            p, q = [(x + e * nx, y + e * ny) for x, y in (a, b)]
            if free_line(p, q) or abs(e) < 0.001:
                return p, q
            e *= 0.8

    def go(self, goal):
        """A short way to a point: straight on if possible, else A* on a grid of 10 cm (part 1), and the string pulled tight."""
        here = (self.x, self.y)
        if free_line(here, goal):
            return self.line(goal)
        at = lambda c: (0.05 + 0.1 * c[0], 0.05 + 0.1 * c[1])
        cells = [(i, j) for i in range(50) for j in range(40) if clearance(*at((i, j))) > GAP]
        near = lambda p: min((c for c in cells if free_line(at(c), p)), key=lambda c: hypot(at(c)[0] - p[0], at(c)[1] - p[1]))
        a, b = near(here), near(goal)
        queue, price, parent, done = [(0, a)], {a: 0}, {}, set()
        while queue:
            _, c = heappop(queue)
            if c == b:
                break
            if c in done:
                continue
            done.add(c)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                m = (c[0] + dx, c[1] + dy)
                if clearance(*at(m)) > GAP and free_line(at(c), at(m)) and price[c] + hypot(dx, dy) < price.get(m, 1e9):
                    price[m], parent[m] = price[c] + hypot(dx, dy), c
                    heappush(queue, (price[m] + hypot(m[0] - b[0], m[1] - b[1]), m))
        way = [b]
        while way[-1] != a:
            way.append(parent[way[-1]])
        way = [at(c) for c in way[::-1]] + [goal]
        while way and self.alive():                     # pull the string tight: farthest visible point first
            for k in range(len(way) - 1, -1, -1):
                if free_line((self.x, self.y), way[k]):
                    break
            self.line(way[k])
            way = way[k + 1:]

    def along_the_walls(self):
        g, (w, h) = GAP, SIZE
        x0, y0, x1, y1 = THINGS[0]
        round_the_room = [(g, g), (w - g, g), (w - g, y0 - g), (x0 - g, y0 - g), (x0 - g, h - g), (g, h - g), (g, g)]
        x0, y0, x1, y1 = THINGS[1]
        round_the_chest = [(x0 - g, y0 - g), (x1 + g, y0 - g), (x1 + g, y1 + g), (x0 - g, y1 + g), (x0 - g, y0 - g)]
        for way in (round_the_room, round_the_chest):
            k = min(range(len(way) - 1), key=lambda i: hypot(way[i][0] - self.x, way[i][1] - self.y))
            way = way[k:-1] + way[:k + 1]
            self.go(way[0])
            for p in way[1:]:
                self.line(p)

    def wait(self):
        """The work is done. Keep the picture on the floor until somebody stops the simulation."""
        while self.robot.step(self.dt) != -1:
            pass


def furniture():
    """The room for the map on the panel."""
    w, h = SIZE
    return [line([(0, 0), (w, 0), (w, h), (0, h), (0, 0)], "ink", 2)] + [
        box((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, "think") for x0, y0, x1, y1 in THINGS]


def patches(squares):
    """Joins neighbouring squares to boxes: first to bars, then equal bars above each other."""
    result, open_bars = [], {}
    for j in range(round(SIZE[1] / S) + 1):
        row, bars, i = sorted(i for i, k in squares if k == j), {}, 0
        while i < len(row):
            n = 1
            while i + n < len(row) and row[i + n] == row[i] + n:
                n += 1
            bars[row[i], n] = open_bars.pop((row[i], n), j)
            i += n
        for (i, n), j0 in open_bars.items():                # these bars do not go on in this row
            result.append(box(S * (i + n / 2), S * (j0 + j) / 2, S * n, S * (j - j0), "act"))
        open_bars = bars
    return result


def report(c, panel):
    """Prints the result and gives it to the panel."""
    c.paint()
    c.show()
    dirty = c.free - set(c.count)
    panel.draw(MAP, furniture() + patches(dirty))
    middle = sum(1 for i, j in dirty if clearance((i + 0.5) * S, (j + 0.5) * S) > MIDDLE) * S * S * 1e4
    print(f"Clean: {c.clean():.1f}% after {c.time:.0f} s.  Driven: {c.driven:.0f} m with {c.turns} turns.  "
          f"90% was {f'reached after {c.ninety:.0f} s' if c.ninety else 'never reached'}.  "
          f"Dirty in the middle of the room: {middle:,.0f} cm2.")
    return dict(clean=c.clean(), time=c.time, driven=c.driven, turns=c.turns, ninety=c.ninety, dirty=middle)
