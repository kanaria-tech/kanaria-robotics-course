"""Shapes, random grasps, hand, display and report. You do not need to change this file."""
import random
import sys
from math import acos, asin, atan2, cos, degrees, hypot, pi, radians, sin

CENTRES = ((-.32, .13), (0, .13), (.32, .13), (-.32, -.13), (0, -.13), (.32, -.13))   # where the six things lie, in metres
PAD, THICK, AIR = 12.0, 10.0, 8.0                          # mm: width and thickness of a finger, free space beside the thing
WIDEST = 84.0                                              # mm: more does not fit between the fingers
MOVED, TURNED = 15, 20                                     # mm and degrees: so much in the hand, or more, counts as lost
MAP = "Six things from above, and where the fingers take them"


def circle(r, n=48):
    return [(r * cos(2 * pi * i / n), r * sin(2 * pi * i / n)) for i in range(n)]


# name, node, kilograms, outline seen from above (mm, counter-clockwise), heavy middle (mm)
THINGS = [
    ("book", "BOOK", 0.50, [(-65, -30), (65, -30), (65, 30), (-65, 30)], (0, 0)),
    ("puck", "PUCK", 0.40, circle(36), (0, 0)),
    ("hammer", "HAMMER", 0.70, [(-110, -12), (62, -12), (62, -45), (98, -45), (98, 45), (62, 45), (62, 12), (-110, 12)], (62.2, 0)),
    ("angle iron", "ANGLE", 0.45, [(-35, -35), (65, -35), (65, -5), (-5, -5), (-5, 65), (-35, 65)], (0.6, 0.6)),
    ("slice of cake", "SLICE", 0.35, [(-80, 0), (40, -39), (40, 39)], (0, 0)),
    ("nut", "NUT", 0.50, [(38.1 * cos(pi * i / 3), 38.1 * sin(pi * i / 3)) for i in range(6)], (0, 0)),
]


def inside(p, outline):
    hit = False
    for (x1, y1), (x2, y2) in zip(outline, outline[1:] + outline[:1]):
        if (y1 > p[1]) != (y2 > p[1]) and p[0] < x1 + (p[1] - y1) * (x2 - x1) / (y2 - y1):
            hit = not hit
    return hit


class Grasp:
    """Two contact points a and b on the outline, and what the program knows about them before the hand touches anything."""

    def __init__(self, a, b, normal_a, normal_b, outline, middle):
        self.a, self.b = a, b
        self.width = hypot(b[0] - a[0], b[1] - a[1])
        u = ((b[0] - a[0]) / self.width, (b[1] - a[1]) / self.width)
        lean = lambda n, s: degrees(acos(max(-1.0, min(1.0, s * (n[0] * u[0] + n[1] * u[1])))))
        self.angle = max(lean(normal_a, 1), lean(normal_b, -1))                          # degrees, the worse one of both fingers
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        self.arm = abs((middle[0] - m[0]) * u[1] - (middle[1] - m[1]) * u[0])            # mm, from the line between the fingers to the heavy middle
        corners = outline if len(outline) < 20 else []
        self.room = min([hypot(p[0] - c[0], p[1] - c[1]) for p in (a, b) for c in corners] or [40.0])   # mm, to the next corner
        self.x, self.y, self.turn = m[0], m[1], atan2(u[1], u[0])

    def moved(self, side, turn):
        """The same grasp, but the hand arrives beside the plan: at a right angle to the line between the fingers, towards you if
        side is above 0. (Along this line a small error does little harm: the fingers close anyway.) turn: the hand, seen from the thing."""
        g = Grasp.__new__(Grasp)
        g.__dict__.update(self.__dict__)
        g.x, g.y, g.turn = self.x + side * sin(turn), self.y - side * cos(turn), turn
        return g

    def lands_on(self, outline, reserve=True):
        """Would an open finger come down on the thing? A finger is 10 mm thick and 12 mm wide. Open, it is 8 to 18 mm beside the place
        where it will press. With the reserve we ask for more free space, from 5 to 20 mm: True can also mean "too near"."""
        for s in (-1, 1):
            for d in (AIR - 3, AIR, AIR + 4, AIR + 8, AIR + 12) if reserve else (AIR, AIR + 5, AIR + THICK):
                for t in (-PAD / 2, -PAD / 4, 0, PAD / 4, PAD / 2):
                    r = s * (self.width / 2 + d)
                    if inside((self.x + r * cos(self.turn) - t * sin(self.turn), self.y + r * sin(self.turn) + t * cos(self.turn)), outline):
                        return True
        return False


