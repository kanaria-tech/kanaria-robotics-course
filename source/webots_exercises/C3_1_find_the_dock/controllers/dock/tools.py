"""Finding markers, driving, drawing. You do not need to change this file, but read find_tags(): it is short."""
import re
import sys
from math import atan2, cos, degrees, hypot, sin

W, H = 320, 240
CODES = {3: "1001100101000110", 7: "1100010011110010"}        # 4 x 4 bits, from the public ArUco dictionary
PLACES = {3: (2.789, -0.95), 7: (2.854, 0.35)}                # metres: the middle of the black squares in the room


class Tag:
    def __init__(self, number, corners):
        self.number, self.corners = number, corners            # top left, top right, bottom right, bottom left
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = corners
        self.height_left, self.height_right = y3 - y0 + 1, y2 - y1 + 1
        self.height = (self.height_left + self.height_right) / 2
        self.u = (x0 + x1 + x2 + x3) / 4


def find_tags(picture):
    """1. make it black and white  2. find dark blobs  3. find four corners  4. read the bits"""
    grey = picture[1::4]                                       # blue, green, red, empty: green alone is enough here
    count = [grey.count(v) for v in range(256)]
    limit = threshold(count)
    dark = grey.translate(bytes(1 if v < limit else 0 for v in range(256)))
    blobs, above = {}, []                                      # number of a blob: its runs (first pixel, last pixel, row)
    for y in range(H):
        row = []
        for m in re.finditer(b"\x01+", dark[y * W:(y + 1) * W]):          # one run of dark pixels in this row
            a, b = m.start(), m.end() - 1
            touching = {n for c, d, n in above if c <= b + 1 and d >= a - 1}
            number = min(touching, default=y * W + a)
            runs = blobs.setdefault(number, [])
            for n in touching - {number}:                      # two blobs meet here: from now on they are one
                runs += blobs.pop(n)
                above = [(c, d, number if k == n else k) for c, d, k in above]
                row = [(c, d, number if k == n else k) for c, d, k in row]
            runs.append((a, b, y))
            row.append((a, b, number))
        above = row
    tags = []
    for runs in blobs.values():
        points = [(a, y) for a, b, y in runs] + [(b, y) for a, b, y in runs]
        if len(runs) < 12 or max(p[0] for p in points) - min(p[0] for p in points) < 10:
            continue
        corners = [min(points, key=lambda p: p[0] + p[1]), max(points, key=lambda p: p[0] - p[1]),
                   max(points, key=lambda p: p[0] + p[1]), min(points, key=lambda p: p[0] - p[1])]
        code = read_bits(grey, corners, limit)
        for number, wanted in CODES.items():
            if code == wanted:
                tags.append(Tag(number, corners))
    return tags


def threshold(count):
    """The method of Otsu: the limit that separates dark and bright pixels best."""
    total, everything = sum(count), sum(i * c for i, c in enumerate(count))
    best, limit, n, s = -1.0, 128, 0, 0
    for i, c in enumerate(count):
        n, s = n + c, s + i * c
        if 0 < n < total:
            gap = (everything - s) / (total - n) - s / n
            if n * (total - n) * gap * gap > best:
                best, limit = n * (total - n) * gap * gap, i + 1
    return limit


def read_bits(grey, corners, limit):
    """Looks at the centre of 6 x 6 fields. The outer ring must be black."""
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = corners
    sx, sy = x0 - x1 + x2 - x3, y0 - y1 + y2 - y3              # perspective of a square
    ax, ay, bx, by = x1 - x2, y1 - y2, x3 - x2, y3 - y2
    det = ax * by - ay * bx
    if abs(det) < 1:
        return ""
    g, h = (sx * by - sy * bx) / det, (ax * sy - ay * sx) / det
    fields = []
    for r in range(6):
        for c in range(6):
            u, v = (c + 0.5) / 6, (r + 0.5) / 6
            w = g * u + h * v + 1
            x = int(((x1 - x0 + g * x1) * u + (x3 - x0 + h * x3) * v + x0) / w + 0.5)
            y = int(((y1 - y0 + g * y1) * u + (y3 - y0 + h * y3) * v + y0) / w + 0.5)
            if not (0 <= x < W and 0 <= y < H):
                return ""
            fields.append(1 if grey[y * W + x] >= limit else 0)
    ring = [fields[r * 6 + c] for r in range(6) for c in range(6) if r in (0, 5) or c in (0, 5)]
    return "" if any(ring) else "".join(str(fields[r * 6 + c]) for r in range(1, 5) for c in range(1, 5))


