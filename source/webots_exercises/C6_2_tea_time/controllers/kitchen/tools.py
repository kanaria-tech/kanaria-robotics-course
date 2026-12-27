"""Robot, kitchen, the board and the map on the panel. You do not need to change this file."""
import math
import os
import sys
import time

from controller import Supervisor
from domain import DOORS, PLACES, actions, cup_names, read_plan, start
from panel import box, circle, text
from planner import check, plan

FURNITURE = {"table": (2.2, 0.42), "cupboard": (0.08, 0.6), "sink": (0.08, 2.0), "stove": (2.0, 3.22), "fridge": (4.22, 2.4)}
SPOT = {"cup": (0.0, -0.12), "kettle": (0.0, 0.12), "milk": (0.0, 0.0), "teabag": (0.0, 0.16)}
LEFT_BEHIND = ("cupboard open", "fridge open", "kettle at table", "kettle at sink", "milk at table")
TOP = 0.36
MAP = "The kitchen from above"


class Kitchen:
    def __init__(self, panel, goal, guests, elbow, surprise):
        self.panel, self.guests, self.robot = panel, guests, Supervisor()
        self.goal = goal if guests == 1 else [f"{what} in {cup}" for cup in cup_names(guests) for what in ("teabag", "hot water")]
        self.dt = int(self.robot.getBasicTimeStep())
        self.actions = actions(guests, elbow)
        self.elbow = elbow
        self.belief = frozenset(start(guests))                     # what the robot believes
        self.truth = self.belief                                   # what is true
        if surprise and guests == 1:
            self.truth = self.belief - {"cup at cupboard"} | {"cup at sink"}
        node = self.robot.getSelf()
        self.t, self.r = node.getField("translation"), node.getField("rotation")
        self.x, self.y = PLACES["table"]
        self.angle = -math.pi / 2
        self.board = Board(self.robot)
        self.done, self.coming, self.now, self.note = [], [], None, ""
        self.metres = self.seconds = 0.0
        self.looked, self.planned, self.end = [], None, ""          # states for each plan, the last plan, an end before the first step
        self.head, self.where = "", {}
        panel.draw(MAP, floor_plan(surprise and guests == 1))
        self.step()

    # ---- thinking --------------------------------------------------------------------------
    def think(self):
        t = time.time()
        steps, looked = plan(self.belief, self.goal, self.actions)
        self.looked.append(looked)
        if steps is None:
            self.note = self.end = self.head = "no plan found"
            self.coming = []
            return []
        metres = sum(a.metres for a in steps)
        self.head = f"plan {len(self.looked)}: {len(steps)} steps, {metres:.1f} m, looked at {looked:,} states"
        print(f"Plan {len(self.looked)}: {len(steps)} steps, {metres:.1f} m of walking. "
              f"Looked at {looked:,} states in {time.time() - t:.1f} s.")
        if self.guests > 1:
            print("  " + "\n  ".join(a.name for a in steps))
            self.end = "only planned"
        self.planned, self.coming = steps, list(steps)
        return steps

    def read(self, file, careful):
        folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "plans")
        steps = read_plan(os.path.join(folder, file), self.guests, self.elbow)
        self.head = f"{file}: {len(steps)} steps, from somebody else"
        good, answer = check(steps, self.belief, self.goal)
        print(f"{file}: {len(steps)} steps. The checker " + ("accepts this plan." if good else f"refuses this plan: {answer}."))
        self.planned, self.coming = steps, list(steps)
        if not good and (careful or self.guests > 1):              # with 2 or 3 guests the robot never starts, also without the check
            self.note = self.end = "refused: " + answer
            self.planned = None
            return []
        if self.guests > 1:
            self.end = "only planned"
        return steps

    def look_around(self):
        print("  looks around and corrects its picture of the kitchen")
        self.belief, self.note = self.truth, "looked around, plans again"
        self.wait(1.0)

    # ---- doing -----------------------------------------------------------------------------
    def do(self, action):
        self.now, self.coming = action, self.coming[1:]
        works = action.possible(self.truth)
        words = action.name.split()
        if words[0] == "go" and works:
            self.drive(PLACES.get(words[-1], (self.x, self.y)))
            self.turn_to(FURNITURE.get(words[-1], (self.x, self.y - 1)))
        else:
            self.wait(0.9)
        if action.possible(self.belief):                           # only if its own list says that this step is possible
            self.belief = action.result(self.belief)               # the robot believes that it worked
        if works:
            self.truth = action.result(self.truth)
        else:
            missing = ", ".join(action.missing(self.truth))
            print(f"  {action.name}: did not work. Not true: {missing}")
            self.note = f"{action.name}: did not work"
        self.done.append((action.name, works))
        self.show_things()
        self.now = None
        self.step()
        return works

    def drive(self, to):
        self.turn_to(to)
        while (d := math.dist((self.x, self.y), to)) > 0.005:
            m = min(d, 1.0 * self.dt / 1000)
            self.x += m * math.cos(self.angle)
            self.y += m * math.sin(self.angle)
            self.metres += m
            self.step()
        self.x, self.y = to

    def turn_to(self, to):
        want = math.atan2(to[1] - self.y, to[0] - self.x)
        while abs(turn := (want - self.angle + math.pi) % (2 * math.pi) - math.pi) > 0.001:
            self.angle += max(-0.2, min(0.2, turn))
            self.step()

    def wait(self, seconds):
        for _ in range(int(seconds * 1000 / self.dt)):
            self.step()

    def step(self):
        self.t.setSFVec3f([self.x, self.y, 0])
        self.r.setSFRotation([0, 0, 1, self.angle])
        if self.robot.step(self.dt) == -1:
            sys.exit()
        self.seconds += self.dt / 1000
        self.show_things()
        self.panel.show(x=self.x, y=self.y, now=self.now.name if self.now else "nothing", steps=len(self.done), failed=self.failed(),
                        believed=self.part(self.belief), really=self.part(self.truth))
        if int(self.seconds * 1000 / self.dt) % 5 == 0:
            self.board.show(self)

    def part(self, state):
        """How much of the goal is true in this state, in percent."""
        return 100 * sum(s in state for s in self.goal) / len(self.goal) if self.goal else 100

    def show_things(self):
        """Moves the things of the simulated kitchen to where they really are."""
        hand = (self.x + 0.24 * math.cos(self.angle), self.y + 0.24 * math.sin(self.angle), 0.44)
        away, state = (0, 0, -2), self.truth
        place = {}
        for s in state:
            thing, _, where = s.partition(" at ")
            if where in FURNITURE and thing in SPOT:
                fx, fy = FURNITURE[where]
                dx, dy = SPOT[thing]
                side = where in ("table", "stove")
                place[thing] = (fx + (dy if side else dx), fy + (dx if side else dy), TOP)
            if s.startswith("hand holds "):
                place[s[11:]] = hand
        if "teabag in cup" in state:
            cx, cy, cz = place.get("cup", away)
            place["teabag"] = (cx + 0.05, cy, cz + 0.03)
        for thing in ("cup", "kettle", "milk", "teabag"):
            self.put(thing.upper(), place.get(thing, away))
        cx, cy, cz = place.get("cup", away)
        self.put("TEA", (cx, cy, cz + 0.115) if "hot water in cup" in state else away)
        kx, ky, kz = place.get("kettle", away)
        self.put("STEAM", (kx, ky, kz + 0.26) if "water hot" in state else away)
        for door in ("cupboard", "fridge"):
            angle = (-1.9 if door == "cupboard" else 2.6) if f"{door} open" in state else 0.0
            if self.where.get(door) != angle:
                self.where[door] = angle
                self.robot.getFromDef(door.upper() + "_DOOR").getField("rotation").setSFRotation([0, 0, 1, angle])

    def put(self, name, where):
        if self.where.get(name) != where:                          # only what really moved
            self.where[name] = where
            self.robot.getFromDef(name).getField("translation").setSFVec3f([float(v) for v in where])

    # ---- the end ---------------------------------------------------------------------------
    def failed(self):
        return sum(not ok for _, ok in self.done)

    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        missing = [g for g in self.goal if g not in self.truth]
        untidy = [s for s in sorted(self.truth) if s.startswith("hand holds") or s in LEFT_BEHIND]
        left = ", ".join(untidy) or "nothing"
        end = self.end or ("goal reached" if not missing else "goal NOT reached: " + ", ".join(missing))
        result = dict(end=end, states=" + ".join(f"{n:,}" for n in self.looked))
        if self.done:
            result.update(steps=len(self.done), failed=self.failed(), metres=self.metres, time=self.seconds, left=left)
            self.note = end
            print(f"{end[0].upper() + end[1:]}.  {len(self.done)} steps, {self.failed()} of them failed.  {self.metres:.1f} m, {self.seconds:.0f} s.  "
                  f"Left behind: {left}.")
        else:
            if self.planned is not None:
                result.update(steps=len(self.planned), metres=sum(a.metres for a in self.planned))
            print(f"{end[0].upper() + end[1:]}.  The robot has not moved.")
        return result

    def stay(self):
        while True:
            self.board.show(self)
            if self.robot.step(self.dt) == -1:
                sys.exit()


