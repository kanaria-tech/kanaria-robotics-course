"""The robot, the door and the measurements. You do not need to change this file."""
import random
import sys
from math import atan2, cos, degrees, hypot, radians, sin

from controller import Supervisor

LINK = 0.45                              # m: upper arm and forearm are equally long
REACH = 0.86                             # m: the goal of the hand is never further from the shoulder. The door can pull the arm longer, up to 0.90 m
HINGE = 0.45                             # m: place of the hinge, to the left of the middle of the doorway
RADIUS = 0.80                            # m: from the hinge to the handle
BAR = 0.06                               # m: the bar stands in front of the door
ROUND = hypot(RADIUS, BAR)               # m: from the hinge to the bar, the radius of its circle
MASS = 40.0                              # kg: the whole robot
LANE = -0.06                             # m: the robot drives a little to the right, because the door needs space on the side of its hinge
AXLE = 0.20                              # m: from the middle of the robot to each axle
WHEEL = 0.08                             # m: radius of the wheels
G = 9.81
SPRING, BRAKE = 1200.0, 90.0             # N/m and Ns/m: the hand is led by a virtual spring with a brake (B2)
GRIP = 100.0                             # N: the fingers can hold this much along the door. Above it the bar slips out
FALLEN = 10.0                            # degrees: with this tilt a run counts as "fell over". The wheels on one side are 7 cm in the air
AWAY = 60.0                              # degrees: a robot that has turned so far from its way stops: "turned away"


def limit(value, most):
    return max(-most, min(most, value))


def bar(angle):
    """Where is the bar when the door is open by this angle (rad, + away from the robot)?"""
    s, c = sin(angle), cos(angle)
    return RADIUS * s - BAR * c, HINGE - RADIUS * c - BAR * s


def bar_velocity(angle, speed):
    """Velocity (m/s, forwards and to the left) of the bar when it moves along its circle with this speed. The derivative of bar()."""
    s, c = sin(angle), cos(angle)
    return speed * (RADIUS * c + BAR * s) / ROUND, speed * (RADIUS * s - BAR * c) / ROUND


