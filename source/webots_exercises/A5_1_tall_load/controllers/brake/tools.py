"""Robot, board, result and the map of all runs. You do not need to change this file."""
import sys
from math import atan2, cos, degrees, radians, sin

RADIUS = 0.06          # m, wheel
LINE = 1.5             # m, the green line. From a speed of 2.1 m/s on it moves further away
RUN_UP = 1.5           # m/s^2, the robot speeds up with this
FELL = 60.0            # degrees. A robot that tilts further than this for half a second counts as fallen
LIFTED = 0.02          # seconds. Both back wheels must be in the air for longer than this, or it does not count
LONGEST = 30.0         # seconds, then the run is over


class Robot:
    def __init__(self, supervisor, panel, limit, height, load, shift, speed, slope):
        self.s = s = supervisor
        self.panel, self.limit, self.height, self.slope = panel, limit, height, radians(slope)
        self.ms = int(s.getBasicTimeStep())
        self.dt = self.ms / 1000
        self.line = max(LINE, speed ** 2 / (2 * RUN_UP) + 0.05)        # far enough to reach the speed
        s.getFromDef("LINE").getField("translation").setSFVec3f([self.line, 0, 0.001])
        a = self.slope
        s.getFromDef("TRACK").getField("rotation").setSFRotation([0, 1, 0, a])
        self.body = s.getSelf()
        self.body.getField("translation").setSFVec3f([0.101 * sin(a), 0, 0.101 * cos(a)])
        self.body.getField("rotation").setSFRotation([0, 1, 0, a])
        s.getFromDef("LOAD_PHYSICS").getField("mass").setSFFloat(float(load))
        self.wheels = [s.getDevice(f"{e} {k}") for e in ("front", "back") for k in ("left", "right")]
        for w in self.wheels:
            w.setPosition(float("inf"))
            w.setVelocity(0)
        self.back = [s.getFromDef("BACK_LEFT"), s.getFromDef("BACK_RIGHT")]
        for wheel in self.back:
            wheel.enableContactPointsTracking(self.ms)
        for name, x, v in (("lift", height - 0.10, 0.8), ("shift", shift, 0.2)):
            motor = s.getDevice(name)
            motor.setVelocity(v)                             # gently: a heavy load that stops suddenly moves the whole robot
            motor.setAcceleration(2.5 * v)
            motor.setPosition(x)
        self.board = Board(s.getDevice("board"))
        panel.draw(MAP, map_of(panel, limit))
        self.speed = self.tilt = self.worst = self.rest = self.down = self.in_the_air = self.longest = 0.0
        self.lifted, self.braking, self.forwards = False, False, True
        self.at_line, self.reached, self.old = None, None, self.along()
        self.t = -2.4
        while self.t < 0 and not self.fallen():              # lift the load, wait until it hangs still
            self.measure()

    def along(self):
        """Metres along the track. The middle of the body stands at 0 when the simulation is opened."""
        x, _, z = self.body.getPosition()
        return x * cos(self.slope) - z * sin(self.slope)

    def fallen(self):
        return self.down > 0.5

    def step(self):
        """One time step. False when the robot has been standing for two seconds, or when it has fallen."""
        self.measure()
        self.board.plot(self.t, self.tilt, self.braking)
        return self.rest < 2.0 and not self.fallen() and self.t < LONGEST

    def measure(self):
        if self.s.step(self.ms) == -1:
            sys.exit()
        self.t += self.dt
        self.x = self.along()
        self.speed, self.old = (self.x - self.old) / self.dt, self.x
        o = self.body.getOrientation()
        self.tilt = degrees(atan2(-o[6], o[0]) - self.slope)     # from the track to the body, forwards is plus
        if abs(self.tilt) <= FELL:
            self.down, self.forwards = 0.0, self.tilt > 0        # the last direction before it falls
        else:
            self.down += self.dt
        self.worst = min(90.0, max(self.worst, abs(self.tilt)))  # 90: it lies on the ground
        self.lifted = not any(wheel.getContactPoints() for wheel in self.back)
        self.in_the_air = self.in_the_air + self.dt if self.braking and self.lifted else 0.0
        self.longest = max(self.longest, self.in_the_air)
        self.panel.show(speed=self.speed, tilt=self.tilt, wheels="in the air" if self.lifted else "on the ground")

    def before_the_line(self):
        if self.x >= self.line and not self.braking:
            self.braking, self.at_line, self.reached = True, self.x, self.speed
        return not self.braking

    def drive(self, speed):
        for w in self.wheels:
            w.setVelocity(speed / RADIUS)
        still = self.braking and speed == 0 and abs(self.speed) < 0.01 and not self.lifted
        self.rest = self.rest + self.dt if still else 0.0

    def report(self, brake):
        """Prints the result and returns it for the table of the control panel."""
        limit, stopped = self.limit(self.height), None
        if self.fallen():
            result = ("FELL OVER" if self.forwards else "FELL BACKWARDS") + ("" if self.braking else " before the line")
        elif not self.braking:
            result = "did not reach the line"
        elif self.rest < 2.0:
            result = "did not come to rest"
        else:
            result = "back wheels lifted" if self.longest > LIFTED else "stands firmly"
            stopped = 100 * (self.x - self.at_line)
        told = f"The robot was told to brake with {brake:.1f} m/s^2." if self.braking else "The robot did not begin to brake."
        print(f"Formula: the back wheels lift above {limit:.1f} m/s^2.  {told}")
        print(f"Largest tilt {self.worst:.1f} degrees: {result}.", flush=True)
        self.board.result(result)
        return {"end": result.lower(), "limit": limit, "tilt": self.worst, "reached": self.reached, "stopped": stopped}

    def wait(self):
        """Keeps the map up to date until Webots is closed."""
        seen = None
        while True:
            if seen != len(self.panel.runs):                 # a new run, or somebody has cleared the table
                seen = len(self.panel.runs)
                self.panel.draw(MAP, map_of(self.panel, self.limit))
            if self.s.step(self.ms) == -1:
                sys.exit()


