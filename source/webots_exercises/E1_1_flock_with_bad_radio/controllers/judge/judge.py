"""Puts the robots at their start, watches them from above, draws the board, writes the report.
The robots do not hear the judge. You do not need to change this file."""
import random
import sys
from math import atan2, cos, hypot, sin

from controller import Supervisor

sys.path.append("../flock")                      # the bales and the time of the breakdown stand there
from panel_setup import FIELD, MAP, line, panel  # noqa: E402
from tools import BALES, BODY, BREAK_TIME, FENCE  # noqa: E402

LINE, LIMIT, N = 6.0, 60.0, 10                   # goal line (metres), longest time (seconds), number of robots
TOUCH = 2 * BODY + 0.005                         # metres: two robots with closer middles have bumped into each other
ORANGE, TEAL = [0.89, 0.34, 0.18], [0.04, 0.54, 0.56]            # colours of the guides and of the others
panel.use("../flock/flock.py")                   # the numbers at the top of flock.py, or those from the control panel


class Field:
    def __init__(self):
        self.s = Supervisor()
        self.dt = int(self.s.getBasicTimeStep())
        self.robots = [self.s.getFromDef(f"R{i}") for i in range(N)]
        self.board = Board(self.s.getDevice("board"))
        dice = random.Random(panel["START"])
        for i, r in enumerate(self.robots):      # START = 1 is the start in the world file
            x, y, a = -6.4 + 0.75 * (i // 4), -1.1 + 0.75 * (i % 4), 0.0
            x, y, a = x + dice.uniform(-0.12, 0.12), y + dice.uniform(-0.12, 0.12), a + dice.uniform(-0.6, 0.6)
            r.getField("translation").setSFVec3f([round(x, 3), round(y, 3), 0])
            r.getField("rotation").setSFRotation([0, 0, 1, round(a, 3)])
            guide = i < panel["GUIDES"]
            self.s.getFromDef(f"FLAG{i}").getField("translation").setSFVec3f([-0.1, 0, 0.3 if guide else -1])
            self.s.getFromDef(f"TOP{i}").getField("baseColor").setSFColor(ORANGE if guide else TEAL)
            panel.plots[0]["tracks"][i].update(label=f"{i}, guide" if guide else f"{i}", colour="act" if guide else "sense")
        self.crossed, self.touching, self.bumps, self.nearest, self.widest = {}, set(), 0, 9.0, 0.0

    def look(self):
        """One look from above, and what follows from it. False: the run is over."""
        self.t = self.s.getTime()
        self.pos = [r.getPosition() for r in self.robots]
        self.alive = [not (i == panel["BROKEN"] and self.t > BREAK_TIME) for i in range(N)]
        for i in range(N):
            if self.alive[i] and self.pos[i][0] > LINE:
                self.crossed.setdefault(i, self.t)
            for j in range(i):
                gap = self.distance(i, j)
                self.nearest = min(self.nearest, gap)
                if gap < TOUCH and (i, j) not in self.touching:
                    self.bumps += 1
                    self.touching.add((i, j))
                elif gap > TOUCH + 0.05:
                    self.touching.discard((i, j))
        # who is in range of whom, with and without a boss. (With a boss only the messages from and to robot 0 are used.)
        self.links = [(i, j) for i in range(N) for j in range(i) if self.alive[i] and self.alive[j]
                      and self.distance(i, j) <= panel["RADIO_RANGE"]]
        if not self.crossed:                     # how far is the last one from the middle of the group?
            crew = [p for p, a in zip(self.pos, self.alive) if a]
            mid = [sum(p[k] for p in crew) / len(crew) for k in (0, 1)]
            self.widest = max(self.widest, max(hypot(p[0] - mid[0], p[1] - mid[1]) for p in crew))
        self.west = min(p[0] for p in self.pos)
        return self.t < LIMIT - 0.001 and any(self.alive[i] and i not in self.crossed for i in range(N))

    def distance(self, i, j):
        return hypot(self.pos[i][0] - self.pos[j][0], self.pos[i][1] - self.pos[j][1])

    def widen_map(self):
        """Without a right guide the group can drive far to the west. Then the map in the control panel grows on this side."""
        across = panel.plots[0]["xr"]
        if self.west < across[0] + 0.5:
            across[0] = round(self.west) - 4
            panel.draw(MAP, FIELD)               # sends the map with its new edge

    def pieces(self):
        """Number of groups that are out of range of each other. Lost messages do not count here."""
        group = list(range(N))
        for i, j in self.links:
            a, b = group[i], group[j]
            group = [a if g == b else g for g in group]
        return len({g for g, a in zip(group, self.alive) if a})

    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        crew = sum(self.alive)
        there = len(self.crossed)
        last = max(self.crossed.values()) if there == crew else None
        print("---------------- Report of the judge ----------------")
        print(f"Over the line      {there} of {crew} working robots" + (f", the last one after {last:.0f} s" if last else f" after {LIMIT:.0f} s"))
        order = sorted(self.crossed.items(), key=lambda z: z[1])
        print("Who, and when      " + ("robots " + ", ".join(f"{i} ({t:.0f} s)" for i, t in order) if order else "nobody"))
        print(f"Bumps              {self.bumps}   (smallest distance between two middles {self.nearest:.2f} m, robots are {2 * BODY:.2f} m wide)")
        print(f"Together?          farthest robot {self.widest:.1f} m from the middle of the group")
        print("End of the report.")
        return {"over": f"{there} of {crew}", "last": last, "bumps": self.bumps, "far": self.widest}


class Board:
    """The field from above, on the small display in the corner."""

    def __init__(self, display):
        self.d, self.w, self.h = display, display.getWidth(), display.getHeight()
        self.west, self.scale = -7.7, 26.0       # the left edge of the picture in metres, points for one metre

    def xy(self, x, y):
        return int(14 + (x - self.west) * self.scale), int(self.h - 34 - (y + FENCE) * self.scale)

    def draw(self, f):
        d = self.d
        if f.west < self.west + 0.3:             # somebody leaves the picture: show more, and everything smaller
            self.west = f.west - 4
            self.scale = min(26.0, (self.w - 14) / (9.0 - self.west))
        d.setColor(0xE6EDDD)
        d.fillRectangle(0, 0, self.w, self.h)
        d.setColor(0xF2A93B)
        d.fillRectangle(*self.xy(LINE, FENCE), 3, int(2 * FENCE * self.scale))
        d.setColor(0xC9A253)
        for x, y, r in BALES:
            d.fillOval(*self.xy(x, y), int(r * self.scale), int(r * self.scale))
        d.setColor(0x5B51B8)
        for i, j in f.links:
            d.drawLine(*self.xy(*f.pos[i][:2]), *self.xy(*f.pos[j][:2]))
        for i, (x, y, _) in enumerate(f.pos):
            d.setColor(0x9AA5AE if not f.alive[i] else 0xE4572E if i < panel["GUIDES"] else 0x0B8A8F)
            d.fillOval(*self.xy(x, y), 5, 5)
            o = f.robots[i].getOrientation()
            a = atan2(o[3], o[0])
            d.drawLine(*self.xy(x, y), *self.xy(x + 0.42 * cos(a), y + 0.42 * sin(a)))
        d.setColor(0x17212B)
        d.setFont("Arial", 12, True)
        d.drawText(f"{f.t:4.0f} s     over the line {len(f.crossed)}/{sum(f.alive)}     bumps {f.bumps}     radio links {len(f.links)}", 12, self.h - 24)


field, k, going = Field(), 0, True
while going and field.s.step(field.dt) != -1:
    going = field.look()
    k += 1
    if k % 5 == 0 or not going:
        field.board.draw(field)
        field.widen_map()
        panel.show(over=len(field.crossed), pieces=field.pieces(), bumps=field.bumps,
                   **{f"{a}{i}": round(field.pos[i][n], 2) for i in range(N) for n, a in enumerate("xy")})
if not going:
    panel.draw(MAP, FIELD + [line([field.pos[i][:2], field.pos[j][:2]], "think", 1) for i, j in field.links])
    panel.result(**field.report())
