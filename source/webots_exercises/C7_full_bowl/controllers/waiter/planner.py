"""Finds a movement: a list of pushes that costs few points. You do not need to change this file.

A plan is a list of pairs (push, turn), one pair for each tenth of a second.
    push: how strongly the motors push forwards (above 0) or backwards (below 0), in m/s2
    turn: how strongly they turn the robot to the left (above 0) or to the right (below 0), in rad/s2
improve() makes a plan better, step by step. Its method is called iterative LQR (lecture C7, Go deeper C7.G6)."""
from math import atan2, cos, hypot, pi, sin

DT = 0.1                        # seconds, length of one step
MOTOR, TWIST = 2.0, 8.0         # the strongest push of the motors: m/s2 forwards and backwards, rad/s2 for turning
TOP, SPIN = 1.5, 3.0            # the largest speed (m/s) and turning speed (rad/s)
SIZE = 0.25                     # radius of the robot, metres
NEAR = 0.40                     # closer than this to a thing costs points, metres
TOUCH = 0.10                    # closer than this costs very many points
END = 1.5                       # points at the end of the plan for every metre that is still to go (times the price of waiting)
FIVE = range(5)


def move(robot, pair):
    """The model: where is the robot after one step? robot = (x, y, heading, speed, turning speed)"""
    x, y, heading, speed, turning = robot
    push, turn = pair
    middle, towards = speed + push * DT / 2, heading + turning * DT / 2
    return (x + middle * cos(towards) * DT, y + middle * sin(towards) * DT,
            heading + (turning + turn * DT / 2) * DT, speed + push * DT, turning + turn * DT)


def drive(robot, pushes):
    """All places of a plan, from the first to the last."""
    places = [robot]
    for pair in pushes:
        places.append(move(places[-1], pair))
    return places


class PriceList:
    """What a movement costs. way(x, y): metres still to go. things: functions that give the distance to one thing."""

    def __init__(self, waiting, spilling, closeness, grip, way, things):
        self.waiting, self.spilling, self.closeness, self.way, self.things = waiting, spilling, closeness, way, things
        self.hold = (9.81 * grip) ** 2                     # the floor cannot push more than this (squared)

    def step(self, robot, pair, k):
        """Points per second for step number k. The same formulas with their slopes are in slopes()."""
        x, y, _, speed, turning = robot
        push, turn = pair
        side = speed * turning                             # the push to the side in a bend
        both = push * push + side * side
        points = self.waiting * self.way(x, y)[0] + self.spilling * both + 0.01 * turn * turn
        if both > self.hold:                               # more than the floor can give
            points += 200 * (both / self.hold - 1) ** 2
        for thing in self.things:
            gap = thing(x, y, k)[0] - SIZE
            if gap < NEAR:
                points += self.closeness * (NEAR - gap) ** 2
                if gap < TOUCH:
                    points += 500 * (TOUCH - gap) ** 2
        if speed > TOP or speed < 0:
            points += 50 * (speed - (TOP if speed > TOP else 0)) ** 2
        if abs(turning) > SPIN:
            points += 20 * (abs(turning) - SPIN) ** 2
        return points

    def end(self, robot):
        """The price for everything after the plan: the metres that are left when the plan ends."""
        return END * self.waiting * self.way(robot[0], robot[1])[0]

    def total(self, places, pushes):
        return DT * sum(self.step(places[k + 1], pair, k + 1) for k, pair in enumerate(pushes)) + self.end(places[-1])

    def slopes(self, robot, pair, k):
        """How the points of one step change with x, y, speed, turning speed, push and turn (first and second slopes)."""
        x, y, _, speed, turning = robot
        push, turn = pair
        side = speed * turning
        _, dx, dy = self.way(x, y)
        gx, gy, xx, xy, yy = self.waiting * dx, self.waiting * dy, 0.0, 0.0, 0.0
        for thing in self.things:
            gap, nx, ny = thing(x, y, k)
            gap -= SIZE
            if gap < NEAR:
                first, second = 2 * self.closeness * (NEAR - gap), 2 * self.closeness
                if gap < TOUCH:
                    first, second = first + 1000 * (TOUCH - gap), second + 1000
                gx, gy = gx - first * nx, gy - first * ny
                xx, xy, yy = xx + second * nx * nx, xy + second * nx * ny, yy + second * ny * ny
        both = push * push + side * side
        over = max(0.0, both / self.hold - 1)
        c = 2 * self.spilling + 800 * over / self.hold     # slope of the points with the push, divided by the push
        o = 1600 / self.hold ** 2 if over > 0 else 0.0
        gv, gw, gp = c * side * turning, c * side * speed, c * push
        vv, vw, ww = c * turning * turning, c * speed * turning, c * speed * speed
        vv, vw, ww = vv + o * (side * turning) ** 2, vw + o * side * side * turning * speed, ww + o * (side * speed) ** 2
        pp, pv, pw = c + o * push * push, o * push * side * turning, o * push * side * speed
        if speed > TOP or speed < 0:
            gv, vv = gv + 100 * (speed - (TOP if speed > TOP else 0)), vv + 100
        if abs(turning) > SPIN:
            gw, ww = gw + 40 * (turning - (SPIN if turning > 0 else -SPIN)), ww + 40
        return (gx, gy, xx, xy, yy), (gv, gw, vv, vw, ww), (gp, 0.02 * turn, pp, 0.02, pv, pw)


