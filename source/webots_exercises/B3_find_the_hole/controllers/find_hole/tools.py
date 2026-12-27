"""Motors, camera, forces and report. You do not need to change this file.

Only for the simulation: this program is not made for a real robot. README.md says what is missing.

Units: metres, newtons, seconds and radians, as in Webots. In millimetres are depth, CATCH, the errors of the camera, the x and y of
press(), and everything that the control panel gets. Forces are the forces of the block on the pin: x to the right, y to the back, z up.
z = 0 is the top of the block, the middle of the hole is x = y = 0. The program in find_hole.py must not know this place.

Every loop below has the same order: give the orders to the motors, make one step, measure, decide. So no order for the old state is
given after the measurement that ends it.
"""
import random
import sys
from math import cos, hypot, pi, radians, sin, sqrt

from panel_setup import draw_map, fit_map

G = 9.81
MASS = {"x": 5.0, "y": 4.8, "z": 4.6}        # kg that each of the three motors moves
WRIST_MASS, PIN_MASS, LEVER = 0.2, 1.0, 0.08  # kg, kg, m: wrist and hand with pin turn about the tip; their middle lies so far above it
TURNING = {"tilt x": 0.0127, "tilt y": 0.0104}  # kg m^2: inertia about the tip. The first joint turns wrist and hand, the second one only the hand
PULL = 8.0                                   # N: never pull harder than this while the pin is in the hole
SIDE, TWIST = 10.0, 1.0                      # N, Nm: more is not allowed to a hand that only holds its place
BOTTOM = 0.030                               # m: depth of the hole
CATCH = 1.0                                  # mm: a resting pin drops in if it is about this close to the middle (circles on the map)
WRISTS = {"stiff": (286.0, 0.0),             # stiffness of the wrist (Nm per rad), height of its compliance centre above the tip (m)
          "soft, turns at the hand": (2.0, 0.10),
          "soft, turns at the tip": (2.0, 0.0)}


