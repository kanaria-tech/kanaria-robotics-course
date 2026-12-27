"""The corridor: walls and box, with the same numbers as in the world file. You do not need to change this file."""
from math import hypot

# straight pieces from corner to corner, in metres
WALLS = [((-0.6, -0.8), (5.0, -0.8)), ((5.0, -0.8), (5.0, 5.4)), ((-0.6, 0.8), (3.4, 0.8)), ((3.4, 0.8), (3.4, 5.4)),
         ((-0.6, -0.8), (-0.6, 0.8)), ((3.4, 5.4), (5.0, 5.4))]
BOX = [((3.8, 4.0), (4.6, 4.0)), ((3.8, 4.0), (3.8, 4.4)), ((4.6, 4.0), (4.6, 4.4))]      # the front first; the back is never seen


def distance(x, y, pieces):
    """Distance from a point to the nearest of these pieces, in metres."""
    best = 9.0
    for (ax, ay), (bx, by) in pieces:
        u = max(0.0, min(1.0, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
        best = min(best, hypot(x - ax - u * (bx - ax), y - ay - u * (by - ay)))
    return best