def candidates(outline, middle, number, seed):
    """Start somewhere on the outline, walk through the thing in a random direction, and see where you come out.
    Returns so many grasps for which the open fingers find free space, or fewer, if this thing is too wide for the hand."""
    r, n, found = random.Random(seed), len(outline), []
    edges = [(outline[i], outline[(i + 1) % n]) for i in range(n)]
    length = [hypot(q[0] - p[0], q[1] - p[1]) for p, q in edges]
    for _ in range(100 * number):
        if len(found) == number:
            break
        (p, q), t = r.choices(edges, length)[0], r.random()
        a = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
        l = hypot(q[0] - p[0], q[1] - p[1])
        inward = (-(q[1] - p[1]) / l, (q[0] - p[0]) / l)
        w = atan2(inward[1], inward[0]) + radians(r.uniform(-45, 45))
        u, best = (cos(w), sin(w)), None
        for (c, d) in edges:
            ex, ey = d[0] - c[0], d[1] - c[1]
            det = u[0] * ey - u[1] * ex
            if abs(det) < 1e-9:
                continue
            s = ((c[0] - a[0]) * ey - (c[1] - a[1]) * ex) / det
            k = ((c[0] - a[0]) * u[1] - (c[1] - a[1]) * u[0]) / det
            if s > 1.0 and 0 <= k <= 1 and (best is None or s < best[0]):
                best = (s, (-ey / hypot(ex, ey), ex / hypot(ex, ey)))
        if best is None or not 8 < best[0] < WIDEST:
            continue
        g = Grasp(a, (a[0] + best[0] * u[0], a[1] + best[0] * u[1]), inward, best[1], outline, middle)
        if not g.lands_on(outline):
            found.append(g)
    return found


