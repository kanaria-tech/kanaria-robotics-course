"""A cart brings books through a library corridor. It meets five people. How polite is it?"""
from math import cos, sin
from controller import Supervisor
from panel_setup import panel
from tools import GOAL, Judge, Planner, Stage, clip, make_people, steer, too_close

POLITE = 0                 # price of discomfort. 0: the cart ignores discomfort. Try 1, 3, 10
PERSONAL_SPACE = 0.8       # metres between the cart and a person that feel fine
ANNOUNCE = 8.0             # metres along the corridor: the first plan below this distance counts the person
SIDE = "right"             # on which side does the cart prefer to pass? "right" or "left"
EXCUSE_ME = False          # True: a blocked cart asks for room
panel.use(globals())       # the control panel in the browser may replace the values above


def discomfort(gap, ahead, left, speed):
    """How unpleasant is the cart for one person at this moment? 0 means: not at all.

    gap    metres between the cart and the person
    ahead  metres in front of the person (negative: behind the back)
    left   metres to the left of the person (negative: to the right)
    speed  speed of the cart in m/s
    """
    room = PERSONAL_SPACE * (1.3 if ahead > 0 else 1.0)      # more room in front than behind
    return max(0, 1 - gap / room) * (0.5 + speed)


robot = Supervisor()
STEP = int(robot.getBasicTimeStep())
dt = STEP / 1000
people = make_people()
planner = Planner(POLITE, discomfort, SIDE, ANNOUNCE)
judge = Judge(people)
stage = Stage(robot, people)

x = y = heading = v = blocked = 0.0
tick, asked = 0, False
while robot.step(STEP) != -1 and x < GOAL and blocked < 20 and judge.t < 70:
    if tick % 6 == 0:                                        # plan about five times per second
        lane, wish = planner.choose(x, y, people)
    if too_close(x, y, people):                              # a brake in every step. It is no protective device
        wish = 0.0
    tick += 1
    if EXCUSE_ME and blocked > 2 and not asked:
        asked = True
        stage.say("Excuse me, may I pass?")
        for p in people:
            if abs(p.x - x) < 4:
                p.make_room()
    forward, turn = steer(y, heading, lane, wish)
    v += clip(forward - v, -1.5 * dt, 1.0 * dt)
    heading += turn * dt
    x += v * cos(heading) * dt
    y += v * sin(heading) * dt
    blocked = blocked + dt if v < 0.05 else 0.0
    for p in people:
        p.step(dt, x, y, v)
    judge.watch(dt, x, y, v)
    stage.draw(x, y, heading, v, lane, wish, judge.t)
    panel.show(time=judge.t, x=x, y=y, speed=v, **judge.now())
panel.result(**judge.report(x))
