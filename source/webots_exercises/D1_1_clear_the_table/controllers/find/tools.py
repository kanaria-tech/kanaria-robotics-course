"""Camera, suction arm, display and report. You do not need to change this file."""
import random
import sys
from math import cos, hypot, pi, radians, sin, tan

from panel import box, circle, line, text

#         name, node, half length, half width, height of the top (metres), angle (radians)
THINGS = [("milk carton", "CARTON", .035, .035, .15, 0), ("tin can", "CAN", .035, .035, .10, 0),
          ("ball", "BALL", .035, .035, .07, 0), ("sugar box", "SUGAR", .05, .03, .05, .45),
          ("green cube", "CUBE_A", .03, .03, .06, 0), ("violet cube", "CUBE_B", .03, .03, .06, 0),
          ("bank card", "CARD", .0425, .0275, .004, 0)]
CUP = 0.010                                   # metres: the middle of the suction cup must be this far inside the edge of the thing
ROUND = {"CAN": 0.025, "BALL": 0.012}         # metres: round things: so far may it be from the middle. The top of the ball is curved
CAMERA, TILT = (0.0, -0.52, 0.56), 47.0       # where the camera hangs, and how far it looks down (degrees)
NOTHING, STUCK = "touched nothing", "the arm did not arrive"
NOISE = 0.0015                                # metres, at a distance of 1 metre
HOME = (0.0, 0.30, 0.45)
COLOURS = (0xE4572E, 0x0B8A8F, 0xF2A93B, 0x2E9E5B, 0x5B51B8, 0xC2407A, 0x2E70DB, 0x8A5A2B, 0x6FA8DC, 0x9BC53D)
MAP, MAP_COLOURS = "The table from above", ("act", "sense", "power", "ok", "think")     # the first five are the same


def three_random(points):
    """Three random points that are not on one line. Through a line there is more than one plane."""
    for _ in range(1000):
        a, b, c = random.sample(points, 3)
        if sum(q * q for q in normal(a, b, c)) > 1e-12:
            return a, b, c
    raise ValueError("All points are on one line, so there is no plane")


def normal(a, b, c):
    """An arrow at a right angle to the triangle abc. Its length is twice the area."""
    u, v = [b[i] - a[i] for i in range(3)], [c[i] - a[i] for i in range(3)]
    return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def plane_through(three):
    """Returns a function: how high is a point above the plane through these three points?"""
    n = normal(*three)
    size = hypot(*n) if n[2] > 0 else -hypot(*n)        # the arrow looks upwards
    n = [q / size for q in n]
    d = sum(n[i] * three[0][i] for i in range(3))
    return lambda p: n[0] * p[0] + n[1] * p[1] + n[2] * p[2] - d


def plane_near(points):
    """For the last experiment: the plane as close as possible to all these points (least squares, for a table that is nearly level).
    Returns the same kind of function as plane_through."""
    n = len(points)
    mx, my, mz = (sum(p[i] for p in points) / n for i in range(3))
    xx, xy, yy, xz, yz = (sum((p[i] - a) * (p[j] - b) for p in points)
                          for i, j, a, b in ((0, 0, mx, mx), (0, 1, mx, my), (1, 1, my, my), (0, 2, mx, mz), (1, 2, my, mz)))
    area = xx * yy - xy * xy
    if area < 1e-12:
        raise ValueError("plane_near needs at least three points that are not on one line")
    slope_x, slope_y = (xz * yy - yz * xy) / area, (yz * xx - xz * xy) / area
    size = hypot(slope_x, slope_y, 1)
    return lambda p: (p[2] - mz - slope_x * (p[0] - mx) - slope_y * (p[1] - my)) / size


def seen_by(tilt):
    """Returns a function: from a pixel (metres to the right, down and forwards) to a place on the table."""
    c, s = cos(radians(tilt)), sin(radians(tilt))
    return lambda right, down, z: (CAMERA[0] + right, CAMERA[1] + z * c - down * s, CAMERA[2] - z * s - down * c)


