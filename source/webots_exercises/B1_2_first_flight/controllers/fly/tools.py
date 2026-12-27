"""Drone, display and report. You do not need to change this file."""
import sys
from math import acos, cos, degrees, dist, exp, sqrt


def clip(value, limit):
    return max(-limit, min(limit, value))


def tilt(angle):
    """How far the drone leans in any direction, in degrees: the angle between its own "up" and the real "up"."""
    return degrees(acos(clip(cos(angle[0]) * cos(angle[1]), 1.0)))


class Drone:
    MASS, ARM, THRUST, DRAG = 0.5, 0.12, 1.362e-5, 2e-7       # kg, m, N per (rad/s)^2, Nm per (rad/s)^2
    INERTIA = (0.0035, 0.0035, 0.006)                         # kg m^2, about x, y and z
    SPIN = (1, -1, -1, 1)                                     # front left, front right, rear left, rear right
    PLACE = ((1, 1), (1, -1), (-1, 1), (-1, -1))
    AIR = 0.12                                                # N for each m/s: air resistance and wind
    LAG = 0.025                                               # seconds: after this time a motor has done 63% of a change

    def __init__(self, robot, wind, load, motor_off):
        self.robot, self.dt, self.time, self.count = robot, int(robot.getBasicTimeStep()), 0.0, -1
        self.me, self.wind, self.motor_off, self.highest = robot.getSelf(), wind, motor_off, 0.0
        self.gps, self.imu, self.gyro = (robot.getDevice(n) for n in ("gps", "attitude", "gyro"))
        for s in (self.gps, self.imu, self.gyro):
            s.enable(self.dt)
        self.props = [robot.getDevice(n) for n in ("front left", "front right", "rear left", "rear right")]
        for m in self.props:
            m.setPosition(float("inf"))
            m.setVelocity(0)
        self.wanted, self.real = [0.0] * 4, [0.0] * 4         # speeds of the motors, rad/s
        self.carry(load)
        for _ in range(3):
            self.go()

    def go(self):
        if self.robot.step(self.dt) == -1:
            sys.exit()

    def carry(self, load):
        """The parcel, a cube on top of the drone. It makes the drone heavier and harder to turn. The mixer does not know this."""
        size = max(0.001, 0.06 * (load / 0.1) ** (1 / 3))
        middle = 0.03 + size / 2                              # of the parcel, above the middle of the drone
        mass = self.MASS + load
        c = load * middle / mass                              # the common centre of mass
        lean = self.INERTIA[0] + self.MASS * c ** 2 + load * (size ** 2 / 6 + (middle - c) ** 2)
        physics = self.robot.getFromDef("MASS")
        physics.getField("mass").setSFFloat(mass)
        physics.getField("centerOfMass").setMFVec3f(0, [0, 0, c])
        physics.getField("inertiaMatrix").setMFVec3f(0, [lean, lean, self.INERTIA[2] + load * size ** 2 / 6])
        self.robot.getFromDef("PARCEL").getField("translation").setSFVec3f([0, 0, middle if load else 0])
        self.robot.getFromDef("PARCEL_BOX").getField("size").setSFVec3f([size, size, size])

    def step(self):
        """One time step of 4 ms: measure, then push with the motors. New orders of the program act from the next step on."""
        self.go()
        self.count += 1
        self.time = round((self.count + 1) * self.dt / 1000, 3)
        self.position, self.speed = tuple(self.gps.getValues()), tuple(self.me.getVelocity()[:3])
        self.angle, self.rate = tuple(self.imu.getRollPitchYaw()), tuple(self.gyro.getValues())
        self.highest = max(self.highest, self.position[2])
        if self.motor_off is not None and self.time >= self.motor_off:
            self.wanted[0] = 0.0                              # the front left motor gets no current any more
        for i, m in enumerate(self.props):                    # a motor needs time to reach a new speed
            self.real[i] += (self.wanted[i] - self.real[i]) * (1 - exp(-self.dt / 1000 / self.LAG))
            m.setVelocity(self.SPIN[i] * self.real[i])
        f = [self.THRUST * w * w for w in self.real]          # every propeller pushes with k * speed^2 ...
        lean = [sum(f[i] * self.PLACE[i][1] for i in range(4)) * self.ARM,
                -sum(f[i] * self.PLACE[i][0] for i in range(4)) * self.ARM,
                -sum(self.SPIN[i] * self.DRAG * self.real[i] ** 2 for i in range(4))]
        self.me.addForce([0, 0, sum(f)], True)                # ... upwards, as seen by the drone,
        self.me.addTorque(lean, True)                         # and all four together can turn it
        v = self.speed
        self.me.addForce([-self.AIR * v[0], self.AIR * (-self.wind - v[1]), -self.AIR * v[2]], False)
        return True

    def every(self, per_second):
        """True in so many steps per second. The program can only wait for whole steps: 100 becomes every second step, 125."""
        return self.count % max(1, round(1000 / self.dt / per_second)) == 0

    def motors(self, lift, turn):
        """Mixer. lift in m/s^2, turn = wanted angular accelerations; result: four motor speeds. Each motor pushes with 0 to 5 N."""
        up = self.MASS * lift / 4
        t = [self.INERTIA[i] * turn[i] for i in range(3)]
        for i, (x, y) in enumerate(self.PLACE):
            f = up + y * t[0] / (4 * self.ARM) - x * t[1] / (4 * self.ARM) - self.SPIN[i] * t[2] * self.THRUST / (4 * self.DRAG)
            self.wanted[i] = sqrt(max(0.0, min(5.0, f)) / self.THRUST)

    def now(self, goal, angles):
        """Live values, the map and the curves of the control panel."""
        return {"x": self.position[0], "y": self.position[1], "wanted": degrees(angles[0]), "real": degrees(self.angle[0]),
                "goal_x": goal[0], "goal_y": goal[1], "distance": 100 * dist(goal, self.position), "height": self.position[2], "tilt": tilt(self.angle)}

    def trouble(self):
        """Why the flight is over, or an empty text."""
        if tilt(self.angle) > 75:                             # degrees
            return "turned over"
        if self.time > 2 and self.position[2] < 0.06:         # metres, the middle of the drone
            return "hit the ground" if self.highest > 0.06 else "did not take off"
        return ""

    def end(self):
        """After a crash the motors stop. After a good flight the simulation holds the drone, so that you can see where it hangs."""
        crashed, fields = self.trouble() != "", [self.me.getField(n) for n in ("translation", "rotation")]
        place, turned = fields[0].getSFVec3f(), fields[1].getSFRotation()
        for _ in range(500 if crashed else 0):                # two seconds are enough to fall down
            self.wanted = [0.0] * 4
            self.step()
        while True:
            if not crashed:
                fields[0].setSFVec3f(place)
                fields[1].setSFRotation(turned)
                self.me.setVelocity([0.0] * 6)
            self.go()


