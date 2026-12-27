"""The simple way: a movement that is calculated once before the start, a small steering rule, and waiting in front of the crossing.
You do not need to change this file."""
from math import cos, hypot, pi, sin

from cafe_map import TROLLEY, TROLLEY_TO, TROLLEY_X
from planner import DT, SIZE, TWIST, Plan, PriceList, limited, move

GENTLE = 0.6                    # m/s2: the follower speeds up and brakes with this push
RATES = (1.0, 0.75, 0.5, 0.25, 0.0)
LOOK = 45                       # tenths of a second that it looks ahead
ROOM = 0.10                     # metres that it keeps from every place where the trolley can be
CROSSING = TROLLEY + SIZE + ROOM                # closer than this to the line of the trolley (sideways), it is on the crossing
FASTEST = 1.1                   # m/s: nobody rolls the trolley faster


def finished_path(robot, waiting, spilling, closeness, grip, way, things):
    """Drives once through the EMPTY room in the calculation, before the start. Returns the place for each tenth of a second.
    These plans look 2.5 seconds ahead, one for each tenth of a second. LOOK_AHEAD and PLAN_EVERY do not change this."""
    plan, places = None, [robot]
    while len(places) < 400 and (hypot(robot[0] - way.goal[0], robot[1] - way.goal[1]) > 0.10 or abs(robot[3]) > 0.05):
        plan = Plan(robot, PriceList(waiting, spilling, closeness, grip, way, things), grip, 2.5, plan)
        robot = move(robot, plan.next_pair())
        places.append(robot)
    return places


class Follower:
    """Follows the fixed movement like a film: rate 1.0 is the planned speed, 0.0 is standing still. Ten times per second it takes the
    quickest rate with which the trolley cannot come near it during the next 4.5 seconds, even at its fastest. If no rate is safe in this sense:
    before the crossing it brakes. On the crossing it leaves, if the trolley at its present speed stays clear for 2 seconds; else it stops."""

    def __init__(self, path):
        self.path = path
        self.restart()

    def restart(self):
        """Back to the beginning of the film, for the next bowl."""
        self.i, self.rate, self.drift, self.places, self.pushes, self.points, self.age = 0.0, 1.0, 0.0, [], [], 0.0, 0
        self.told = (0.0, 0.0)                                      # the speeds that the wheels were told last

    def at(self, i):
        i = min(max(i, 0.0), len(self.path) - 1.001)
        a, b, u = self.path[int(i)], self.path[int(i) + 1], i - int(i)
        return tuple(a[n] * (1 - u) + b[n] * u for n in range(5))

    def change(self, i, rate, drift, wanted):
        """The rate one step later, and its drift (change per step). Neither can jump: a push that changes suddenly makes the soup
        swing, so the push grows over five steps, about one swing."""
        most = GENTLE * DT / max(self.at(i)[3], 0.3)
        drift += limited(limited(0.3 * (wanted - rate), most) - drift, most / 5)
        return min(max(rate + drift, 0.0), 1.0), drift

    def film(self, wanted):
        """Where would it be if it aims at this rate?"""
        i, rate, drift, places = self.i, self.rate, self.drift, []
        for _ in range(LOOK):
            rate, drift = self.change(i, rate, drift, wanted)
            i += rate
            places.append(self.at(i))
        return places

    @staticmethod
    def free(film, trolley):
        """Is this film clear of every place that the trolley can reach by then? It only rolls towards smaller y."""
        for k, (x, y, *_) in enumerate(film, 1):
            low = trolley[1] - (FASTEST * k * DT if trolley[1] > TROLLEY_TO + 0.05 else 0.0)
            if hypot(x - trolley[0], y - min(max(y, low), trolley[1])) - TROLLEY - SIZE < ROOM:
                return False
        return True

    def pair(self, robot, trolley):
        """trolley: x, y and speeds, or None"""
        x, y, heading, speed, _ = robot
        films, n = [self.film(r) for r in RATES], 0
        if trolley:
            n = next((n for n, f in enumerate(films) if self.free(f, trolley)), None)
            if n is None:                                           # no rate is safe
                n = len(RATES) - 1                                  # brake
                if abs(x - TROLLEY_X) < CROSSING:                   # already on the crossing: better leave it, if the trolley is not close
                    away = [hypot(p[0] - trolley[0], p[1] - trolley[1] - trolley[3] * k * DT) for k, p in enumerate(films[0][:20], 1)]
                    n = 0 if min(away) - TROLLEY - SIZE > 0.02 else n
        self.rate, self.drift = self.change(self.i, self.rate, self.drift, RATES[n])
        self.i = min(self.i + self.rate, len(self.path) - 1.0)
        tx, ty, th, tv, tw = self.at(self.i)
        ahead = cos(th) * (tx - x) + sin(th) * (ty - y)             # metres that it is late
        side = -sin(th) * (x - tx) + cos(th) * (y - ty)             # metres to the left of the path
        turn = (heading - th + pi) % (2 * pi) - pi
        want_v = self.rate * tv + 1.0 * (ahead - self.rate * tv * DT / 2)
        want_w = self.rate * tw - (4.0 * side + 3.0 * turn) * max(speed, 0.2)
        self.places = [(x, y, heading, *self.told)] + films[n]      # where it will be if it keeps this rate
        self.pushes = [(limited((want_v - self.told[0]) / DT, 1.5), limited((want_w - self.told[1]) / DT, TWIST))]
        self.told = tuple(told + DT * push for told, push in zip(self.told, self.pushes[0]))
        return self.pushes[0]

    def start_of_step(self):
        return self.places[0]
