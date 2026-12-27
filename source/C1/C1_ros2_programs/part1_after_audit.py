"""Tests with ROS 2 Lyrical that were added after the audit of part 1. Start it in a terminal with ROS 2:  python part1_after_audit.py

match   every row of the tables on the slides "Why does nothing arrive?" and "Request and offer" with a real writer and a real reader
wait    four ways to ask a service inside a callback
"""
import json, os, sys, time

import rclpy
from rclpy.callback_groups import MutuallyExclusiveCallbackGroup
from rclpy.duration import Duration
from rclpy.executors import SingleThreadedExecutor
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy as Dur, LivelinessPolicy as Live, QoSProfile, ReliabilityPolicy as Rel
from std_msgs.msg import String
from std_srvs.srv import SetBool

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'C1_part1_measurements.json')
s = lambda x: Duration(seconds=x)
base = dict(depth=10, reliability=Rel.RELIABLE, liveliness=Live.AUTOMATIC, durability=Dur.VOLATILE)


def spin(executor, seconds):
    end = time.time() + seconds
    while time.time() < end:
        executor.spin_once(timeout_sec=0.02)


def match():
    rows, k = [], 0
    for what, kinds in (
        ('reliability', [('reliable', dict(reliability=Rel.RELIABLE)), ('best effort', dict(reliability=Rel.BEST_EFFORT))]),
        ('durability', [('transient local', dict(durability=Dur.TRANSIENT_LOCAL)), ('volatile', dict(durability=Dur.VOLATILE))]),
        ('deadline', [('none', {}), ('0.1 s', dict(deadline=s(0.1))), ('0.3 s', dict(deadline=s(0.3)))]),
        ('liveliness', [('automatic', {}), ('by topic', dict(liveliness=Live.MANUAL_BY_TOPIC))]),
        ('lease', [('none', {}), ('0.1 s', dict(liveliness_lease_duration=s(0.1))), ('0.3 s', dict(liveliness_lease_duration=s(0.3)))]),
        ('lifespan', [('none', {}), ('0.1 s', dict(lifespan=s(0.1)))]),
        ('depth', [('1', dict(depth=1)), ('100', dict(depth=100))]),
    ):
        for o, okw in kinds:
            for a, akw in kinds:
                k += 1
                w, r, early, late = Node('writer'), Node('reader'), [], []
                ex = SingleThreadedExecutor()
                ex.add_node(w), ex.add_node(r)
                pub = w.create_publisher(String, f'board_{k}', QoSProfile(**{**base, **okw}))
                pub.publish(String(data='old'))
                spin(ex, 0.3)
                r.create_subscription(String, f'board_{k}', lambda m: (early if m.data == 'old' else late).append(m.data), QoSProfile(**{**base, **akw}))
                w.create_timer(0.05, lambda: pub.publish(String(data='new')))
                spin(ex, 1.5)
                rows.append((what, o, a, bool(late), bool(early)))
                print(f"{what:12} writer {o:16} reader {a:16} {'messages arrive' if late else 'nothing arrives':16} {'also the one from before' if early else ''}")
                w.destroy_node(), r.destroy_node()
    return rows


def wait():
    out = {}
    for way in ('call', 'await call_async', 'await call_async, client in a group of its own', 'call_async and a second callback'):
        lamp, n, log = Node('lamp'), Node('navigator'), []
        lamp.create_service(SetBool, 'lamp', lambda q, a: (setattr(a, 'success', True), a)[1])
        import threading

        exs = SingleThreadedExecutor()
        exs.add_node(lamp)
        go = [True]
        th = threading.Thread(target=lambda: [exs.spin_once(timeout_sec=0.05) for _ in iter(lambda: go[0], False)], daemon=True)
        th.start()
        group = MutuallyExclusiveCallbackGroup() if 'its own' in way else None
        c = n.create_client(SetBool, 'lamp', callback_group=group)
        c.wait_for_service(3)

        def tick_call():
            log.append('asked')
            try:
                c.call(SetBool.Request(data=True), timeout_sec=1.5)
                log.append('answer')
            except Exception as e:
                log.append(type(e).__name__)

        async def tick_await():
            log.append('asked')
            await c.call_async(SetBool.Request(data=True))
            log.append('answer')

        def tick_done():
            log.append('asked')
            c.call_async(SetBool.Request(data=True)).add_done_callback(lambda f: log.append('answer'))

        n.create_timer(0.5, tick_call if way == 'call' else tick_done if 'second' in way else tick_await)
        ex = SingleThreadedExecutor()
        ex.add_node(n)
        spin(ex, 3.2)
        go[0] = False
        th.join()
        out[way] = [log.count('asked'), log.count('answer'), log.count('TimeoutError')]
        print(f'{way:50} asked {log.count("asked")}, answered {log.count("answer")}, {[x for x in log if x not in ("asked", "answer")]}')
        n.destroy_node(), lamp.destroy_node()
    return out


rclpy.init()
for f in (match, wait):
    if len(sys.argv) < 2 or f.__name__ in sys.argv:
        print('---', f.__name__)
        rows = f()
        result = json.load(open(OUT))
        result['real_' + f.__name__] = rows
        with open(OUT, 'w') as out:
            json.dump(result, out, indent=1)
sys.stdout.flush()
os._exit(0)