def limited(value, limit):
    return -limit if value < -limit else limit if value > limit else value


def improve(robot, pushes, prices, rounds=8, seen=None):
    """Changes all pushes at the same time so that the plan costs less, and repeats this up to `rounds` times.
    Returns (points, pushes, places). seen: a list that gets the first guess and the plan after each round."""
    places = drive(robot, pushes)
    best, stiff = prices.total(places, pushes), 1e-3
    seen = [] if seen is None else seen
    seen.append((best, pushes, places))
    for _ in range(rounds):
        advice = backwards(places, pushes, prices, stiff)
        part, better = 1.0, False
        while advice and part > 0.02:                      # try the whole change, then smaller parts of it
            new_pushes, new_places = [], [robot]
            for old, pair, (p, t, P, T) in zip(places, pushes, advice):
                off = [new_places[-1][i] - old[i] for i in FIVE]
                pair = (limited(pair[0] + part * p + sum(P[i] * off[i] for i in FIVE), MOTOR),
                        limited(pair[1] + part * t + sum(T[i] * off[i] for i in FIVE), TWIST))
                new_pushes.append(pair)
                new_places.append(move(new_places[-1], pair))
            points = prices.total(new_places, new_pushes)
            if points < best - 1e-9:
                better = True
                break
            part *= 0.4
        if not better:
            if stiff > 10:
                break
            stiff *= 30                                    # smaller, more careful changes
            continue
        gain, best, pushes, places = best - points, points, new_pushes, new_places
        seen.append((best, pushes, places))
        stiff = max(stiff / 5, 1e-6)
        if gain < 1e-3 * best:
            break
    return best, pushes, places


def lowest(Qp, Qt, Qpp, Qtt, Qpt, low_p, high_p, low_t, high_t):
    """The lowest place of the square  Qp p + Qt t + Qpp p p / 2 + Qpt p t + Qtt t t / 2  inside the limits of the motors.
    Returns the change of the push, the change of the turn, and for each of them: is it free (True) or at its limit (False)?"""
    det = Qpp * Qtt - Qpt * Qpt
    p, t = (Qpt * Qt - Qtt * Qp) / det, (Qpt * Qp - Qpp * Qt) / det
    if low_p <= p <= high_p and low_t <= t <= high_t:
        return p, t, True, True
    edges = []                                             # the lowest place lies on one of the four edges: look at all of them
    for p in (low_p, high_p):
        t = -(Qt + Qpt * p) / Qtt
        edges.append((p, min(max(t, low_t), high_t), False, low_t <= t <= high_t))
    for t in (low_t, high_t):
        p = -(Qp + Qpt * t) / Qpp
        edges.append((min(max(p, low_p), high_p), t, low_p <= p <= high_p, False))
    return min(edges, key=lambda e: Qp * e[0] + Qt * e[1] + Qpp * e[0] * e[0] / 2 + Qpt * e[0] * e[1] + Qtt * e[1] * e[1] / 2)