class Drive:
    """Wheels, camera, clock, and the true place of the robot. Only the simulator knows this place: it is for the report."""

    def __init__(self, robot, number):
        self.robot, self.dt, self.time, self.goal, self.before_turning = robot, 64, 0.0, PLACES[number], None
        self.number = number
        self.camera = robot.getDevice("camera")
        self.camera.enable(self.dt)
        self.motors = [robot.getDevice(s + " motor") for s in ("left", "right")]
        for m in self.motors:
            m.setPosition(float("inf"))
        self.go(0, 0)
        self.step()
        self.step()

    def go(self, v, w):
        self.motors[0].setVelocity((v - 0.1 * w) / 0.04)
        self.motors[1].setVelocity((v + 0.1 * w) / 0.04)

    def towards(self, point, marker, rest):
        """Steer to a point, but never more than 20 degrees away from the marker: it has to stay in the picture.
        point, marker: (metres ahead, metres to the left). rest: distance that is left, it sets the speed."""
        self.before_turning = None
        seen = atan2(marker[1], marker[0])
        direction = max(seen - 0.35, min(seen + 0.35, atan2(point[1], max(point[0], 0.05))))
        v = max(0.04, min(0.30, 0.8 * rest))
        w = max(-0.8, min(0.8, 2.0 * direction))
        self.go(v if abs(w) < 0.7 else 0.4 * v, w)

    def turn(self, w):
        """Turn on the spot. The report uses the place where the robot stood before."""
        self.before_turning = self.before_turning or self.place()
        self.go(0, w)

    def stop(self):
        self.go(0, 0)

    def step(self):
        self.time += self.dt / 1000
        if self.robot.step(self.dt) == -1:
            sys.exit()
        return True

    def picture(self):
        return self.camera.getImage()

    def place(self):
        """x, y, heading of the robot in the room (metres, radians; 0: looks straight at the wall)."""
        x, y, _ = self.robot.getSelf().getPosition()
        m = self.robot.getSelf().getOrientation()
        return x, y, atan2(m[3], m[0])

    def truth(self, forward=None, left=0.0):
        """For the panel: the true place, the true distance ahead, and where in the room the calculated marker stands."""
        x, y, a = self.place()
        u, v = x + 0.10 * cos(a), y + 0.10 * sin(a)            # the camera is 10 cm in front of the wheels
        news = {"x": x, "y": y, "real": (self.goal[0] - u) * cos(a) + (self.goal[1] - v) * sin(a), "mx": None, "my": None}
        if forward is not None:
            news.update(mx=u + forward * cos(a) - left * sin(a), my=v + forward * sin(a) + left * cos(a))
        return news

    def wait(self):
        while True:
            self.step()


def set_light(robot, amount):
    lamp = robot.getFromDef("LAMP")
    lamp.getField("intensity").setSFFloat(1.4 * amount)
    lamp.getField("ambientIntensity").setSFFloat(0.6 * amount)


def report(drive, seen, lost, parked):
    """Prints the result and returns it for the table of the control panel.
    seen: the marker was found at least once. lost: it is not in the last picture. parked: the program has stopped the robot."""
    seconds = drive.time
    for _ in range(10):                                        # until the robot stands still
        drive.step()
    x, y, a = drive.place() if parked else drive.before_turning or drive.place()
    distance = hypot(drive.goal[0] - x - 0.10 * cos(a), drive.goal[1] - y - 0.10 * sin(a))
    beside, turned = abs(y - drive.goal[1]), abs(degrees(a))
    good = abs(distance - 0.30) < 0.02 and beside < 0.03 and turned < 5
    if not seen:
        print(f"Marker {drive.number} was never found. Time: {seconds:.0f} s")
        return {"end": "marker never found", "time": seconds}
    if lost:
        end, words = "lost the marker", f"Lost marker {drive.number} from the picture."
    elif not parked or not good:
        end, words = "not docked", "Not docked. (Needed: 28 to 32 cm, less than 3 cm, less than 5 degrees, marker 7)"
    elif drive.number != 7:
        end, words = "at the shelf", "Not docked: well parked, but this is the shelf and not the charging station."
    else:
        end, words = "docked", "DOCKED."
    print(f"Real distance from the camera to marker {drive.number}: {100 * distance:.0f} cm (wanted: 30 cm)")
    print(f"Beside the middle line: {100 * beside:.0f} cm.  Turned away: {turned:.0f} degrees.  Time: {seconds:.0f} s")
    print(words)
    return {"end": end, "distance": 100 * distance, "beside": 100 * beside, "turned": turned, "time": seconds}


class Board:
    """The first 320 pixels stay free: Webots shows the picture of the camera there."""

    def __init__(self, robot):
        self.d = d = robot.getDevice("board")
        d.setFont("Arial", 13, True)
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, d.getWidth(), d.getHeight())
        d.setColor(0x5F6E7B)
        d.drawText("the room from above", 550, 8)
        for (x, y), colour in ((PLACES[7], 0x2E9E5B), (PLACES[3], 0xB57A3B)):
            u, v = self.place(x, y)
            d.setColor(colour)
            d.fillRectangle(u, v - 11, 7, 22)

    @staticmethod
    def place(x, y):
        return int(556 + 88 * x), int(108 - 88 * y)

    def show(self, drive, tags, words):
        """Middle: the markers that were found in the picture (smaller). Right: the way of the robot."""
        d = self.d
        d.setColor(0xF1F4F6)
        d.fillRectangle(330, 0, 210, H)
        d.setColor(0x5F6E7B)
        d.drawText("found in the picture", 340, 8)
        d.fillRectangle(340, 28, 192, 144)
        for tag in tags:
            d.setColor(0xFFFFFF)
            p = [(340 + int(0.6 * a), 28 + int(0.6 * b)) for a, b in tag.corners]
            for (a, b), (c, e) in zip(p, p[1:] + p[:1]):
                d.drawLine(a, b, c, e)
                d.drawLine(a + 1, b, c + 1, e)
            d.drawText(str(tag.number), p[1][0] + 4, p[1][1] - 6)
        d.setColor(0xE4572E)
        d.drawText(words, 340, 184)
        d.drawText(", ".join(f"{t.number}: {t.height:.0f} pixels high" for t in tags[:2]) or "no marker", 340, 206)
        u, v = self.place(*drive.place()[:2])
        d.fillRectangle(u - 1, v - 1, 3, 3)
