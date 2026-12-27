"""The objects, the drawings and the table at the end. You do not need to change this file."""
from math import radians

from panel import box, circle, line, text
from panel_setup import MAP, panel

# name, place along the way in metres, does it stand in front of the wall?
STATIONS = [("wooden box", 0.5, True), ("glass pane", 1.3, True), ("white box", 2.1, True),
            ("turned board", 2.9, True), ("thin pole", 3.7, True), ("table", 4.5, True),
            ("poster on the wall", 5.3, False)]
EYES = 0.08                      # the sensors sit 8 cm in front of the middle of the cart
WALL = []


def camera_sees_something(camera):
    """Compares 105 points in the middle of the picture with the empty wall, seen at the start.
    True: at least 8 of them are brighter or darker by more than 20 (0 is black, 255 is white)."""
    image, w, h = camera.getImage(), camera.getWidth(), camera.getHeight()
    pixels = [camera.imageGetGray(image, w, u, v)
              for u in range(w // 2 - 9, w // 2 + 10, 3) for v in range(6, int(0.8 * h), 6)]
    if not WALL:
        WALL.append(sum(pixels) / len(pixels))
    return sum(abs(p - WALL[0]) > 20 for p in pixels) >= 8


def set_board(robot, degrees):
    robot.getFromDef("BOARD").getField("rotation").setSFRotation([0, 0, 1, radians(degrees)])


def set_light(robot, on):
    robot.getFromDef("LAMP").getField("on").setSFBool(on)
    if not on:
        sky = robot.getFromDef("SKY")
        sky.getField("luminosity").setSFFloat(0.0)
        sky.getField("skyColor").setMFColor(0, [0.005, 0.005, 0.008])


class Survey:
    """Writes down every measurement, draws it, and counts at the end."""

    def __init__(self, display, board_angle):
        self.log, self.picture = [], Picture(display)
        panel.draw(MAP, [line([(0, 1.5), (6, 1.5)], "ink", 3), line([(0, 0), (5.75, 0)], "grey", 3),
                         box(0.5, 1.1, 0.3, 0.2), box(1.3, 1.0, 0.5, 0.02), box(2.1, 1.04, 0.36, 0.08), box(2.9, 1.05, 0.42, 0.03, angle=board_angle),
                         circle(3.7, 1.0, 0.02), box(4.5, 1.15, 0.5, 0.34), box(5.3, 1.49, 0.34, 0.02),
                         *[text(x, 0.6, word) for x, word in ((0.5, "box"), (1.3, "glass"), (2.1, "white"), (2.9, "board"), (3.7, "pole"), (4.5, "table"), (5.3, "poster"))]])

    def add(self, x, laser, ultra, seen, stop):
        self.log.append((x, laser, ultra, seen, stop))
        self.picture.add(x, laser, ultra, seen, stop)

    def view(self):
        """For the panel. Its map keeps every second time step, so each point shows the nearest of the last two measurements."""
        two = self.log[-2:]
        x, laser, ultra, seen, _ = self.log[-1]
        return {"laser": laser, "ultrasonic": ultra, "camera": "something" if seen else "nothing", "x": x,
                "laser_y": EYES + min(r[1] for r in two), "ultra_y": EYES + min(r[2] for r in two),
                **self.bar("camera", 3, 1.68), **self.bar("stop", 4, 1.85)}

    def bar(self, name, column, y):
        """A bar goes from the place of a report to the place of the next measurement. Its end waits there for one more time step,
        so that the map has two points for the line, even for a single report."""
        last = next((k for k in (-1, -2, -3) if k >= -len(self.log) and self.log[k][column]), None)
        return {name + "_x": None if last is None else self.log[min(last + 1, -1)][0], name + "_y": None if last is None else y}

    def report(self):
        """Prints the table and returns the result for the control panel."""
        print("Near each object: the smallest distances, and did the camera and the rule report something?")
        print(f"{'object':20s}{'laser':>8s}{'ultrasonic':>12s}{'camera':>9s}{'rule':>12s}")
        wrong = []
        for name, centre, real in STATIONS:
            here = [r for r in self.log if abs(r[0] - centre) < 0.12]
            near_laser, near_ultra = min(r[1] for r in here), min(r[2] for r in here)
            seen, stop = any(r[3] for r in here), any(r[4] for r in here)
            if stop != real:
                wrong.append(name)
            print(f"{name:20s}{near_laser:6.2f} m{near_ultra:10.2f} m{'yes' if seen else 'no':>9s}"
                  f"{('stop' if stop else 'go on') + ('' if stop == real else ' !'):>12s}")
        right = len(STATIONS) - len(wrong)
        print(f"The rule is right for {right} of {len(STATIONS)} objects.")
        return {"right": f"{right} of {len(STATIONS)}", "wrong": ", ".join(wrong) or "none"}


class Picture:
    """What the laser (orange) and the ultrasonic sensor (teal) report, seen from above, on the display in the 3D view."""

    def __init__(self, display):
        self.d, self.w, self.h = display, display.getWidth(), display.getHeight()
        d = display
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        d.setFont("Arial", 13, True)
        for y, words, colour in ((30, "wall", 0x5F6E7B), (76, "laser", 0xE4572E), (96, "ultrasonic", 0x0B8A8F),
                                 (self.h - 39, "camera", 0x5B51B8), (self.h - 21, "your rule", 0x5F6E7B)):
            d.setColor(colour)
            d.drawText(words, 172, y)
        d.setColor(0x5F6E7B)
        d.drawText("camera picture", 8, 128)

    def add(self, x, laser, ultra, seen, stop):
        d = self.d
        u = int(250 + (self.w - 260) * x / 5.75)
        for r, colour in ((ultra, 0x0B8A8F), (laser, 0xE4572E)):
            d.setColor(colour)
            d.fillRectangle(u, int(self.h - 52 - (self.h - 66) * (min(r, 1.6) - 0.7) / 0.9), 2, 3)
        d.setColor(0x5B51B8 if seen else 0xD3DAE0)
        d.fillRectangle(u, self.h - 36, 2, 11)
        d.setColor(0xE4572E if stop else 0xD3DAE0)
        d.fillRectangle(u, self.h - 18, 2, 11)
