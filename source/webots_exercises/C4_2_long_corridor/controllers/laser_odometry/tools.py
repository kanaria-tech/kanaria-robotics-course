"""Everything around the lecture: the search for the closest point, the best move, the building, the cart, the board and the report.
You do not need to change this file. Only the Python standard library is used."""
import os
import random
import sys
from math import atan2, cos, floor, hypot, pi, radians, sin, sqrt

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


def distance(a, b):
    return hypot(a[0] - b[0], a[1] - b[1])


def move_points(points, pose):
    """Points that the cart sees, drawn into the building at this pose."""
    c, s = cos(pose[2]), sin(pose[2])
    return [(pose[0] + c * x - s * y, pose[1] + s * x + c * y) for x, y in points]


# ---------------------------------------------------------------- the two parts of ICP: move and pair
def best_move(pairs):
    """The turn and the slide that bring every p as close as possible to its q (least squares, exact solution in the plane)."""
    n = len(pairs)
    px, py = sum(p[0] for p, q in pairs) / n, sum(p[1] for p, q in pairs) / n           # the middle of all p
    qx, qy = sum(q[0] for p, q in pairs) / n, sum(q[1] for p, q in pairs) / n           # the middle of all q
    s = sum((p[0] - px) * (q[1] - qy) - (p[1] - py) * (q[0] - qx) for p, q in pairs)
    c = sum((p[0] - px) * (q[0] - qx) + (p[1] - py) * (q[1] - qy) for p, q in pairs)
    a = atan2(s, c)
    return qx - cos(a) * px + sin(a) * py, qy - sin(a) * px - cos(a) * py, a


class Reference:
    """Known points in drawers of 20 x 20 cm. So the closest point is found without looking at all of them."""
    SIDE = 0.2

    def __init__(self, points):
        self.drawers = {}
        self.add(points)

    def drawer(self, p):
        return floor(p[0] / self.SIDE), floor(p[1] / self.SIDE)

    def add(self, points):
        """Adds the points that are new: farther than 2 cm from the others in their drawer, and at most 12 in one drawer."""
        for p in points:
            known = self.drawers.setdefault(self.drawer(p), [])
            if len(known) < 12 and all(distance(p, q) > 0.02 for q in known):
                known.append(p)

    def nearest(self, p, reach):
        """The closest known point, or None if there is no one closer than `reach`."""
        i, j = self.drawer(p)
        best, gap, ring = None, reach, 0
        while (ring - 1) * self.SIDE < gap:                     # first the drawer of p, then the rings of drawers around it
            for a in range(i - ring, i + ring + 1):
                whole = abs(a - i) == ring
                for b in range(j - ring, j + ring + 1) if whole else (j - ring, j + ring):
                    for q in self.drawers.get((a, b), ()):
                        if distance(p, q) < gap:
                            best, gap = q, distance(p, q)
            ring += 1
        return best


def average_gap(points, reference, reach):
    """The average distance of the pairs after the matching, in centimetres. None if no point has a partner."""
    gaps = [distance(p, q) for p, q in ((p, reference.nearest(p, reach)) for p in points) if q]
    return 100 * sum(gaps) / len(gaps) if gaps else None


# ---------------------------------------------------------------- the building. Only the report and the panel use it, the cart does not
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


CORRIDOR = 5.0, 17.0                                            # it begins and ends at these x
CORNERS = [(0, 0), (5, 0), (5, 1.2), (17, 1.2), (17, 0), (22, 0), (22, 4), (17, 4), (17, 2.8), (5, 2.8), (5, 4), (0, 4)]
THINGS = (box(0.45, 1.4, 0.7, 1.6) + ring(3.9, 0.6, 0.28) + box(2.3, 0.5, 1.1, 0.6, 0.25) + box(4.3, 3.6, 0.8, 0.5)
          + box(18.6, 3.55, 1.4, 0.5) + ring(21.2, 0.7, 0.35) + box(18.3, 0.45, 1.0, 0.5) + box(21.6, 3.2, 0.5, 1.0))
BUILDING = [(CORNERS[i], CORNERS[(i + 1) % 12]) for i in range(12)] + THINGS
PLACES = [(6.9, 1.29), (8.6, 2.71), (10.9, 1.29), (12.4, 2.71), (15.0, 1.29)]
PILLAR_WALLS = [wall for x, y in PLACES for wall in box(x, y, 0.25, 0.18)]
WAY = [(1.2, 2.9), (3.6, 2.6), (5.0, 2.0), (17.0, 2.0), (18.8, 1.5), (20.6, 2.6)]


