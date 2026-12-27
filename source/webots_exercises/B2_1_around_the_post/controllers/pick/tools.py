"""The work cell: arm, parts, post, map and score. You do not need to change this file."""
import heapq
import random
import sys
from math import atan2, ceil, cos, degrees, floor, hypot, pi, radians, sin

from controller import Supervisor

L1, L2 = 0.30, 0.25                      # lengths of the two links
THE_POST = [0.40, 0.0, 0.025]            # x, y, radius. The place comes from pick.py
WIDTH = (0.032, 0.028)                   # half width of upper arm and forearm (with the hand)
UP, DOWN = 0.0, -0.10                    # height of the hand, relative to the arm
LIMITS = (170, 150)                      # degrees
VACUUM = 0.18                            # seconds until the suction cup holds
CUP = 0.008                              # metres: the cup must hit the part at least this well
ACCELERATION = 900                       # degrees / s^2, for the fastest joint
GRID = 5                                 # degrees: the planner searches on a grid of joint angles
HOME = (0.42 * cos(radians(75)), 0.42 * sin(radians(75)))      # the hand waits here


def forward(q):
    a, b = radians(q[0]), radians(q[0] + q[1])
    elbow = (L1 * cos(a), L1 * sin(a))
    return elbow, (elbow[0] + L2 * cos(b), elbow[1] + L2 * sin(b))


def distance_to_segment(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def clearance(q):
    """Free distance between the arm and the post in metres. Negative: collision."""
    elbow, hand = forward(q)
    return min(distance_to_segment(THE_POST, (0, 0), elbow) - WIDTH[0],
               distance_to_segment(THE_POST, elbow, hand) - WIDTH[1]) - THE_POST[2]


def far(a, b):
    """The way of the joint that has to turn more, in degrees."""
    return max(abs(b[0] - a[0]), abs(b[1] - a[1]))


def between(a, b):
    """The points on the straight line from a to b on the joint map, every quarter of a degree."""
    n = max(1, ceil(4 * far(a, b)))
    return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]


def free(a, b, margin):
    """Does the arm keep more than this distance on the whole line from a to b?"""
    return all(clearance(q) > margin for q in between(a, b))


def planner(start, goal, margin):
    """The shortest way over a grid of joint angles, then short cuts. How the search (A*) works: lecture C5."""
    def neighbours(q):
        """The points of the grid around q that the arm can reach without coming too near to the post."""
        xs, ys = ([k * GRID for k in range(ceil(v / GRID) - 1, floor(v / GRID) + 2)] for v in q)
        return [(x, y) for x in xs for y in ys if (x, y) != q and abs(x) <= LIMITS[0] and abs(y) <= LIMITS[1] and free(q, (x, y), margin)]

    before_goal = neighbours(goal)
    queue, came, cost = [(far(start, goal), start)], {start: None}, {start: 0}
    while queue:
        _, here = heapq.heappop(queue)
        if here == goal:
            break
        for q in neighbours(here) + ([goal] if here in before_goal else []):
            new = cost[here] + far(here, q)
            if new < cost.get(q, 1e9):
                cost[q], came[q] = new, here
                heapq.heappush(queue, (new + far(q, goal), q))
    else:
        print("The planner found no way. Is the margin too large?")
        return None
    path = [goal]
    while came[path[-1]] is not None:
        path.append(came[path[-1]])
    path.reverse()
    short, i = [start], 0
    while i < len(path) - 1:                 # from each point straight to the last point that can be reached
        i = max(j for j in range(i + 1, len(path)) if j == i + 1 or free(path[i], path[j], margin))
        short.append(path[i])
    return short