def backwards(places, pushes, prices, stiff):
    """From the last step to the first: how should each pair change, and how should it react if the robot is a little
    off? V and W are the slope and the bend of 'all points from here to the end'."""
    x, y = places[-1][:2]
    _, dx, dy = prices.way(x, y)
    V, W = [END * prices.waiting * dx, END * prices.waiting * dy, 0.0, 0.0, 0.0], [[0.0] * 5 for _ in FIVE]
    advice = [None] * len(pushes)
    for k in range(len(pushes) - 1, -1, -1):
        push, turn = pushes[k]
        (gx, gy, xx, xy, yy), (gv, gw, vv, vw, ww), (gp, gt, pp, tt, pv, pw) = prices.slopes(places[k + 1], pushes[k], k + 1)
        V = [V[0] + DT * gx, V[1] + DT * gy, V[2], V[3] + DT * gv, V[4] + DT * gw]
        W[0][0] += DT * xx; W[1][1] += DT * yy; W[3][3] += DT * vv; W[4][4] += DT * ww
        W[0][1] += DT * xy; W[1][0] += DT * xy; W[3][4] += DT * vw; W[4][3] += DT * vw
        _, _, heading, speed, turning = places[k]
        middle, towards = speed + push * DT / 2, heading + turning * DT / 2
        c, s, h = cos(towards) * DT, sin(towards) * DT, DT / 2
        # the model as slopes: column i says how the next state changes if state number i changes
        A = ((1, 0, 0, 0, 0), (0, 1, 0, 0, 0), (-middle * s, middle * c, 1, 0, 0), (c, s, 0, 1, 0), (-middle * s * h, middle * c * h, DT, 0, 1))
        Wp = [r[0] * c * h + r[1] * s * h + r[3] * DT for r in W]           # W times the effect of the push
        Wt = [r[2] * DT * h + r[4] * DT for r in W]                         # W times the effect of the turn
        Qp = DT * gp + V[0] * c * h + V[1] * s * h + V[3] * DT
        Qt = DT * gt + V[2] * DT * h + V[4] * DT
        Qpp = DT * pp + c * h * Wp[0] + s * h * Wp[1] + DT * Wp[3] + 2 * DT * DT * pv + stiff
        Qtt = DT * tt + DT * h * Wt[2] + DT * Wt[4] + stiff
        Qpt = c * h * Wt[0] + s * h * Wt[1] + DT * Wt[3] + DT * DT * pw
        det = Qpp * Qtt - Qpt * Qpt
        if Qpp <= 0 or det <= 0:
            return None
        Px = [sum(Wp[i] * a[i] for i in FIVE) + DT * (pv * a[3] + pw * a[4]) for a in A]
        Tx = [sum(Wt[i] * a[i] for i in FIVE) for a in A]
        p, t, free_p, free_t = lowest(Qp, Qt, Qpp, Qtt, Qpt, -MOTOR - push, MOTOR - push, -TWIST - turn, TWIST - turn)
        if free_p and free_t:                              # a number at its limit does not react to errors
            P = [(Qpt * Tx[i] - Qtt * Px[i]) / det for i in FIVE]
            T = [(Qpt * Px[i] - Qpp * Tx[i]) / det for i in FIVE]
        else:
            P = [-Px[i] / Qpp if free_p else 0.0 for i in FIVE]
            T = [-Tx[i] / Qtt if free_t else 0.0 for i in FIVE]
        advice[k] = (p, t, P, T)
        WA = [[sum(W[i][j] * a[j] for j in FIVE) for i in FIVE] for a in A]
        rest_p, rest_t = Qpp * p + Qpt * t + Qp, Qpt * p + Qtt * t + Qt
        V = [sum(V[j] * A[i][j] for j in FIVE) + P[i] * rest_p + T[i] * rest_t + Px[i] * p + Tx[i] * t for i in FIVE]
        W = [[sum(WA[i][m] * A[j][m] for m in FIVE) + P[i] * (Qpp * P[j] + Qpt * T[j] + Px[j]) + T[i] * (Qpt * P[j] + Qtt * T[j] + Tx[j])
              + Px[i] * P[j] + Tx[i] * T[j] for j in FIVE] for i in FIVE]
    return advice


