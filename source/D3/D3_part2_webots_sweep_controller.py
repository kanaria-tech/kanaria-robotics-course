"""Makes D3/intermediate/webots_sweep.bin: 152 pictures of the travelling block, the turned camera and the falling night. Runs inside Webots: use it as controller "buyer" in a copy of webots_exercises/D3_2_honest_test"""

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


def snap(P, li=1.0, col=(1, 1, 1), turn=0.0, tag=b'S', word=b'R'):
    for c in N:
        N[c].setSFVec3f([*(P[c] if c in P else (0, 0)), 0.022 if c in P else -1])
        Rr[c].setSFRotation([0, 0, 1, 0])
    Sk.setSFFloat(0.6 * li)
    Li.setSFFloat(1.4 * li)
    La.setSFFloat(0.5 * li)
    Er.setSFRotation([0, 0, 1, turn])
    s.step(dt)
    s.step(dt)
    p = P['RED' if word == b'R' else 'BLUE']
    out.append(tag + word + (b'%8.5f%8.5f' % p) + cam.getImage())


for k in range(72):  # the red block travels
    u = 2 * math.pi * k / 72
    snap(
        {
            'RED': (0.36 + 0.04 + 0.0 - 0.075 * (1 - math.cos(u)), 0.09 - 0.12 * (1 - math.cos(u)) * 0.5 + 0.055 * math.sin(u)),
            'BLUE': (0.40, -0.09 - 0.05 * (1 - math.cos(u)) * 0.5),
        }
    )
for k in range(40):
    snap(STD, turn=math.radians(20 * k / 39), tag=b'U')
for k in range(40):
    snap(STD, li=1 - 0.95 * k / 39, tag=b'V')
open('/tmp/robotics/D3/webots_sweep.bin', 'wb').write(b''.join(out))
print('End of the report', len(out), flush=True)
while s.step(dt) != -1:
    pass