def touch(x, y, top, places):
    """What does the suction cup hold at this place and height?  places: node -> (x, y, z) of the things on the table.
    Returns the nearest thing, its distance from the middle in mm, and the reason why it is lost ("" if it is held)."""
    all_things = []
    for name, node, a, b, high, angle in THINGS:
        if node in places:
            dx, dy = x - places[node][0], y - places[node][1]
            px, py = dx * cos(angle) + dy * sin(angle), dy * cos(angle) - dx * sin(angle)
            beside = abs(px) > a + 0.03 or abs(py) > b + 0.03
            inside = hypot(px, py) < ROUND[node] if node in ROUND else abs(px) < a - CUP and abs(py) < b - CUP
            lost = NOTHING if beside else "too far out" if not inside else "wrong height" if abs(top - high) > 0.012 else ""
            all_things.append((beside, hypot(px, py), name, node, lost))
    if not all_things:
        return "nothing", None, 0, NOTHING
    _, distance, name, node, lost = min(all_things)
    return name, node, 1000 * distance, lost


class Robot3D:
    def __init__(self, supervisor, panel):
        self.s, self.panel, self.dt = supervisor, panel, int(supervisor.getBasicTimeStep())
        self.depth = supervisor.getDevice("depth")
        self.motor = {n: supervisor.getDevice(n) for n in "xyz"}
        self.sensor = {n: supervisor.getDevice(n + " position") for n in "xyz"}
        for q in self.sensor.values():
            q.enable(self.dt)
        self.board, self.log, self.cleared, self.load = supervisor.getDevice("board"), [], [], None
        self.node = {t[1]: supervisor.getFromDef(t[1]) for t in THINGS}
        self.drawing = [shape for t in THINGS for shape in self.outline(t)]
        panel.draw(MAP, self.drawing)
        self.go(*HOME)

    def step(self, n=1):
        for _ in range(n):
            if self.s.step(self.dt) == -1:
                sys.exit()

    def place(self):
        """Where the suction cup really is (x, y, z), read from the three position sensors."""
        return [self.sensor[n].getValue() for n in "xyz"]

    def go(self, x, y, z):
        """Moves the suction cup to a place, together with the thing that it holds. Returns whether it has arrived."""
        for name, value in zip("xyz", (x, y, z)):
            self.motor[name].setPosition(value)
        for _ in range(400):
            self.step()
            now = self.place()
            if self.load:
                node, offset = self.load
                self.node[node].getField("translation").setSFVec3f([p + o for p, o in zip(now, offset)])
            if all(abs(p - v) < 0.0008 for p, v in zip(now, (x, y, z))):
                return True
        return False

    def look(self, tilt_error):
        """One depth picture as a list of points in the frame of the table (x right, y away from the camera, z up)."""
        self.depth.enable(self.dt)
        self.step(3)
        picture = self.depth.getRangeImage()
        self.depth.disable()
        self.pixel = self.cloud(picture, self.depth.getWidth(), self.depth.getHeight(), self.depth.getFov(), tilt_error)
        return list(self.pixel)

    @staticmethod
    def cloud(picture, w, h, fov, tilt_error, seed=7):
        """From each pixel to a point (x, y, z). Returns point -> pixel. The camera looks down by TILT degrees, but the program
        calculates with TILT + tilt_error."""
        f, noise, place, pixel = w / 2 / tan(fov / 2), random.Random(seed), seen_by(TILT + tilt_error), {}
        for v in range(h):
            for u in range(w):
                z = picture[v * w + u]                                                    # metres, forwards
                if z < 2:
                    z += noise.gauss(0, NOISE * z * z)
                    p = place((u + 0.5 - w / 2) * z / f, (v + 0.5 - h / 2) * z / f, z)
                    if abs(p[0]) < 0.40 and abs(p[1]) < 0.24 and p[2] > -0.05:            # only the table
                        pixel[p] = (u, v)
        return pixel

    def show(self, points, height, tolerance, groups):
        """On the display: the picture with coloured groups, and the same points from above. In the panel: the map."""
        d, w, h = self.board, self.board.getWidth(), self.board.getHeight()
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, w, h)
        d.setFont("Arial", 13, True)
        d.setColor(0x5F6E7B)
        d.drawText("the depth picture", 8, 128)
        d.drawText("near is dark", 8, 146)
        d.drawText("your groups in the picture", 192, 6)
        d.drawText("the same points from above", 620, 6)
        colour = {p: COLOURS[i % len(COLOURS)] for i, g in enumerate(groups) for p in g}
        for p in points:
            u, v = self.pixel[p]
            table = height(p) <= tolerance
            d.setColor(colour.get(p, 0xD3DAE0 if table else 0x17212B))
            d.fillRectangle(int(192 + u * 2.5), int(24 + (v - 12) * 2.4), 3, 3)
            if not table:
                d.fillRectangle(*self.on_board(p[0], p[1]), 2, 2)
        d.setColor(0x9AA6B0)
        d.drawRectangle(*self.on_board(-0.42, 0.26), int(0.84 * 470), int(0.52 * 440))
        for i, g in enumerate(groups):
            self.drawing += [circle(100 * x, 100 * y, 0.25, MAP_COLOURS[i % len(MAP_COLOURS)]) for x, y, _ in g[::max(1, len(g) // 60)]]
        self.panel.draw(MAP, self.drawing)
        self.panel.show(above=sum(height(p) > tolerance for p in points), groups=len(groups), box=0)
        self.step(20)

    @staticmethod
    def on_board(x, y):
        return int(820 + x * 470), int(140 - y * 440)

    def outline(self, thing):
        """Where the thing really is, and its name. The map is in centimetres."""
        name, node, a, b, _, angle = thing
        x, y, _ = [100 * p for p in self.node[node].getPosition()]
        shape = circle(x, y, 100 * a, "grey") if node in ROUND else box(x, y, 200 * a, 200 * b, "grey", angle * 180 / pi)
        return shape, text(x, y - 100 * max(a, b) - 1.8 if node == "CUBE_B" else y + 100 * max(a, b) + 1.2, name)

    def pick(self, x, y, top):
        """Comes down from above at (x, y), stops at the height top, and carries what it holds into the box."""
        x, y, top = max(-0.4, min(0.4, x)), max(-0.25, min(0.25, y)), max(-0.05, min(0.2, top))      # the arm cannot leave its space
        arrived = self.go(x, y, 0.22) and self.go(x, y, top)
        self.step(30)                                        # half a second, until the arm stands still
        x, y, top = self.place()                             # from here on: where the cup is, not where it should be
        u, v = self.on_board(x, y)
        self.board.setColor(0x17212B)
        self.board.drawLine(u - 7, v, u + 7, v)
        self.board.drawLine(u, v - 7, u, v + 7)
        places = {node: self.node[node].getPosition() for node in self.node if node not in self.cleared}
        name, node, distance, lost = touch(x, y, top, places)
        lost = lost if arrived else STUCK
        u, v = 100 * x, 100 * y
        self.drawing += [line([(u - 1.2, v), (u + 1.2, v)], "ink", 3), line([(u, v - 1.2), (u, v + 1.2)], "ink", 3)]
        self.panel.draw(MAP, self.drawing)
        if lost:
            self.go(x, y, 0.30)
        else:
            offset = [p - q for p, q in zip(places[node], (x, y, top))]
            self.load, n = (node, offset), len(self.cleared)
            goal = 0.60 + 0.12 * (n % 2) - offset[0], -0.14 + 0.09 * (n // 2) - offset[1]        # the middle of the thing goes there
            if self.go(x, y, 0.30) and self.go(*goal, 0.30) and self.go(*goal, -0.31 + top):
                self.cleared.append(node)                    # only now it is in the box
                self.panel.show(box=len(self.cleared))
            else:
                lost = "the arm did not reach the box"       # the simulation puts the thing back on the table
                self.node[node].getField("translation").setSFVec3f(list(places[node]))
            self.load = None
            self.go(0.60, 0.0, 0.30)
        self.log.append((name, distance, lost))

    def report(self, all_points, above, groups):
        """Prints the result and returns it for the table of the control panel."""
        self.go(*HOME)
        print(f"{all_points} points of the table and the things, {above} of them above the table, {groups} groups")
        for name, distance, lost in self.log:
            print(f"  {name}: {f'LOST, {lost}' if lost else 'in the box'} ({distance:.0f} mm beside its middle)" if lost not in (NOTHING, STUCK)
                  else f"  {lost} (nearest: {name}, {distance:.0f} mm away)")
        missed = sum(lost in (NOTHING, STUCK) for *_, lost in self.log)
        rest = ", ".join(t[0] for t in THINGS if t[1] not in self.cleared) if self.cleared else "everything"
        print(f"{len(self.cleared)} of {len(THINGS)} things are in the box. Still on the table: {rest or 'nothing'}.")
        return {"groups": groups, "box": len(self.cleared), "farthest": max([r[1] for r in self.log if r[2] not in (NOTHING, STUCK)], default=None),
                "missed": missed, "rest": rest or "nothing"}

    def wait(self):
        while True:
            self.step()