def report(log, trouble):
    """Prints one line for each goal and returns the largest values for the table of the control panel.
    overshoot: how far the drone flew past the goal, in the direction of the way from the last goal to this one.
    distance at the end: at the moment when the next goal comes, or the flight ends.
    there after: seconds after the order. From then on the drone stayed within 10 cm of the goal."""
    parts, seconds = [], log[-1][0]                           # the flight, cut where the goal changes
    for q in log:
        if not parts or q[1] != parts[-1][0][1]:
            parts.append([])
            if len(parts) > 1:
                parts[-2].append(q)                           # where the drone is when the new goal comes: the end of the old part
        parts[-1].append(q)
    moving = sum(len(p) < 200 for p in parts[:-1]) > 0        # goals that last less than 0.8 seconds: for example a circle
    past, beside, there = [0.0], [0.0], [0.0]
    print("goal              overshoot   distance at the end   there after   largest tilt")
    for k, part in enumerate(parts):
        goal, start = part[0][1], parts[k - 1][0][1] if k else (0, 0, 0)
        if trouble and k == len(parts) - 1:
            print(f"{str(goal):14s}{part[-1][0] - part[0][0]:10.1f} s on the way, then the end of the flight")
        elif len(part) >= 200:
            way, length = [g - a for g, a in zip(goal, start)], dist(goal, start) or 1
            away = [i for i, q in enumerate(part) if dist(q[2], goal) > 0.10]                 # samples that are too far away
            order = part[0][0] if k else 0.0                  # when the goal came. The drone is there with the sample after the last of these
            past.append(100 * max(sum((q[2][i] - goal[i]) * way[i] for i in range(3)) / length for q in part))
            beside.append(100 * dist(part[-1][2], goal))
            there.append(None if away and away[-1] == len(part) - 1 else part[away[-1] + 1][0] - order if away else 0.0)
            print(f"{str(goal):14s}{max(0, past[-1]):10.0f} cm{beside[-1]:16.1f} cm" + ("        not yet" if there[-1] is None else f"{there[-1]:13.1f} s")
                  + f"{max(tilt(q[4]) for q in part):11.0f} deg")
    print(f"CRASH after {seconds:.1f} s: the drone {trouble}." if trouble else "No crash.", flush=True)
    result = {"end": trouble or "no crash", "time": seconds, "tilt": max(tilt(q[4]) for q in log)}
    if moving:
        last = [100 * dist(q[1], q[2]) for q in log if q[0] > seconds - 6]
        result["average distance"] = f"{sum(last) / len(last):.0f} cm"
        print(f"The goal moves. Average distance from it in the last 6 seconds: {result['average distance']}", flush=True)
    elif not trouble:
        result.update(past=max(past), beside=max(beside), there="not at all goals" if None in there else f"{max(there):.1f} s")
    return result


