"""Does a grasp of the exercise D1_2_hold_it still work if the hand arrives beside the planned place? Used by the number scripts and by the pictures."""
import math

import numpy as np


def crossings(o, x, y, turn):
    """where the line through (x, y) in the direction 'turn' crosses the outline: distance and cosine of the angle to the surface normal"""
    u, hit = (math.cos(turn), math.sin(turn)), []
    for c, d in zip(o, o[1:] + o[:1]):
        ex, ey = d[0] - c[0], d[1] - c[1]
        det = u[0] * ey - u[1] * ex
        if abs(det) < 1e-9:
            continue
        s = ((c[0] - x) * ey - (c[1] - y) * ex) / det
        k = ((c[0] - x) * u[1] - (c[1] - y) * u[0]) / det
        if 0 <= k <= 1:
            hit.append((s, abs(-ey * u[0] + ex * u[1]) / math.hypot(ex, ey)))
    return sorted(hit)


def beside(g, e, turn=0.0):
    """The grasp g, but the hand arrives e millimetres beside the plan and turned by 'turn' (radians). Seen along the line from finger a to
    finger b, e above 0 is to the left. (In the exercise ERROR is counted from the view of the hand: above 0 is nearer to the person.)"""
    m = g.moved(-e, g.turn)
    m.turn = g.turn + turn
    return m


def P_side(g, o, e, turn=0.0, mu=0.5):
    """True if the open fingers find free space (with the reserve of 'lands_on') and both surfaces lie inside the friction cone;
    e: millimetres to the side, turn: radians"""
    m = beside(g, e, turn)
    if m.lands_on(o):
        return False
    h = crossings(o, m.x, m.y, m.turn)
    lo, hi = [q for q in h if q[0] <= 0], [q for q in h if q[0] > 0]
    if not lo or not hi:
        return False
    return min(lo[-1][1], hi[0][1]) >= math.cos(math.atan(mu))


E = np.arange(-36, 36.01, 1.0)


def survive(g, o, sigma):
    """share of the random errors (normal distribution, 'sigma' millimetres to the side) that the grasp survives"""
    w = np.exp(-0.5 * (E / sigma) ** 2)
    return float((w * [P_side(g, o, e) for e in E]).sum() / w.sum())