# ---------------------------------------------------------------- a plan: guess, improve, compare, check
def down_the_map(robot, steps, way):
    """A rough first guess: drive in the direction in which the metres still to go become fewer."""
    guess = []
    for _ in range(steps):
        metres, dx, dy = way(robot[0], robot[1])
        turn = (atan2(-dy, -dx) - robot[2] + pi) % (2 * pi) - pi
        speed = min(TOP, (2 * max(metres, 0.0)) ** 0.5) * max(0.0, cos(turn))
        guess.append((limited((speed - robot[3]) / 0.4, 1.2), limited((limited(3 * turn, 2.0) - robot[4]) / 0.2, TWIST)))
        robot = move(robot, guess[-1])
    return guess


def brake(robot, steps, grip, most=MOTOR):
    """A simple rule: stop turning, and brake with what the assumed grip leaves beside the push to the side.
    It does not look at the things in the room, and nobody checks whether the robot stops in time."""
    guess, speed, turning = [], robot[3], robot[4]
    for _ in range(steps):
        left = max(0.0, (9.0 * grip) ** 2 - (speed * turning) ** 2) ** 0.5       # 9.0 and not 9.81: a little reserve
        guess.append((limited(-speed / DT, min(most, left)), limited(-turning / DT, TWIST)))
        speed, turning = speed + guess[-1][0] * DT, turning + guess[-1][1] * DT
    return guess


class Plan:
    """The movement for the next `seconds`, starting from the place where the robot is now."""

    def __init__(self, robot, prices, grip, seconds, old=None):
        steps = max(1, round(seconds / DT))
        guesses = [down_the_map(robot, steps, prices.way), brake(robot, steps, grip)]
        if old is not None:                                          # the rest of the old plan is often the best first guess
            guesses.insert(0, (old.pushes[old.age:] + [(0.0, 0.0)] * steps)[:steps])
        seen = []
        plans = [improve(robot, g, prices, seen=seen) for g in guesses]
        free = lambda p: self.smallest_gap(p[2], prices) >= 0
        # if each improved plan touches something: is one of the first guesses, or of the plans on the way, free?
        allowed = [p for p in plans if free(p)] or [p for p in seen if free(p)]
        self.braking = not allowed                                   # plan B: every plan touches something
        if allowed:
            self.points, self.pushes, self.places = min(allowed, key=lambda p: p[0])
        else:
            self.pushes, self.points = guesses[-1], None
            self.places = drive(robot, self.pushes)
        self.grip, self.age = grip, 0                                # age: tenths of a second

    @staticmethod
    def smallest_gap(places, prices):
        return min(thing(p[0], p[1], k)[0] - SIZE for k, p in enumerate(places) if k for thing in prices.things)

    def expected(self):
        """Where does this plan expect the robot now?"""
        return self.places[self.age]

    def miss(self, robot):
        """Metres between the place that the plan expects and the place where the robot is."""
        return hypot(robot[0] - self.expected()[0], robot[1] - self.expected()[1])

    def start_of_step(self):
        """Place and speeds that the plan expects at the beginning of the present tenth of a second."""
        return self.places[self.age - 1]

    def next_pair(self):
        """The pair for the next tenth of a second. A plan that is used up gets longer: the robot brakes gently, and the
        expected places go on in the same way. So the comparison in miss() stays fair."""
        self.age += 1
        if self.age > len(self.pushes):
            self.pushes = self.pushes + brake(self.places[-1], 1, self.grip, 1.0)
            self.places = self.places + [move(self.places[-1], self.pushes[-1])]
        return self.pushes[self.age - 1]
