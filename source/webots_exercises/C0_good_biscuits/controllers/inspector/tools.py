"""The biscuit factory: belt, sun, hood, boxing glove, tray and bin, the pictures at the top of the window, and the report.
You do not need to change this file. Nothing in this world has weight or friction: this program moves the biscuits."""
import sys
from math import cos, pi, sin

import bakery
from controller import Supervisor
from panel import box, circle, line, text
from vision import HEIGHT, WIDTH, Picture

GAP, STEPS = 0.2, 25                           # metres between two places on the belt, and time steps from one place to the next
STOP = 5                                       # time steps: the belt stands still for each picture
START, GLOVE, END = -0.8, 0.272, 0.584         # metres along the belt. The camera is at 0
TRAY, BIN = (0.655, -0.20, 7, 8), (-0.02, -0.41, 10, 4)       # first slot x, y, columns, rows. The same places stand in the world
SUNSHINE = 315.0
KINDS = {"good": "a good one", "pair": "two good ones", "burnt": "burnt", "broken": "broken", "bite": "with a bite"}
HISTOGRAM, MEASURED = "Last picture: how many pixels have which number?", "Largest thing at each place: area and brightness"


def sun_at(place, hood=False):
    """Where the lamp of the sun stands: during the shift its patch of light wanders over the belt. It cannot get under the hood.
    (The light of Webots has no shadow here, because shadows can be switched off in Webots. The patch simply ends at the hood.)"""
    d, edge = (0.35, -0.45, -0.82), -0.075 + 0.14 * place / 59 if not hood else -0.137
    k = 3 / (d[0] ** 2 + d[1] ** 2 + d[2] ** 2) ** 0.5
    return [edge - 0.33 - k * d[0], -k * d[1], -k * d[2]]


