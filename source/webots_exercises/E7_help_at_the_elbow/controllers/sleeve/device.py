"""The sleeve: it listens to the muscle, asks your function, and pulls. You do not need to change this file."""
from math import degrees, sin

from people import BOX, CUFF, SLEEVE, weight

MOTOR = 10.0                                 # Nm, the motor cannot do more
SMOOTH, SLOW = 0.03, 0.03                    # seconds: filter of the muscle signal (twice), and the motor itself


class Device:
    """What your function gets: muscle, angle, speed, heavy."""

    def __init__(self, share, late, fitted, person, lifts_with_power, dt):
        self.share, self.power, self.dt = share, lifts_with_power, dt
        self.scale = person.signal if fitted else 1.0         # fitted: read from the model, so without any error. A real device has to measure it
        self.half, self.muscle, self.torque = 0.0, 0.0, 0.0
        self.line = [0.0] * (round(late / dt) + 1)            # commands on their way to the motor: whole steps of 4 ms, and always at least one
        self.angle = self.speed = self.heavy = 0.0

    def step(self, arm, angle, speed, rule):
        self.half += self.dt * (arm.signal / self.scale - self.half) / SMOOTH
        self.muscle += self.dt * (self.half - self.muscle) / SMOOTH      # Nm: the torque of the muscle, estimated from its signal
        self.angle, self.speed = degrees(angle), degrees(speed)
        self.heavy = weight(BOX, SLEEVE) * sin(angle)         # Nm that carry arm, sleeve and box at this angle
        if self.power < 1 or arm.lift > self.power:           # the battery is empty: no torque from this moment on, also not from commands on their way
            self.line, self.torque = [0.0] * len(self.line), 0.0
            return 0.0
        self.line.append(max(0.0, min(MOTOR, rule(self, self.share))))
        self.torque += self.dt * (self.line.pop(0) - self.torque) / SLOW
        return self.torque

    def cuff(self):
        """N between cuff and forearm that come from the motor. The weight of the sleeve and the tight belt are not in this number."""
        return self.torque / CUFF
