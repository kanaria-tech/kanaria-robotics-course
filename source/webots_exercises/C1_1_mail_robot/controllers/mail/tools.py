"""The world of the mail robot: drivers, map, report. You do not need to change this file."""
import math
import os

from controller import Supervisor

import tinyros as ros
from corridor import BOX, WALLS, distance
from panel_setup import MAP, drawing, panel

LATE = 0.16                                   # seconds between measuring and publishing a scan (8 steps of 0.02 s)
LONGEST = 60.0                                # seconds: then the run ends, also if the robot still moves
RECORDING = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "recordings", "last_run.jsonl")
RADIUS = 0.17                                 # metres: the robot, seen from above
BOXES = {"laser_driver": (10, 30), "base_driver": (10, 112), "navigator": (146, 71), "mapper": (282, 30), "vision": (282, 112)}


def scan_point(x, y, theta, i, distance):
    """Where in the corridor is the point that beam i has seen? The 360 beams go from left to right, 1 degree apart;
    beams 179 and 180 lie half a degree to the left and to the right of straight ahead."""
    angle = theta + math.radians(179.5 - i)
    return x + distance * math.cos(angle), y + distance * math.sin(angle)


class World:
    def __init__(self, use_stamp, watchdog):
        self.robot = robot = Supervisor()
        self.step = int(robot.getBasicTimeStep())
        self.lidar = robot.getDevice("laser")
        self.lidar.enable(self.step)               # always a fresh picture; the laser driver takes one every 0.1 s
        self.place = robot.getSelf().getField("translation")
        self.turn = robot.getSelf().getField("rotation")
        self.x = self.y = self.theta = self.v = self.w = 0.0
        self.use_stamp, self.watchdog, self.ahead = use_stamp, watchdog, None
        self.order, self.last_command = None, 0.0  # what the navigator has ordered, and when
        self.tf = ros.TransformBuffer()
        self.on_the_way, self.errors, self.cells, self.board = [], [], set(), Board(robot.getDevice("board"))
        self.crash, self.time, self.still = None, 0.0, 0.0             # crash: "wall" or "box". still: seconds since the run is finished
        self.stands_since = None                                       # the moment when the robot stopped for the last time. None: it moves

    # --- drivers
    def start_drivers(self):
        executor = ros.Executor()
        self.workers = [executor]
        base = ros.Node("base_driver", executor)
        self.odom = base.create_publisher("/odom")
        base.create_subscription("/cmd_vel", self.on_command)
        base.create_timer(self.step / 1000, self.publish_odom)
        self.laser = ros.Node("laser_driver", executor)
        self.scans = self.laser.create_publisher("/scan")
        self.laser.create_timer(0.1, self.measure)
        self.laser.create_timer(self.step / 1000, self.publish_scan)

    def measure(self):
        ranges = [round(r, 3) if r < 9 else 9.0 for r in self.lidar.getRangeImage()]
        self.on_the_way.append((ros.now + LATE, {"stamp": round(ros.now, 3), "frame": "laser", "ranges": ranges}))

    def publish_scan(self):
        while self.on_the_way and self.on_the_way[0][0] <= ros.now + 1e-6:
            scan = self.on_the_way.pop(0)[1]
            self.ahead = min(scan["ranges"][170:190])
            self.scans.publish(scan)

    def on_command(self, command):
        self.order, self.last_command = (command["v"], command["w"]), ros.now
        self.v, self.w = self.order

    def publish_odom(self):
        self.odom.publish({"stamp": round(ros.now, 3), "x": round(self.x, 4), "y": round(self.y, 4), "theta": round(self.theta, 4)})

    # --- mapper
    def start_mapper(self):
        executor = ros.Executor()
        self.workers.append(executor)
        ros.Node("mapper", executor).create_subscription("/scan", self.draw, depth=5)

    def draw(self, scan):
        x, y, theta = self.tf.lookup_transform(scan["stamp"] if self.use_stamp else self.tf.poses[-1][0])
        for i in range(0, 360, 4):
            if scan["ranges"][i] < 6:
                px, py = scan_point(x, y, theta, i, scan["ranges"][i])
                self.board.point(px, py)
                self.errors.append(distance(px, py, WALLS + BOX))
                self.cells.add((round(px / 0.04), round(py / 0.04)))

    # --- main loop
    def run(self, workers, laser_dies_at):
        ros.bag = open(RECORDING, "w", encoding="utf-8")
        dt = self.step / 1000
        while self.still < 1.5 and self.time < LONGEST and self.robot.step(self.step) != -1:
            t = self.time = self.robot.getTime()                          # x, y, theta: where the robot is now
            for name, pieces in (("wall", WALLS), ("box", BOX)):
                if self.crash is None and distance(self.x, self.y, pieces) < RADIUS:
                    self.crash = name
            if laser_dies_at is not None and t >= laser_dies_at and self.laser.alive:
                self.laser.alive = False
                print(f"{t:5.1f} s  the node laser_driver has died")
            self.tf.set_transform(t, self.x, self.y, self.theta)
            ros.spin_once(t, self.workers + workers)
            if self.crash is not None or (self.watchdog is not None and t - self.last_command > self.watchdog + 1e-6):
                self.v = self.w = 0.0
            if self.v or self.w:
                self.stands_since = None
            elif self.stands_since is None:
                self.stands_since = t
            self.board.graph(t, self.x, self.y)
            panel.show(x=self.x, y=self.y, speed=self.v, ahead=self.ahead, silence=t - self.last_command)
            self.theta += self.w * dt                                     # where it will be after the next step
            self.x += self.v * math.cos(self.theta) * dt
            self.y += self.v * math.sin(self.theta) * dt
            self.place.setSFVec3f([self.x, self.y, 0])
            self.turn.setSFRotation([0, 0, 1, self.theta])
            self.still = self.still + dt if self.finished() else 0.0
        ros.bag.close()
        ros.bag = None

    def finished(self):
        """A robot that the watchdog has stopped may drive again: it has finished only if no command can come any more.
        A command needs a scan. So a scan must still be possible: from a living laser, or in the queue of the navigator."""
        waiting = self.laser.alive or any(queue for node, _, queue in ros.subscribers["/scan"] if node.name == "navigator")
        return self.crash or self.order == (0.0, 0.0) or (self.v == self.w == 0.0 and not waiting)

    def report(self, navigator):
        """Prints the result and returns it for the table of the control panel."""
        gap, time = None, self.time if self.still < 1.5 else self.stands_since      # when the robot stopped for the last time, or crashed
        (left, _), (right, _) = BOX[0]
        if self.crash:
            end = f"crashed into the {self.crash}"
            print(f"{time:5.1f} s  CRASH into the {self.crash} at x = {self.x:.2f}, y = {self.y:.2f}")
        elif self.still < 1.5:
            end = f"not finished after {LONGEST:.0f} s"
            print(f"The robot has not finished after {time:.0f} s, x = {self.x:.2f}, y = {self.y:.2f}.")
        elif self.order == (0.0, 0.0) and self.y > 2 and left - RADIUS < self.x < right + RADIUS:
            end, gap = "stopped before the box", 100 * distance(self.x, self.y, BOX)
            print(f"Stopped after {time:.1f} s, {gap:.0f} cm before the box (measured from the laser; the robot needs 17 cm).")
        else:
            end = "stopped on the way"
            print(f"Stopped after {time:.1f} s, on the way, at x = {self.x:.2f}, y = {self.y:.2f}.")
        waited = max([navigator.waited] + [self.time - asked for asked, node, *_ in navigator.executor.jobs if node is navigator])
        print(f"Longest time that the navigator waited for its worker: {1000 * waited:.0f} ms.")
        result = {"end": end, "time": time, "gap": gap, "waited": 1000 * waited}
        if self.errors:
            result["error"], result["wrong"] = 100 * sum(self.errors) / len(self.errors), 100 * sum(e > 0.1 for e in self.errors) / len(self.errors)
            print(f"Map: {len(self.errors)} points, average distance to the nearest wall or box {result['error']:.1f} cm, {result['wrong']:.0f}% of them more than 10 cm.")
        print("Messages: " + "  ".join(f"{k} {v}" for k, v in sorted(ros.counts.items())) + ".  All of them are in recordings/last_run.jsonl.")
        panel.draw(MAP, drawing([(0.04 * i, 0.04 * k) for i, k in self.cells]))
        return result

    def wait(self):
        while self.robot.step(self.step) != -1:
            pass


