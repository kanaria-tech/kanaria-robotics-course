"""Street, battery, board and the rule "plan". You do not need to change this file.

1 m in the picture is 100 m in reality, 1 s is 1 minute.
"""
import sys
from math import sqrt

from controller import Supervisor

SCALE, LAPSE = 100.0, 60.0
END, HILL, GRADE = 1200.0, 400.0, 0.08                  # m, m, 8%: the first 400 m go downhill, then the street is flat
MASS, ROLL, DRAG, EFFICIENCY, BASE = 40.0, 0.03, 4.0, 0.6, 40.0     # kg, -, N per (m/s)^2, -, W for all that is always on
SWITCH_OFF = 3.0                                        # volts per cell. Below, the electronics protect the battery


def power(speed, load, slope):
    """Watts from the battery. slope: 0.08 uphill, -0.08 downhill, 0 flat. Only the first part of the force grows with the mass.
    When the hill pushes enough, the motors need nothing. The robot then brakes, and no energy comes back."""
    force = (MASS + load) * 9.81 * (ROLL + slope) + DRAG * speed ** 2
    return BASE + max(0.0, force * speed / EFFICIENCY)


def plan(charge, distance, speed, reserve):
    """The better rule: the energy for the flat piece and for the hill, and a reserve. It uses the data sheet, and nothing
    in it knows about parcels or about the cold.
    The robot asks this question every 1.2 s, and between two questions it drives on. So the gauge at home can show a little
    less than the reserve: at 1 m/s up to 0.06 Wh, at 3 m/s up to 0.19 Wh."""
    flat, hill = max(0.0, distance - HILL), min(distance, HILL)                                  # m
    need = (power(speed, 0, 0.0) * flat + power(speed, 0, GRADE) * hill) / speed / 3600 if speed else 0.0     # Wh
    return charge < need + reserve


class Battery:
    """Six lithium cells in series. The gauge counts the energy that was taken out."""

    def __init__(self, wh, cold):
        self.full, self.used, self.heat = wh, 0.0, 0.0
        self.really = wh * (0.75 if cold else 1.0)       # Wh, what the chemistry gives today
        self.r = (0.06 if cold else 0.025) * 36.0 / wh    # ohm per cell
        self.volt = 4.2                                   # of one cell

    def voltage(self, watt, gone):
        """Volts of one cell at this power, when so many Wh are gone. 0: no current is large enough for this power."""
        x = max(0.0, 1 - gone / self.really)                                          # how full the cells really are
        rest = 3.0 + 1.2 * x ** 0.5 if x < 0.1 else 3.38 + 0.82 * (x - 0.1) / 0.9     # volts of a cell without load
        root = rest ** 2 - 4 * self.r * watt / 6
        return (rest + sqrt(root)) / 2 if root > 0 else 0.0                           # so that volt x current = watts of one cell

    def take(self, watt, seconds):
        """Takes energy out and returns for how many seconds this was possible. When a cell falls to 3.0 V on the way, the
        electronics switch off, and the time is shorter than asked."""
        gone = self.used + self.heat
        volt = self.voltage(watt, gone)
        loss = 6 * self.r * (watt / 6 / volt) ** 2 if volt else 0.0                   # W, stays inside. The gauge does not see it

        def after(t):
            return self.voltage(watt, gone + (watt + loss) * t / 3600)

        if volt <= SWITCH_OFF:
            seconds = 0.0
        elif after(seconds) <= SWITCH_OFF:                                            # it switches off within this time: when?
            early, late = 0.0, seconds
            for _ in range(40):
                middle = (early + late) / 2
                early, late = (middle, late) if after(middle) > SWITCH_OFF else (early, middle)
            seconds = early
        self.used += watt * seconds / 3600
        self.heat += loss * seconds / 3600
        self.volt = max(SWITCH_OFF, after(seconds))
        return seconds


class Trip:
    """The robot, its battery and the street, without Webots."""

    def __init__(self, speed, load, cold, wh):
        self.speed, self.load, self.battery = max(0.0, speed), load, Battery(wh, cold)
        self.distance = self.farthest = self.seconds = 0.0
        self.home = self.off = False

    @property
    def gauge(self):
        return self.battery.full - self.battery.used

    @property
    def at_the_end(self):
        return self.distance >= END

    @property
    def finished(self):
        return self.home or self.off

    def go(self, going_home, seconds, dt=0.1):
        """Drives for some seconds, in pieces of 0.1 s. A piece is shorter when it reaches the hill, the end of the street or the
        door, or when the battery switches off. So time and energy belong exactly to the way that was driven."""
        while seconds > 1e-9:                                                         # smaller than this: only rounding is left
            self.home = going_home and self.distance == 0
            if self.finished or (self.at_the_end and not going_home):
                return
            if going_home:
                on_the_hill = self.distance <= HILL
                goal, slope = (0.0, GRADE) if on_the_hill else (HILL, 0.0)
            else:
                on_the_hill = self.distance < HILL
                goal, slope = (HILL, -GRADE) if on_the_hill else (END, 0.0)
            to_goal = abs(goal - self.distance) / self.speed if self.speed else seconds + 1     # s
            piece = min(dt, seconds, to_goal)
            driven = self.battery.take(power(self.speed, self.load, slope), piece)
            self.off = driven < piece
            self.seconds += driven
            seconds -= piece
            if driven == to_goal:
                self.distance = goal
            else:
                self.distance += (-driven if going_home else driven) * self.speed
            self.farthest = max(self.farthest, self.distance)


