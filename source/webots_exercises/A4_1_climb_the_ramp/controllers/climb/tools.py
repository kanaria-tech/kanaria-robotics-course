"""Robot, temperature of the motor, display and the map of all runs. You do not need to change this file."""
import sys
from math import log2

FOOT = 1.2                   # metres, here the ramp begins
GOAL = 5.55                  # metres, the middle of the robot. Now the front wheels are behind the green line
STEADY = (2.0, 3.0)          # metres: on this part of the ramp speed and current do not change any more
HOT = 125.0                  # degrees, the driver switches the motor off
LONGEST = 60.0               # seconds, then the run is over
HEAT_CAPACITY = 5.0          # joule per degree
HEAT_RESISTANCE = 5.2        # degrees per watt
ROTOR_INERTIA = 5e-5         # kg m^2


class Robot:
    WHEEL_RADIUS = 0.1

    def __init__(self, supervisor, panel, gear, efficiency, load):
        self.s, self.panel, self.dt = supervisor, panel, int(supervisor.getBasicTimeStep())
        self.left, self.right = supervisor.getDevice("left"), supervisor.getDevice("right")
        self.angle = supervisor.getDevice("left angle")
        self.angle.enable(self.dt)
        self.body = supervisor.getSelf()
        self.body.getField("physics").getSFNode().getField("mass").setSFFloat(14.0 + load)
        # The rotor of the motor turns GEAR times as fast as the wheel. Behind the gear it feels like a heavy disc on the axle,
        # with GEAR squared times its inertia. The torque that speeds up the rotor does not go through the gear, so the loss in
        # the gear makes this part smaller: times 0.8. This is right while the motor drives the wheel. When the robot slips back
        # and the wheel turns the motor, the disc should be heavier (divided by 0.8). It stays as it is: a simplification.
        # (The two other numbers belong to a flat disc. The robot drives straight: no effect.)
        disc = efficiency * gear ** 2 * ROTOR_INERTIA
        for name in ("LEFT", "RIGHT"):
            inertia = supervisor.getFromDef(name).getField("physics").getSFNode().getField("inertiaMatrix")
            inertia.setMFVec3f(0, [0.004 + disc / 2, 0.0075 + disc, 0.004 + disc / 2])
        self.board = Board(supervisor.getDevice("board"))
        self.time, self.temperature, self.hottest, self.current, self.most = 0.0, 25.0, 25.0, 0.0, 0.0
        self.energy, self.x, self.farthest, self.wheel_speed, self.steady = 0.0, 0.0, 0.0, 0.0, []
        self.too_hot, self.arrived, self.hot_at, self.hot_x, self.progress, self.count = False, False, None, None, (0.0, 0.0), 0
        panel.draw(MAP, map_of(panel))
        self.drive(0.0, 0.0, 0.0)
        if supervisor.step(self.dt) == -1:
            sys.exit()
        self.last = self.angle.getValue()

    def step(self):
        """One time step. False when the drive is over."""
        if self.s.step(self.dt) == -1:
            sys.exit()
        self.time += self.dt / 1000
        angle = self.angle.getValue()
        self.wheel_speed += 0.3 * ((angle - self.last) / (self.dt / 1000) - self.wheel_speed)      # rad/s, a little smoothed
        self.last, self.count = angle, self.count + 1
        self.x = self.body.getPosition()[0]
        self.farthest = max(self.farthest, self.x)
        if STEADY[0] < self.x < STEADY[1] and self.x == self.farthest and not self.too_hot:
            self.steady.append((self.wheel_speed * self.WHEEL_RADIUS, self.current))
        if self.count % 10 == 0:
            self.board.plot(self)
        self.arrived = self.x > GOAL
        rolled_back = self.farthest > FOOT + 0.05 and self.x < self.farthest - 0.4
        if self.farthest > self.progress[1] + 0.01:
            self.progress = self.time, self.farthest
        stuck = self.time > self.progress[0] + 4          # not one centimetre more in four seconds
        return not (self.arrived or rolled_back or stuck or self.time > LONGEST)

    def drive(self, torque, current, resistance):
        self.left.setTorque(torque)
        self.right.setTorque(torque)
        self.current = current
        self.most = max(self.most, abs(current))
        heat = current ** 2 * resistance                  # watts, in one motor
        self.temperature += (heat - (self.temperature - 25) / HEAT_RESISTANCE) / HEAT_CAPACITY * self.dt / 1000
        self.hottest = max(self.hottest, self.temperature)
        self.energy += 2 * heat * self.dt / 1000
        if self.temperature > HOT and not self.too_hot:
            self.too_hot, self.hot_at, self.hot_x = True, self.time, self.x

    def now(self):
        return {"speed": self.wheel_speed * self.WHEEL_RADIUS, "current": self.current, "temperature": self.temperature}

    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        if self.too_hot:
            last = "the robot only rolled over the line with its last speed" if self.arrived else "the robot did not get up the ramp"
            end, words = "motor too hot", f"MOTOR TOO HOT after {self.hot_at:.1f} s. The driver switched off, and {last}."
        elif self.arrived:
            end, words = "arrived", f"ARRIVED after {self.time:.1f} s."
        elif self.time > LONGEST:
            end, words = "too slow", f"TOO SLOW. After {LONGEST:.0f} s the robot is still on its way."
        else:
            end, words = "too weak", "TOO WEAK. The robot did not get up the ramp."
        print(words)
        speed = current = None
        if self.farthest > STEADY[1] and not (self.too_hot and self.hot_x < STEADY[1]):
            speed, current = (sum(r[i] for r in self.steady) / len(self.steady) for i in (0, 1))
            print(f"On the ramp: {speed:.2f} m/s with {current:.1f} A in each motor.")
        print(f"Hottest: {self.hottest:.0f} °C.  Largest current: {self.most:.1f} A.  Lost as heat in the wires of both motors: {self.energy:.0f} J.", flush=True)
        return {"end": end, "time": self.time if end == "arrived" else None, "hot_after": self.hot_at, "hottest": self.hottest, "ramp_current": current,
                "ramp_speed": speed, "heat": self.energy}

    def wait(self):
        """Stands still with its brakes on, and keeps the map up to date until Webots is closed."""
        for motor in (self.left, self.right):
            motor.setPosition(float("inf"))                # from torque back to speed control
            motor.setVelocity(0)
        seen = None
        while True:
            if seen != len(self.panel.runs):               # a new run, or somebody has cleared the table
                seen = len(self.panel.runs)
                self.panel.draw(MAP, map_of(self.panel))
            if self.s.step(self.dt) == -1:
                sys.exit()


