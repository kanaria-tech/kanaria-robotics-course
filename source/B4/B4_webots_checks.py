"""Is it physics or an artefact? Tests of the simulated robot against pencil and paper.   python3 B4/B4_webots_checks.py
-> B4/B4_webots_checks.json. Runs in a hidden Webots with a COPY of the exercise "Through the door".

ramp    The robot stands still and is pushed harder and harder, 5 N more every second. When do the wheels on one side lose the floor?
        When does it slide by 1 cm? "centre": a force on the middle of the robot, 1 m above the floor. "hand": the hand pushes a blocked door.
sleep   The same push of 95 N, with and without the automatic sleep of slow bodies in Webots.
steps   Five experiments of the exercise with a time step of 2, 4 and 8 ms.   (alone: --steps)
hinge   The same robot with its first wrist, a hinge instead of a ball joint: does the door hold it upright?   (alone: --hinge)
shut    The hand lets go. How long does the door need from 90 and from 87 to 12 degrees? The door starts from rest.   (alone: --shut)
push    A second estimate of two numbers, from the measured motion.   (alone: --push)
        1. The part of the push along the circle of the bar, from the acceleration of the door. The part towards the hinge cannot be seen in it,
           so this says nothing about the size of the whole force that the panel shows.
        2. The centre of pressure with the acceleration of the robot: the arm is two point masses, the turning of the bodies is left out.
        Left out of the comparison: the first 40 ms, tilts of 0.5 degrees and more, door angles of 80 degrees and more.
        It is a comparison of two estimates. A reference would need force sensors under the wheels."""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
from run_exercise import Run  # noqa: E402

RAMP = '''
import json
from math import degrees
from tools import DoorRobot
how, door, lean, friction, constant = json.load(open("job.json"))
r = DoorRobot(door, 400.0, friction, lean, 0)
if how == "hand":
    r.take_the_handle()
else:
    for m, p in zip(r.joints, (-1.3, 1.8)):
        m.setPosition(p)
    r.body.setPosition(r.lean)
start, x0, centre, lifts, slides, fell, air = r.time, None, 0, None, None, None, 0
while r._read() and r.time < start + 90:
    t = r.time - start - 2
    f = 0.0 if t < 0 else (constant or 5.0 * t)
    if how == "hand":
        r.push = (r.side * f, 0.0)
        for i, m in enumerate(r.joints):
            m.setTorque(r.jacobian[0][i] * r.side * f - 1.0 * r.dq[i])
    else:
        r.me.addForceWithOffset([-r.side * f, 0, 0], [0, 0, 0.8], False)
    r.drive(0)
    if t < 0:
        x0, centre = r.x, r.centre
        continue
    far = [p for p in r.me.getContactPoints(True) if r.side * (p.point[0] - r.x) > 0]
    air = 0 if far else air + 1
    if lifts is None and air >= 5: lifts = f
    if slides is None and lifts is None and abs(r.x - x0) > 0.01: slides = f
    if abs(r.tilt) > 10: fell = t
    if fell or slides or (constant and t > 5): break
print("JSON" + json.dumps({"how": how, "door": door, "lean": lean, "friction": friction, "centre": centre, "lifts_at": lifts, "slides_at": slides,
                           "seconds_to_10_degrees": fell, "tilt": r.tilt, "yaw": degrees(r.yaw)}), flush=True)
print("ALL DONE", flush=True)
'''
SHUT = '''
import json
from math import degrees, radians
from tools import DoorRobot
r = DoorRobot("push", 30.0, 0.8, 0.0, 0)
r.take_the_handle()
r.hand_lock.unlock()
r.door.getField("rotation").setSFRotation([0, 0, 1, radians(90)])
r.door.resetPhysics()
r.angle = radians(90)          # without this line the program sees a jump from 0 to 90 degrees in one step and hits the door shut with 1,200 Nm
t90, t87, t12 = r.time, None, None
r.me.getField("translation").setSFVec3f([-1.5, 0, 0.2])
while r._read() and r.time < 60:
    a = degrees(r.angle)
    if t87 is None and 10 < a < 87: t87 = r.time
    if t87 is not None and a < 12:
        t12 = r.time
        break
print("JSON" + json.dumps({"seconds from 87 to 12 degrees": None if t12 is None else t12 - t87, "seconds from 90 to 12 degrees": None if t12 is None else t12 - t90}), flush=True)
print("ALL DONE", flush=True)
'''