class Hand:
    def __init__(self, supervisor, panel, friction, force, error):
        self.s, self.panel, self.dt, self.force, self.error = supervisor, panel, int(supervisor.getBasicTimeStep()), force, error
        contact = supervisor.getFromDef("CONTACT")
        contact.getField("coulombFriction").setMFFloat(0, friction)
        names = ("x", "y", "z", "turn", "left", "right")
        self.motor = {n: supervisor.getDevice(n) for n in names}
        self.sensor = {n: supervisor.getDevice(n + " position") for n in names}
        for q in self.sensor.values():
            q.enable(self.dt)
        self.old, self.log, self.board, self.drawing = (0.0, 0.0), [], Board(supervisor.getDevice("board")), []
        self.node, self.start = None, None                       # the thing between the fingers, and its pose when they closed
        self.step(20)

    def step(self, n=1):
        for _ in range(n):
            if self.s.step(self.dt) == -1:
                sys.exit()

    def go(self, squeeze=0, limit=700, **target):
        for n, v in target.items():
            self.motor[n].setPosition(v)
        for _ in range(limit):
            if squeeze:
                self.press(squeeze)
            self.step()
            self.panel.show(turned=self.changed()[1] if self.start else None)
            if all(abs(self.sensor[n].getValue() - v) < 0.0006 for n, v in target.items()):
                return True
        return False

    def open(self, gap):
        for n in ("left", "right"):
            self.motor[n].setAvailableForce(200)
            self.motor[n].setPosition(0.055 - gap / 2000)
            self.motor[n].setVelocity(0.5)
        self.step(50)

    def press(self, force):
        """Orders the push of both fingers. 'force' is the plan for each one. The middle part keeps them symmetric, as in a real gripper
        with one motor, and the speed part brakes them. So while the fingers move, one of them pushes more and the other one less, and
        together they push with 2 * force only when they stand still. The force at the contact is not measured."""
        now = (self.sensor["left"].getValue(), self.sensor["right"].getValue())
        speed = [(a - b) / (self.dt / 1000) for a, b in zip(now, self.old)]
        self.old, middle = now, 3000 * (now[0] - now[1])
        self.motor["left"].setForce(force - middle - 8 * speed[0])
        self.motor["right"].setForce(force + middle - 8 * speed[1])

    def pose(self, node):
        """Place of the thing seen from the hand, and its three directions."""
        p, m = node.getPosition(), node.getOrientation()
        t = self.sensor["turn"].getValue()
        x, y = p[0] - self.sensor["x"].getValue(), p[1] - self.sensor["y"].getValue()
        return (x * cos(t) + y * sin(t), y * cos(t) - x * sin(t), p[2] - self.sensor["z"].getValue()), m

    def changed(self):
        """How far has the thing moved (mm) and turned (degrees) in the hand since the fingers closed? The hand itself does not turn."""
        (p0, m0), (p1, m1) = self.start, self.pose(self.node)
        trace = sum(m0[j] * m1[j] for j in range(9))
        return 1000 * hypot(*(b - a for a, b in zip(p0, p1))), degrees(acos(max(-1.0, min(1.0, (trace - 1) / 2))))

    def try_it(self, i, grasps, grasp):
        """Takes thing number i with this grasp, lifts it, shakes it and puts it down again."""
        name, def_name, mass, outline, middle = THINGS[i]
        self.panel.show(thing=name)
        if grasp is None:
            return self.note(i, name, grasp, "LOST", "no grasp found")
        self.node = node = self.s.getFromDef(def_name)
        place, rotation = node.getPosition(), node.getField("rotation").getSFRotation()
        lie = rotation[3] * (1 if rotation[2] > 0 else -1)
        turn = (grasp.turn + lie + pi / 2) % pi - pi / 2                                 # of the hand, between -90 and 90 degrees
        g = grasp.moved(self.error, turn - lie)
        x, y = g.x / 1000, g.y / 1000
        blocked = g.lands_on(outline)
        gap = AIR if blocked else 0.0                                                    # the drawing shows the open fingers if they find no space
        self.board.draw(i, grasp, g, gap)
        self.drawing += on_map(i, grasps, grasp, g, gap)
        self.panel.draw(MAP, self.drawing)
        if blocked:
            return self.note(i, name, grasp, "LOST", "a finger would land on it" if g.lands_on(outline, reserve=False) else "a finger would come too near")
        self.open(g.width + 2 * AIR)
        above = self.go(x=place[0] + x * cos(lie) - y * sin(lie), y=place[1] + x * sin(lie) + y * cos(lie), turn=turn, z=-0.09)
        if not above or not self.go(z=-0.2):
            self.note(i, name, grasp, "LOST", "the hand did not arrive")
            self.open(100)
            self.go(z=-0.09)
            return
        self.old = (self.sensor["left"].getValue(), self.sensor["right"].getValue())
        for n in ("left", "right"):
            self.motor[n].setAvailableForce(400)
        for _ in range(90):
            self.press(self.force)
            self.step()
        self.start = self.pose(node)
        lifted = self.go(squeeze=self.force, z=-0.09)
        home = self.sensor["x"].getValue()
        for k in range(4):                                                               # shake it: four times a quarter of a second
            self.go(squeeze=self.force, limit=60, x=home + (0.03 if k % 2 else -0.03))
        self.go(squeeze=self.force, x=home)
        moved, turned = self.changed()
        self.start = None
        if moved > 50:
            self.note(i, name, grasp, "LOST", "it fell")
        elif not lifted or node.getPosition()[2] < place[2] + 0.05:
            self.note(i, name, grasp, "LOST", "the hand did not lift it")
        elif turned >= TURNED:
            self.note(i, name, grasp, "LOST", f"it hangs crooked, turned by {turned:.1f} degrees")
        elif moved >= MOVED:
            self.note(i, name, grasp, "LOST", f"it moved by {moved:.1f} mm in the hand")
        else:
            self.note(i, name, grasp, "held", f"turned by {turned:.1f} degrees")
        self.go(squeeze=self.force, z=-0.197)
        self.open(100)
        self.go(z=-0.09)

    def note(self, i, name, g, result, why):
        self.log.append((name, result))
        self.board.result(i, name, result)
        self.drawing += name_on_map(i, name, result)
        self.panel.draw(MAP, self.drawing)
        self.panel.show(held=sum(r == "held" for _, r in self.log))
        numbers = f"angle {g.angle:3.0f}   arm {g.arm:3.0f} mm   room {g.room:3.0f} mm   " if g else ""
        print(f"{name:14s} {numbers}{result:5s} {why}")

    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        self.panel.show(thing="finished")
        lost = [name for name, result in self.log if result != "held"]
        print(f"{len(self.log) - len(lost)} of {len(self.log)} things are held.")
        return {"held": len(self.log) - len(lost), "lost": ", ".join(lost) or "nothing"}

    def wait(self):
        while True:
            self.step()