class Factory:
    def __init__(self, panel, light, exposure, shift):
        self.panel, self.exposure, self.number = panel, exposure, shift
        self.r = r = Supervisor()
        self.dt = int(r.getBasicTimeStep())
        self.camera = r.getDevice("camera")
        self.camera.enable(self.dt)
        self.places = bakery.shift(shift)
        self.shop = r.getFromDef("SHOP").getField("children")
        for i, place in enumerate(self.places):
            for node in bakery.nodes(place, f"P{i}"):
                self.shop.importMFNodeFromString(-1, node)
            place["biscuit"], place["crumb"] = (r.getFromDef(f"P{i}{s}").getField("translation") for s in ("", "_CRUMBS"))
            place["turn"], place["where"], place["fly"] = r.getFromDef(f"P{i}").getField("rotation"), "belt", 0
        self.glove = r.getFromDef("GLOVE").getField("translation")
        self.glove_home, self.punch = self.glove.getSFVec3f(), 99
        self.sun, self.hood = None, light == "hood"
        if light != "morning":
            r.getFromDef("SUN").getField("intensity").setSFFloat(SUNSHINE)
            self.sun = r.getFromDef("SUN").getField("location")
        if self.hood:
            r.getFromDef("HOOD").getField("translation").setSFVec3f([0, 0, 0])
        self.board = Board(r.getDevice("board"))
        self.now, self.count = -1, round(START / GAP * STEPS)                    # the belt has moved by 'count' steps since place 0 was under the camera
        self.thrown = self.passed = self.boxed = self.binned = 0
        self.good = sum(p["count"] for p in self.places if p["good"])
        self.bad = sum(not p["good"] for p in self.places)
        self.wrong, self.dots = {}, []
        self.move()

    # ------------------------------------------------------------ the world
    def step(self):
        if self.r.step(self.dt) == -1:
            sys.exit()

    def next_place(self):
        """Runs the belt until the next biscuit is under the camera. False: the shift is over."""
        self.now += 1
        last = self.now == len(self.places)
        goal = self.now * STEPS if not last else 10 ** 9
        while self.count < goal and not (last and all(p["where"] in ("tray", "bin") for p in self.places)):
            self.count += 1
            self.move()
            self.step()
        if last:
            return False
        for _ in range(STOP):                                                    # the belt stands still, so the picture is sharp
            self.move()
            self.step()
        return True

    def take_picture(self):
        return Picture(self.camera.getImage(), self.exposure, 1000 * self.number + self.now)

    def move(self):
        """Puts everything where it belongs in this time step."""
        belt = self.count * GAP / STEPS
        if self.sun:
            self.sun.setSFVec3f(sun_at(max(0.0, min(59.0, belt / GAP)), self.hood))
        for i, p in enumerate(self.places):
            x = belt - GAP * i
            if x < START or p["where"] in ("tray", "bin") and x > END + GAP:
                continue
            p["crumb"].setSFVec3f([x, 0, 0] if x < END else [0, 0, -5])          # crumbs fall off at the end of the belt
            if p["where"] == "belt":
                p["biscuit"].setSFVec3f([x, 0, 0])
                if not p.get("keep", True) and x >= GLOVE - 1e-6:
                    self.punch, p["where"] = 0, "to the bin"
                    p["from"], p["to"] = (x, 0.0), self.slot(BIN, self.binned, -0.090, p)
                    self.binned += 1
                elif x >= END - 1e-6:
                    p["where"] = "to the tray"
                    p["from"], p["to"] = (x, 0.0), self.slot(TRAY, self.boxed, -0.054, p)
                    self.boxed += 1
            elif p["where"] not in ("tray", "bin"):
                p["fly"] += 1
                bin_ = p["where"] == "to the bin"
                t = max(0.0, min(1.0, (p["fly"] - (4 if bin_ else 0)) / 22))
                (x0, y0), (x1, y1, z1) = p["from"], p["to"]
                p["biscuit"].setSFVec3f([x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, z1 * t * t + (0.5 if bin_ else 0.25) * t * (1 - t)])
                if bin_:
                    p["turn"].setSFRotation([0.6, 0, 0.8, 4 * pi * t])
                if t == 1:
                    p["turn"].setSFRotation([0, 0, 1, 0])
                    p["where"] = "bin" if bin_ else "tray"
                    self.judge(i, p)
        self.punch += 1
        out = 0.17 * max(0.0, 1 - abs(self.punch - 5) / 5)
        self.glove.setSFVec3f([self.glove_home[0], self.glove_home[1] - out, self.glove_home[2]])

    def slot(self, where, n, z, place):
        """The next free slot of the tray or the bin. If it is full, a second layer begins. Pairs need more room, so they lie on top."""
        x, y, columns, rows = where
        layer, n = divmod(n, columns * rows)
        _, px, py, _, _ = place["pieces"][0]
        mx, my = (px, py) if place["count"] == 1 else [sum(q[k] for q in place["pieces"]) / 2 for k in (1, 2)]
        return x + 0.066 * (n % columns) - mx / 1000, y + 0.066 * (n // columns) - my / 1000, z + 0.009 * (layer + (place["count"] == 2))

    def judge(self, i, p):
        """The simulator knows the truth. A mistake gets a red plate."""
        ok = p["good"] == (p["where"] == "tray")
        if not ok:
            self.wrong[i] = p["kind"]
            x, y, z = p["to"]
            for _, px, py, _, _ in p["pieces"]:
                self.shop.importMFNodeFromString(-1, "Pose { translation %.4f %.4f %.4f children [ Shape { appearance PBRAppearance { baseColor 0.89 0.1 0.05 roughness 0.8 metalness 0 emissiveColor 0.45 0 0 } geometry Cylinder { radius 0.0365 height 0.002 subdivision 28 } } ] }" % (x + px / 1000, y + py / 1000, z))
            if p["good"]:
                self.thrown += p["count"]
            else:
                self.passed += 1

    # ------------------------------------------------------------ the decision
    def sort(self, keep, picture, values, threshold, raw, white, things):
        """Remembers the decision for the glove, and shows all steps."""
        p = self.places[self.now]
        p["keep"] = keep = bool(keep)
        self.board.show(picture, values, threshold, raw, white, things, keep, self.now + 1, len(self.places))
        t = things[0] if things else None
        p["thing"], p["found"] = t, len(things)
        self.dots.append((min(t.area, 6200) if t else 60, t.light if t else 4, p["good"], keep))          # larger things at the right edge, nothing found: in the corner
        self.panel.draw(HISTOGRAM, histogram(values, threshold))
        self.panel.draw(MEASURED, scatter(self.dots, self.panel["SMALLEST"], self.panel["DARKEST"]))
        done = self.places[:self.now + 1]
        self.panel.show(place=self.now + 1, thrown=sum(q["count"] for q in done if q["good"] and not q["keep"]), passed=sum(not q["good"] and q["keep"] for q in done))

    # ------------------------------------------------------------ the report
    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        bad = {k: sum(v == k for v in self.wrong.values()) for k in ("burnt", "broken", "bite")}
        which = ", ".join(f"{n} {KINDS[k]}" for k, n in bad.items() if n) or "none"
        print(f"Good biscuits: {self.good}. Thrown away: {self.thrown}.")
        print(f"Bad biscuits: {self.bad}. In the tray: {self.passed} ({which}).")
        print(f"Cost of the mistakes: {self.thrown + 10 * self.passed} (a good one in the bin costs 1, a bad one in the tray costs 10)")
        for i in sorted(self.wrong)[:10]:
            t, where = self.places[i]["thing"], "in the bin" if self.places[i]["good"] else "in the tray"
            print(f"  Mistake at place {i + 1}: {KINDS[self.wrong[i]]}, {where}. " + (f"Things counted: {self.places[i]['found']}. The largest: area {t.area:.0f} mm2, light {t.light:.0f}, full {t.full:.4f}" if t else "The program found nothing"))
        if len(self.wrong) > 10:
            print(f"  and {len(self.wrong) - 10} more places")
        print("End of the report")
        return {"thrown": self.thrown, "passed": self.passed, "which": which, "cost": self.thrown + 10 * self.passed}


# ---------------------------------------------------------------- the two diagrams of the control panel
def histogram(values, threshold):
    """Hills of the last picture. One bar stands for 5 neighbouring numbers. What is higher than 400 is cut off. Numbers below -150 stand at the left edge."""
    count = {}
    for v in values:
        v = max(v, -150)
        count[v // 5] = count.get(v // 5, 0) + 1
    points, last = [], None
    for k in sorted(count):
        if last is None or k > last + 1:
            points += [(5 * (last + 1), 0), (5 * k, 0)] if last is not None else [(5 * k, 0)]
        points += [(5 * k, min(count[k], 400)), (5 * k + 5, min(count[k], 400))]
        last = k
    return [line(points + [(5 * last + 5, 0)], "sense", 2), line([(threshold + 0.5, 0), (threshold + 0.5, 400)], "act", 2), text(threshold + 0.5, 415, "threshold", "act")]


def scatter(dots, smallest, darkest):
    out = [line([(smallest, 0), (smallest, 255)], "act", 2)] if smallest else []
    out += [line([(0, darkest), (6300, darkest)], "act", 2)] if darkest else []
    for area, light, good, keep in dots:
        out.append(circle(area, light, 45, "ok" if good else "ink", filled=good))
        if good != keep:
            out.append(circle(area, light, 95, "act", filled=False))
    return out


# ---------------------------------------------------------------- the pictures at the top of the window
INK, PAPER, SOFT, OK, ACT = 0x17212B, 0xF1F4F6, 0x5F6E7B, 0x2E7D32, 0xC63F1A
THING = ((0x0B, 0x8A, 0x8F), (0x5B, 0x51, 0xB8), (0xF2, 0xA9, 0x3B), (0xE4, 0x57, 0x2E))


class Board:
    """Four pictures, twice as large as the camera takes them: picture, one number for each pixel, black and white, things."""

    def __init__(self, display):
        self.d = d = display
        d.setFont("Arial", 14, True)
        self.fill(PAPER, 0, 0, d.getWidth(), d.getHeight())

    def fill(self, colour, x, y, w, h):
        self.d.setColor(colour)
        self.d.fillRectangle(x, y, w, h)

    def write(self, words, x, y, colour=INK):
        self.d.setColor(colour)
        self.d.drawText(words, x, y)

    def paste(self, pixels, x, y):
        """pixels: 4 bytes (blue, green, red, 255) for each pixel. Each pixel becomes 2 x 2."""
        rows = []
        for i in range(0, WIDTH * HEIGHT, WIDTH):
            row = b"".join([p + p for p in pixels[i:i + WIDTH]])
            rows += [row, row]
        image = self.d.imageNew(b"".join(rows), self.d.BGRA, 2 * WIDTH, 2 * HEIGHT)
        self.d.imagePaste(image, x, y, False)
        self.d.imageDelete(image)

    def show(self, picture, values, threshold, raw, white, things, keep, number, of):
        x = [134 + 266 * i for i in range(4)]
        self.fill(PAPER, 0, 98, 130, 142)
        self.fill(PAPER, 130, 0, 1070, 22)
        self.fill(PAPER, 130, 216, 1070, 24)
        colour = values is not picture.brightness
        for i, words in enumerate(("1  picture", "2  red minus blue" if colour else "2  brightness", f"3  white: above {threshold}", "4  things")):
            self.write(words, x[i], 3)
        self.write("camera", 6, 102, SOFT)
        self.write(f"{number} of {of}", 6, 124)
        self.write("into the tray" if keep else "GLOVE!", 6, 160, OK if keep else ACT)
        self.paste([bytes((b, g, r, 255)) for r, g, b in zip(picture.red, picture.green, picture.blue)], x[0], 22)
        grey = [bytes((v, v, v, 255)) for v in range(256)]
        self.paste([grey[max(0, min(255, v + 128))] for v in values] if colour else [grey[v] for v in values], x[1], 22)
        self.paste(self.dots(raw), x[2], 22)
        pixels = self.dots(white, bytes((130, 120, 110, 255)))
        for i, t in enumerate(things):
            r, g, b = THING[min(i, 3)]
            for y, first, last in t.runs:
                pixels[y * WIDTH + first:y * WIDTH + last + 1] = [bytes((b, g, r, 255))] * (last - first + 1)
        self.paste(pixels, x[3], 22)
        words = "nothing found" if not things else f"{things[0].area:,.0f} mm\u00b2, light {things[0].light:.0f}, full {100 * things[0].full:.0f}%"
        self.write(words, x[3], 220)
        if len(things) > 1:
            self.write(f"{len(things)} things", x[2], 220, ACT)

    @staticmethod
    def dots(rows, one=bytes((255, 255, 255, 255)), zero=bytes((30, 24, 18, 255))):
        return [one if c == "1" else zero for row in rows for c in bin(row)[2:].zfill(WIDTH)]