class Street(Trip):
    """The same in Webots, with the board and the control panel."""

    def __init__(self, panel, speed, load, cold, wh):
        super().__init__(speed, load, cold, wh)
        self.s, self.panel = Supervisor(), panel
        self.ms = int(self.s.getBasicTimeStep())
        self.me = self.s.getSelf()
        self.board = Board(self.s.getDevice("board"), wh)
        panel.draw(MAP, picture())

    def drive(self, going_home):
        """One time step: 20 ms in the picture, 1.2 s in reality."""
        if self.s.step(self.ms) == -1:
            sys.exit()
        self.go(going_home, self.ms / 1000 * LAPSE)
        self.board.plot(self.distance, self.gauge, going_home)
        x, square = self.distance / SCALE, self.gauge / 6
        self.panel.show(distance=self.distance, gauge=self.gauge, volt=self.battery.volt, x=x,
                        out=None if going_home else square, back=square if going_home else None)
        z = 0.32 * (1 - x / 4) if x < 4 else 0.0
        self.me.getField("translation").setSFVec3f([x, 0, z + 0.01])
        self.me.getField("rotation").setSFRotation([0, 1, 0, 0.0798 if x < 4 else 0.0])

    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        missing = max(0.1, self.distance) if self.off else 0.0      # m. 5 cm must not look like "0.0 m"
        if self.home:
            text = f"HOME after {self.seconds / 60:.0f} minutes. Farthest point: {self.farthest:.0f} m. Gauge: {self.gauge:.1f} Wh left."
        else:
            lamp = self.s.getFromDef("LAMP").getField("appearance").getSFNode()
            lamp.getField("baseColor").setSFColor([0.8, 0.1, 0.1])
            lamp.getField("emissiveColor").setSFColor([0.8, 0.1, 0.1])
            text = f"BATTERY OFF, {missing:.{0 if missing >= 10 else 1}f} m from home. Farthest point: {self.farthest:.0f} m. Gauge: {self.gauge:.1f} Wh."
        print(text, flush=True)
        self.board.text(text, self.home)
        return {"end": "home" if self.home else "battery off", "farthest": self.farthest, "missing": missing,
                "gauge": self.gauge, "minutes": self.seconds / 60}

    def wait(self):
        while self.s.step(self.ms) != -1:
            pass


class Board:
    """Charge against distance: teal on the way out, red on the way home."""

    def __init__(self, display, wh):
        self.d, self.w, self.h, self.wh = display, display.getWidth(), display.getHeight(), wh
        d = display
        d.setFont("Arial", 14, True)
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, self.w, self.h)
        for part in (0, 0.5, 1):
            y = self.y(part * wh)
            d.setColor(0xD3DAE0)
            d.drawLine(70, y, self.w - 20, y)
            d.setColor(0x5F6E7B)
            d.drawText(f"{part * wh:.0f} Wh", 12, y - 8)
        for m in range(0, 1201, 200):
            d.drawText(f"{m} m", self.x(m) - 14, self.h - 22)

    def x(self, metres):
        return int(74 + (self.w - 140) * metres / 1200)

    def y(self, charge):
        return int(self.h - 34 - (self.h - 72) * charge / self.wh)

    def plot(self, metres, charge, back):
        self.d.setColor(0xE4572E if back else 0x0B8A8F)
        self.d.fillRectangle(self.x(metres), self.y(charge) - 1, 3, 3)

    def text(self, text, good):
        self.d.setColor(0x2E9E5B if good else 0xE4572E)
        self.d.drawText(text, 74, 8)


# ---------------------------------------------------------------- the map of the panel
MAP = "The gauge over the way"


def picture():
    """One square is 100 m to the right and 6 Wh upwards."""
    from panel import line, text
    drawing = [line([(0, k), (12, k)], "grey", 0.5) for k in range(0, 11, 2)] + [text(-1.0, k, f"{6 * k} Wh") for k in range(0, 11, 2)]
    drawing += [line([(k, 0), (k, 10)], "grey", 0.5) for k in range(0, 13, 2)] + [text(k, -0.6, f"{100 * k:,}") for k in range(0, 13, 2)]
    return drawing + [line([(4, 0), (4, 10)], "ink", 1.2), text(2, 10.4, "hill"), text(8, 10.4, "flat street"), text(6, -1.4, "metres from home")]
