"""The exercise "The full bowl" without Webots: the same planner, the same follower, the same café, but a body of 20 lines instead of the
physics of Webots. It is quick, so many settings and many bowls can be tried.   .venv/bin/python C7/C7_exercise_without_webots.py

The body: the wheels want to give it the speeds of the plan. The floor gives at most grip x 9.81 m/s2, in any direction. What is missing
is slipping. The soup is a pendulum, as in the world. C7_webots_experiments.py compares the results with Webots.
Numbers from this file are marked in the lecture as "calculation without Webots"."""
import random
import sys
from math import atan2, cos, degrees, hypot, sin, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'webots_exercises/C7_full_bowl/controllers/waiter'))
import planner                                                                    # noqa: E402
from cafe_map import FIXED, GUEST, NAMES, START, SLIPPERY as WET, DRY_GRIP, SLIPPERY_GRIP, TROLLEY, Colleague, WayLeft, round_thing  # noqa: E402
from planner import DT, SIZE, Plan, PriceList                                     # noqa: E402
from simple import Follower, finished_path                                        # noqa: E402

WAY = WayLeft(GUEST, SIZE + 0.10)
FAST, LENGTH, DAMP = 12.03, 0.0678, 0.05                 # soup: rad/s, pendulum in metres, damping
SPILL, LATE, H = 15.0, 40.0, 0.01
SLOW, CALM = 0.1, 1.0                                    # served: slower than this in any direction (m/s), and turning slower than this (rad/s)
DELIVERED = dict(waiting=1.0, spilling=3.5, closeness=10.0, look_ahead=2.5, plan_every=0.1, grip=0.6, floor='dry', trolley='crosses', method='plan')


class Body:
    def __init__(self, floor):
        self.x, self.y, self.h = START
        self.vx = self.vy = self.w = 0.0
        self.s = [0.0, 0.0, 0.0, 0.0]                     # soup: place x, y and speed of the pendulum against the bowl, world directions
        self.floor = floor

    def grip(self):
        wet = self.floor == 'slippery' and WET[0] < self.x < WET[2] and WET[1] < self.y < WET[3]
        return SLIPPERY_GRIP if wet else DRY_GRIP

    def step(self, speed, turning):
        c, s, most = cos(self.h), sin(self.h), 9.81 * self.grip()
        ax, ay = (speed * c - self.vx) / H, (speed * s - self.vy) / H
        need = hypot(ax, ay)
        if need > most:
            ax, ay = ax * most / need, ay * most / need
        self.vx, self.vy = self.vx + ax * H, self.vy + ay * H
        most_w = 13 * most * 0.18 / 0.42                  # friction of both wheels on their lever, inertia 0.42 kg m2
        self.w += max(-most_w * H, min(most_w * H, turning - self.w))
        self.x, self.y, self.h = self.x + self.vx * H, self.y + self.vy * H, self.h + self.w * H
        px, py, qx, qy = self.s
        qx += H * (-FAST**2 * px - 2 * DAMP * FAST * qx - ax)
        qy += H * (-FAST**2 * py - 2 * DAMP * FAST * qy - ay)
        self.s = [px + H * qx, py + H * qy, qx, qy]
        return degrees(atan2(hypot(self.s[0], self.s[1]), LENGTH))

    def state(self):
        c, s = cos(self.h), sin(self.h)
        return self.x, self.y, self.h, self.vx * c + self.vy * s, self.w


PATHS = {}


