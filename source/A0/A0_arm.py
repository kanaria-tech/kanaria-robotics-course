"""The pencil arm of lecture A0, with the same functions as the exercise (webots_exercises/A0_pencil_arm). Used by the numbers script,
by the pictures and by the book figures."""

from math import atan2, cos, degrees, hypot, radians, sin, sqrt
from random import Random

L = (20.0, 15.0)


def pencil(q1, q2, l1=L[0], l2=L[1]):
    x = l1 * cos(radians(q1)) + l2 * cos(radians(q1 + q2))
    y = l1 * sin(radians(q1)) + l2 * sin(radians(q1 + q2))
    return x, y


def elbow(q1, l1=L[0]):
    return l1 * cos(radians(q1)), l1 * sin(radians(q1))


def seen(p, a):
    """the point p, measured along axes that are turned to the left by a degrees"""
    c, s = cos(radians(a)), sin(radians(a))
    return p[0] * c + p[1] * s, p[1] * c - p[0] * s


def gap(q, target):
    x, y = pencil(*q)
    return hypot(target[0] - x, target[1] - y)


def slopes(q, target):
    s1 = (gap((q[0] + 1, q[1]), target) - gap((q[0] - 1, q[1]), target)) / 2
    s2 = (gap((q[0], q[1] + 1), target) - gap((q[0], q[1] - 1), target)) / 2
    return s1, s2


def improve(q, target, step):
    s1, s2 = slopes(q, target)
    far = gap(q, target)
    return q[0] - step * far * s1, q[1] - step * far * s2


def search(q, target, step, rounds=100, good=0.1):
    """all postures from the start to the end"""
    way = [tuple(map(float, q))]
    for _ in range(rounds):
        if gap(way[-1], target) < good:
            break
        way.append(improve(way[-1], target, step))
    return way


def cloud(q, tremble=1.0, readings=1, tries=200, seed=12):
    """the dots of experiment 4, with the same random numbers"""
    d, out = Random(seed), []
    for _ in range(tries):
        e = [sum(d.gauss(0, tremble) for _ in range(readings)) / readings for _ in '12']
        out.append(pencil(q[0] + e[0], q[1] + e[1]))
    return out


def rms(points):
    n = len(points)
    mx, my = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
    return sqrt(sum((p[0] - mx) ** 2 + (p[1] - my) ** 2 for p in points) / n)


def jacobian(q):
    """centimetres per degree: columns shoulder and elbow"""
    k = radians(1)
    (x, y), (ex, ey) = pencil(*q), elbow(q[0])
    return [[-y * k, -(y - ey) * k], [x * k, (x - ex) * k]]


__all__ = ['L', 'pencil', 'elbow', 'seen', 'gap', 'slopes', 'improve', 'search', 'cloud', 'rms', 'jacobian', 'cos', 'sin', 'radians', 'degrees', 'hypot', 'atan2', 'sqrt']
