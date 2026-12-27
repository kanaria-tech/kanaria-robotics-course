"""Everything around the lecture: the matching of two scans, the closing of the loop, the robot, the board and the report.
You do not need to change this file. Only the Python standard library is used."""
import math
import os
import random
import sys
from math import atan2, ceil, cos, floor, hypot, pi, sin

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------- poses: (x, y, angle) in metres and radians
def wrap(angle):
    """The same direction between -pi and pi."""
    return (angle + pi) % (2 * pi) - pi


def compose(a, b):
    """Hang the movement b onto the pose a."""
    return a[0] + cos(a[2]) * b[0] - sin(a[2]) * b[1], a[1] + sin(a[2]) * b[0] + cos(a[2]) * b[1], a[2] + b[2]


def relative(a, b):
    """The movement from pose a to pose b, seen from a."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    return cos(a[2]) * dx + sin(a[2]) * dy, -sin(a[2]) * dx + cos(a[2]) * dy, wrap(b[2] - a[2])


def distance(a, b=(0, 0, 0)):
    return hypot(a[0] - b[0], a[1] - b[1])


# ---------------------------------------------------------------- the front end: slide one scan onto another
def match(scan, reference, guess, reach=0.4, rounds=20):
    """ICP: where was the robot when it made `scan`, seen from the pose of `reference`?
    Again and again: find the nearest point of the reference for every point, then move the scan a little towards the walls."""
    x, y, a = guess
    for r in range(rounds):
        limit = max(0.12, reach * 0.85 ** r)                    # pairs that are farther apart do not count
        c, s = cos(a), sin(a)
        H, g = [[1e-6, 0, 0], [0, 1e-6, 0], [0, 0, 1e-6]], [0, 0, 0]
        for px, py in scan:
            qx, qy = c * px - s * py, s * px + c * py           # the point, turned like the robot
            mx, my = qx + x, qy + y                             # and moved to its place
            gap, k = min(((u - mx) ** 2 + (v - my) ** 2, i) for i, (u, v) in enumerate(reference))
            if gap > limit ** 2:
                continue
            (ux, uy), (vx, vy) = reference[k - 1], reference[(k + 1) % len(reference)]
            tx, ty = vx - ux, vy - uy                           # the direction of the wall, from the two neighbours
            length = hypot(tx, ty)
            if not 1e-6 < length < 0.8:
                continue
            nx, ny = -ty / length, tx / length                  # at right angles to the wall
            e = (mx - reference[k][0]) * nx + (my - reference[k][1]) * ny
            weight = 1 / (1 + (e / 0.05) ** 2)                  # points far from the wall count less
            J = nx, ny, -nx * qy + ny * qx                      # how e changes with x, y and the angle
            for i in range(3):
                g[i] += weight * J[i] * e
                for j in range(3):
                    H[i][j] += weight * J[i] * J[j]
        dx, dy, da = solve(H, g)
        x, y, a = x - dx, y - dy, a - da
        if max(abs(dx), abs(dy), abs(da)) < 1e-4:
            break
    return x, y, a


def solve(M, b):
    """Three equations with three unknowns."""
    rows = [row[:] + [v] for row, v in zip(M, b)]
    for i in range(3):
        p = max(range(i, 3), key=lambda r: abs(rows[r][i]))
        rows[i], rows[p] = rows[p], rows[i]
        for r in range(3):
            if r != i:
                f = rows[r][i] / rows[i][i]
                rows[r] = [u - f * v for u, v in zip(rows[r], rows[i])]
    return [rows[i][3] / rows[i][i] for i in range(3)]


# ---------------------------------------------------------------- the back end: repair all poses
def share_the_error(poses, end):
    """The last pose should be `end`. Every step of the round gets the same small part of the error (the simplest pose graph)."""
    n = len(poses) - 1
    turn = wrap(end[2] - poses[-1][2])
    angles = [p[2] + turn * k / n for k, p in enumerate(poses)]
    turned = [poses[0]]                                         # the same steps, driven with the new directions
    for k in range(1, n + 1):
        x, y, _ = turned[-1]
        turned.append(compose((x, y, angles[k - 1]), relative(poses[k - 1], poses[k])))
    dx, dy = end[0] - turned[-1][0], end[1] - turned[-1][1]
    return [(p[0] + dx * k / n, p[1] + dy * k / n, angles[k]) for k, p in enumerate(turned)]


# ---------------------------------------------------------------- the museum. Only the report and the visitor use it, the robot does not
def box(x, y, width, height, angle=0):
    """Four lines around a box."""
    c, s = cos(angle), sin(angle)
    corners = [(x + c * u - s * v, y + s * u + c * v) for u, v in
               ((-width / 2, -height / 2), (width / 2, -height / 2), (width / 2, height / 2), (-width / 2, height / 2))]
    return [(corners[i], corners[(i + 1) % 4]) for i in range(4)]


def ring(x, y, radius, n=16):
    """Lines around a round thing."""
    points = [(x + radius * cos(2 * pi * i / n), y + radius * sin(2 * pi * i / n)) for i in range(n)]
    return [(points[i], points[(i + 1) % n]) for i in range(n)]


WALLS = box(4, 3, 8, 6) + box(4, 3, 3.2, 1.6)
for door in (2.4, 5.6):
    for y, height in ((0.2, 0.4), (2.0, 0.4), (4.0, 0.4), (5.8, 0.4)):
        WALLS += box(door, y, 0.1, height)
THINGS = (ring(0.7, 0.7, 0.35) + ring(4.0, 0.3, 0.2) + box(7.2, 1.0, 0.9, 0.9, 0.5) + ring(7.35, 5.2, 0.3)
          + box(4.2, 5.65, 0.45, 0.45, 0.3) + box(0.45, 4.2, 0.5, 1.5))
MUSEUM = WALLS + THINGS
WAY = [(1.6, 1.1), (6.2, 1.1), (6.5, 4.9), (1.6, 4.9), (1.6, 0.9)]


def to_line(px, py, line):
    """The distance from a point to a piece of a wall."""
    (ax, ay), (bx, by) = line
    dx, dy = bx - ax, by - ay
    t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return hypot(px - ax - t * dx, py - ay - t * dy)


def round_trip(step=0.01, r=0.6):
    """The path of the guard: straight lines with round corners, back to the start. One pose for every centimetre."""
    corners = [WAY[0]]
    for a, b, c in zip(WAY, WAY[1:], WAY[2:]):
        before, after = distance(a, b), distance(b, c)
        p = [b[i] + (a[i] - b[i]) / before * r for i in (0, 1)]
        q = [b[i] + (c[i] - b[i]) / after * r for i in (0, 1)]
        for t in [k / 12 for k in range(13)]:
            corners.append(tuple((1 - t) ** 2 * p[i] + 2 * t * (1 - t) * b[i] + t * t * q[i] for i in (0, 1)))
    corners.append((WAY[-1][0], WAY[0][1]))
    points, left = [], 0
    for a, b in zip(corners, corners[1:]):
        length, s = distance(a, b), left
        while s < length:
            points.append((a[0] + (b[0] - a[0]) * s / length, a[1] + (b[1] - a[1]) * s / length))
            s += step
        left = s - length
    angles = []
    for i in range(len(points)):                                # the direction from 14 cm behind to 14 cm ahead
        a, b = points[max(0, i - 14)], points[min(len(points) - 1, i + 14)]
        angle = atan2(b[1] - a[1], b[0] - a[0])
        angles.append(angles[-1] + wrap(angle - angles[-1]) if angles else angle)
    return [(x, y, a) for (x, y), a in zip(points, angles)]


# ---------------------------------------------------------------- the robot
class Guard:
    SPEED = 0.5

    def __init__(self, cell, visitor, seed):
        from controller import Supervisor
        self.robot = Supervisor()
        self.dt = int(self.robot.getBasicTimeStep())
        self.lidar, self.board = self.robot.getDevice("laser"), self.robot.getDevice("board")
        self.node, self.man = self.robot.getSelf(), self.robot.getFromDef("VISITOR")
        self.prepare(cell, visitor, seed)
        self.place()
        for _ in range(3):
            self.step()
        self.background()

    def prepare(self, cell, visitor, seed):
        self.cell, self.visitor, self.random = cell, visitor, random.Random(seed)
        self.path, self.i, self.time = round_trip(), 0, 0.0
        self.start = self.last = self.path[0]
        self.moved, self.first = (0, 0, 0), True
        self.truth = []                                         # the real poses, for the report
        self.drawn, self.shown = None, {}

    def step(self):
        if self.robot.step(self.dt) == -1:
            sys.exit()

    def place(self):
        """Moves the robot, and the visitor, to their places on the path."""
        x, y, a = self.path[self.i]
        self.node.getField("translation").setSFVec3f([x, y, 0])
        self.node.getField("rotation").setSFRotation([0, 0, 1, a])
        if self.visitor:
            self.man.getField("translation").setSFVec3f([*self.walker(), 0])

    def walker(self):
        """The visitor walks about 1.3 m in front of the robot, from side to side."""
        ahead = self.i + 130 + int(22 * sin(self.time * 0.8))
        x, y, _ = self.path[ahead % len(self.path)]            # the round goes on where it began
        return x + 0.3 * sin(self.time * 1.1), y + 0.3 * cos(self.time * 0.7)

    def drive(self, way):
        """Drive `way` metres along the round. False at the end of the round."""
        if self.first:                                          # the first scan is made at the start
            self.first = False
            self.truth.append(self.path[0])
            return True
        goal = self.i + max(1, int(round(way * 100)))
        if goal >= len(self.path):
            return False
        while self.i < goal:
            self.step()
            self.time += self.dt / 1000
            self.i = min(goal, self.i + max(1, int(round(self.SPEED * self.dt / 10))))
            self.place()
        self.slip()
        return True

    def slip(self):
        """What the wheels count: 2% too much, 1.2 degrees per metre too far to the left, and a little noise."""
        now = self.path[self.i]
        x, y, a = relative(self.last, now)
        length, noise = hypot(x, y), self.random.gauss
        self.moved = x * 1.02 + noise(0, 0.01) * length, y, a + math.radians(1.2) * length + noise(0, 0.004)
        self.last = now
        self.truth.append(now)

    def wheels(self):
        """The movement since the last call, as the wheels count it: metres ahead, metres to the left, radians."""
        moved, self.moved = self.moved, (0, 0, 0)
        return moved

    def laser(self):
        """A cheap laser: 120 beams, 3.5 m, 3 cm noise. A list of points (x, y), seen from the robot."""
        self.lidar.enable(self.dt)
        self.step()
        self.step()
        ranges = self.lidar.getRangeImage()
        self.lidar.disable()
        points, n = [], len(ranges)
        for i in range(0, n, n // 120):
            if ranges[i] < 3.5:
                d, a = ranges[i] + self.random.gauss(0, 0.03), pi - 2 * pi * (i + 0.5) / n
                points.append((d * cos(a), d * sin(a)))
        return points

    def add_scan(self, grid, pose, scan, update):
        """Puts one scan into the map. grid: {(column, row): points}. Every cell counts only once per scan, and an end wins."""
        c, s, k = cos(pose[2]), sin(pose[2]), 1 / self.cell
        ends, free = set(), set()
        for x, y in scan:
            ends.add((floor((pose[0] + c * x - s * y) * k), floor((pose[1] + s * x + c * y) * k)))
            wx, wy = c * x - s * y, s * x + c * y
            n = int(hypot(wx, wy) * k * 1.5)
            for j in range(n):
                free.add((floor((pose[0] + wx * j / n) * k), floor((pose[1] + wy * j / n) * k)))
        for q in free - ends:
            grid[q] = update(grid.get(q, 0.0), False)
        for q in ends:
            grid[q] = update(grid.get(q, 0.0), True)

    # ------------------------------------------------------------ the board: 600 x 480 pixels, 67 pixels per metre
    @staticmethod
    def pixel(x, y):
        return int(32 + 67 * x), int(456 - 67 * y)

    def background(self):
        self.board.setColor(0x22303C)
        self.board.fillRectangle(0, 0, 600, 480)
        self.board.setFont("Arial", 20, True)

    def show(self, grid, poses, text=""):
        """Draws the cells that have changed. Draws everything again when the map is a new one."""
        b, size, side = self.board, 67 * self.cell, max(2, ceil(67 * self.cell))
        new = grid is not self.drawn
        if new:
            self.background()
            self.drawn, self.shown = grid, {}
        for q, points in grid.items():
            colour = 0x0B1015 if points > 0.3 else 0xE4EAEE if points < -0.3 else 0x22303C
            if self.shown.get(q, 0x22303C) != colour:
                self.shown[q] = colour
                b.setColor(colour)
                b.fillRectangle(int(32 + size * q[0]), int(456 - size * (q[1] + 1)), side, side)
        places = [self.pixel(p[0], p[1]) for p in poses]
        b.setColor(0xE4572E)
        for p, q in zip(places, places[1:]):
            b.drawLine(*p, *q)
        for p in places if new else places[-1:]:
            b.fillOval(*p, 4, 4)
        b.setColor(0x0B8A8F)
        b.fillOval(*places[0], 7, 7)
        b.setColor(0x22303C)
        b.fillRectangle(0, 0, 600, 40)
        b.setColor(0xFFFFFF)
        b.drawText(text or f"scan {len(poses)}: the map so far", 14, 6)
        self.step()
        for _ in range(25 if text else 0):                      # one second to read the text
            self.step()

    def news(self, pose, grid):
        """For the control panel: the real place, the calculated place, and how far they are apart."""
        real = self.truth[-1]
        return dict(x=real[0], y=real[1], px=pose[0], py=pose[1], error=100 * distance(pose, real),
                    turned=math.degrees(abs(wrap(pose[2] - real[2]))), walls=len(wall_cells(grid)))


# ---------------------------------------------------------------- the report
def wall_cells(grid):
    return [q for q, points in grid.items() if points > 0.3]


def wrong_cells(grid, cell):
    """The wall squares that are farther than `limit` away from every real wall and thing."""
    limit = 0.10 + 0.7 * cell
    return [(i, j) for i, j in wall_cells(grid) if all(to_line((i + 0.5) * cell, (j + 0.5) * cell, w) > limit for w in MUSEUM)], limit


def report(grid, poses, truth, cell):
    """Prints the result and returns it for the table of the control panel."""
    end, turned = 100 * distance(poses[-1], truth[-1]), math.degrees(abs(wrap(poses[-1][2] - truth[-1][2])))
    average = 100 * sum(distance(p, t) for p, t in zip(poses, truth)) / len(poses)
    walls, (wrong, limit) = len(wall_cells(grid)), wrong_cells(grid, cell)
    share = 100 * len(wrong) / walls if walls else None         # a map without walls has no wrong ones
    way = sum(distance(a, b) for a, b in zip(truth, truth[1:]))
    print(f"One round through the museum: {way:.1f} m, {len(poses)} scans")
    print(f"  error of the last place    {end:5.0f} cm and {turned:.1f} degrees")
    print(f"  average error on the way   {average:5.0f} cm")
    if walls:
        print(f"  map: {walls} wall squares, {len(wrong)} of them ({share:.0f}%) are more than {100 * limit:.3g} cm away from every real wall and thing")
    else:
        print("  map: no wall squares")
    return dict(end=end, turned=turned, average=average, walls=walls, wrong=share)


def save(grid, cell):
    """Writes the map as the map saver of Nav2 does: a picture and a small text file.
    Black: wall, more than 0.6 points. White: free, less than -0.6 points. Grey: not enough evidence yet (no beam, or too few).
    The board in the Webots window uses 0.3 and -0.3, so that you see changes early. Nav2 reads only how dark a pixel is: that is what
    occupied_thresh and free_thresh are for.
    The picture shows the museum and a border of at least 50 cm with a whole number of squares. What the robot draws farther outside is cut off."""
    border = ceil(0.5 / cell - 1e-9)
    width, height = ceil(8.5 / cell - 1e-9) + border, ceil(6.5 / cell - 1e-9) + border
    pixels = bytearray()
    for row in reversed(range(height)):                         # a picture begins at the top
        for column in range(width):
            points = grid.get((column - border, row - border), 0)
            pixels.append(0 if points > 0.6 else 254 if points < -0.6 else 205)
    with open(os.path.join(HERE, "museum.pgm"), "wb") as f:
        f.write(b"P5\n%d %d\n255\n" % (width, height) + pixels)
    with open(os.path.join(HERE, "museum.yaml"), "w") as f:
        f.write(f"image: museum.pgm\nmode: trinary\nresolution: {cell}\norigin: [{-border * cell:.2f}, {-border * cell:.2f}, 0]\n"
                "negate: 0\noccupied_thresh: 0.65\nfree_thresh: 0.196\n")
    print("Saved: museum.pgm and museum.yaml, the files that Nav2 reads.")
