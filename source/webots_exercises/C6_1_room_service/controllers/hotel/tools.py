"""The hotel: robot, doors, guests, faults, the board and the map on the panel. You do not need to change this file.

What your tree can use
  actions      drive_to(place, way)   place: 201, 202, 203, "reception".  way: "short" or "long"
               knock_and_wait(room)   until the guest opens
               hand_over(room)        only through an open door
               leave_note(room), charge(), slow_down()
  questions    done(room), battery_ok(), laser_ok()
"""
import math
import sys

from controller import Supervisor
from panel import box, circle, line, text
from trees import Timeout

W, H, X0 = 6.0, 2.6, 1.0                       # the corridor is a ring, the reception is at (1, 0)
RING = 2 * (W + H)
PLACE = {"reception": 0.0, 201: X0 + H + 1.5, 202: X0 + H + 3.0, 203: X0 + H + 4.5}
CORNERS = [X0, X0 + H, X0 + H + W, X0 + 2 * H + W]
CART = X0 + 1.35                               # the corridor on the left side of the picture
FAST, SLOW, MAX_TIME = 0.8, 0.3, 180           # m/s, m/s, s
DRAIN, RESERVE = 3.0, 10.0                     # % of the battery for each metre, and what must be left at the reception
MAP = "The hotel from above"


def on_ring(s):
    s %= RING
    if s < X0:
        return X0 - s, 0.0
    if s < CORNERS[1]:
        return 0.0, s - X0
    if s < CORNERS[2]:
        return s - CORNERS[1], H
    if s < CORNERS[3]:
        return W, H - (s - CORNERS[2])
    return W - (s - CORNERS[3]), 0.0