BALL = 'BallJoint {\n                          jointParameters BallJointParameters { anchor 0.45 0 0'
HINGE = 'HingeJoint {\n                          jointParameters HingeJointParameters { axis 0 0 1 anchor 0.45 0 0'


def go(program, job=None, step=4, values=None, sleep=False, hinge=False):
    def prepare(copy):
        folder = copy / 'controllers/door'
        if program:
            (folder / 'job.json').write_text(json.dumps(job))
            (folder / 'door.py').write_text(program, encoding='utf-8')
        w = copy / 'worlds/through_the_door.wbt'
        s = w.read_text().replace('basicTimeStep 4', f'basicTimeStep {step}')
        if sleep:
            s = s.replace('  physicsDisableLinearThreshold 0\n  physicsDisableAngularThreshold 0\n', '')
        if hinge:
            assert BALL in s
            s = s.replace(BALL, HINGE)
        w.write_text(s)
    with Run('B4_through_the_door', values, prepare=prepare) as run:
        run.wait('ALL DONE|Traceback|Result', 200)
        text = run.output(True)
    if program is None:
        return next((x for x in text.splitlines() if x.startswith('Result')), text[-500:])
    found = [x[4:] for x in text.splitlines() if x.startswith('JSON')]
    return json.loads(found[0]) if found else text[-1500:]


def first_wrist():
    out = {'blocked door': go(RAMP, ['hand', 'push', 0.0, 0.8, 0], hinge=True)}
    for closer in ('60', '90', '120'):
        out['closer ' + closer] = go(None, values={'CLOSER': closer}, hinge=True)
    print(out, flush=True)
    return out


def push_check(name, values):
    """Newton for the door gives the part of the push along the circle, Newton for the robot a pressure point with acceleration."""
    import numpy as np

    def prepare(copy):
        f = copy / 'controllers/door/tools.py'
        t = f.read_text()
        a = "        self.door.addTorque([0, 0, -self.closer * direction - brake * self.turning], False)\n"
        b = "        self.reserve = self.centre"
        assert t.count(a) == 1 and t.count(b) == 1
        t = t.replace(a, a + "        self.closing = -self.closer * direction - brake * self.turning\n")
        t = t.replace(b, "        if self.t0 is not None: print('ROW' + repr([self.time - self.t0, self.angle, self.door.getVelocity()[5], self.closing, *self.push, "
                         "self.me.getVelocity()[0], self.s.getFromDef('BODY').getVelocity()[0], self.elbow[0], self.hand[0], self.middle[0], x, self.tilt]), flush=True)\n" + b)
        f.write_text(t)
    with Run('B4_through_the_door', values, prepare=prepare) as run:
        run.wait('Result|Traceback', 120)
        rows = np.array([json.loads(q[3:]) for q in run.output(True).splitlines() if q.startswith('ROW')])
    t, angle, turn, closing, fx, fy, base, body, elbow, hand, middle, x, tilt = rows.T
    n = 5                                                             # differences over 2 * 5 steps = 40 ms

    def rate(v):
        return (v[2 * n:] - v[:-2 * n]) / (t[2 * n:] - t[:-2 * n])
    cut = lambda v: v[n:-n]
    ex, ey = 0.80 * np.sin(angle) - 0.06 * np.cos(angle), -0.80 * np.cos(angle) - 0.06 * np.sin(angle)      # from the hinge to the bar
    side = -1 if 'pull' in name else 1
    told = cut((ex * fy - ey * fx) / 0.8022)                          # N along the circle, as the program tells the arm
    true = ((2.03 + 30 * 0.45 ** 2) * rate(turn) - cut(closing)) / 0.8022
    arm = 1.0 * rate(np.gradient(elbow, t)) + 1.0 * rate(np.gradient(hand, t))      # kg m/s^2: the 2 kg of the arm, half at the elbow, half at the hand
    inertia = 18 * 0.2 * rate(base) + 2 * 0.08 * rate(base) + 18 * 0.65 * rate(body) + 1.0 * arm
    calm = 100 * (0.20 + side * (cut(middle) - cut(fx) / (40 * 9.81) - cut(x)))
    fx_true = cut(fx) + (true - told) * np.cos(cut(angle))
    exact = 100 * (0.20 + side * (cut(middle) - fx_true / (40 * 9.81) - inertia / (40 * 9.81) - cut(x)))
    w = (cut(t) > 0.04) & (np.abs(cut(tilt)) < 0.5) & (np.abs(cut(angle)) < 1.4)
    s = lambda v: round(float(v), 1)
    dn, dc = np.abs(told - true)[w], np.abs(calm - exact)[w]
    out = {'largest push along the circle, commanded N': s((side * told)[w].max()), '... from the motion of the door N': s((side * true)[w].max()),
           'smallest reserve shown cm': s(calm[w].min()), '... with acceleration cm': s(exact[w].min()),
           'difference N: median, 95%, largest': [s(np.median(dn)), s(np.quantile(dn, 0.95)), s(dn.max())],
           'difference cm: median, 95%, largest': [s(np.median(dc)), s(np.quantile(dc, 0.95)), s(dc.max())], 'samples': int(w.sum()), 'of': int(len(w))}
    print(name, out, flush=True)
    return out


