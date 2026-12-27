"""The hall, the shortest ways, the booking table and the report. You do not need to change this file."""
import heapq
import random
import sys
from types import SimpleNamespace

W, H = 14, 13                                  # cells of 0.5 m
AISLES, ROWS, LANE = (4, 7, 10, 13), (1, 6, 11), 1
STATIONS = [(0, y) for y in (2, 4, 6, 8, 10)]  # packing tables on the left
SHELVES = {(x, y): (x + 1 if x in (3, 6, 9, 12) else x - 1, y)
           for x in (3, 5, 6, 8, 9, 11, 12) for y in (2, 3, 4, 5, 7, 8, 9, 10)}
HOMES = [(x, y) for x in range(2, 14) for y in (0, 12)]     # one parking place for each robot
ROAD = {(x, y) for x in range(1, 14) for y in ROWS} | {(x, y) for x in AISLES + (LANE,) for y in range(1, 12)}
WORK, TIME, OPEN = 3, 600, 12                  # steps for loading, length of the test, boxes on the list


def one_way_ok(a, b, old=False):
    """May a robot drive from cell a to its neighbour b? The outside rows lead to the right, the aisles to the middle row,
    the middle row to the left, and the lane at the tables leads away from the middle row.
    old: the signs of last year, with a mistake (experiment 8)."""
    if a not in ROAD or b not in ROAD:
        return True
    (x, y), (u, v) = a, b
    if y == v:
        return u < x if y == 6 else u > x
    if old and y + v == 13:
        return True
    to_the_middle = abs(v - 6) < abs(y - 6)
    return not to_the_middle if x == LANE else to_the_middle


def build(one_way):
    """From each cell to the cells that a robot may enter next. one_way: False, True or "old"."""
    net = {c: [] for c in ROAD}
    for (x, y) in ROAD:
        for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if n in ROAD and (not one_way or one_way_ok((x, y), n, one_way == "old")):
                net[x, y].append(n)
    pockets = {**{s: (1, s[1]) for s in STATIONS}, **SHELVES, **{h: (h[0], 1 if h[1] == 0 else 11) for h in HOMES}}
    for p, door in pockets.items():            # places beside the road: nobody blocks an aisle there
        net[p] = [door]
        net[door].append(p)
    return net


def signs():
    """The one-way roads of the present hall: pairs of cells (from, to)."""
    return [(a, b) for a in sorted(ROAD) for b in NET[a] if b in ROAD and a not in NET[b]]


NET, FAR = {}, {}


def distances(goal):
    """Steps from every cell to the goal (breadth-first search backwards)."""
    if goal not in FAR:
        back = {}
        for a, ns in NET.items():
            for b in ns:
                back.setdefault(b, []).append(a)
        far, todo = {goal: 0}, [goal]
        for c in todo:
            for n in back.get(c, ()):
                if n not in far:
                    far[n] = far[c] + 1
                    if n in ROAD:
                        todo.append(n)
        FAR[goal] = far
    return FAR[goal]


def steps(a, b):
    return 0 if a == b else distances(b)[a]


class Booking:
    """Who is where, and when. A cell can be booked by one robot for one step."""

    def __init__(self):
        self.cell, self.move, self.parked = {}, {}, {}

    def cancel(self, r):
        for table in (self.cell, self.move):
            for k in r.booked:
                if table.get(k) == r.number:
                    del table[k]
        r.booked = []
        self.parked = {c: v for c, v in self.parked.items() if v[1] != r.number}

    def book(self, r, t0, path):
        for k, c in enumerate(path):
            self.cell[c, t0 + k] = r.number
            r.booked.append((c, t0 + k))
            if k:
                key = (path[k - 1], c, t0 + k - 1)
                self.move[key] = r.number
                r.booked.append(key)
        self.parked[path[-1]] = (t0 + len(path) - 1, r.number)

    def free(self, c, t):
        p = self.parked.get(c)
        return (c, t) not in self.cell and not (p and t >= p[0])

    def search(self, start, t0, goal, stay, forever=False, limit=140):
        """A* in space AND time: a state is (cell, time), waiting costs one step."""
        far = distances(goal)
        heap, seen, last = [(far[start], t0, start, None)], {}, None
        end = max((t for (c, t) in self.cell if c == goal), default=-1) if forever else -1
        while heap:
            f, t, c, before = heapq.heappop(heap)
            if (c, t) in seen:
                continue
            seen[c, t] = before
            if c == goal and t > end and all(self.free(c, t + k) for k in range(stay)):
                path, key = [], (c, t)
                while key:
                    path.append(key[0])
                    key = seen[key]
                return path[::-1] + [c] * (stay - 1)
            if t - t0 >= limit:
                continue
            for n in NET[c] + [c]:
                if n in far and self.free(n, t + 1) and (n, c, t) not in self.move:
                    heapq.heappush(heap, (t + 1 - t0 + far[n], t + 1, n, (c, t)))
        return None