class Board:
    """Three curves over time: speed, current, temperature."""
    ROWS = (("speed (m/s)", 0x0B8A8F, 2.0), ("current (A)", 0xF2A93B, 20.0), ("temperature", 0xE4572E, 130.0))

    def __init__(self, display):
        self.d, self.w, self.h = display, display.getWidth(), display.getHeight()
        d = display
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        d.setFont("Arial", 13, True)
        for i, (name, colour, top) in enumerate(self.ROWS):
            y = 10 + i * 73
            d.setColor(0xFFFFFF)
            d.fillRectangle(150, y, self.w - 230, 66)
            d.setColor(colour)
            d.drawText(name, 12, y + 24)
        d.setColor(0xD3A29A)
        d.fillRectangle(150, self.row(2, HOT), self.w - 230, 1)

    def row(self, i, value):
        return int(10 + i * 73 + 63 - 60 * max(0.0, min(1.0, value / self.ROWS[i][2])))

    def plot(self, robot):
        d = self.d
        x = int(150 + min(robot.time * 40, self.w - 234))              # the first 15 seconds
        values = (robot.wheel_speed * robot.WHEEL_RADIUS, robot.current, robot.temperature)
        for i, value in enumerate(values):
            d.setColor(self.ROWS[i][1])
            d.fillRectangle(x, self.row(i, value), 3, 3)
            d.setColor(0xF1F4F6)
            d.fillRectangle(self.w - 74, 26 + i * 73, 74, 20)
            d.setColor(0x17212B)
            d.drawText(f"{value:.1f}" if i < 2 else f"{value:.0f} °C", self.w - 66, 28 + i * 73)


# ---------------------------------------------------------------- the map of all runs
MAP = "All runs: hottest temperature for each gear"


def map_of(panel):
    """One mark for each run with the same speed, load and battery as now. To the right: the gear, one step for each doubling.
    Upwards: the hottest temperature, one step for 25 degrees. The number at a dot is the speed on the ramp: a run can arrive and
    still be much slower than the order."""
    from panel import circle, line, text
    drawing = [line([(1.5, k), (7.3, k)], "grey", 0.5) for k in range(1, 5)] + [text(1.0, k, f"{25 * k} °C") for k in range(1, 6)]
    drawing += [line([(1.5, 5), (7.3, 5)], "act", 2), text(5.6, 5.25, "the driver switches off")]
    drawing += [line([(log2(g), 0.9), (log2(g), 5)], "grey", 0.5) for g in (5, 10, 20, 40, 80)]
    drawing += [text(log2(g), 0.65, f"{g}") for g in (5, 10, 20, 40, 80)] + [text(4.4, 0.3, "gear")]
    drawing += [text(3.9, -0.1, "dot: arrives, with its speed on the ramp in m/s"), text(3.9, -0.45, "cross: does not arrive")]
    same, above = ("SPEED", "LOAD", "BATTERY"), []
    for run in panel.runs:
        if all(run["values"].get(n) == panel[n] for n in same):
            x, y, speed = log2(run["values"]["GEAR"]), min(run["results"]["hottest"], HOT) / 25, run["results"]["ramp_speed"]
            if run["results"]["end"] == "arrived":
                free = all(x == x2 or abs(x - x2) > 0.6 for x2 in above)        # else a neighbour has its number there
                above += [x] if free else []
                drawing += [circle(x, y, 0.09, "ok"), text(x, y + (0.24 if free else -0.24), f"{speed:.2f}")]
            else:
                drawing += [line([(x - 0.09, y - 0.09), (x + 0.09, y + 0.09)], "act", 2.5), line([(x - 0.09, y + 0.09), (x + 0.09, y - 0.09)], "act", 2.5)]
    return drawing