def floor_plan(surprise=False):
    """The kitchen for the map on the panel."""
    out = []
    for name, width, height, up in (("table", 1.0, 0.5, -0.38), ("cupboard", 0.44, 0.62, 0.42), ("sink", 0.44, 0.8, 0.5), ("stove", 0.9, 0.5, 0.36),
                                    ("fridge", 0.44, 0.62, 0.42)):
        x, y = FURNITURE[name]
        out += [box(x, y, width, height, "think" if name in DOORS else "grey"), text(x, y + up, name)]
    cup = FURNITURE["sink" if surprise else "cupboard"]
    return out + [circle(*cup, 0.08, "act"), text(cup[0] + 0.12, cup[1] - 0.52, "cup, at the start")]


class Board:
    """The plan, live: green done, red did not work, orange now, grey still to come."""

    def __init__(self, robot):
        self.d = robot.getDevice("board")
        self.w, self.h = self.d.getWidth(), self.d.getHeight()

    def show(self, k):
        d = self.d
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        d.setFont("Arial", 12, True)
        d.setColor(0x17212B)
        d.drawText(k.head or "thinking", 12, 8)
        d.setColor(0xE4572E if any(w in k.note for w in ("did not", "NOT", "refused", "no plan")) else 0x2E9E5B)
        if k.note:
            d.drawText(k.note[:75], 12, self.h - 20)
        rows = [(n, 0x2E9E5B if ok else 0xC0392B) for n, ok in k.done]
        rows += [(k.now.name, 0xE4572E)] if k.now else []
        rows += [(a.name, 0xA9B4BD) for a in k.coming]
        d.setFont("Arial", 11, True)
        for i, (name, colour) in enumerate(rows[:39]):
            x, y = 12 + (i // 13) * 190, 32 + (i % 13) * 14
            d.setColor(colour)
            d.fillOval(x + 4, y + 7, 4, 4)
            d.drawText(f"{i + 1} {name}", x + 13, y)
        d.setColor(0x5B51B8)
        d.setFont("Arial", 12, True)
        d.drawText("the robot believes", 600, 8)
        d.setFont("Arial", 11, True)
        for i, s in enumerate(sorted(k.belief)[:14]):
            d.setColor(0x5F6E7B if s in k.truth else 0xC0392B)
            d.drawText(s, 600, 32 + i * 14)