class Board:
    """Left: the nodes, bright while they work. Right: the map that the mapper draws."""

    def __init__(self, display):
        self.d = d = display
        self.w, self.h, self.old = d.getWidth(), d.getHeight(), {}
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        d.setFont("Arial", 12, True)
        d.setColor(0x9AA6B0)
        for a, b in ((("laser_driver", 118, 12), ("navigator", 0, 8)), (("navigator", 0, 20), ("base_driver", 118, 14)),
                     (("laser_driver", 118, 8), ("mapper", 0, 8))):
            d.drawLine(BOXES[a[0]][0] + a[1], BOXES[a[0]][1] + a[2], BOXES[b[0]][0] + b[1], BOXES[b[0]][1] + b[2])
        d.setColor(0x5F6E7B)
        for text, x, y in (("/scan", 186, 20), ("/cmd_vel, /odom", 134, 134), ("map", 480, 6)):
            d.drawText(text, x, y)

    def px(self, x, y):
        return int(440 + x * 24), int(self.h - 24 - y * 24)

    def point(self, x, y):
        self.d.setColor(0xE4572E)
        u, v = self.px(x, y)
        if 412 < u < self.w - 2 and 2 < v < self.h - 2:
            self.d.fillRectangle(u, v, 2, 2)

    def graph(self, t, x, y):
        for name, (u, v) in BOXES.items():
            node = ros.nodes[name]
            busy = t - node.last_run < 0.06 or (name == "vision" and node.last_run > 0 and node.executor.busy_until > t)
            colour = 0xE4572E if not node.alive else 0x0B8A8F if busy else 0x9AA6B0
            if self.old.get(name) != colour:
                self.old[name] = colour
                self.d.setColor(colour)
                self.d.fillRectangle(u, v, 118, 28)
                self.d.setColor(0xFFFFFF)
                self.d.drawText(name, u + 9, v + 8)
        self.d.setColor(0x5B51B8)
        self.d.fillRectangle(*self.px(x, y), 3, 3)