def bowl(luck, watch=None, log=None, late=0.0, forecast=False, **more):
    """One bowl. luck: a random.Random for the trolley. late: seconds until a new plan is ready.
    forecast: does it plan from the place where the robot will be when the plan is ready?"""
    p = {**DELIVERED, **more}
    body, t, plan, grip, tilt, gap, plans, seen = Body(p['floor']), 0.0, None, p['grip'], 0.0, 9.0, 0, None
    waiting_plan = None
    simple = None
    if p['method'] == 'simple':
        k = (p['waiting'], p['spilling'], p['closeness'], p['grip'])
        PATHS.setdefault(k, finished_path((*START, 0.0, 0.0), *k, WAY, FIXED))
        simple = Follower(PATHS[k])
    now = Colleague(p['trolley'], luck).now
    end = None
    while end is None:
        robot = body.state()
        if hypot(robot[0] - GUEST[0], robot[1] - GUEST[1]) < 0.15 and hypot(body.vx, body.vy) < SLOW and abs(body.w) < CALM:
            end = 'served'                                 # also at exactly 40.0 s
            break
        if t >= LATE:
            end = 'too late'
            break
        a = now(t)
        things = FIXED + ([round_thing(a[0], a[1], TROLLEY, a[2], a[3], DT)] if a else [])
        if simple:
            pair, use = simple.pair(robot, a), simple
        else:
            again = plan is None
            if plan:
                k = plan.age * DT
                again, grip = watch(plan.miss(robot), hypot(a[0] - seen[0] - seen[2] * k, a[1] - seen[1] - seen[3] * k) if a else 0.0, grip) if watch else (False, grip)
                again = again or (p['plan_every'] is not None and plan.age * DT >= p['plan_every'] - 1e-3)
            if waiting_plan and t >= waiting_plan[0] - 1e-6:          # a late plan is ready
                plan, waiting_plan, again = waiting_plan[1], None, False
            if again and not waiting_plan:
                begin = robot
                if late and plan and forecast:                        # plan from the place where the robot will be when the plan is ready
                    rest = plan.pushes[plan.age:plan.age + round(late / DT)]
                    begin = planner.drive(robot, rest)[-1]
                shifted = things if not (a and late and forecast) else FIXED + [round_thing(a[0] + a[2] * late, a[1] + a[3] * late, TROLLEY, a[2], a[3], DT)]
                new = Plan(begin, PriceList(p['waiting'], p['spilling'], p['closeness'], grip, WAY, shifted), grip, p['look_ahead'], plan)
                plans, seen = plans + 1, a
                if late and plan:
                    waiting_plan = (t + late, new)
                else:
                    plan = new
            pair, use = plan.next_pair(), plan
        speed, turning = use.start_of_step()[3:]
        if log is not None:
            log.append((t, *robot, pair, [q[:2] for q in use.places[use.age - 1 if use.age else 0:]], a[:2] if a else None, use.points, grip))
        for k in range(1, 11):
            tilt = max(tilt, body.step(speed + pair[0] * k * H, turning + pair[1] * k * H))
            t = round(t + H, 3)
            a = now(t)
            for thing, name in zip(FIXED + ([round_thing(a[0], a[1], TROLLEY)] if a else []), NAMES + ['the trolley']):
                g = thing(body.x, body.y)[0] - SIZE
                gap = min(gap, g)
                if g < 0 and end is None:
                    end = 'touched ' + name
    return dict(end=end, time=t, tilt=tilt, gap=gap, plans=plans, grip=grip)


def many(n, luck=1, remembers=False, **p):
    """n bowls, one after the other. remembers: what the watchman has learned about the floor stays for the next bowl. The exercise forgets it."""
    r = random.Random(luck)
    rows, p = [], {**DELIVERED, **p}
    for _ in range(n):
        rows.append(bowl(r, **p))
        if remembers:
            p['grip'] = rows[-1]['grip']
    return rows


def short(rows):
    ok = [r for r in rows if r['end'] == 'served']
    t = sorted(r['time'] for r in ok)
    good = sum(r['tilt'] <= SPILL for r in ok)
    return (f"good {good:3d} of {len(rows)}  touched {sum(r['end'].startswith('touched') for r in rows):3d}  spilled {sum(r['tilt'] > SPILL for r in rows):3d}  "
            f"late {sum(r['end'] == 'too late' for r in rows):2d}  time {sum(t) / len(t) if t else 0:5.1f} ({t[0] if t else 0:.1f}-{t[-1] if t else 0:.1f})  "
            f"tilt {sorted(r['tilt'] for r in rows)[len(rows) // 2]:4.1f}  gap {100 * min(r['gap'] for r in rows):4.0f}  plans {sum(r['plans'] for r in rows) / len(rows):.0f}")


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    for text in sys.argv[2:]:
        p = eval(f'dict({text})')
        print(f'{text:75s}', short(many(1 if p.get('trolley') == 'none' else n, **p)), flush=True)
