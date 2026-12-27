"""Ten robots cross a field together. Every robot runs THIS file."""
from panel import follow
from tools import Swarm

SEPARATION = 1.6      # keep away from robots that are closer than SPACE
ALIGNMENT = 0.8       # drive in the same direction as the neighbours
COHESION = 0.4        # stay near the middle of the neighbours
SPACE = 0.9           # metres

GUIDES = 3            # number of robots that know: the goal is in the east (orange flag)
RADIO_RANGE = 2.5     # metres
LOSS = 0.0            # part of the messages that get lost: 0.0 (none) to 1.0 (all)
FORGET = 1.0          # seconds: older news is thrown away

BOSS = False          # True: robot 0 decides for all, the others only obey
BROKEN = None         # number of a robot (0 to 9) that breaks after 12 seconds
START = 1             # another number: slightly different places at the start, and other messages get lost
follow(globals())     # the control panel in the browser may replace the numbers above


def where_now(news):
    """A message says where a neighbour WAS. news.age tells you how many seconds ago.
    news.vx and news.vy are its speed. Can you say where it is NOW?"""
    return news.x, news.y


def decide(me, heard):
    """The three rules. heard: the neighbours whose messages have arrived.
    Returns the speed that this robot wishes for (1.0 = full speed)."""
    vx = vy = 0.0
    for n in heard:
        dx, dy = n.x - me.x, n.y - me.y
        distance = max((dx * dx + dy * dy) ** 0.5, 0.01)
        if distance < SPACE:                                   # 1. separation
            push = SEPARATION * (SPACE - distance) / SPACE
            vx -= push * dx / distance
            vy -= push * dy / distance
    if heard:
        k = len(heard)
        vx += ALIGNMENT * sum(n.vx for n in heard) / k / me.full_speed    # 2. alignment
        vy += ALIGNMENT * sum(n.vy for n in heard) / k / me.full_speed
        vx += COHESION * (sum(n.x for n in heard) / k - me.x)             # 3. cohesion
        vy += COHESION * (sum(n.y for n in heard) / k - me.y)
    if me.number < GUIDES:
        vx += 0.6                                              # a guide knows: go east
    return vx, vy


swarm = Swarm(RADIO_RANGE, LOSS, FORGET, BOSS, BROKEN, START)
while swarm.step():
    swarm.run(decide, where_now)