# ---------------------------------------------------------------- the map of the control panel, in centimetres
def spot(i, p):
    """Place on the map of point p (mm) of thing i: three columns and two rows."""
    return 26.0 * (i % 3 - 1) + p[0] / 10, 10.5 - 21.0 * (i // 3) + p[1] / 10


def on_map(i, grasps, wanted, real, gap):
    """Outline, forty of the random grasps, the winner with both fingers, and the heavy middle. gap: mm between a finger and its place of contact."""
    from panel import box, circle, line
    outline, middle = THINGS[i][3], THINGS[i][4]
    few = [line([spot(i, g.a), spot(i, g.b)], "grey", 0.5) for g in grasps[:40]]
    r = real.width / 2 + gap + THICK / 2
    fingers = [box(*spot(i, (real.x + s * r * cos(real.turn), real.y + s * r * sin(real.turn))), THICK / 10, PAD / 10, "sense", degrees(real.turn)) for s in (-1, 1)]
    return few + [line([spot(i, p) for p in outline + outline[:1]], "ink", 1.5), line([spot(i, wanted.a), spot(i, wanted.b)], "act", 3),
                  *fingers, circle(*spot(i, middle), 0.35, "ink")]


def name_on_map(i, name, result):
    from panel import text
    x, y = spot(i, (0, 0))
    return [text(x, y - 7.6, f"{name}: {result}")]


class Board:
    """The six things from above, with the chosen grasp."""

    def __init__(self, display):
        self.d, self.w, self.h = display, display.getWidth(), display.getHeight()
        display.setColor(0xF1F4F6)
        display.fillRectangle(0, 0, self.w, self.h)
        display.setFont("Arial", 14, True)
        for i in range(6):
            display.setColor(0xFFFFFF)
            display.fillRectangle(8 + i * 176, 8, 168, 168)

    def at(self, i, p):
        return int(92 + i * 176 + 0.72 * p[0]), int(92 - 0.72 * p[1])

    def draw(self, i, wanted, real, gap):
        d, outline, middle = self.d, THINGS[i][3], THINGS[i][4]
        q = [self.at(i, p) for p in outline]
        d.setColor(0xD3DAE0)
        d.fillPolygon([p[0] for p in q], [p[1] for p in q])
        for s in (-1, 1):
            r, c, k = s * (real.width / 2 + gap + THICK / 2), cos(real.turn), sin(real.turn)
            corner = [self.at(i, (real.x + (r + e) * c - t * k, real.y + (r + e) * k + t * c)) for e, t in ((-5, -6), (5, -6), (5, 6), (-5, 6))]
            d.setColor(0x0B8A8F)
            d.fillPolygon([p[0] for p in corner], [p[1] for p in corner])
        a, b = self.at(i, wanted.a), self.at(i, wanted.b)
        d.setColor(0xE4572E)
        d.drawLine(a[0], a[1], b[0], b[1])
        m = self.at(i, middle)
        d.setColor(0x17212B)
        d.fillOval(m[0], m[1], 4, 4)

    def result(self, i, name, result):
        self.d.setColor(0x17212B)
        self.d.drawText(name, 14 + i * 176, 182)
        self.d.setColor(0x2E9E5B if result == "held" else 0xE4572E)
        self.d.drawText(result, 14 + i * 176, 202)