class Board:
    """Left: the flight from above. Right: how far the drone leans to the side, wanted (grey) and real (orange). Up: to the right.
    The curve ends at 31 degrees. The control panel shows all of it."""

    def __init__(self, robot):
        self.d = d = robot.getDevice("board")
        self.w, self.h, self.n = d.getWidth(), d.getHeight(), 0
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        d.setFont("Arial", 13, True)
        d.setColor(0x9FD3B2)
        for x, y in ((0, 0), (1, 1), (-1, 1), (-1, -1)):
            d.fillOval(*self.xy(x, y), 9, 9)
        d.setColor(0x5F6E7B)
        d.drawText("seen from above", 12, 6)
        d.drawText("lean to the side:", 330, 6)
        d.setColor(0x8A97A3)
        d.drawText("wanted", 470, 6)
        d.setColor(0xE4572E)
        d.drawText("real", 536, 6)
        for deg in (-20, 0, 20):
            d.setColor(0xD3DAE0)
            d.fillRectangle(330, self.row(deg / 57.3), self.w - 345, 1)
            d.setColor(0x5F6E7B)
            d.drawText(f"{deg}", 300, self.row(deg / 57.3) - 7)

    def xy(self, x, y):
        return int(140 + x * 72), int(self.h / 2 + 8 - y * 72)

    def row(self, a):
        return int(self.h / 2 + 8 - max(-0.55, min(0.55, a)) * 180)

    def plot(self, log):
        self.n += 1
        if self.n % 10:
            return
        d, (t, _, p, want, angle) = self.d, log[-1]
        d.setColor(0xE4572E)
        d.fillOval(*self.xy(p[0], p[1]), 2, 2)
        u = int(332 + t * 25)
        d.setColor(0x8A97A3)
        d.fillRectangle(u, self.row(want[0]), 2, 2)
        d.setColor(0xE4572E)
        d.fillRectangle(u, self.row(angle[0]), 2, 2)