class Hand:
    def __init__(self, robot, panel, stiffness, tilt, wrist, luck):
        self.robot, self.panel, self.step_ms = robot, panel, int(robot.getBasicTimeStep())
        self.dt, self.luck, self.first = self.step_ms / 1000, luck, random.Random(luck)
        self.names = ("x", "y", "z", "tilt x", "tilt y")
        self.motor = {n: robot.getDevice(n) for n in self.names}
        self.sensor = {n: robot.getDevice(n + " position") for n in self.names}
        for n in self.names:
            self.sensor[n].enable(self.step_ms)
            m = self.motor[n]                                # hold() of an earlier run has made the motors weak
            m.setAvailableForce(m.getMaxForce()) if n in MASS else m.setAvailableTorque(m.getMaxTorque())
            m.setVelocity(m.getMaxVelocity())
        self.motor["z"].setForce(MASS["z"] * G)              # carry the weight from the first step on
        self.ring = robot.getFromDef("GUESS").getField("translation")
        self.stiffness, self.tilt, (self.wrist, self.centre) = stiffness, radians(tilt), WRISTS[wrist]
        self.at, self.speed, self.order = (dict.fromkeys(self.names, 0.0) for _ in range(3))
        self.moment, self.momentum = dict.fromkeys(MASS, 0.0), dict.fromkeys(MASS, 0.0)
        self.last, self.time = [], 0.0
        self.force_x = self.force_y = 0.0                    # push of the block on the pin to the right and to the back (N, mean of 0.02 s)
        self.up = self.side = 0.0                            # the same upwards, and the size of the push to the side
        self.seen, self.lean, self.log, self.largest = (0.0, 0.0), (0.0, 0.0), [], 0.0
        self.pin, self.pins, self.looks, self.holes = 0, [], 0, []
        self.doing, self.on_map, self.shown, self.waiting = "starts", False, (0.0, 0.0, 0.0, -1.0), []      # for the control panel
        fit_map(self.error_of_camera, CATCH)
        self.step()
        self.step()
        self.speed, self.last, self.largest = dict.fromkeys(self.names, 0.0), [], 0.0        # the first two steps do not count

    # ------------------------------------------------------------ orders, one step, measurement
    def push(self, x, y, z, stiffness):
        """Orders for the motors. Sideways a spring to the place (x, y), downwards the force z, and a spring that holds the direction of the pin."""
        at, speed, (lean_x, lean_y), h = self.at, self.speed, self.lean, self.centre
        if at["z"] < 0:
            z = min(z, PULL)                                 # holds for every order while the pin is in the hole
        # the sideways spring holds a point of the pin that lies h above the tip; the brake suits the mass that is felt at this height
        brake = {n: 1.6 * sqrt(stiffness / (1 / MASS["x"] + h * h / TURNING[n])) for n in TURNING}
        fx = -stiffness * (at["x"] + h * sin(at["tilt y"]) - x - h * sin(lean_y)) - brake["tilt y"] * (speed["x"] + h * speed["tilt y"])
        fy = -stiffness * (at["y"] - h * sin(at["tilt x"]) - y + h * sin(lean_x)) - brake["tilt x"] * (speed["y"] - h * speed["tilt x"])
        self.order.update({"x": fx, "y": fy, "z": z})
        self.motor["x"].setForce(fx)
        self.motor["y"].setForce(fy)
        self.motor["z"].setForce(z + MASS["z"] * G)          # the weight is carried separately
        a, b = at["tilt x"], at["tilt y"]
        weight = {"tilt x": -G * LEVER * sin(a) * (PIN_MASS * cos(b) + WRIST_MASS), "tilt y": -G * LEVER * cos(a) * sin(b) * PIN_MASS}
        for n, goal, twist in (("tilt x", lean_x, -h * fy), ("tilt y", lean_y, h * fx)):
            self.motor[n].setTorque(-self.wrist * (at[n] - goal) - 1.6 * sqrt(self.wrist * TURNING[n]) * speed[n] + twist + weight[n])

    def step(self):
        """One step of the simulation. Then: where is the hand, and how does the block push on the pin?"""
        if self.robot.step(self.step_ms) == -1:
            sys.exit()
        self.time += self.dt
        for n in self.names:
            new = self.sensor[n].getValue()
            self.at[n], self.speed[n] = new, (new - self.at[n]) / self.dt
        # Mass times place, for everything that moves. The hand turns, so its middle moves in another way than the tip.
        a, b = self.at["tilt x"], self.at["tilt y"]
        moment = {"x": MASS["x"] * self.at["x"] + LEVER * PIN_MASS * sin(b),
                  "y": MASS["y"] * self.at["y"] - LEVER * sin(a) * (PIN_MASS * cos(b) + WRIST_MASS),
                  "z": MASS["z"] * self.at["z"] + LEVER * cos(a) * (PIN_MASS * cos(b) + WRIST_MASS)}
        contact = []
        for n in MASS:                                       # what is missing between the motors and the movement comes from the block
            momentum = (moment[n] - self.moment[n]) / self.dt
            contact.append((momentum - self.momentum[n]) / self.dt - self.order[n])
            self.moment[n], self.momentum[n] = moment[n], momentum
        self.last = (self.last + [contact])[-round(0.02 / self.dt):]                 # mean of 0.02 s
        self.force_x, self.force_y, self.up = (sum(c) / len(self.last) for c in zip(*self.last))
        self.side = hypot(self.force_x, self.force_y)
        self.largest = max(self.largest, self.side)
        self.show()

    def show(self, important=False):
        """New values for the control panel: if the pin has moved far enough, and always at an important moment (touch, found, in, stuck, out)."""
        now = {"doing": self.doing, "depth": self.depth, "up": self.up, "side": self.side, "x": None, "y": None}
        x = y = 0.0
        if self.on_map:
            x, y = 1000 * (self.at["x"] - self.seen[0]), 1000 * (self.at["y"] - self.seen[1])
            now.update(x=x, y=y)
        if important:
            self.waiting.append(now)
        old_x, old_y, old_depth, then = self.shown
        if self.time - then < self.panel.every + 0.0005:     # the panel takes a new point only every 0.02 s
            return
        if self.waiting:                                     # first the important moments, one after the other
            now.update(self.waiting.pop(0))
        elif hypot(x - old_x, y - old_y) < max(0.4, 0.45 * hypot(x, y)) and abs(self.depth - old_depth) < 3 and self.time - then < 0.15:
            return
        self.panel.show(**now)
        self.shown = (x, y, self.depth, self.time)

    @property
    def depth(self):
        """How deep is the tip of the pin below the top of the block? In mm."""
        return -1000 * self.at["z"]

    # ------------------------------------------------------------ the actions
    def error_of_camera(self, pin, look):
        """x and y for a typical error of 1 mm. The same LUCK, pin and look always give the same error, whatever happened before."""
        while len(self.pins) <= pin:                         # first look, and the direction in which the pin leans in the hand
            self.pins.append((self.first.gauss(0, 1), self.first.gauss(0, 1), self.first.uniform(0, 2 * pi)))
        if look == 0:
            return self.pins[pin][:2]
        again = random.Random(f"{self.luck} {pin} {look}")
        return again.gauss(0, 1), again.gauss(0, 1)

    def look(self, pin, look, error):
        """The camera reports the hole, with a random error in both directions. A new look does not change how the pin sits in the hand."""
        self.seen = tuple(error * e / 1000 for e in self.error_of_camera(pin, look))
        way = self.pins[pin][2]
        self.lean = (self.tilt * cos(way), self.tilt * sin(way))
        self.ring.setSFVec3f([*self.seen, 0.0])
        self.pin, self.looks, self.began = pin, self.looks + 1, self.time

    def go_above(self):
        self.doing = "goes above the place"
        for _ in range(round(0.4 / self.dt)):
            self.push(*self.seen, -20000 * (self.at["z"] - 0.006) - 500 * self.speed["z"], 20000)
            self.step()

    def down_until_contact(self, force):
        """Slowly down (20 mm/s) until the block pushes back with more than half of the force and the pin has nearly stopped. True: it does.
        False: no touch, although the pin is 2 mm deeper than the hole, or 5 s are over. (A pin that meets the hole at once goes down to its bottom.)"""
        self.doing, self.on_map = "goes down", True
        for k in range(round(5.0 / self.dt)):
            self.push(*self.seen, -force - 50 * force * self.speed["z"], self.stiffness)
            self.step()
            if k * self.dt > 0.1 and self.up > 0.5 * force and abs(self.speed["z"]) < 0.002:
                self.show(important=True)
                return True
            if self.depth > 1000 * BOTTOM + 2:
                break
        return False

    def press(self, x, y, force):
        """One step: press down with this force. Sideways: a spring to the place x, y (mm from where the camera saw the hole)."""
        self.doing = "presses and searches"
        self.push(self.seen[0] + x / 1000, self.seen[1] + y / 1000, -force - 100 * self.speed["z"], self.stiffness)
        self.step()

    def push_in(self, force):
        """The hole is found. Stay here sideways and press.
        "in": deeper than 29.5 mm, and the block pushes up with more than half of the pressing force. This is taken as the bottom.
        "stuck": less than 0.2 mm deeper in 0.7 s, or not at the bottom after 5 s."""
        self.doing = "pushes the pin in"
        self.show(important=True)
        x, y, deepest, since, start = self.at["x"], self.at["y"], self.depth, self.time, self.time
        while self.time - since < 0.7 and self.time - start < 5:
            self.push(x, y, -force - 100 * self.speed["z"], self.stiffness)
            self.step()
            if self.depth > 1000 * BOTTOM - 0.5 and self.up > 0.5 * force:
                return "in"
            if self.depth > 1000 * BOTTOM + 2:
                self.stop("The hole has no bottom.")
            if self.depth > deepest + 0.2:
                deepest, since = self.depth, self.time
        return "stuck"

    def let_go_and_lift(self, result):
        """First stop pushing, then go up. Sideways the hand is soft, so that a stuck pin can come free.
        True: the pin is out. False: it is still in the hole after 3 s."""
        self.show(important=True)                            # the measurement that decided
        self.doing, self.on_map = "lifts: " + result, False
        depth = self.depth
        # on the map the middle is the place that the camera reported, so the true hole lies on the other side
        self.holes.append((result, -1000 * self.seen[0], -1000 * self.seen[1]))
        draw_map(self.holes, CATCH)
        lean, centre, wrist, self.centre = self.lean, self.centre, self.wrist, 0.0
        for _ in range(round(3.0 / self.dt)):
            goal = min(0.006, self.at["z"] + 0.0004)         # always a little above the hand, so that it rises slowly
            self.lean, self.wrist = (self.at["tilt x"], self.at["tilt y"]) if self.depth > 0 else lean, 20.0 if self.depth > 0 else wrist
            self.push(self.at["x"], self.at["y"], min(PULL, 20000 * (goal - self.at["z"]) - 100 * self.speed["z"]), 500)
            self.step()
            if self.at["z"] > 0.004:
                self.log.append((result, self.time - self.began, depth))      # the time ends when the hand is up again
                self.lean, self.centre, self.wrist = lean, centre, wrist
                return True
        return False

    # ------------------------------------------------------------ the end
    def hold(self):
        """The motors keep the hand where it is, with little force. This also holds after the end of the program.
        (A motor that has got a force keeps this force. Only setPosition() makes it hold a place again.)"""
        for n in self.names:
            m = self.motor[n]
            if n in MASS:
                m.setAvailableForce(MASS["z"] * G + PULL if n == "z" else SIDE)
            else:
                m.setAvailableTorque(TWIST)
            m.setVelocity(0.05)
            m.setPosition(self.at[n])

    def stop(self, reason):
        """Something is wrong. The hand holds its place, says why, and the program ends. There is no result: the test is not complete."""
        print(f"The hand stops at pin {self.pin + 1}, {self.depth:.0f} mm deep. {reason} At this point a real robot has to call a person.", flush=True)
        self.panel.show(doing="stopped: " + reason, depth=self.depth, up=self.up, side=self.side)
        self.hold()
        sys.exit()

    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        largest, self.doing = self.largest, "is ready"
        for k in range(round(1.0 / self.dt)):                # go up to 6 mm and wait there, until the panel has got everything
            self.push(self.at["x"], self.at["y"], -20000 * (self.at["z"] - 0.006) - 500 * self.speed["z"], 500)
            self.step()
        self.show(important=True)
        pins = [r for r in self.log if r[0] != "missed"]
        inside = sum(r[0] == "in" for r in self.log)
        stuck = [r[2] for r in self.log if r[0] == "stuck"]
        seconds = sum(r[1] for r in self.log) / 20
        print(f"{inside} of 20 pins are in.  Not found: {20 - len(pins)}.  Stuck: {len(stuck)}" +
              (f", at a depth of {sum(stuck) / len(stuck):.0f} mm" if stuck else "") +
              f".  Looks: {self.looks}.  Time for each pin: {seconds:.2f} s.  Largest force sideways (mean of 0.02 s): {largest:.1f} N.")
        return {"inside": inside, "missed": 20 - len(pins), "stuck": len(stuck), "looks": self.looks, "time": seconds, "force": largest}
