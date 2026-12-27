"""TinyROS: the ideas of ROS 2 in about 100 lines. One process, no network, simulated time.

Same names as in the real thing: Node, create_publisher, create_subscription, create_timer, an executor
that runs one callback after the other, a buffer for transforms, and a bag that records everything.
"""
import json
import math
from collections import defaultdict, deque

now = 0.0                                    # simulated time in seconds
subscribers = defaultdict(list)             # topic name -> [(node, callback, queue)]
counts = defaultdict(int)                    # topic name -> number of messages
bag = None                                   # an open file while recording
nodes = {}


class Executor:
    """One worker. It takes the waiting callbacks one after the other. A slow one blocks the rest."""

    def __init__(self):
        self.jobs, self.busy_until = deque(), 0.0

    def add(self, node, callback, args, cost=0.0):
        self.jobs.append((now, node, callback, args, cost))

    def work(self):
        for _ in range(len(self.jobs)):
            if self.busy_until > now + 1e-9:
                break
            asked, node, callback, args, cost = self.jobs.popleft()
            if node.alive:
                node.waited = max(node.waited, now - asked)
                node.last_run = now
                callback(*args)
                self.busy_until = now + cost     # the callback has used up this much time


class Node:
    def __init__(self, name, executor):
        self.name, self.executor, self.alive = name, executor, True
        self.waited, self.last_run, self.timers = 0.0, -1.0, []
        nodes[name] = self

    def create_publisher(self, topic):
        return Publisher(topic)

    def create_subscription(self, topic, callback, depth=1):
        """depth: how many messages may wait. The oldest one is thrown away first."""
        subscribers[topic].append((self, callback, deque(maxlen=depth)))

    def create_timer(self, period, callback, cost=0.0):
        """cost: seconds of simulated time that the callback needs"""
        self.timers.append([period, period, callback, cost])


class Publisher:
    def __init__(self, topic):
        self.topic = topic

    def publish(self, message):
        """The publisher does not know who listens. Perhaps nobody."""
        counts[self.topic] += 1
        if bag:
            bag.write(json.dumps({"t": round(now, 3), "topic": self.topic, "msg": message}) + "\n")
        for node, callback, queue in subscribers[self.topic]:
            queue.append(message)
            node.executor.add(node, _take, (callback, queue))


def _take(callback, queue):
    if queue:                                # empty: a newer message took the place, and it was read already
        callback(queue.popleft())


def spin_once(time, executors):
    """Advance the clock, fire the timers, let every executor work."""
    global now
    now = time
    for node in nodes.values():
        for timer in node.timers:
            if node.alive and now + 1e-9 >= timer[0]:
                timer[0] += timer[1]
                node.executor.add(node, timer[2], (), timer[3])
    for _ in range(5):                       # a callback publishes, and this gives work to others
        for executor in executors:
            executor.work()


class TransformBuffer:
    """Remembers where the robot was. Ask for any moment of the last ten seconds."""

    def __init__(self):
        self.poses = deque(maxlen=501)       # (time, x, y, theta), one every 0.02 s

    def set_transform(self, time, x, y, theta):
        self.poses.append((time, x, y, theta))

    def lookup_transform(self, time):
        if not self.poses or time > self.poses[-1][0] + 1e-6:
            raise LookupError("extrapolation into the future")
        if time < self.poses[0][0] - 1e-6:
            raise LookupError("extrapolation into the past")
        for a, b in zip(reversed(list(self.poses)[:-1]), reversed(self.poses)):
            if a[0] <= time:                 # between a and b: go the same part of the way
                u = (time - a[0]) / (b[0] - a[0])
                turn = math.remainder(b[3] - a[3], 2 * math.pi)
                return a[1] + u * (b[1] - a[1]), a[2] + u * (b[2] - a[2]), a[3] + u * turn
        return self.poses[0][1:]
