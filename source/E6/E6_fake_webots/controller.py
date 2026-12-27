"""A stand-in for Webots: just enough for the program of the exercise E6_who_said_drive. The cart is a point with two wheels and a round body."""
import os, sys
from math import cos, hypot, inf, pi, radians, sin, sqrt

sys.path.append(os.environ['E6_CONTROLLER'])   # at the end: the stand-in for the panel must be found first
from track import ROOM, THINGS

DT, R, B, BODY = 0.01, 0.04, 0.2, 0.115


class Wheel:
    def __init__(self):
        self.now = self.want = 0.0
    def setPosition(self, p): pass
    def setAcceleration(self, a): self.a = a
    def setVelocity(self, v): self.want = v
    def move(self):
        self.now += max(-self.a * DT, min(self.a * DT, self.want - self.now))


class Eye:
    ANGLES = [radians(a) for a in (85, 50, 22, 0, -22, -50, -85)]
    def __init__(self, robot, k): self.robot, self.angle = robot, self.ANGLES[k]
    def enable(self, dt): pass
    def getValue(self):
        q = self.robot
        ox, oy = q.x + 0.09 * cos(q.a), q.y + 0.09 * sin(q.a)
        dx, dy, best = cos(q.a + self.angle), sin(q.a + self.angle), 0.6
        for x, y, r, _ in THINGS:
            along = (x - ox) * dx + (y - oy) * dy
            side = (x - ox) * dy - (y - oy) * dx
            if along > 0 and abs(side) < r:
                best = min(best, max(0.0, along - sqrt(r * r - side * side)))
        for wall, o, d in ((ROOM[0], ox, dx), (ROOM[1], ox, dx), (ROOM[2], oy, dy), (ROOM[3], oy, dy)):
            if abs(d) > 1e-9 and (wall - o) / d > 0:
                best = min(best, (wall - o) / d)
        return best


class Contact:
    point = (0, 0, 0.05)


class Me:
    def __init__(self, robot): self.robot = robot
    def getPosition(self): return [self.robot.x, self.robot.y, 0.04]
    def getOrientation(self):
        a = self.robot.a
        return [cos(a), -sin(a), 0, sin(a), cos(a), 0, 0, 0, 1]
    def getContactPoints(self, deep): return [Contact] if self.robot.touch else []


class Display:
    def getWidth(self): return 860
    def getHeight(self): return 240
    def __getattr__(self, name): return lambda *a: None


class Supervisor:
    def __init__(self):
        self.n, self.x, self.y, self.a, self.touch = 0, 0.0, 0.0, 0.0, False
        self.left, self.right = Wheel(), Wheel()
        self.left.a = self.right.a = 40
    def getBasicTimeStep(self): return 1000 * DT
    def getTime(self): return self.n * 10 / 1000        # counted in whole steps, like Webots: the same radio messages at the same times
    def getSelf(self): return Me(self)
    def getDevice(self, name):
        if name == 'board': return Display()
        if name.startswith('eye'): return Eye(self, int(name[4:]))
        return self.left if name.startswith('left') else self.right
    def step(self, dt):
        self.n += 1
        self.left.move(); self.right.move()
        v, w = R * (self.left.now + self.right.now) / 2, R * (self.right.now - self.left.now) / B
        self.a += w * DT
        self.x += v * DT * cos(self.a)
        self.y += v * DT * sin(self.a)
        self.touch = False
        for x, y, r, _ in THINGS:
            d = hypot(self.x - x, self.y - y)
            if d < r + BODY:
                self.touch = True
                self.x, self.y = x + (self.x - x) * (r + BODY) / d, y + (self.y - y) * (r + BODY) / d
        x, y = max(ROOM[0] + BODY, min(ROOM[1] - BODY, self.x)), max(ROOM[2] + BODY, min(ROOM[3] - BODY, self.y))
        self.touch |= (x, y) != (self.x, self.y)
        self.x, self.y = x, y
        return 0
