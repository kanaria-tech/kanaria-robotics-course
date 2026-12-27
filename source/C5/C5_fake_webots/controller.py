"""tiny stand-in for the Webots controller library: enough for kinematic exercises (no physics)"""


class _F:
    getHeight = getWidth = lambda s: 320

    def __getattr__(s, n):
        return lambda *a, **k: _F()


class Supervisor:
    N = 0
    LIMIT = 10**7

    def __init__(s):
        s.n = 0
        s.dt = int(__import__("os").environ.get("DT", "20"))

    def getBasicTimeStep(s):
        return s.dt

    def step(s, dt=None):
        s.n += 1
        return -1 if s.n > s.LIMIT else 0

    def getTime(s):
        return s.n * s.dt / 1000

    def getFromDef(s, n):
        return _F()

    def getDevice(s, n):
        return _F()

    def getSelf(s):
        return _F()


Robot = Supervisor
