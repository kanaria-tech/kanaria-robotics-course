"""plain Python stand-in for Webots: same devices, one dimension. Logs every step."""

import re

LOG = []


class M:
    def __init__(s):
        s.v = 0
        s.a = 1
        s.x = 0
        s.t = 0

    def setPosition(s, p):
        pass

    def setVelocity(s, v):
        s.t = v

    def setAcceleration(s, a):
        s.a = a


class F:
    def __init__(s, v):
        s.v = v

    def setSFVec3f(s, v):
        s.v = v

    def setSFRotation(s, v):
        s.v = v


class D:
    def __init__(s, i):
        s.f = {'translation': F([(2.4, 4.5, 6.6)[i - 1], 1.35, 0]), 'rotation': F([0, 0, 1, 0])}

    def getField(s, n):
        return s.f[n]


class Disp:
    def getWidth(s):
        return 900

    def getHeight(s):
        return 130

    def __getattr__(s, n):
        return lambda *a: None


class Pos:
    def __init__(s, r):
        s.r = r

    def enable(s, t):
        pass

    def getValue(s):
        return s.r.m.x


from math import sin, cos


class Eye:
    def __init__(s, r, n):
        s.r = r
        s.d = 1 if n.startswith('front') else -1
        s.a = (int(n[-1]) - 4) * 0.09

    def enable(s, t):
        pass

    def getValue(s):
        g = 4.2
        for q in s.r.q:
            x, y, z = q.f['translation'].v
            if z or abs(y) > 1.3:
                continue
            a = (x - s.r.m.x) * s.d - 0.3
            c, k = cos(s.a), sin(s.a)
            t = a * c + y * k
            h = a * k - y * c
            if t > 0 and abs(h) < 0.18:
                g = min(g, max(0, t - (0.18**2 - h * h) ** 0.5))
        return g


class Supervisor:
    def __init__(s):
        s.m = M()
        s.q = [D(1), D(2), D(3)]

    def getBasicTimeStep(s):
        return 20

    def getDevice(s, n):
        return s.m if n == 'drive' else Pos(s) if n == 'position' else Disp() if n == 'board' else Eye(s, n)

    def getFromDef(s, n):
        return s.q[int(n[-1]) - 1]

    def step(s, dt):
        e = s.m.t - s.m.v
        s.m.v += max(-s.m.a * 0.02, min(s.m.a * 0.02, e))
        s.m.x += s.m.v * 0.02
        return 0