PUSH = {'closer 30': {}, 'closer 60': {'CLOSER': '60'}, 'closer 90': {'CLOSER': '90'}, 'closer 90 lean': {'CLOSER': '90', 'LEAN': '0.15'}, 'pull 30': {'DOOR': '"pull"'}}

STEPS = (('both', {}), ('closer 60', {'CLOSER': '60'}), ('closer 90', {'CLOSER': '90'}), ('closer 90 lean', {'CLOSER': '90', 'LEAN': '0.15'}),
         ('wet', {'CLOSER': '60', 'FRICTION': '0.15'}))


def time_steps():
    out = {}
    for step in (2, 4, 8):
        for name, v in STEPS:
            out[f'{step} ms, {name}'] = go(None, step=step, values=v)
            print(step, name, out[f'{step} ms, {name}'], flush=True)
    return out


if __name__ == '__main__' and {'--push', '--shut', '--steps'} & set(sys.argv):
    # only the tests that depend on the program of the exercise. The others (ramp, sleep) do not use its controller
    file = HERE / 'B4_webots_checks.json'
    new = json.loads(file.read_text())
    if '--push' in sys.argv:
        new['push'] = {n: push_check(n, v) for n, v in PUSH.items()}
    if '--shut' in sys.argv:
        new['shut'] = go(SHUT)
        print(new['shut'])
    if '--steps' in sys.argv:
        new['steps'] = time_steps()
    file.write_text(json.dumps(new, indent=1))
elif __name__ == '__main__' and '--hinge' in sys.argv:
    file = HERE / 'B4_webots_checks.json'
    file.write_text(json.dumps(json.loads(file.read_text()) | {'hinge': first_wrist()}, indent=1))
elif __name__ == '__main__':
    out = {'ramp': []}
    G = 9.81
    for how, door, lean, mu in (('centre', 'push', 0.0, 0.8), ('centre', 'push', 0.15, 0.8), ('centre', 'push', 0.0, 0.05), ('centre', 'push', 0.0, 0.10),
                                ('centre', 'push', 0.0, 0.15), ('hand', 'push', 0.0, 0.8), ('hand', 'push', 0.05, 0.8), ('hand', 'push', 0.10, 0.8),
                                ('hand', 'push', 0.15, 0.8), ('hand', 'pull', 0.0, 0.8), ('hand', 'pull', 0.15, 0.8), ('hand', 'push', 0.0, 0.05),
                                ('hand', 'push', 0.0, 0.10), ('hand', 'push', 0.0, 0.15), ('hand', 'push', 0.0, 0.25)):
        r = go(RAMP, [how, door, lean, mu, 0])
        r['formula_lifts'], r['formula_slides'] = round(40 * G * r['centre'], 1), round(mu * 40 * G, 1)
        out['ramp'].append(r)
        print({k: round(v, 3) if isinstance(v, float) else v for k, v in r.items()}, flush=True)
    out['sleep'] = {str(s): go(RAMP, ['centre', 'push', 0.0, 0.8, 95.0], sleep=s) for s in (False, True)}
    print(out['sleep'], flush=True)
    out['hinge'] = first_wrist()
    out['shut'] = go(SHUT)
    print(out['shut'], flush=True)
    out['push'] = {n: push_check(n, v) for n, v in PUSH.items()}
    out['steps'] = time_steps()
    (HERE / 'B4_webots_checks.json').write_text(json.dumps(out, indent=1))