def best_match(cost):
    """Hungarian method: the cheapest way to give every row its own column (rows <= columns)."""
    if not cost:
        return {}
    n, m, INF = len(cost), len(cost[0]), 1e9
    u, v, p, way = [0] * (n + 1), [0] * (m + 1), [0] * (m + 1), [0] * (m + 1)
    for i in range(1, n + 1):
        p[0], j0, low, used = i, 0, [INF] * (m + 1), [False] * (m + 1)
        while True:
            used[j0], i0, delta, j1 = True, p[j0], INF, 0
            for j in range(1, m + 1):
                if not used[j]:
                    c = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if c < low[j]:
                        low[j], way[j] = c, j0
                    if low[j] < delta:
                        delta, j1 = low[j], j
            for j in range(m + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    low[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while j0:
            p[j0], j0 = p[way[j0]], way[j0]
    return {p[j] - 1: j - 1 for j in range(1, m + 1) if p[j]}


class Fleet:
    """The warehouse as numbers only. Hall (below) shows it in Webots."""

    def __init__(self, robots, jobs, paths, one_way, orders=4):
        NET.clear()
        FAR.clear()
        NET.update(build(one_way))
        self.jobs, self.paths, self.dice = jobs, paths, random.Random(orders)
        self.robots = [SimpleNamespace(number=i, cell=HOMES[i], home=HOMES[i], box=None, loaded=False, busy=0,
                                       path=[], booked=[], waited=0, wants=None, driven=0, empty=0, goal=HOMES[i]) for i in range(robots)]
        self.list, self.t, self.done, self.next, self.quiet, self.stuck = [], 0, [], 0, 0, None
        self.table = Booking()
        if paths == "booked":
            for r in self.robots:
                self.table.parked[r.home] = (0, r.number)
        self.fill()

    def fill(self):
        while len(self.list) < OPEN:
            used = {b.shelf for b in self.list} | {r.box.shelf for r in self.robots if r.box}
            shelf = self.dice.choice(sorted(set(SHELVES) - used))
            self.list.append(SimpleNamespace(number=self.next, shelf=shelf, station=self.dice.choice(STATIONS), born=self.t))
            self.next += 1

    def give_jobs(self, bid):
        for r in self.robots:                  # what the bids may use
            r.free_at, r.free_in = r.cell, 0
            if r.box:                          # an estimate, without waiting and detours. Loading begins in the step of the arrival
                r.free_at = r.box.station
                r.free_in = r.busy or steps(r.cell, r.box.station if r.loaded else r.box.shelf) + WORK - 1
                if not r.loaded:
                    r.free_in += steps(r.box.shelf, r.box.station) + WORK - 1
        free = [r for r in self.robots if not r.box and not r.busy]
        pairs = []
        if not free or not self.list:
            return
        if self.jobs == "turn":
            pairs = list(zip(sorted(free, key=lambda r: -r.waited), self.list))
        elif self.jobs == "nearest":
            left = list(self.list)
            for r in free[:len(left)]:
                b = min(left, key=lambda b: steps(r.cell, b.shelf))
                left.remove(b)
                pairs.append((r, b))
        elif self.jobs == "best":
            if len(free) <= len(self.list):
                pairs = [(free[i], self.list[j]) for i, j in best_match([[steps(r.cell, b.shelf) for b in self.list] for r in free]).items()]
            else:                              # more robots than boxes: every box gets a robot
                pairs = [(free[i], self.list[j]) for j, i in best_match([[steps(r.cell, b.shelf) for r in free] for b in self.list]).items()]
        elif self.jobs == "auction":
            able, boxes = list(self.robots), list(self.list)
            for b in boxes:
                b.age = self.t - b.born
            bids = sorted((round(bid(r, b), 6), r.number, b.number, r, b) for r in able for b in boxes)
            for _, _, _, r, b in bids:         # the lowest bid of all wins first
                if r in able and b in boxes:
                    able.remove(r)
                    boxes.remove(b)
                    if r in free:              # a busy winner may bid again when it is free
                        pairs.append((r, b))
        for r, b in pairs:
            r.box = b
            if self.paths == "booked" and not self.plan(r):
                r.box = None                   # no free way at this moment: try again in the next step
                continue
            r.goal = b.shelf
            self.list.remove(b)
        self.fill()

    def plan(self, r):
        """Books the whole trip: to the shelf, to the packing table, and home again."""
        old = [r.cell] + r.path
        self.table.cancel(r)
        trip, t = [r.cell], self.t
        for goal, stay, last in ((r.box.shelf, WORK, False), (r.box.station, WORK, False), (r.home, 1, True)):
            part = self.table.search(trip[-1], t, goal, stay, last)
            if not part:
                self.table.book(r, self.t, old)
                return False
            trip += part[1:]
            t = self.t + len(trip) - 1
        r.path = trip[1:]
        self.table.book(r, self.t, trip)
        return True

    def move(self):
        """One step for everybody."""
        self.t += 1
        taken, moved = {r.cell: r for r in self.robots}, 0
        for r in self.robots:
            r.wants = None                     # the cell that it wants to enter, if it has to wait
            if self.paths == "booked":
                n = r.path.pop(0) if r.path else r.cell
                if n == r.cell and not r.busy and not (r.box and n == (r.box.station if r.loaded else r.box.shelf)):
                    r.wants = next((c for c in r.path if c != n), None)
            elif r.busy:
                n = r.cell
            else:
                goal = r.goal if r.box else r.home
                n = r.cell if r.cell == goal else min(NET[r.cell], key=lambda c: distances(goal).get(c, 999))
                full = goal in STATIONS and goal in taken and n == (1, goal[1])     # n lies in front of my table, and the table is in use
                if n != r.cell and (n in taken or full):
                    n, r.wants = r.cell, n     # wait, with full also if n is empty: else nobody could leave the table
            if n != r.cell:
                if self.paths != "booked":
                    del taken[r.cell]
                    taken[n] = r
                r.cell, r.waited = n, 0
                r.driven += 1
                r.empty += not r.loaded
                moved += 1
            else:
                r.waited += 1
            if r.box and not r.busy and r.cell == (r.box.station if r.loaded else r.box.shelf):
                r.busy = WORK
            if r.busy:
                r.busy -= 1
                moved += 1
                if r.busy == 0 and r.box:
                    if r.loaded:
                        self.done.append((self.t, self.t - r.box.born, r.box))
                        r.box, r.loaded, r.goal = None, False, r.home
                    else:
                        r.loaded, r.goal = True, r.box.station
        self.quiet = 0 if moved else self.quiet + 1
        # At the end one quiet step is enough if every robot has a box: then the next step would be the same again.
        end = self.t == TIME and self.paths == "blind" and (self.quiet > 1 or self.quiet == 1 and all(r.box for r in self.robots))
        if any(r.box for r in self.robots) and (self.quiet == 20 or end):
            self.stuck = self.t - self.quiet   # nobody has moved since then, and nobody ever will

    def ring(self):
        """Robots that wait for each other, face to face or in a ring. A blind robot never gives way, so they stand for ever."""
        at, found = {r.cell: r for r in self.robots}, set()
        for r in self.robots:
            chain = []
            while r and r.wants and r.number not in chain:
                chain.append(r.number)
                r = at.get(r.wants)
            if r and r.number in chain and self.paths == "blind":
                found |= set(chain[chain.index(r.number):])
        return sorted(found)

    def summary(self):
        n, waits = len(self.done), [w for _, w, _ in self.done]
        each = lambda total: total / n if n else None          # without a box there is no average
        return dict(boxes=n, empty=each(sum(r.empty for r in self.robots)), driven=each(sum(r.driven for r in self.robots)),
                    wait=max(waits, default=None), mean=each(sum(waits)), stuck=self.stuck, ring=len(self.ring()),
                    open=max([self.t - b.born for b in self.list + [r.box for r in self.robots if r.box]], default=0))


class Hall:
    """Moves the robots and boxes in the 3D world, draws the board and writes the report."""
    FRAMES, CELL, ALL = 5, 0.5, 24             # pictures for each step, metres, robots in the world file

    def __init__(self, robots, jobs, paths, one_way, orders):
        from controller import Supervisor
        self.s = Supervisor()
        self.dt = int(self.s.getBasicTimeStep())
        self.fleet = Fleet(max(1, min(robots, self.ALL)), jobs, paths, one_way, orders)
        self.title = f"{len(self.fleet.robots)} robots, {jobs}, {paths}" + {False: "", True: ", one way", "old": ", old signs"}[one_way]
        self.signs = signs() if one_way else []
        self.car = [self.s.getFromDef(f"R{i}").getField("translation") for i in range(self.ALL)]
        self.crate = [self.s.getFromDef(f"B{i}").getField("translation") for i in range(self.ALL + OPEN)]
        self.board, self.curve = self.s.getDevice("board"), []
        for i, c in enumerate(self.car):
            c.setSFVec3f(self.place(HOMES[i], 0) if i < len(self.fleet.robots) else [i, 0, -3])
        self.where = {}                        # number of the box -> crate that shows it
        self.old = [r.cell for r in self.fleet.robots]

    def place(self, cell, z):
        return [cell[0] * self.CELL, cell[1] * self.CELL, z]

    def step(self):
        """Shows the last step in the 3D world. False: the test is over."""
        f = self.fleet
        jobs = f.list + [r.box for r in f.robots if r.box]
        alive = {b.number for b in jobs}
        self.where = {n: c for n, c in self.where.items() if n in alive}
        idle = [c for c in range(len(self.crate)) if c not in self.where.values()]
        for b in jobs:
            if b.number not in self.where:
                self.where[b.number] = idle.pop()
                self.crate[self.where[b.number]].setSFVec3f(self.place(b.shelf, 0.43))
        for c in idle:
            self.crate[c].setSFVec3f([c, 0, -4])
        for k in range(1, self.FRAMES + 1):    # drive smoothly from the old cell to the new one
            for r, a in zip(f.robots, self.old):
                p = [a[i] + (r.cell[i] - a[i]) * k / self.FRAMES for i in (0, 1)]
                self.car[r.number].setSFVec3f(self.place(p, 0))
                if r.box and r.loaded:
                    self.crate[self.where[r.box.number]].setSFVec3f(self.place(p, 0.27))
            if self.s.step(self.dt) == -1:
                sys.exit()
        self.old = [r.cell for r in f.robots]
        self.draw()
        return f.t < TIME and f.stuck is None

    def now(self):
        """The live values of the control panel."""
        f = self.fleet
        return {"step": f.t, "boxes": len(f.done), "waiting": sum(r.wants is not None for r in f.robots)}

    def give_jobs(self, bid):
        self.fleet.give_jobs(bid)

    def move(self):
        self.fleet.move()

    def draw(self):
        d, f, c = self.board, self.fleet, 21
        px = lambda q: (int(14 + q[0] * c), int(14 + (12 - q[1]) * c))
        d.setColor(0xF1F4F6)
        d.fillRectangle(0, 0, d.getWidth(), d.getHeight())
        d.setColor(0xFFFFFF)
        for q in ROAD:
            x, y = px(q)
            d.fillRectangle(x - 10, y - 10, c, c)
        d.setColor(0x9AA5AE)
        for (x, y), (u, v) in self.signs:      # small triangles show the direction of one-way roads
            i, j = px(((x + u) / 2, (y + v) / 2))
            k, m = 3 * (u - x), 3 * (y - v)    # the board counts from the top
            d.fillPolygon([i + k, i - k + m, i - k - m], [j + m, j - m + k, j - m - k])
        d.setColor(0x5B51B8)
        for r in f.robots:                     # the booked way of every robot
            way = [r.cell] + r.path
            for a, b in zip(way, way[1:]):
                d.drawLine(*px(a), *px(b))
        d.setColor(0xF2A93B)
        for b in f.list + [r.box for r in f.robots if r.box and not r.loaded]:
            x, y = px(b.shelf)
            d.fillRectangle(x - 5, y - 5, 11, 11)
        for r in f.robots:
            d.setColor(0xE4572E if r.wants and r.waited > 15 else 0x0B8A8F)
            d.fillOval(*px(r.cell), 7, 7)
        if f.t % 10 == 0:
            self.curve.append(len(f.done))
        d.setColor(0x17212B)
        d.setFont("Arial", 13, True)
        d.drawText(self.title, 10, 284)
        d.drawText(f"step {f.t} of {TIME}     boxes delivered: {len(f.done)}", 10, 304)
        d.setColor(0x0B8A8F)
        for i, n in enumerate(self.curve):
            d.fillRectangle(10 + 5 * i, 392 - int(n * 0.28), 4, int(n * 0.28) + 1)

    def report(self):
        """Prints the result and returns it for the table of the control panel."""
        r = self.fleet.summary()
        print(f"---------------- {self.title} ----------------")
        if r["stuck"] is not None:
            print(f"THE HALL STANDS STILL since step {r['stuck']}. No robot can move any more.")
        if r["ring"]:
            print("Robots that block each other: " + ", ".join(str(i + 1) for i in self.fleet.ring()))
        print(f"Boxes delivered            {r['boxes']}   in {self.fleet.t} steps")
        if r["boxes"]:
            print(f"Cells driven for each box  {r['driven']:.1f}   ({r['empty']:.1f} of them without a load)")
            print(f"Time from order to table   {r['mean']:.0f} steps on average, longest {r['wait']} (only boxes that have arrived)")
        print(f"Oldest order still open    {r['open']} steps")
        print("End of the report.")
        return {k: r[k] for k in ("boxes", "stuck", "ring", "driven", "wait", "open")}
