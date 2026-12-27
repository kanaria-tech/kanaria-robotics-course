"""Motor, sensor, curve and report. You do not need to change this file."""
import sys
from math import degrees

REAL_MASS = 1.2                  # kg, without the load


class Arm:
    def __init__(self, robot, target, load, seconds):
        self.robot, self.ms, self.target, self.seconds = robot, int(robot.getBasicTimeStep()), target, seconds
        self.dt, self.steps, self.time, self.log, self.reported = self.ms / 1000, 0, 0.0, [], False
        self.motor, self.sensor = robot.getDevice("motor"), robot.getDevice("angle")
        self.sensor.enable(self.ms)
        robot.getFromDef("LINK_MASS").getField("mass").setSFFloat(REAL_MASS + load)
        self.line, self.shown = robot.getFromDef("TARGET").getField("rotation"), 0.0
        self.curve = Curve(robot.getDevice("plot"), seconds)
        self.robot.step(self.ms)
        self.angle = self.sensor.getValue()               # radians, 0 is horizontal, positive is up

    def step(self):
        """One time step of 2 ms. Reads the sensor."""
        if self.robot.step(self.ms) == -1:
            sys.exit()
        self.steps += 1
        self.time, self.angle = self.steps * self.dt, self.sensor.getValue()
        goal = self.target(self.time)
        if not self.reported:
            self.log.append((degrees(self.angle), degrees(goal)))
            self.curve.add(self.time, *self.log[-1])
        if goal != self.shown and self.steps % 8 == 0:    # the green line in the 3D view
            self.line.setSFRotation([0, -1, 0, goal])
            self.shown = goal
        return True

    def push(self, torque):
        self.motor.setTorque(torque)

    def view(self):
        """For the panel, in degrees."""
        angle, goal = degrees(self.angle), degrees(self.target(self.time))
        return {"angle": angle, "goal": goal, "error": goal - angle}

    def time_is_over(self):
        """True once, in the last step before the report."""
        return not self.reported and self.time >= self.seconds - 1e-9

    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        self.reported = True
        errors, half = [goal - angle for angle, goal in self.log], round(0.5 / self.dt)
        mean = sum(errors[-half:]) / len(errors[-half:])             # of the last half second. At rest this is the final error
        mean = 0.0 if abs(mean) < 0.05 else mean                     # no "-0.0"
        top = max(0.0, max(-e for e in errors))
        last = [angle for angle, _ in self.log[-half:]]
        swing = max(last) - min(last)
        far = [k for k, e in enumerate(errors) if abs(e) > 2]
        close = (far[-1] + 2) * self.dt if far else 0.0              # log[0] was measured after one step
        if close > self.seconds - 0.5:                               # it must stay close for the last half second
            close = "never"
        late = errors[round(2 / self.dt):]
        average = (sum(e * e for e in late) / len(late)) ** 0.5 if late else None
        print(f"Mean error, last 0.5 s: {mean:.1f} deg | highest above the line {top:.1f} deg | still swings by {swing:.1f} deg | "
              + ("never stays within 2 deg" if close == "never" else f"stays within 2 deg after {close:.2f} s")
              + ("" if average is None else f" | average error from second 2 on: {average:.1f} deg"))
        return {"mean": mean, "top": top, "swing": swing, "close": close, "average": average}


class Curve:
    """The angle against time, on the display above the arm."""

    def __init__(self, display, seconds, low=-100, high=60):
        self.d, self.seconds, self.low, self.high = display, seconds, low, high
        self.w, self.h, self.last = display.getWidth(), display.getHeight(), None
        display.setColor(0xF1F4F6)
        display.fillRectangle(0, 0, self.w, self.h)
        display.setFont("Arial", 14, True)
        for a in range(-90, 46, 45):
            display.setColor(0xCCD5DB)
            display.drawLine(44, self.y(a), self.w - 6, self.y(a))
            display.setColor(0x5F6E7B)
            display.drawText(f"{a}", 8, self.y(a) - 8)

    def y(self, angle):
        return int(self.h * (self.high - max(self.low, min(self.high, angle))) / (self.high - self.low))

    def add(self, t, angle, goal):
        x = int(44 + (self.w - 52) * min(1.0, t / self.seconds))
        if self.last and x == self.last[0]:
            return
        now = x, self.y(angle), self.y(goal)
        if self.last:
            before, d = self.last, self.d
            d.setColor(0x2E9E5B)
            d.drawLine(before[0], before[2], x, now[2])
            d.setColor(0xE4572E)
            for k in (-1, 0, 1, 2):
                d.drawLine(before[0], before[1] + k, x, now[1] + k)
        self.last = now
