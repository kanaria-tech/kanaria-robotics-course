"""The judge: looks at the robot from above and measures. You do not need to change this file."""
from math import atan2, cos, degrees, hypot, pi, radians, sin
from random import Random

from panel import box, circle
from panel_setup import panel


LEAST = 10.0                                               # metres: a robot that stands still touches nothing, too
TWO_MINUTES = 120.0                                        # seconds: the promise is about this time, also if the test is longer
REST = 78                                                  # steps: about 5 seconds


def places(room, count):
    """Where the boxes stand in room 1, 2, 3 ...: always the same places for the same number."""
    dice, found = Random(room), []
    while len(found) < count:
        r, a = 2.6 * dice.random() ** 0.5, dice.uniform(-pi, pi)
        x, y = r * cos(a), r * sin(a)
        if r > 0.6 and all(hypot(x - p[0], y - p[1]) > 0.8 for p in found):    # not on the robot, not too close together
            found.append((x, y, dice.uniform(0, pi / 2)))
    return found


class Judge:
    def __init__(self, robot, boxes, room=0):
        self.robot, self.me, self.boxes = robot, robot.getSelf(), boxes
        drawing, things = [circle(0, 0, 3.0, filled=False)], robot.getRoot().getField("children")
        crates = [thing for thing in [things.getMFNode(i) for i in range(things.getCount())] if thing.getTypeName() == "WoodenBox"]
        new = places(int(room), len(crates)) if room else [None] * len(crates)
        for crate, spot in zip(crates, new):
            place, turn = crate.getField("translation"), crate.getField("rotation")
            if spot:
                place.setSFVec3f([spot[0], spot[1], 0.15])
                turn.setSFRotation([0, 0, 1, spot[2]])
            x, y, z = place.getSFVec3f()
            if boxes:
                axis = turn.getSFRotation()
                drawing.append(box(x, y, 0.3, 0.3, "power", degrees(axis[3] * (1 if axis[2] >= 0 else -1))))
            else:
                place.setSFVec3f([x, y, -2.0])             # into the cellar
        panel.draw("Seen from above", drawing)
        self.way, self.touched, self.what, self.stuck, self.promise = 0.0, None, "", None, None
        self.start = self.pose()
        self.old = [(robot.getTime(), *self.start)]        # time and place after each of the last steps

    def pose(self):
        p, o = self.me.getPosition(), self.me.getOrientation()
        return p[0], p[1], atan2(o[3], o[0])

    def look(self):
        """Measures once after every step, also after the last one."""
        now, (x, y, a) = self.robot.getTime(), self.pose()
        if now <= self.old[-1][0]:                         # this step was measured before
            return
        self.way += hypot(x - self.old[-1][1], y - self.old[-1][2])
        self.old.append((now, x, y, a))
        high = [c.point for c in self.me.getContactPoints(True) if c.point[2] > 0.03]     # a contact that is not the floor
        if self.touched is None and high:
            self.touched, self.what = now, "wall" if hypot(high[0][0], high[0][1]) > 2.9 else "box"
        if len(self.old) > REST:                           # stuck: in all these 5 seconds less than 5 cm and 20 degrees away from here
            if any(hypot(x - x0, y - y0) > 0.05 or cos(a - a0) < cos(radians(20)) for _, x0, y0, a0 in self.old):
                self.stuck = None
            elif self.stuck is None:
                self.stuck = self.old[0][0]                # the beginning of the rest
            self.old.pop(0)
        if self.promise is None and now > TWO_MINUTES - 0.001:
            self.promise = "kept" if self.touched is None and self.way >= LEAST else "broken"

    def watch(self, ahead, action):
        self.look()
        _, x, y, _ = self.old[-1]
        panel.show(x=x, y=y, ahead=ahead, action=action, way=self.way)

    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        self.look()                                        # the step that ended the loop
        x0, y0, a0 = self.start
        x, y, a = self.pose()
        answer = {"way": self.way, "touched": "no" if self.touched is None else f"{self.what}, after {self.touched:.0f} s",
                  "stuck": "no" if self.stuck is None else f"after {self.stuck:.0f} s"}
        if self.promise:                                   # not in a test of less than two minutes
            answer["promise"] = self.promise
        if not self.boxes:                                 # how far is it beside the line that it should have driven?
            answer["right"] = 100 * ((x - x0) * sin(a0) - (y - y0) * cos(a0))
            answer["turned"] = -degrees(atan2(sin(a - a0), cos(a - a0)))
        print(f"Drove {self.way:.1f} m in {self.robot.getTime():.0f} s.  Touched something: {answer['touched']}.  Stuck: {answer['stuck']}."
              + (f"  Promise {answer['promise']}." if "promise" in answer else "")
              + (f"  {answer['right']:.0f} cm to the right of the line, turned by {answer['turned']:.0f} degrees to the right." if "right" in answer else ""))
        return answer
