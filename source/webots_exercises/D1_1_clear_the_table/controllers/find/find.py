"""One depth picture, 19,200 distances. Which of them are the table, and which are things?"""
import random

from controller import Supervisor
from panel_setup import panel
from tools import Robot3D, plane_through, three_random

GAP = 0.015            # metres: side of small cubes. Points in neighbouring cubes belong to the same thing
TOLERANCE = 0.010      # metres: a point this close to the plane belongs to the table
TOP = None             # metres: touch the middle of the highest points only, for example of the top 0.006. None: of all points
TRIES = 50             # how many guesses for the table
TILT_ERROR = 0.0       # degrees: the program believes that the camera looks down so much more than it does
SEED = 1               # where the random numbers start. 2, 3, 4: other guesses for the table
SMALLEST = 25          # points: smaller groups are thrown away
panel.use(globals())   # the control panel in the browser may replace the numbers above


def find_table(points):
    """RANSAC: guess a plane through three random points, keep the guess with the most votes."""
    best, most = None, -1
    for _ in range(TRIES):
        height = plane_through(three_random(points))
        votes = sum(abs(height(p)) < TOLERANCE for p in points[::20])      # every 20th point votes
        if votes > most:
            best, most = height, votes
    return best


def group(points):
    """Start at one point, collect all neighbours, then their neighbours, and so on.

    Space is cut into cubes with the side GAP. Two points are neighbours if their cubes touch, also at an edge or a corner."""
    cube = lambda p: tuple(int(c // GAP) for c in p)
    grid = {}
    for p in points:
        grid.setdefault(cube(p), []).append(p)
    groups = []
    while grid:
        todo, found = [next(iter(grid))], []
        while todo:
            x, y, z = todo.pop()
            for near in [(x + i, y + j, z + k) for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)]:
                if near in grid:
                    found += grid.pop(near)
                    todo.append(near)
        if len(found) >= SMALLEST:
            groups.append(found)
    return groups


def where_to_touch(thing):
    """The suction cup comes from above. Where should it touch?  thing: the points (x, y, z) of one group. z is the height"""
    if TOP is not None:
        top = max(p[2] for p in thing)
        thing = [p for p in thing if p[2] >= top - TOP]
    n = len(thing)
    return sum(p[0] for p in thing) / n, sum(p[1] for p in thing) / n


robot = Robot3D(Supervisor(), panel)
random.seed(SEED)
points = robot.look(TILT_ERROR)                      # list of (x, y, z) in metres
height = find_table(points)
above = [p for p in points if height(p) > TOLERANCE]
groups = group(above)
robot.show(points, height, TOLERANCE, groups)
for g in groups:
    robot.pick(*where_to_touch(g), max(height(p) for p in g))
panel.result(**robot.report(len(points), len(above), len(groups)))
robot.wait()
