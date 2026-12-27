"""World, robot and report. You do not need to change this file."""
import math
from statistics import median

from corridor import CENTRE, GOAL, HALF, MIDDLE, RADIUS, WALLS, distance
from radio import Channel, Link

SCAN_SIZE, COMMAND_SIZE, PACKET = 1500, 100, 1500      # bytes. A camera picture travels in packets of this size


class World:
    def __init__(self, loss, scan, command, start, camera, watchdog, luck=1):
        self.setup()
        self.up = Link(loss, 250, seed=100 * luck - 99)            # from the robot to the laptop, 250 kB/s
        self.down = Link(loss, 250, seed=100 * luck - 98)          # from the laptop to the robot, another 250 kB/s
        self.scan = Channel(self.up, *scan, SCAN_SIZE)
        self.command = Channel(self.down, *command, COMMAND_SIZE)
        self.start = Channel(self.down, *start, COMMAND_SIZE)
        self.camera, self.watchdog = 1000 * camera, watchdog

    # --- these five belong to Webots
    def setup(self):
        from controller import Supervisor
        self.robot = robot = Supervisor()
        self.dt = robot.getBasicTimeStep() / 1000
        self.lidar = robot.getDevice("laser")
        self.lidar.enable(100)                                     # one scan every 0.1 s
        self.place, self.turn = robot.getSelf().getField("translation"), robot.getSelf().getField("rotation")
        self.board = Board(robot.getDevice("board"))

    def step(self):
        return self.robot.step(int(1000 * self.dt)) != -1

    def ranges(self, x, y, theta):
        """360 beams from the back over the left side; beams 179 and 180 are straight ahead."""
        return [r if r < 8 else 8.0 for r in self.lidar.getRangeImage()]

    def move(self, x, y, theta):
        """The next step puts the robot there, and then the laser measures."""
        self.place.setSFVec3f([x, y, 0])
        self.turn.setSFRotation([0, 0, 1, theta])

    def show(self, t, x, y, v, age, middle):
        from panel_setup import panel
        self.board.draw(t, x, y, age)
        panel.show(x=x, y=y, speed=v, age=age, middle=100 * middle)

    # --- one drive
    def run(self, steer):
        x = y = theta = v = w = t = 0.0
        going, stamp, last = False, None, 0.0                     # stamp: when was the scan behind the last command taken?
        halted, stopped = False, 0.0                              # halted: the watchdog has stopped the robot
        ages, worst, tick, end = [], 0.0, 0, ""
        while not end:
            theta += w * self.dt                                  # the step from t to t + dt, with the command that was valid at t
            x += v * math.cos(theta) * self.dt
            y += v * math.sin(theta) * self.dt
            stopped += halted * self.dt
            self.move(x, y, theta)
            if not self.step():
                return {}
            tick += 1
            t = tick * self.dt                                    # from here on, place, scan and commands belong to the same time t
            if tick % 5 == 0:                                     # ten scans per second, stamped by the robot
                for _ in range(math.ceil(self.camera / PACKET)):  # the camera shares the air
                    self.up.packet(t, PACKET)
                self.scan.publish(t, (t, self.ranges(x, y, theta)))
            if tick == 25:                                        # the laptop says "start!" after half a second
                self.start.publish(t, "start!")
            if self.start.take(t):
                going = True
            message = self.scan.take(t)
            if message:                                           # on the laptop
                self.command.publish(t, (message[0], steer(message[1])))
            answer = self.command.take(t)
            if answer and going:                                  # back on the robot
                stamp, last = answer[0], t
                v, w = answer[1]["v"], answer[1]["w"]
                ages.append(1000 * (t - stamp))
            halted = self.watchdog is not None and stamp is not None and t - last >= self.watchdog - 1e-9
            if halted:
                v = w = 0.0
            middle = distance(x, y, MIDDLE)
            worst = max(worst, middle)
            self.show(t, x, y, v, None if stamp is None else 1000 * (t - stamp), middle)
            if distance(x, y, WALLS) < RADIUS:
                end = "crashed into the wall"
            elif x > GOAL:
                end = "arrived"
            elif x < CENTRE[0][0]:
                end = "left the corridor at its beginning"
            elif t >= 10 and not going:
                end = "never started"
            elif t >= 60:
                end = "not there after 60 s"
        return self.report(end, t, x, ages, worst, stopped)

    def report(self, end, t, x, ages, worst, stopped):
        """Prints the result and returns it for the table of the control panel."""
        sent, lost = self.up.sent + self.down.sent, self.up.lost + self.down.lost
        result = {"end": end, "time": t, "worst": 100 * worst, "lost": lost}
        print(f"Result: {end}, {t:.1f} s, at x = {x:.1f} m.  Largest distance from the middle: {100 * worst:.0f} cm "
              f"(on a straight piece, it touches the wall at {100 * (HALF - RADIUS):.0f} cm).")
        if ages:
            result.update(typical=median(ages), oldest=max(ages), stopped=stopped)
            print(f"Age of the scan behind a command, when the command arrives: typical {result['typical']:.0f} ms, oldest {result['oldest']:.0f} ms.  "
                  f"Stopped by the watchdog for {stopped:.1f} s.")
        print(f"Radio: {sent} packets sent, {lost} lost.")
        return result

    def wait(self):
        while self.step():
            pass


class Board:
    """Left: the path from above. Right: how old is the scan behind the last command at this moment?"""

    def __init__(self, display):
        self.d = d = display
        self.w, self.h = d.getWidth(), d.getHeight()
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        d.setFont("Arial", 13, True)
        d.setColor(0x5F6E7B)
        d.drawText("path of the robot", 12, 8)
        for a, b in WALLS:
            d.drawLine(*self.px(*a), *self.px(*b))
        self.page = 0
        self.clear_right()

    def clear_right(self):
        self.d.setColor(0xF1F4F6)
        self.d.fillRectangle(505, 0, self.w - 505, self.h)
        self.d.setColor(0x5F6E7B)
        self.d.drawText("age of the data, 0 to 2 s (red: > 0.4 s)", 520, 8)
        self.d.setColor(0xC9D1D7)
        for s in (0, 1, 2):
            self.d.drawLine(520, self.h - 14 - 85 * s, self.w - 12, self.h - 14 - 85 * s)

    def px(self, x, y):
        return int(38 + x * 43), int(self.h / 2 + 12 - y * 43)

    def draw(self, t, x, y, age):
        self.d.setColor(0xE4572E)
        self.d.fillRectangle(*self.px(x, y), 3, 3)
        if age is None:                                            # no command yet
            return
        if int(t / 25) != self.page:                               # after 25 s the right side begins again
            self.page = int(t / 25)
            self.clear_right()
        self.d.setColor(0x2E9E5B if age < 150 else 0xF2A93B if age < 400 else 0xE4572E)
        top = int(85 * min(2000, age) / 1000) + 2
        self.d.fillRectangle(int(520 + t % 25 * 13), self.h - 14 - top, 2, top)
