"""Find a way through the labyrinth with A*, then drive it."""
from heapq import heappop, heappush

from controller import Supervisor
from panel_setup import panel
from tools import DIRECTIONS, Driver, Floor, grid, guess, report

HEURISTIC = "none"      # the guess: "none" (that is Dijkstra), "euclid", "octile" or "manhattan"
WEIGHT = 1.0            # multiplies the guess. 1 is A*, more than 1 is a search in a hurry
MARGIN = 0.0            # metres: a cell is blocked if its centre is closer to a wall than this
DIAGONAL = True         # False: only up, down, left, right
FEAR = 0.0              # extra price of the cells near a wall. It fades away within 30 cm
SURPRISE = False        # True: somebody has put a box into the narrow door
panel.use(globals())    # the control panel in the browser may replace the values above


def neighbours(cell, cost):
    """The free cells around this one, and the length of the step. A diagonal step needs both cells beside it free, too."""
    x, y = cell
    for dx, dy, length in DIRECTIONS[:8 if DIAGONAL else 4]:
        if (x + dx, y + dy) in cost and (x + dx, y) in cost and (x, y + dy) in cost:
            yield (x + dx, y + dy), length


def search(cost, start, goal, seen):
    """A* on a grid. cost[cell]: price of this cell for each step into it. Cells that are not in cost are blocked.
    Returns the way as a list of cells, or None. Every cell that it looks at is added to the list seen."""
    if start not in cost or goal not in cost:
        return None
    queue = [(0.0, start)]                          # (price so far + guess, cell): the smallest sum comes out first
    price, parent, done = {start: 0.0}, {}, set()   # the cheapest way known so far, and from which cell it came
    while queue:
        _, cell = heappop(queue)
        if cell in done:
            continue
        done.add(cell)
        seen.append(cell)                           # only for the pictures and the report
        if cell == goal:
            way = [goal]
            while way[-1] != start:
                way.append(parent[way[-1]])
            return way[::-1]
        for new, length in neighbours(cell, cost):
            if new in done:
                continue
            g = price[cell] + length * cost[new]
            if g < price.get(new, float("inf")):
                price[new], parent[new] = g, cell
                heappush(queue, (g + WEIGHT * guess(HEURISTIC, new, goal), new))
    return None


robot = Supervisor()
floor, driver = Floor(robot, panel), Driver(robot, panel, SURPRISE)
boxes, searches, plan_again = [], [], True

while plan_again:                                   # plan, drive, and plan again if something stands in the way
    cost, seen = grid(MARGIN, FEAR, boxes), []
    path = search(cost, driver.cell(), driver.goal, seen)
    searches.append(len(seen))
    floor.show(driver, cost, seen, path, boxes)
    plan_again = driver.follow(path, floor, boxes) if path else False

panel.result(**report(driver, cost, searches, path))
driver.wait()
