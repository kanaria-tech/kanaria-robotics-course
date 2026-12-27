"""plain Python copy of the exercise (no Webots): same tools.py"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, math

sys.path.insert(0, (ROOT + '/webots_exercises/E2_after_you/controllers/library_cart'))
import tools as T


def disc(ps):
    def f(gap, ahead, left, speed):
        room = ps * (1.3 if ahead > 0 else 1.0)
        return max(0, 1 - gap / room) * (0.5 + speed)

    return f


def run(polite=0, ps=0.8, side='right', ann=8, d=None, log=None, tmax=70, out=None, ask=False, noise=0):
    P = T.make_people()
    J = T.Judge(P)
    pl = T.Planner(polite, d or disc(ps), side, ann)
    x, y, th, v = 0, 0, 0, 0.0
    dt = 0.032
    n = 0
    still = 0
    asked = None
    while J.t < tmax and x < T.GOAL and still < 20:
        if n % 6 == 0:
            lane, vt = pl.choose(x, y, P)
        if T.too_close(x, y, P):
            vt = 0.0
        if ask and still > 2 and asked is None:
            asked = J.t
            for p in P:
                if abs(p.x - x) < 4:
                    p.make_room()
        n += 1
        vc, w = T.steer(y, th, lane, vt)
        v += T.clip(vc - v, -1.5 * dt, 1.0 * dt)
        th += w * dt
        x += v * math.cos(th) * dt
        y += v * math.sin(th) * dt
        for p in P:
            p.step(dt, x, y, v)
        J.watch(dt, x, y, v)
        still = still + dt if v < 0.05 else 0
        if log is not None:
            log.append((J.t, x, y, th, v, lane, [(p.x, p.y, p.th, p.v) for p in P], min(p.gap for p in P)))  # last: smallest gap so far, as the exercise measures it
    r = []
    c = J.report(x, out or r.append)['comfort']
    return dict(asked=asked, t=J.t, c=c, x=x, rep='\n'.join(r), pts=[J.points(s) for s in sorted({p.scene for p in P})])


if __name__ == '__main__':
    import time

    for k in [
        dict(polite=0),
        dict(polite=0, side=None),
        dict(polite=1),
        dict(polite=3),
        dict(polite=10),
        dict(polite=30),
        dict(polite=10, ps=0.5),
        dict(polite=10, ps=1.2),
        dict(polite=10, ps=1.6),
        dict(polite=10, ann=2),
        dict(polite=10, ann=3.5),
        dict(polite=10, side='left'),
        dict(polite=10, side='left', ann=3),
    ]:
        t0 = time.time()
        r = run(**k)
        print('##', k, f'{time.time()-t0:.1f}s')
        print(r['rep'])
