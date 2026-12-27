"""The hall, the drive, the floor display, the map on the panel and the report. You do not need to change this file."""
import sys
from math import atan2, cos, hypot, pi, sin

CELL, NX, NY = 0.1, 60, 40                  # the grid: 60 x 40 cells of 10 cm
RADIUS = 0.13                               # the robot, metres
START, GOAL = (0.55, 0.55), (5.45, 0.55)
SPEED, AHEAD = 0.5, 0.25                    # m/s, and metres: the robot steers to the next point of the plan that is not nearer than this
SIGHT = 0.6                                 # metres: how near the box must be before the robot sees it
BOX = (2.85, 2.90, 3.25, 3.40)              # the surprise in the narrow door: x and y of two corners
WALLS = [(1.5, 0.0, 1.6, 2.8), (3.0, 1.2, 3.1, 2.9), (3.0, 3.4, 3.1, 4.0), (4.5, 0.0, 4.6, 2.6),
         (0.8, 1.5, 1.1, 1.8), (2.1, 0.0, 2.4, 0.4), (1.95, 1.7, 2.3, 2.1), (3.8, 1.7, 4.2, 2.0), (5.3, 1.5, 5.6, 1.8)]
DIRECTIONS = [(1, 0, 1.0), (-1, 0, 1.0), (0, 1, 1.0), (0, -1, 1.0),        # step in x, step in y, length in cells
              (1, 1, 2 ** 0.5), (1, -1, 2 ** 0.5), (-1, 1, 2 ** 0.5), (-1, -1, 2 ** 0.5)]


def clearance(x, y, boxes=()):
    """Distance from a point to the nearest wall or box."""
    d = min(x, y, NX * CELL - x, NY * CELL - y)
    for x0, y0, x1, y1 in WALLS + list(boxes):
        d = min(d, hypot(max(x0 - x, 0, x - x1), max(y0 - y, 0, y - y1)))
    return d


def centre(cell):
    return (cell[0] + 0.5) * CELL, (cell[1] + 0.5) * CELL


def grid(margin, fear, boxes):
    """Price of every free cell: 1, and up to 1 + fear beside a wall. A cell is blocked if its centre lies in a wall or is
    closer to a wall than the margin."""
    cost = {}
    for i in range(NX):
        for j in range(NY):
            d = round(clearance(*centre((i, j)), boxes), 6)      # rounded: many centres lie at exactly 15 or 25 cm
            if d > 0 and d >= margin:
                cost[i, j] = 1.0 + fear * max(0.0, 1 - d / 0.30)
    return cost


def guess(kind, cell, goal):
    """How far is it to the goal if there are no walls? In cells."""
    dx, dy = abs(cell[0] - goal[0]), abs(cell[1] - goal[1])
    return {"none": 0.0, "euclid": hypot(dx, dy), "manhattan": dx + dy,
            "octile": max(dx, dy) + (2 ** 0.5 - 1) * min(dx, dy)}[kind]


class Driver:
    """Moves the robot along the path: it always steers to the next point of the plan that is at least AHEAD away. No physics:
    only speed limits and a collision test."""

    def __init__(self, robot, panel, surprise):
        self.robot, self.panel, self.dt = robot, panel, int(robot.getBasicTimeStep())
        node = robot.getFromDef("CAR")
        self.pos, self.rot = node.getField("translation"), node.getField("rotation")
        self.x, self.y, self.a = *START, pi / 2
        self.goal = (int(GOAL[0] / CELL), int(GOAL[1] / CELL))
        self.driven, self.gap, self.time, self.state, self.planned = 0.0, float("inf"), 0.0, "", []
        self.real = [BOX] if surprise else []       # what really stands in the hall and is not on the map
        if surprise:
            robot.getFromDef("SURPRISE").getField("translation").setSFVec3f([3.05, 3.15, 0.15])
        self.place()

    def place(self):
        self.pos.setSFVec3f([self.x, self.y, 0])
        self.rot.setSFRotation([0, 0, 1, self.a])

    def step(self):
        if self.robot.step(self.dt) == -1:
            sys.exit()

    def cell(self):
        return int(self.x / CELL), int(self.y / CELL)

    def follow(self, path, floor, boxes):
        """Returns True if a new plan is necessary."""
        points = [centre(c) for c in path]
        self.planned.append(sum(hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(points, points[1:])))
        k = 0
        while True:
            if hypot(points[-1][0] - self.x, points[-1][1] - self.y) < 0.05:
                self.state = "arrived"
                return False
            while k < len(points) - 1 and hypot(points[k][0] - self.x, points[k][1] - self.y) < AHEAD:
                k += 1
            turn = (atan2(points[k][1] - self.y, points[k][0] - self.x) - self.a + pi) % (2 * pi) - pi
            h = self.dt / 1000
            v = SPEED * max(0.0, cos(turn)) if abs(turn) < 1.2 else 0.0       # slower in a turn, a sharp turn on the spot
            self.a += max(-4.0, min(4.0, 5 * turn)) * h
            self.x += v * cos(self.a) * h
            self.y += v * sin(self.a) * h
            self.driven += v * h
            self.time += h
            self.place()
            self.step()
            floor.trace(self.x, self.y)
            gap = clearance(self.x, self.y, self.real) - RADIUS
            self.gap = min(self.gap, gap)
            self.panel.show(x=self.x, y=self.y, gap=100 * gap, driven=self.driven)
            if gap < 0:
                self.state = "crash"
                return False
            for b in self.real:                     # the laser: it sees the box when the robot is in front of the door
                near = hypot(max(b[0] - self.x, 0, self.x - b[2]), max(b[1] - self.y, 0, self.y - b[3]))
                if b not in boxes and near < SIGHT and abs(self.y - (b[1] + b[3]) / 2) < 0.5:
                    boxes.append(b)
                    return True

    def wait(self):
        while True:
            self.step()


