import math

BOX = [(3, 1.3, 2.5, 0.8), (3, -0.55, 3.6, 0.05), (-0.55, 1.3, 0.05, 1.9), (6.55, 1.3, 0.05, 1.9), (3, 3.15, 3.6, 0.05)]


class F:
    def __init__(s, n, k):
        s.n, s.k = n, k

    def setSFVec3f(s, v):
        s.n.v[s.k] = v

    def setSFRotation(s, v):
        s.n.v[s.k] = v


class N:
    def __init__(s):
        s.v = {'translation': [1, 0, 0], 'rotation': [0, 0, 1, math.pi]}

    def getField(s, k):
        return F(s, k)


class Dev:
    def __init__(s, S, n):
        s.S, s.n = S, n

    def enable(s, *a):
        pass

    def getWidth(s):
        return 900

    def getHeight(s):
        return 250

    def getRangeImage(s):
        x, y, _ = s.S.me.v['translation']
        h = s.S.me.v['rotation'][3]
        bx = list(BOX)
        c = s.S.nodes.get('CART')
        if c is None or c.v['translation'][1] > -1:
            bx.append((0, 1.35, 0.23, 0.25))
        o = []
        for i in range(180):
            if not 82 <= i < 98:
                o.append(8.0)
                continue
            a = h + (90 - i) * 2 * math.pi / 180 * 1.0
            dx, dy = math.cos(a), math.sin(a)
            best = 8.0
            for cx, cy, hx, hy in bx:
                t0, t1 = -1e9, 1e9
                for p, d, c_, h_ in ((x, dx, cx, hx), (y, dy, cy, hy)):
                    if abs(d) < 1e-9:
                        if abs(p - c_) > h_:
                            t0 = 1e9
                    else:
                        q = sorted(((c_ - h_ - p) / d, (c_ + h_ - p) / d))
                        t0 = max(t0, q[0])
                        t1 = min(t1, q[1])
                if t0 <= t1 and t0 > 0:
                    best = min(best, t0)
            o.append(best)
        return o

    def __getattr__(s, k):
        return lambda *a: None


class Supervisor:
    def __init__(s):
        s.me = N()
        s.nodes = {}
        s.n = 0

    def getBasicTimeStep(s):
        return 32

    def getSelf(s):
        return s.me

    def getDevice(s, n):
        return Dev(s, n)

    def getFromDef(s, n):
        return s.nodes.setdefault(n, N())

    def step(s, dt):
        s.n += 1
        return -1 if s.n > 9000 else 0


Robot = Supervisor
