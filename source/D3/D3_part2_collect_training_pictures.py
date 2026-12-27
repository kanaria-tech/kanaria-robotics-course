"""makes the training pictures with the camera of the exercise world (run as controller 'buyer' in a copy)"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, math, random, json
from controller import Supervisor

s = Supervisor()
dt = 20
cam = s.getDevice('eye')
cam.enable(dt)
M = [s.getDevice(n) for n in ('shoulder', 'elbow', 'lift')]
[m.setPosition(q) for m, q in zip(M, (2.3, 1.2, 0.0))]
N = {c: s.getFromDef(c).getField('translation') for c in ('RED', 'BLUE', 'ORANGE', 'GREEN')}
Rr = {c: s.getFromDef(c).getField('rotation') for c in N}
L = s.getFromDef('LAMP')
Li = L.getField('intensity')
La = L.getField('ambientIntensity')
Lc = L.getField('color')
Sk = s.getFromDef('SKY').getField('luminosity')
E = s.getFromDef('EYE')
Et = E.getField('translation')
Er = E.getField('rotation')
for _ in range(30):
    s.step(dt)
r = random.Random(5)
STD = {'RED': (0.40, 0.09), 'BLUE': (0.40, -0.09)}
X0, X1, Y0, Y1 = 0.24, 0.48, -0.18, 0.18


def free(ps):
    while 1:
        p = (r.uniform(X0, X1), r.uniform(Y0, Y1))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 0.075 for q in ps):
            return p


out = []
for kind, n in (('A', 1000), ('B', 1000), ('C', 1600), ('T', 300)):
    for i in range(n):
        P = {}
        word = 'RED'
        li, la = 1.4, 0.5
        col = (1, 1, 1)
        cx = cy = 0.0
        turn = 0.0
        if kind == 'A':
            P = {c: (STD[c][0] + r.gauss(0, 0.008), STD[c][1] + r.gauss(0, 0.008)) for c in STD}
        else:
            P['RED'] = free([])
            P['BLUE'] = free(P.values())
        if kind in 'CT':
            word = r.choice(('RED', 'BLUE'))
            if r.random() < 0.5:
                for c in r.choice((('ORANGE',), ('GREEN',), ('ORANGE', 'GREEN'))):
                    P[c] = free(P.values())
            f = r.uniform(0.35, 1.35)
            li, la = 1.4 * f, 0.5 * f
            w = r.uniform(-0.3, 0.3)
            col = (1, 1 - max(0, w) * 0.6, 1 - abs(w)) if w > 0 else (1 + w, 1 + w * 0.4, 1)
            cx, cy = r.gauss(0, 0.012), r.gauss(0, 0.012)
            turn = r.gauss(0, math.radians(3))
        for c in N:
            N[c].setSFVec3f([*(P[c] if c in P else (0, 0)), 0.022 if c in P else -1])
            Rr[c].setSFRotation([0, 0, 1, r.uniform(-0.25, 0.25) if kind != 'A' else r.uniform(-0.05, 0.05)])
        Sk.setSFFloat(0.6 * li / 1.4)
        Li.setSFFloat(li)
        La.setSFFloat(la)
        Lc.setSFColor([max(0, min(1, q)) for q in col])
        Et.setSFVec3f([0.36 + cx, cy, 0.63])
        Er.setSFRotation([0, 0, 1, turn])
        s.step(dt)
        s.step(dt)
        out.append(kind.encode() + (b'R' if word == 'RED' else b'B') + (b'%8.5f%8.5f' % P[word]) + cam.getImage())
open((ROOT + '/D3/intermediate/pics.bin'), 'wb').write(b''.join(out))
print('End of the report', len(out), len(out[0]), flush=True)
while s.step(dt) != -1:
    pass