MAP = "The hall from above. Violet: cells the search looked at. Orange: blocked cells. Amber: the plan"


def blocks(cells, colour):
    """Neighbouring cells become one large box, so that the drawing for the panel stays small."""
    from panel import box                      # imported here, so that this file can also be used without Webots
    out, left = [], set(cells)
    for i, j in sorted(cells):
        if (i, j) in left:
            n = m = 1
            while (i + n, j) in left:
                n += 1
            while all((i + k, j + m) in left for k in range(n)):
                m += 1
            left -= {(i + a, j + b) for a in range(n) for b in range(m)}
            out.append(box(round((i + n / 2) * CELL, 3), round((j + m / 2) * CELL, 3), round(n * CELL, 3), round(m * CELL, 3), colour))
    return out


def drawing(cost=None, seen=(), path=None, boxes=()):
    """The map on the control panel."""
    from panel import box, circle, line
    every = [(i, j) for i in range(NX) for j in range(NY)]
    shapes = blocks([c for c in every if c not in cost], "act") + blocks(seen, "think") if cost is not None else []
    shapes += [line([(i * CELL, 0), (i * CELL, NY * CELL)], "grey", 0.4) for i in range(NX)]
    shapes += [line([(0, j * CELL), (NX * CELL, j * CELL)], "grey", 0.4) for j in range(NY)]
    shapes += [box((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, "ink") for x0, y0, x1, y1 in WALLS]
    shapes += [box((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, "power") for x0, y0, x1, y1 in boxes]
    shapes += [line([(0, 0), (6, 0), (6, 4), (0, 4), (0, 0)], "ink", 3), circle(*START, 0.15, "sense"), circle(*GOAL, 0.15, "ok")]
    return shapes + ([line([centre(c) for c in path], "power", 4)] if path else [])


class Floor:
    """The floor is a screen: 6 pixels for each cell. The map on the panel shows the same."""

    def __init__(self, robot, panel):
        self.d, self.p, self.panel, self.count = robot.getDevice("floor"), 6, panel, 0

    def cells(self, cells, colour):
        self.d.setColor(colour)
        for i, j in cells:
            self.d.fillRectangle(i * self.p, (NY - 1 - j) * self.p, self.p - 1, self.p - 1)

    def show(self, driver, cost, seen, path, boxes):
        self.d.setColor(0x5A6875)
        self.d.fillRectangle(0, 0, NX * self.p, NY * self.p)
        self.cells([(i, j) for i in range(NX) for j in range(NY) if (i, j) not in cost], 0xB9572F)
        self.cells(cost, 0x74828F)
        n = max(1, len(seen) // 90)
        for k in range(0, len(seen), n):            # the search, in slow motion
            self.cells(seen[k:k + n], 0x8D86D6)
            self.count += len(seen[k:k + n])
            self.panel.show(x=driver.x, y=driver.y, cells=self.count)
            driver.step()
        self.cells(path or [], 0xF2A93B)
        self.panel.draw(MAP, drawing(cost, seen, path, boxes))
        for _ in range(15):
            driver.step()

    def trace(self, x, y):
        self.d.setColor(0xFFFFFF)
        self.d.fillRectangle(int(x / CELL * self.p) - 1, int((NY - y / CELL) * self.p) - 1, 2, 2)


def report(driver, cost, searches, path):
    """Prints the result and returns it for the table of the control panel."""
    cells, planned = " + ".join(map(str, searches)), " + ".join(f"{m:.2f}" for m in driver.planned)
    if not path:
        driver.state = "robot stands in a blocked cell" if driver.cell() not in cost else "no way"
    end, result = driver.state, {"end": driver.state, "cells": sum(searches)}
    drive = ""
    if planned:                                     # there was a plan, and the robot drove
        result.update(time=driver.time, planned=planned, driven=driver.driven, gap=100 * max(0.0, driver.gap))
        drive = f"  Planned: {planned} m, driven: {driver.driven:.2f} m in {driver.time:.1f} s.  Smallest gap: {result['gap']:.0f} cm."
    print(f"{end[0].upper() + end[1:]}.  Cells looked at: {cells}.{drive}")
    return result