class DoorRobot:
    def __init__(self, door, closer, friction, lean, number):
        self.s = Supervisor()
        self.dt = int(self.s.getBasicTimeStep())
        self.side = 1 if door == "push" else -1                       # + the door opens away from the robot
        chance = random.Random(number)
        g = (lambda size: chance.gauss(0, size)) if number else (lambda size: 0.0)
        start = (-0.66 + g(0.02), LANE + g(0.01), radians(g(1.0)))
        self.closer = closer * (1 + g(0.05)) * RADIUS                 # Nm at the hinge
        friction *= 1 + g(0.05)
        self.me, self.door = self.s.getFromDef("ROBOT"), self.s.getFromDef("DOOR")
        self.marks = [self.s.getFromDef(n).getField("translation") for n in ("RULER", "CENTRE", "PRESSURE")]
        self.ruler = self.s.getFromDef("RULER").getField("rotation")
        self.me.getField("translation").setSFVec3f([start[0], start[1], 0.2])
        self.me.getField("rotation").setSFRotation([0, 0, 1, start[2]])
        self.s.getFromDef("GRIP").getField("coulombFriction").setMFFloat(0, friction)
        self.wheels = [self.s.getDevice(n) for n in ("front left", "front right", "back left", "back right")]
        for w in self.wheels:
            w.setPosition(float("inf"))
            w.setVelocity(0)
        self.joints = [self.s.getDevice(n) for n in ("shoulder", "elbow")]
        self.eyes = [self.s.getDevice(n) for n in ("shoulder angle", "elbow angle", "body position")]
        for e in self.eyes:
            e.enable(self.dt)
        self.body, self.hand_lock = self.s.getDevice("body"), self.s.getDevice("hand")
        self.hand_lock.enablePresence(self.dt)                        # feels whether the bar is in the hand
        self.body.setVelocity(0.2)
        self.lean = self.side * lean
        self.speed, self.push, self.target, self.q, self.time, self.t0 = 0.0, (0.0, 0.0), 0.0, None, 0.0, None
        self.holding, self.opened, self.still, self.end = False, False, [], ""
        self.slip = [0.0, 0.0]                                        # m: motion of the base that does not come from turning wheels
        self.log = {"angle": 0.0, "push": 0.0, "reserve": 99.0, "tilt": 0.0, "slide": 0.0, "turn": 0.0}
        self._read()

    # ------------------------------------------------------------ measuring
    def _read(self):
        """One time step of the world, then all numbers that the program uses."""
        old = self.q
        if self.s.step(self.dt) == -1:
            return False
        self.time += self.dt / 1000
        x, y, z = self.me.getPosition()
        r = self.me.getOrientation()
        self.x, self.y, self.yaw, self.tilt = x, y, atan2(r[3], r[0]), degrees(atan2(hypot(r[2], r[5]), r[8]))      # tilt: in any direction
        ahead, aside = cos(self.yaw), sin(self.yaw)                   # the direction in which the robot looks
        self.q = [e.getValue() for e in self.eyes]
        self.dq = [(a - b) / self.dt * 1000 for a, b in zip(self.q, old)] if old else [0.0] * 3
        a, b = self.yaw + self.q[0], self.yaw + self.q[0] + self.q[1]
        slide = self.q[2]
        self.shoulder = (x + r[0] * slide + r[2] * 0.8, y + r[3] * slide + r[5] * 0.8)           # 0.8 m above the axles' plane
        self.elbow = (self.shoulder[0] + LINK * cos(a), self.shoulder[1] + LINK * sin(a))
        self.hand = (self.elbow[0] + LINK * cos(b), self.elbow[1] + LINK * sin(b))
        # the Jacobian: how the hand moves when the shoulder (first column) or the elbow (second column) turns
        self.jacobian = ((self.shoulder[1] - self.hand[1], self.elbow[1] - self.hand[1]),
                         (self.hand[0] - self.shoulder[0], self.hand[0] - self.elbow[0]))
        j = self.jacobian
        # Speed of the hand in the room, from what a robot measures itself: wheels, turning of the base (gyroscope), upper body, joints.
        # While the wheels slip, this is wrong, as at a real robot
        vx, vy, _, _, _, turn = self.me.getVelocity()
        forward = self.speed + self.dq[2]
        self.hand_speed = (forward * ahead - turn * (self.hand[1] - y) + j[0][0] * self.dq[0] + j[0][1] * self.dq[1],
                           forward * aside + turn * (self.hand[0] - x) + j[1][0] * self.dq[0] + j[1][1] * self.dq[1])
        away = (self.hand[0] - self.shoulder[0], self.hand[1] - self.shoulder[1])
        self.reach = away[0] * ahead + away[1] * aside                # m: how far the hand is ahead of the shoulder, as the robot looks
        self.stretch = hypot(*away)
        d = self.door.getOrientation()
        angle = atan2(d[3], d[0])
        self.turning = (angle - getattr(self, "angle", angle)) / self.dt * 1000
        self.angle = angle
        self._closer()
        # the centre of mass of all parts, and how far it is ahead of the middle of the robot
        self.middle = [(20 * p + 18 * s + 1.0 * (s + 0.2 * f(a)) + 0.6 * (e + 0.2 * f(b)) + 0.4 * h) / MASS
                       for p, s, e, h, f in zip((x, y), self.shoulder, self.elbow, self.hand, (cos, sin))]
        weight = (self.middle[0] - x) * ahead + (self.middle[1] - y) * aside
        push = (self.push[0] * ahead + self.push[1] * aside) * 1.0 / (MASS * G)       # m: so far a push at a height of 1.0 m moves the pressure
        self.centre = AXLE + self.side * weight                       # m: from the centre of mass to the wheels it would tip over
        self.reserve = self.centre - self.side * push                 # m: from the calculated centre of pressure to the same wheels.
        # This is an estimate: it knows only the weight and the push of the hand, no acceleration, no slope and no touch of the base
        for mark, place, height in zip(self.marks, (0, weight, weight - push), (0.003, 0.007, 0.012)):
            mark.setSFVec3f([x + place * ahead + 0.33 * aside, y + place * aside - 0.33 * ahead, height])       # the ruler beside the robot
        self.ruler.setSFRotation([0, 0, 1, self.yaw])
        # what the wheels do not explain: the base moves although they do not turn, or in another direction. Not counted while it tips
        if self.t0 is not None and self.tilt < 1:
            self.slip[0] += (vx * ahead + vy * aside - self.speed) * self.dt / 1000
            self.slip[1] += (vy * ahead - vx * aside) * self.dt / 1000
        # one sample for the control panel: all values belong to the same step
        self.sample = {"angle": abs(degrees(self.angle)), "push": hypot(*self.push), "reserve": 100 * self.reserve, "x": x, "y": y,
                       "hand_x": self.hand[0], "hand_y": self.hand[1], "edge_x": 0.9 * sin(self.angle), "edge_y": HINGE - 0.9 * cos(self.angle)}
        return True

    def _closer(self):
        """The door closer: the same torque towards 'closed' at every angle above 1 degree (less below it), and an oil brake that lets the door
        shut slowly."""
        direction = limit(self.angle / 0.02, 1.0)
        shutting = self.angle * self.turning < 0
        brake = self.closer / 0.27 if shutting else 3.0
        self.door.addTorque([0, 0, -self.closer * direction - brake * self.turning], False)

    def step(self):
        """One time step. False when the run is over: self.end says why."""
        if self.end or not self._read():
            return False
        n = self.log
        n["angle"] = max(n["angle"], abs(degrees(self.angle)))
        n["push"] = max(n["push"], hypot(*self.push))
        n["reserve"] = min(n["reserve"], 100 * self.reserve)
        n["tilt"] = max(n["tilt"], self.tilt)
        n["slide"] = max(n["slide"], 100 * hypot(*self.slip))
        n["turn"] = max(n["turn"], abs(degrees(self.yaw)))
        self.still.append((self.angle, self.x, self.y, self.yaw))
        last = self.still[-int(3000 / self.dt):]                      # the last 3 seconds: did the door turn (rad), or the robot move (m) or turn?
        moving = len(last) < int(3000 / self.dt) or any(max(v) - min(v) > 0.01 for v in zip(*last))
        along = self.push[0] * sin(self.angle) - self.push[1] * cos(self.angle)      # N, the part of the push along the door
        if self.tilt > FALLEN:
            self.end = "fell over"
        elif abs(along) > GRIP:
            self.end = "lost the handle"
            self.hand_lock.unlock()
            self.holding, self.push = False, (0.0, 0.0)
        elif abs(degrees(self.yaw)) > AWAY:
            self.end = "turned away"
        elif self.x > 1.5:                                            # m: the middle of the robot is so far behind the door frame
            self.end = "through"
        elif self.side < 0 and self.angle < radians(-70):
            self.end = "open"
        elif not moving:
            self.end = "stuck"
        elif self.time - self.t0 > 40:
            self.end = "too slow"
        return not self.end

    # ------------------------------------------------------------ moving
    def drive(self, speed):
        """The wheels speed up and brake gently, with 0.6 m/s^2."""
        self.speed += limit(limit(speed, 0.5) - self.speed, 0.6 * self.dt / 1000)
        for w in self.wheels:
            w.setVelocity(self.speed / WHEEL)

    def pull_hand(self, goal, goal_speed=(0.0, 0.0), most=60.0):
        """A virtual spring pulls the hand towards the goal, but never with more than 'most' newtons. (tau = J^T F)"""
        away = hypot(goal[0] - self.shoulder[0], goal[1] - self.shoulder[1])
        if away > REACH:                                              # too far for the arm: the nearest point that it can reach
            goal = [s + (g - s) * REACH / away for g, s in zip(goal, self.shoulder)]
        f = [SPRING * (g - h) + BRAKE * (v - w) for g, h, v, w in zip(goal, self.hand, goal_speed, self.hand_speed)]
        size = hypot(*f)
        if size > most:
            f = [k * most / size for k in f]
        self.push = tuple(f) if self.holding else (0.0, 0.0)
        for i, motor in enumerate(self.joints):
            motor.setTorque(limit(self.jacobian[0][i] * f[0] + self.jacobian[1][i] * f[1] - 1.0 * self.dq[i], 200))

    def stiff_arm(self, most):
        """The joints keep their angles, but the hand never pushes with more than 'most' newtons. True: it is at this limit and gives way."""
        t = [limit(4000 * (a - b) - 60 * v, 200) for a, b, v in zip(self.kept, self.q, self.dq)]
        (a, b), (c, d) = self.jacobian                                # which force at the hand belongs to these torques?
        size = a * d - b * c
        f = ((t[0] * d - t[1] * c) / size, (a * t[1] - b * t[0]) / size) if abs(size) > 1e-3 else (0.0, 0.0)
        part = min(1.0, most / max(hypot(*f), 1e-9)) if abs(size) > 1e-3 else 0.0       # a stretched arm: the force is not known, so no torque
        self.push = (part * f[0], part * f[1])
        for motor, torque in zip(self.joints, t):
            motor.setTorque(part * torque)
        return part < 1

    def take_the_handle(self):
        """The hand moves to the bar and closes, in about one second. The robot knows where the bar is."""
        begin, start = self.time, self.hand
        while self._read():
            part = min(1.0, (self.time - begin) / 1.0)
            goal = [a + part * (b - a) for a, b in zip(start, bar(0.0))]
            self.pull_hand(goal)
            if part == 1.0 and hypot(self.hand[0] - goal[0], self.hand[1] - goal[1]) < 0.01 and self.hand_lock.getPresence() == 1:
                break
            if self.time - begin > 5:
                self.end = "no handle"                                # the hand has not found the bar: there is no experiment
                return
        else:
            return                                                    # Webots was stopped
        self.hand_lock.lock()
        self.s.getDevice("hook").setForce(0)                          # from now on the hook slides freely up and down the bar
        if self._read():
            self.holding, self.t0, self.kept, self.target = True, self.time, self.q[:2], 0.0
            self.body.setPosition(self.lean)

    def lead_the_door(self, speed, most):
        """The goal of the hand travels along the circle of the bar. It waits when the hand cannot follow."""
        ahead = abs(self.target - self.angle) * ROUND
        if self.time - self.t0 > (0.8 if self.lean else 0.0) and ahead < 0.16 and self.stretch < REACH:
            v = self.side * speed
            self.target += v / ROUND * self.dt / 1000
        else:
            v = 0.0
        self.pull_hand(bar(self.target), bar_velocity(self.target, v), most)

    def door_is_open(self):
        self.opened = self.side > 0 and (self.opened or self.angle > radians(86))
        return self.opened

    def go_through(self, speed, most):
        """The base has its own way now. The hand holds the door until the arm is too short."""
        self.drive(speed)
        if self.holding:
            self.pull_hand(bar(self.target), most=most)
            if self.stretch > REACH and self.x > 0.5:
                self.hand_lock.unlock()
                self.holding, self.push = False, (0.0, 0.0)
        else:
            self.pull_hand((self.shoulder[0] + 0.45, self.shoulder[1] - 0.1), most=20)

    def numbers(self):
        """For the control panel: what happened in the last time step."""
        return self.sample


def report(robot):
    """Prints one line and returns the numbers for the table."""
    n, seconds = robot.log, robot.time - (robot.t0 or 0)
    print(f"Result: {robot.end} after {seconds:.1f} s. The door was open by {n['angle']:.0f} degrees. Largest push {n['push']:.0f} N, "
          f"smallest reserve {n['reserve']:.1f} cm, largest tilt {n['tilt']:.1f} degrees. The wheels slid by {n['slide']:.0f} cm, "
          f"the robot turned by {n['turn']:.0f} degrees.")
    sys.stdout.flush()
    return {"end": robot.end, "time": seconds, **n}