class Hotel:
    def __init__(self, fault, panel):
        assert fault in ("none", "cart", "asleep", "battery", "laser", "all"), fault
        self.fault, self.panel = fault, panel
        self.robot = Supervisor()
        self.dt = int(self.robot.getBasicTimeStep())
        self.time, self.s, self.speed, self.goal, self.blocked = 0.0, 0.0, FAST, None, 0.0
        self.heading = math.pi
        node = self.robot.getSelf()
        self.t, self.r = node.getField("translation"), node.getField("rotation")
        self.battery = 42.0 if fault in ("battery", "all") else 100.0
        self.delivered, self.notes, self.knocks, self.asked, self.dead, self.open = {}, {}, {}, {}, None, None
        self.cart_known = False
        self.has_cart = fault in ("cart", "laser", "all")
        if not self.has_cart:
            self.robot.getFromDef("CART").getField("translation").setSFVec3f([0, -3, 0])
        self.laser = self.robot.getDevice("laser")
        self.laser.enable(100)
        self.board = Board(self.robot)
        self.scan_age, self.steps = 0.0, 0
        Timeout.clock = lambda: self.time
        self.place()
        panel.draw(MAP, floor_plan(self.has_cart))

    # ---- the world -------------------------------------------------------------------------
    def place(self):
        x, y = on_ring(self.s)
        self.t.setSFVec3f([x, y, 0])
        self.r.setSFRotation([0, 0, 1, self.heading])

    def broken_laser(self):
        return self.fault in ("laser", "all") and self.time > 1.5

    def step(self, tree):
        """One time step. False if the robot is dead or the night is over."""
        if self.robot.step(self.dt) == -1:
            sys.exit()
        self.steps += 1
        self.time = self.steps * self.dt / 1000
        self.scan_age = self.scan_age + self.dt / 1000 if self.broken_laser() else 0.0
        x, y = on_ring(self.s)
        doing = [node.name for node in every_node(tree) if node.asked and node.status == "running" and not node.children]
        self.panel.show(x=x, y=y, battery=self.battery, home=self.needed(), orders=len(self.delivered), **({"doing": doing[-1]} if doing else {}))
        if self.steps % 6 == 1:
            self.board.show(tree, self)
        if self.dead or self.time >= MAX_TIME:
            return False
        for node in every_node(tree):              # a new tick begins, nobody has been asked yet
            node.asked = False
        return True

    def since(self, *action):
        """Seconds since an action began. If it was not asked at the last tick, somebody interrupted it, and it begins again."""
        start, last = self.asked.get(action, (self.time, -1.0))
        if self.time - last > 1.5 * self.dt / 1000:
            start = self.time
        self.asked[action] = start, self.time
        return self.time - start

    def ahead(self):
        """Free distance in front. A silent laser reports nothing, and nothing looks like a free way."""
        if self.broken_laser():
            return 9.0
        scan = self.laser.getRangeImage()
        n = len(scan)
        return min(scan[n // 2 - 7:n // 2 + 8])

    # ---- actions ---------------------------------------------------------------------------
    def drive_to(self, place, way="short"):
        """Drive to a place. Failure if something stands in the way. The robot remembers where it stood."""
        if self.goal is None or self.goal[:2] != (place, way):
            left = (PLACE[place] - self.s) % RING     # metres to go in the direction of growing s
            short = 1 if left <= RING / 2 else -1
            sign = short if way == "short" else -short
            if min(left, RING - left) < 0.012:
                return "success"
            if self.cart_known and (sign * (CART - self.s)) % RING < (sign * (PLACE[place] - self.s)) % RING:
                return "failure"
            self.goal, self.blocked = (place, way, sign), 0.0
        sign = self.goal[2]
        d = (sign * (PLACE[place] - self.s)) % RING
        if d < 0.012 or d > RING - 0.012:
            self.goal = None
            return "success"
        x, y = on_ring(self.s)
        nx, ny = on_ring(self.s + sign * 0.02)
        turn = (math.atan2(ny - y, nx - x) - self.heading + math.pi) % (2 * math.pi) - math.pi
        if abs(turn) > 0.02:
            self.heading += max(-0.14, min(0.14, turn))
            self.place()
            return "running"
        corner = min((sign * (c - self.s)) % RING for c in CORNERS)
        corner = 0.0 if corner > RING - 0.001 else corner
        if self.ahead() < min(0.50, corner + 0.33):
            self.blocked += self.dt / 1000
            if self.blocked > 3:                      # perhaps it goes away? No.
                self.goal, self.cart_known = None, True
                return "failure"
            return "running"
        ds = min(d, corner if corner > 0.001 else d, self.speed * self.dt / 1000)
        self.s = (self.s + sign * ds) % RING
        self.battery -= DRAIN * ds
        cx, cy = on_ring(CART)
        x, y = on_ring(self.s)
        if self.battery <= 0:
            self.battery, self.dead = 0.0, "battery empty in the corridor"
        if self.has_cart and abs(x - cx) < 0.40 and abs(y - cy) < 0.42:
            if self.speed > SLOW:
                self.dead = f"crash into the cleaning cart at {self.speed:.1f} m/s"
            else:                                     # slow enough: the bumper stops the robot
                self.s = (self.s - sign * 0.05) % RING
                self.goal, self.cart_known = None, True
                self.place()
                return "failure"
        self.place()
        return "running"

    def at(self, room):
        return abs(self.s - PLACE[room]) < 0.02

    def knock_and_wait(self, room):
        if not self.at(room):
            return "failure"
        waited = self.since("knock", room)
        if waited == 0:
            self.knocks[room] = self.knocks.get(room, 0) + 1
        if waited > 2 and not (room == 202 and self.fault in ("asleep", "all")):
            self.door(room, True)
            return "success"
        return "running"

    def hand_over(self, room):
        if not self.at(room) or self.open != room:
            return "failure"                          # nobody can take the order
        if self.since("hand over", room) < 1:
            return "running"
        self.door(room, False)
        if room not in self.delivered:
            self.delivered[room] = self.time
            self.robot.getFromDef(f"GIFT{room}").getField("translation").setSFVec3f([PLACE[room] - CORNERS[1] + 0.28, 2.98, 0.05])
        return "success"

    def leave_note(self, room):
        if not self.at(room):
            return "failure"
        self.notes[room] = self.time
        self.robot.getFromDef(f"NOTE{room}").getField("translation").setSFVec3f([PLACE[room] - CORNERS[1] - 0.28, 2.98, 0.005])
        return "success"

    def charge(self):
        if self.s > 0.02 and self.s < RING - 0.02:
            return "failure"                          # only at the reception
        self.battery = min(100.0, self.battery + 10 * self.dt / 1000)
        return "success" if self.battery >= 100 else "running"

    def slow_down(self):
        self.speed = SLOW
        return "success"

    def door(self, room, open_):
        self.open = room if open_ else None
        self.robot.getFromDef(f"DOOR{room}").getField("rotation").setSFRotation([0, 0, 1, 1.3 if open_ else 0])

    # ---- questions -------------------------------------------------------------------------
    def done(self, room):
        """Has this room got its order, or a note?"""
        return room in self.delivered or room in self.notes

    def battery_ok(self):
        """Enough to come home from here with 10% left?"""
        return self.battery > self.needed()

    def needed(self):
        """Battery for the way home and 10% more. The way does not lead past a cart that the robot knows."""
        metres = min(self.s, RING - self.s)
        if self.cart_known:
            metres = self.s if self.s < CART else RING - self.s
        return DRAIN * metres + RESERVE

    def laser_ok(self):
        """Did a new scan arrive during the last 0.3 seconds?"""
        return self.scan_age < 0.3

    # ---- the end ---------------------------------------------------------------------------
    def report(self, answer):
        """Prints the result and returns it for the table of the control panel."""
        home = min(self.s, RING - self.s) < 0.02
        end = self.dead or {"running": "the night is over, and the tree is still at work", "failure": "the tree gives up",
                            "success": "finished, at the reception" if home else "finished, but not at the reception"}[answer]
        knocked = ", ".join(f"{room} x{n}" for room, n in sorted(self.knocks.items())) or "nowhere"
        x, y = on_ring(self.s)                        # the bumper may have moved the robot during the last tick
        self.panel.show(x=x, y=y, battery=self.battery, home=self.needed(), orders=len(self.delivered), doing="nothing, the evening is over")
        self.board.show(None, self)
        self.board.final(f"After {self.time:.0f} s: {end}.", answer == "success" and home)
        print(f"After {self.time:.0f} s: {end}.  Orders: {len(self.delivered)} of 3, notes: {len(self.notes)}.  Battery: {self.battery:.0f}%.  "
              f"Knocked: {knocked}.")
        return dict(end=end, time=self.time, orders=len(self.delivered), notes=len(self.notes), battery=self.battery, knocked=knocked)

    def wait(self):
        """The evening is over. Keep the board until somebody stops the simulation."""
        while self.robot.step(self.dt) != -1:
            pass


def every_node(node):
    yield node
    for child in node.children:
        yield from every_node(child)


def floor_plan(cart):
    """The hotel for the map on the panel."""
    out = [line([(-0.5, -0.5), (W + 0.5, -0.5), (W + 0.5, H + 0.5), (-0.5, H + 0.5), (-0.5, -0.5)], "ink", 2), box(W / 2, H / 2, W - 1, H - 1, "grey"),
           circle(X0, 0, 0.14, "ok"), text(X0, 0.32, "reception")]
    for room in (201, 202, 203):
        x = on_ring(PLACE[room])[0]
        out += [box(x, H + 0.85, 0.9, 0.6, "think"), text(x, H + 0.8, str(room))]
    x, y = on_ring(CART)
    return out + ([box(x, y, 0.46, 0.5, "power"), text(x + 0.75, y, "cart")] if cart else [])


class Board:
    """The tree, live. Orange: running, green: success, red: failure, black: stopped before it was ready, grey: not asked yet.
    A full disc is an answer from this moment. A ring is an older answer, the node is not asked now."""
    COLOUR = {"running": 0xE4572E, "success": 0x2E9E5B, "failure": 0xC0392B, "stopped": 0x17212B, None: 0xA9B4BD}

    def __init__(self, robot):
        self.d, self.tree = robot.getDevice("board"), None
        self.w, self.h = self.d.getWidth(), self.d.getHeight()

    def rows(self, node, depth=0):
        yield depth, node
        for child in node.children:
            yield from self.rows(child, depth + 1)

    def show(self, tree, hotel):
        self.tree = tree = tree or self.tree
        d, rows = self.d, list(self.rows(tree))
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        per = (self.h - 34) // 14
        d.setFont("Arial", 10, True)
        columns = max(1, -(-len(rows) // per))
        for i, (depth, node) in enumerate(rows):
            x, y = 12 + (i // per) * (self.w - 20) // max(3, columns), 30 + (i % per) * 14
            d.setColor(self.COLOUR[node.status])
            (d.fillOval if node.asked else d.drawOval)(x + 5 + 12 * depth, y + 6, 4, 4)
            d.setColor(self.COLOUR[node.status if node.asked else None])
            d.drawText(node.name, x + 14 + 12 * depth, y)
        d.setColor(0x17212B)
        d.setFont("Arial", 12, True)
        d.drawText(f"{hotel.time:5.1f} s     battery {hotel.battery:3.0f}%     delivered {len(hotel.delivered)} of 3     "
                   f"laser {'ok' if hotel.laser_ok() else 'SILENT'}     speed {hotel.speed:.1f} m/s", 12, 8)

    def final(self, words, good):
        self.d.setColor(0xF1F4F6)
        self.d.fillRectangle(0, 0, self.w, 28)
        self.d.setColor(0x2E9E5B if good else 0xE4572E)
        self.d.setFont("Arial", 12, True)
        self.d.drawText(words, 12, 8)