def fixed_path(step=0.01, r=0.5):
    """The path of the cart: straight lines with round corners. One pose for every centimetre."""
    corners = [WAY[0]]
    for a, b, c in zip(WAY, WAY[1:], WAY[2:]):
        before, after = distance(a, b), distance(b, c)
        p = [b[i] + (a[i] - b[i]) / before * r for i in (0, 1)]
        q = [b[i] + (c[i] - b[i]) / after * r for i in (0, 1)]
        for t in [k / 12 for k in range(13)]:
            corners.append(tuple((1 - t) ** 2 * p[i] + 2 * t * (1 - t) * b[i] + t * t * q[i] for i in (0, 1)))
    corners.append(WAY[-1])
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
        angles.append(atan2(b[1] - a[1], b[0] - a[0]))
    return [(x, y, a) for (x, y), a in zip(points, angles)]


# ---------------------------------------------------------------- the cart
class Cart:
    SCAN = 0.4                                                  # seconds of driving between two scans of the laser

    def __init__(self, pillars, every, seed):
        from controller import Supervisor
        self.robot = Supervisor()
        self.dt = int(self.robot.getBasicTimeStep())
        self.lidar, self.board = self.robot.getDevice("laser"), self.robot.getDevice("board")
        self.node = self.robot.getSelf()
        self.prepare(every, seed)
        for k, (x, y) in enumerate(PLACES):                     # pillars that are not used stand far away
            self.robot.getFromDef(f"PILLAR{k}").getField("translation").setSFVec3f([x, y if pillars else -40, 0])
        self.place()
        self.background()
        for _ in range(3):
            self.step()

    def prepare(self, every, seed):
        self.random = random.Random(seed)
        self.pause = self.SCAN * every
        self.path, self.i, self.way = fixed_path(), 0, 0.0
        self.start = self.last = self.path[0]
        self.truth, self.gaps = [self.start], [None]            # for the report: the true poses, and the average gaps of the pairs
        self.drawn = []                                         # all points of the map that the cart draws

    def step(self):
        if self.robot.step(self.dt) == -1:
            sys.exit()

    def place(self):
        x, y, a = self.path[self.i]
        self.node.getField("translation").setSFVec3f([x, y, 0])
        self.node.getField("rotation").setSFRotation([0, 0, 1, a])

    def go(self, seconds):
        """0.6 m/s, but only 0.3 m/s in the middle of the corridor, as if a cleaner were at work there."""
        speed = 0.3 if 10.0 < self.path[self.i][0] < 13.0 else 0.6
        self.way += speed * seconds
        self.i = min(len(self.path) - 1, int(round(100 * self.way)))

    def drive(self):
        """Drives on until the next scan is due. False at the end of the way."""
        self.last = self.path[self.i]
        for _ in range(int(round(1000 * self.pause / self.dt))):
            if self.i == len(self.path) - 1:
                return False
            self.step()
            self.go(self.dt / 1000)
            self.place()
        self.truth.append(self.path[self.i])
        return True

    def wheels(self):
        """The movement since the last scan, as wheel sensors would count it: 3% too long, 1 degree per metre too far to the left,
        and a random error of 1 cm. The movement to the side is exact. The cart has no such sensors, the program makes them up for experiment 6."""
        x, y, a = relative(self.last, self.path[self.i])
        return x * 1.03 + self.random.gauss(0, 0.01), y, a + radians(1.0) * hypot(x, y)

    def laser(self):
        """240 beams, 4 m, 1.5 cm noise. A list of points (x, y), seen from the cart."""
        self.lidar.enable(self.dt)
        self.step()
        self.step()
        ranges = list(self.lidar.getRangeImage())
        self.lidar.disable()
        return self.points(ranges)

    def points(self, ranges):
        n, points = len(ranges), []
        for i, r in enumerate(ranges):
            if r < 4.0:
                d, a = r + self.random.gauss(0, 0.015), pi - 2 * pi * (i + 0.5) / n
                points.append((d * cos(a), d * sin(a)))
        return points

    # ------------------------------------------------------------ the board: 940 x 330 pixels, 38 pixels per metre
    @staticmethod
    def pixel(x, y):
        return int(20 + 38 * x), int(255 - 38 * y)

    def background(self):
        b = self.board
        b.setColor(0x22303C)
        b.fillRectangle(0, 0, 940, 330)
        b.setColor(0xFFFFFF)
        b.setFont("Arial", 18, True)
        b.drawText("the map that the laser draws, and the way that the cart calculates", 14, 6)
        b.setFont("Arial", 14, True)
        b.drawText("yellow: the true way    orange: the calculated way", 14, 272)

    def show(self, points, pose):
        """The points of this scan, the calculated place, and one mark in each of the two rows."""
        self.drawn += points
        b = self.board
        b.setColor(0x9FD8DA)
        for p in points[::2]:
            b.fillRectangle(*self.pixel(*p), 2, 2)
        b.setColor(0xE4572E)
        b.fillOval(*self.pixel(pose[0], pose[1]), 3, 3)
        b.fillRectangle(self.pixel(pose[0], 0)[0] - 1, 311, 4, 9)
        b.setColor(0xF2A93B)
        b.fillRectangle(self.pixel(self.path[self.i][0], 0)[0] - 1, 296, 4, 9)
        self.step()

    def news(self, pose, gap):
        """For the control panel: the true place, the calculated place and the average gap of the pairs."""
        self.gaps.append(gap)
        x, y, _ = self.truth[-1]
        return dict(x=x, y=y, px=pose[0], py=pose[1], gap=gap)

    def report(self, poses):
        """Prints the result, writes the two paths into files and returns the line for the table of the control panel."""
        r = judge(poses, self.truth)
        inside, rooms = gaps_by_place(self.gaps, self.truth)
        print(f"{len(poses)} scans, {r['way']:.1f} m")
        print(f"  length of the corridor     {r['corridor']:5.2f} m   (true: {r['true']:.2f} m)")
        print(f"  error at the last scan     {r['end']:5.2f} m")
        print(f"  absolute error (ATE)       {r['ate']:5.2f} m   after the best fit of both paths")
        print(f"  relative error (RPE)       {r['rpe']:5.1f} %   over pieces of at least 1 m")
        print(f"  average gap of the pairs   {words(inside)} in the corridor, {words(rooms)} in the rooms")
        save("true.txt", self.truth, self.pause)
        save("estimated.txt", poses, self.pause)
        print("Saved: true.txt and estimated.txt (format TUM, for the program evo).")
        return dict(corridor=r["corridor"], end=r["end"], ate=r["ate"], rpe=r["rpe"], inside=inside)