class Board:
    """The tilt of the robot over time."""

    def __init__(self, display):
        self.d, self.w, self.h = display, display.getWidth(), display.getHeight()
        d = display
        d.setFont("Arial", 14, True)
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        d.setColor(0x5F6E7B)
        d.drawText("tilt in degrees (the curve ends at 33)", 14, 10)
        for a in (0, 10, 20, 30):
            y = self.y(a)
            d.setColor(0xD3DAE0)
            d.drawLine(50, y, self.w - 230, y)
            d.setColor(0x5F6E7B)
            d.drawText(f"{a:2d}", 20, y - 8)

    def y(self, a):
        return int(self.h - 22 - (self.h - 64) * min(max(a, -1), 33) / 32)

    def plot(self, t, tilt, braking):
        x = int(52 + t * 95)
        if x < self.w - 232:
            self.d.setColor(0xE4572E if braking else 0x0B8A8F)
            self.d.fillRectangle(x, self.y(tilt) - 1, 3, 3)

    def result(self, text):
        self.d.setColor(0xE4572E if "FELL" in text else 0x2E9E5B if "firmly" in text else 0xB9770E)
        self.d.drawText(text, self.w - 200, self.h // 2 - 8)


# ---------------------------------------------------------------- the map of all runs
MAP = "The limit: how hard may the robot brake?"


def map_of(panel, limit):
    """To the right: the height of the load, one step for 10 cm. Upwards: the braking, one step for 1 m/s^2.
    The curve is limit() of brake.py. One mark for each run with the same LOAD, SHIFT and SLOPE as now that reached the line
    and then stood still or fell. All other runs are only in the table."""
    from panel import box, circle, line, text
    drawing = [line([(2.5, b), (12.5, b)], "grey", 0.5) for b in range(13)] + [text(1.9, b, f"{b}") for b in range(0, 13, 2)]
    drawing += [line([(h, 0), (h, 12)], "grey", 0.5) for h in range(3, 13)] + [text(h, -0.7, f"{h / 10:.1f}") for h in (3, 6, 9, 12)]
    drawing += [text(4.2, 12.8, "braking in m/s²"), text(9.2, -1.5, "height of the load in m")]
    curve = [(h / 4, limit(h / 40)) for h in range(10, 51)]
    curve = [p for p in curve if 0 <= p[1] <= 12]
    if len(curve) > 1:
        drawing.append(line(curve, "think", 2.5))
    drawing += [text(7.1, -2.5, "violet: limit() in your program" if len(curve) > 1 else "limit() is outside of this map"),
                text(7.1, -3.4, "circle: stands, square: lifted, cross: fell")]
    for run in panel.runs:
        values, end = run["values"], run["results"]["end"]
        if all(values.get(n) == panel[n] for n in ("LOAD", "SHIFT", "SLOPE")) and "line" not in end:
            x, y, r = 10 * values["HEIGHT"], values["BRAKE"], 0.18
            if "fell" in end:
                drawing += [line([(x - r, y - r), (x + r, y + r)], "act", 2.5), line([(x - r, y + r), (x + r, y - r)], "act", 2.5)]
            elif end == "stands firmly":
                drawing.append(circle(x, y, r, "ok"))
            elif end == "back wheels lifted":
                drawing.append(box(x, y, 2 * r, 2 * r, "power"))
    return drawing