class Cell:
    def __init__(self, panel, elbow, speed, camera_error, seed, post):
        self.panel, self.sign = panel, 1 if elbow == "right" else -1
        self.speed, self.error, self.random = speed, camera_error, random.Random(seed)
        self.robot = Supervisor()
        self.dt = int(self.robot.getBasicTimeStep())
        self.motors = [self.robot.getDevice(n) for n in ("shoulder", "elbow", "lift")]
        self.sensors = [self.robot.getDevice(n) for n in ("q1", "q2", "z")]
        for s in self.sensors:
            s.enable(self.dt)
        self.number, self.held, self.scores, self.crash, self.closest = 0, None, [], False, None
        THE_POST[:2] = post                      # for the planner and the collisions, and now for the world:
        self.robot.getFromDef("POST").getField("translation").setSFVec3f([*post, 0.24])
        self.places, self.parts = [], []
        for i in range(6):
            u, v = (i % 2 - 0.5) * 0.07, (i // 2 - 1) * 0.07
            for sign, where in ((-1, self.parts), (1, self.places)):
                a = radians(50 * sign)
                where.append([0.42 * cos(a) + u * cos(a) - v * sin(a), 0.42 * sin(a) + u * sin(a) + v * cos(a)])
        self.nodes = [self.robot.getFromDef(f"PART{i + 1}") for i in range(6)]
        for node, p in zip(self.nodes, self.parts):
            node.getField("translation").setSFVec3f([p[0], p[1], 0.032])
        self.go_home()
        self.map = Map(self.robot.getDevice("map"), panel)
        self.start = self.part_start = self.robot.getTime()

    # ---- information
    def parts_left(self):
        return self.number < 6

    def look(self):
        """Where the camera sees the part. Each new photo has another error."""
        x, y = self.parts[self.number]
        return x + self.random.gauss(0, self.error), y + self.random.gauss(0, self.error)

    def free_place(self):
        return self.places[self.number]

    def joints(self):
        return tuple(degrees(s.getValue()) for s in self.sensors[:2])

    def inverse(self, p):
        """Two solutions: elbow to the left or to the right."""
        x, y = p
        c = max(-1.0, min(1.0, (x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2)))       # too far away: the arm is stretched
        q2 = self.sign * atan2((1 - c * c) ** 0.5, c)
        q1 = atan2(y, x) - atan2(L2 * sin(q2), L1 + L2 * cos(q2))
        return degrees((q1 + pi) % (2 * pi) - pi), degrees(q2)

    # ---- actions
    def go(self):
        if self.robot.step(self.dt) == -1:
            sys.exit()

    def go_home(self):
        for m, q in zip(self.motors, self.inverse(HOME)):
            m.setPosition(radians(q))
        self.motors[2].setPosition(UP)
        for _ in range(60):
            self.go()
        self.last = self.joints()

    def step(self, corners=()):
        """One step of the simulation. Returns False if the arm has touched the post, also between two steps.
        corners: the corners of the path that the arm has passed in this step. The test goes over them, as the arm does."""
        self.go()
        q = self.joints()
        way = [self.last, *corners, q]
        free_distance = min(clearance(p) for a, b in zip(way, way[1:]) for p in between(a, b))
        distance, self.last = max(0.0, free_distance), q
        self.closest = distance if self.closest is None else min(self.closest, distance)
        self.panel.show(shoulder=q[0], elbow=q[1], distance=distance, part=min(6, self.number + 1), delivered=sum(s[0] for s in self.scores))
        self.map.point(q)
        if self.held is not None:
            hand = forward(q)[1]
            field = self.nodes[self.held].getField("translation")
            a = radians(q[0] + q[1])
            c, s = cos(a - self.angle), sin(a - self.angle)
            field.setSFVec3f([hand[0] + c * self.offset[0] - s * self.offset[1],
                              hand[1] + s * self.offset[0] + c * self.offset[1], 0.132 + self.sensors[2].getValue()])
        return free_distance >= 0

    def move(self, path):
        """Follows the joint path. Returns False after a collision, or if there is no path.
        The faster joint speeds up and brakes with about ACCELERATION along the whole path. At a corner of the path the arm changes its
        direction at once. A real arm has to round the corner or to stop there."""
        if not path:
            return False
        self.map.path(path)
        lengths = [far(a, b) for a, b in zip(path, path[1:])]
        total, done, v, corner = sum(lengths), 0.0, 0.0, 0     # corner: how many corners the arm has passed
        dt = self.dt / 1000
        while total - done > 0.05:
            v = min(self.speed, v + ACCELERATION * dt, (2 * ACCELERATION * max(0.0, total - done)) ** 0.5)
            done = min(total, done + max(v, 1) * dt)
            rest, k = done, 0
            while k < len(lengths) - 1 and rest > lengths[k]:
                rest -= lengths[k]
                k += 1
            t = rest / lengths[k] if lengths[k] else 1
            q = [a + (b - a) * t for a, b in zip(path[k], path[k + 1])]
            for m, x in zip(self.motors, q):
                m.setPosition(radians(x))
            passed, corner = path[corner + 1:k + 1], k
            if not self.step(passed):
                self.collision()
                return False
        for m, x in zip(self.motors, path[-1]):
            m.setPosition(radians(x))
        self.step(path[corner + 1:-1])
        for _ in range(2):
            self.step()
        return True

    def collision(self):
        self.crash = True
        self.map.cross(self.joints())
        self.drop()
        for _ in range(40):
            self.step()
        self.go_home()                       # only here: a real arm is first supported, without power, and checked

    def height(self, z):
        self.motors[2].setVelocity(0.6)
        self.motors[2].setPosition(z)
        while abs(self.sensors[2].getValue() - z) > 0.0005:
            self.step()

    def lower(self):
        self.height(DOWN)

    def lift(self):
        self.height(UP)

    def suction(self, on, wait):
        t = self.robot.getTime()
        if not on:
            self.drop()
        while self.robot.getTime() - t < wait - 1e-6:
            self.step()
        if on:
            hand = forward(self.joints())[1]
            p = self.nodes[self.number].getField("translation").getSFVec3f()
            if hypot(hand[0] - p[0], hand[1] - p[1]) < CUP and wait >= VACUUM:
                self.held, self.angle = self.number, radians(sum(self.joints()))
                self.offset = p[0] - hand[0], p[1] - hand[1]

    def drop(self):
        if self.held is not None:
            p = self.nodes[self.held].getField("translation").getSFVec3f()
            self.nodes[self.held].getField("translation").setSFVec3f([p[0], p[1], 0.032 if p[2] < 0.05 else 0.02])
        self.held = None

    def next_part(self):
        if self.held is not None:            # there was no way to the teal tray: somebody puts the part back
            self.nodes[self.held].getField("translation").setSFVec3f([*self.parts[self.held], 0.032])
            self.held = None
        p = self.nodes[self.number].getField("translation").getSFVec3f()
        goal = self.places[self.number]
        good = hypot(p[0] - goal[0], p[1] - goal[1]) < 0.015 and not self.crash
        now = self.robot.getTime()
        self.scores.append((good, self.crash, now - self.part_start))
        self.map.result(self.number, good, self.crash)
        self.part_start, self.crash = now, False
        self.number += 1

    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        self.step()                          # shows the last delivered part among the live values, too
        good = sum(s[0] for s in self.scores)
        crashes = sum(s[1] for s in self.scores)
        cycle = sum(s[2] for s in self.scores) / 6
        print(f"Delivered: {good} of 6.  Collisions: {crashes}.")
        if not cycle:
            print("The arm did not move at all: there was no route.", flush=True)
            return {"delivered": good, "collisions": crashes}
        hour, distance = good / 6 * 3600 / cycle, 1000 * self.closest
        print(f"Time per part: {cycle:.2f} s.  Good parts per hour: {hour:.0f}.  Smallest distance to the post: {distance:.0f} mm.", flush=True)
        return {"delivered": good, "collisions": crashes, "seconds": cycle, "hour": hour, "distance": distance}

    def wait(self):
        while True:
            self.go()


class Map:
    """Left: all joint positions of the arm. Grey ones touch the post. Right: the score. The panel shows the same map."""

    def __init__(self, display, panel):
        self.d = d = display
        self.panel, self.paths = panel, []
        self.w, self.h = 400, d.getHeight()
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, d.getWidth(), self.h)
        d.setFont("Arial", 13, True)
        d.setColor(0xB9C3CB)
        for u in range(0, self.w, 4):
            for v in range(24, self.h, 4):
                q = u / self.w * 340 - 170, 150 - (v - 24) / (self.h - 24) * 300
                if clearance(q) <= 0:
                    d.fillRectangle(u, v, 4, 4)
        d.setColor(0x5F6E7B)
        d.drawText("elbow angle up, shoulder angle to the right", 8, 6)
        d.drawText("grey: the arm would touch the post", 416, 6)
        d.drawText("part", 416, 40)
        d.drawText("result", 470, 40)
        self.zones = joint_map(panel["MARGIN"] if panel["ROUTE"] == "planner" else 0)
        panel.draw(MAP, self.zones)

    def pixel(self, q):
        return int((q[0] + 170) / 340 * self.w), int(24 + (150 - q[1]) / 300 * (self.h - 24))

    def path(self, path):
        from panel import line
        self.paths.append(line(path, "think", 1.5))
        self.panel.draw(MAP, self.zones + self.paths)
        self.d.setColor(0x5B51B8)
        for a, b in zip(path, path[1:]):
            self.d.drawLine(*self.pixel(a), *self.pixel(b))
        for q in path:
            u, v = self.pixel(q)
            self.d.fillOval(u, v, 4, 4)

    def point(self, q):
        u, v = self.pixel(q)
        self.d.setColor(0xE4572E)
        self.d.fillRectangle(u - 1, v - 1, 3, 3)

    def cross(self, q):
        u, v = self.pixel(q)
        self.d.setColor(0xE4572E)
        for k in range(-1, 2):
            self.d.drawLine(u - 9 + k, v - 9, u + 9 + k, v + 9)
            self.d.drawLine(u - 9 + k, v + 9, u + 9 + k, v - 9)

    def result(self, number, good, crash):
        y = 66 + number * 24
        self.d.setColor(0x17212B)
        self.d.drawText(str(number + 1), 426, y)
        self.d.setColor(0x2E9E5B if good else 0xE4572E)
        self.d.drawText("delivered" if good else "collision" if crash else "lost", 470, y)


# ---------------------------------------------------------------- the joint map of the control panel
MAP = "Joint map: the whole arm is one point"


def joint_map(margin):
    """Grey: here the arm touches the post. Amber: here it is nearer than the planner allows."""
    from panel import box, line, text
    drawing = [line([(-LIMITS[0], 0), (LIMITS[0], 0)], "grey", 0.5), line([(0, -LIMITS[1]), (0, LIMITS[1])], "grey", 0.5)]
    for x in range(-LIMITS[0], LIMITS[0] + 1, GRID):
        kinds = [0 if d <= 0 else 1 if d <= margin else 2 for d in (clearance((x, y)) for y in range(-LIMITS[1], LIMITS[1] + 1, GRID))] + [None]
        first = 0
        for k in range(1, len(kinds)):
            if kinds[k] != kinds[first]:                       # one box for each piece of a column
                if kinds[first] < 2:
                    drawing.append(box(x, -LIMITS[1] + GRID * (first + k - 1) / 2, GRID, GRID * (k - first), ("grey", "power")[kinds[first]]))
                first = k
    return drawing + [text(130, -14, "shoulder"), text(26, 138, "elbow")]