# ---------------------------------------------------------------- the report
def fit(path, truth):
    """The best fit: turn and slide the whole path until it lies on the true one as well as possible."""
    move = best_move(list(zip(path, truth)))
    return [compose(move, p) for p in path]


def passing(path, truth, x):
    """Where is the cart on this path when it really passes the line x? Between two scans the path is taken as straight."""
    k = next(k for k in range(1, len(truth)) if truth[k][0] >= x)
    part = (x - truth[k - 1][0]) / (truth[k][0] - truth[k - 1][0])
    return tuple(path[k - 1][i] + part * (path[k][i] - path[k - 1][i]) for i in (0, 1))


def gaps_by_place(gaps, truth):
    """The average of all gaps: in the corridor, and in the two rooms. In centimetres, None if there is no gap."""
    inside, rooms = [], []
    for gap, (x, _, _) in zip(gaps, truth):
        if gap is not None:
            (inside if CORRIDOR[0] <= x <= CORRIDOR[1] else rooms).append(gap)
    return [sum(v) / len(v) if v else None for v in (inside, rooms)]


def words(gap):
    return "no pairs" if gap is None else f"{gap:.1f} cm"


def judge(path, truth):
    """How good is the path? All lengths in metres, the relative error in percent."""
    n = len(path)
    ate = sqrt(sum(distance(a, t) ** 2 for a, t in zip(fit(path, truth), truth)) / n)       # square, average, root
    way = [0.0]
    for a, b in zip(truth, truth[1:]):
        way.append(way[-1] + distance(a, b))
    pieces = []                                                 # one piece of at least 1 m behind every scan
    for i in range(n):
        j = next((k for k in range(i, n) if way[k] - way[i] >= 1.0), None)
        if j:
            wrong = relative(relative(truth[i], truth[j]), relative(path[i], path[j]))
            pieces.append(hypot(wrong[0], wrong[1]) / (way[j] - way[i]))
    rpe = 100 * sqrt(sum(p * p for p in pieces) / len(pieces))
    length, true = [distance(*(passing(p, truth, x) for x in CORRIDOR)) for p in (path, truth)]     # from one end of the corridor to the other
    return dict(way=way[-1], corridor=length, true=true,
                end=distance(path[-1], truth[-1]), ate=ate, rpe=rpe)


def save(name, poses, pause):
    """The format of the TUM data set: time, x, y, z, and four numbers for the direction (a quaternion).
    The time counts only while the cart drives. For each scan it stands still for a moment."""
    with open(os.path.join(HERE, name), "w") as f:
        for k, (x, y, a) in enumerate(poses):
            f.write(f"{k * pause:.3f} {x:.4f} {y:.4f} 0 0 0 {sin(a / 2):.6f} {cos(a / 2):.6f}\n")
