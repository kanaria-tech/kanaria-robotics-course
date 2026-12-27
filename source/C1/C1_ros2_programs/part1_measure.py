"""All ROS 2 measurements of lecture C1, part 1. Needs a sourced ROS 2 Lyrical (for example from RoboStack).

    python part1_measure.py            everything, about 3 minutes, writes ../C1_part1_measurements.json
    python part1_measure.py gaps queue only these parts

gaps      safety check every 100 ms next to a camera function of 350 ms: one worker, two workers, pure Python work
order     why a slow callback can cost one period more: one worker, the slow timer made last or first
queue     a reader that needs 150 ms for a scan that comes every 100 ms: how old is the data with depth 10, 5 and 1
late      a reader that comes one second after the only message: volatile and transient local
match     which quality of service settings fit together (asked from ROS 2 itself, and tried)
sizes     bytes of the messages of the mail robot
tf        what tf2 answers for a moment between two entries, compared with the exact motion
tfwait    waiting for a frame that arrives 40 ms late: one worker and a worker of its own
"""
import json
import math
import os
import sys
import time

import rclpy
from geometry_msgs.msg import TransformStamped, Twist
from rclpy.callback_groups import MutuallyExclusiveCallbackGroup as Group
from rclpy.duration import Duration
from rclpy.executors import MultiThreadedExecutor, SingleThreadedExecutor
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy as Dur
from rclpy.qos import LivelinessPolicy as Live
from rclpy.qos import QoSProfile, qos_check_compatible, qos_profile_sensor_data
from rclpy.qos import ReliabilityPolicy as Rel
from rclpy.serialization import serialize_message
from rclpy.time import Time
from sensor_msgs.msg import Image, LaserScan
from std_msgs.msg import String

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'C1_part1_measurements.json')
result = json.load(open(OUT)) if os.path.exists(OUT) else {}  # noqa: SIM115
want = sys.argv[1:]
rclpy.init()


def busy(seconds):
    """work in pure Python: keeps the lock of the interpreter"""
    end = time.perf_counter() + seconds
    while time.perf_counter() < end:
        sum(range(200))


def spin(executor, nodes, seconds):
    for n in nodes:
        executor.add_node(n)
    end = time.time() + seconds
    while time.time() < end:
        executor.spin_once(timeout_sec=0.05)
    executor.shutdown()
    for n in nodes:
        n.destroy_node()


def gaps():
    out = {}
    for name, make, two, work in (
        ('one worker', SingleThreadedExecutor, False, time.sleep),
        ('two workers', lambda: MultiThreadedExecutor(num_threads=2), True, time.sleep),
        ('two workers, one group', lambda: MultiThreadedExecutor(num_threads=2), False, time.sleep),
        ('two workers, work in pure Python', lambda: MultiThreadedExecutor(num_threads=2), True, busy),
    ):
        n, T, V = Node('robot'), [], []
        a = Group()
        b = Group() if two else a

        def camera():
            V.append(time.perf_counter())
            work(0.35)

        n.create_timer(0.1, lambda: T.append(time.perf_counter()), callback_group=a)
        n.create_timer(1.0, camera, callback_group=b)
        spin(make(), [n], 20)
        d = [(y - x) * 1000 for x, y in zip(T, T[1:])]
        out[name] = dict(checks=len(T), longest_gap_ms=round(max(d), 1), median_ms=round(sorted(d)[len(d) // 2], 1), p99_ms=round(sorted(d)[int(len(d) * 0.99)], 1))
        out[name]['times_ms'] = [round((x - T[0]) * 1000) for x in T if x - T[0] < 3.2]
        out[name]['camera_ms'] = [round((x - T[0]) * 1000) for x in V if x - T[0] < 3.2]
        print(name, {k: v for k, v in out[name].items() if 'times' not in k})
    return out


def order():
    out = {}
    for name, make, slow_first in (
        ('one worker, slow timer made last', SingleThreadedExecutor, False),
        ('one worker, slow timer made first', SingleThreadedExecutor, True),
        ('two workers, one group', lambda: MultiThreadedExecutor(num_threads=2), False),
    ):
        n, T, g = Node('robot'), [], Group()
        check = lambda: n.create_timer(0.1, lambda: T.append(time.perf_counter()), callback_group=g)
        slow = lambda: n.create_timer(1.0, lambda: time.sleep(0.35), callback_group=g)
        for make_timer in (slow, check) if slow_first else (check, slow):
            make_timer()
        spin(make(), [n], 30)
        out[name] = [round((y - x) * 1000) for x, y in zip(T, T[1:]) if y - x > 0.2]
        print(name, 'long gaps in ms:', out[name])
    return out


def queue():
    out = {}
    for depth in (10, 5, 1):
        p, r = Node('laser_driver'), Node('slow_reader')
        q = QoSProfile(depth=depth, reliability=Rel.BEST_EFFORT)
        pub, ages = p.create_publisher(LaserScan, 'scan', q), []

        def send():
            m = LaserScan(ranges=[1.0] * 360)
            m.header.stamp = p.get_clock().now().to_msg()
            pub.publish(m)

        def read(m):
            ages.append((time.time(), (r.get_clock().now() - Time.from_msg(m.header.stamp)).nanoseconds * 1e-6))
            time.sleep(0.15)

        p.create_timer(0.1, send)
        r.create_subscription(LaserScan, 'scan', read, q)
        ex = SingleThreadedExecutor()
        ex.add_node(p)
        import threading

        th = threading.Thread(target=lambda: spin(ex, [], 14), daemon=True)
        th.start()
        spin(SingleThreadedExecutor(), [r], 12)
        th.join()
        p.destroy_node()
        t0 = ages[0][0]
        late = [a for t, a in ages if t - t0 > 6]
        out[str(depth)] = dict(age_ms=[(round(t - t0, 2), round(a)) for t, a in ages], steady_mean_ms=round(sum(late) / len(late)), steady_max_ms=round(max(late)))
        print('depth', depth, 'read', len(ages), 'age after 6 s: mean', out[str(depth)]['steady_mean_ms'], 'max', out[str(depth)]['steady_max_ms'])
    return out


def late():
    out = {}
    for dur in (Dur.VOLATILE, Dur.TRANSIENT_LOCAL):
        q = QoSProfile(depth=1, durability=dur)
        p, s, got = Node('map_server'), Node('navigator'), []
        pub = p.create_publisher(String, 'map_' + dur.name.lower(), q)
        pub.publish(String(data='the map'))
        time.sleep(1)
        s.create_subscription(String, 'map_' + dur.name.lower(), lambda m: got.append(m.data), q)
        spin(SingleThreadedExecutor(), [p, s], 2.5)
        out[dur.name] = got
        print(dur.name, got)
    return out


def match():
    s = lambda x: Duration(seconds=x)
    base = dict(depth=10, reliability=Rel.RELIABLE, liveliness=Live.AUTOMATIC, durability=Dur.VOLATILE)
    rows = []
    for what, offered, asked in (
        ('reliability', [('reliable', dict(reliability=Rel.RELIABLE)), ('best effort', dict(reliability=Rel.BEST_EFFORT))], None),
        ('durability', [('transient local', dict(durability=Dur.TRANSIENT_LOCAL)), ('volatile', dict(durability=Dur.VOLATILE))], None),
        ('deadline', [('none', {}), ('0.1 s', dict(deadline=s(0.1))), ('0.3 s', dict(deadline=s(0.3)))], None),
        ('liveliness', [('automatic', dict(liveliness=Live.AUTOMATIC)), ('by topic', dict(liveliness=Live.MANUAL_BY_TOPIC))], None),
        ('lease', [('none', {}), ('0.1 s', dict(liveliness_lease_duration=s(0.1))), ('0.3 s', dict(liveliness_lease_duration=s(0.3)))], None),
        ('lifespan', [('none', {}), ('0.1 s', dict(lifespan=s(0.1)))], None),
        ('depth', [('1', dict(depth=1)), ('100', dict(depth=100))], None),
    ):
        for o, okw in offered:
            for a, akw in offered:
                c, why = qos_check_compatible(QoSProfile(**{**base, **okw}), QoSProfile(**{**base, **akw}))
                rows.append((what, o, a, c.name))
                print(f'{what:12} offered {o:16} asked {a:16} {c.name}')
    return rows


def sizes():
    m = LaserScan(ranges=[1.0] * 360)
    m.header.frame_id = 'laser_link'
    t = TransformStamped()
    t.header.frame_id, t.child_frame_id = 'odom', 'base_link'
    img = Image(height=720, width=1280, encoding='rgb8', step=3840, data=bytes(1280 * 720 * 3))
    img.header.frame_id = 'camera_optical'
    out = {type(x).__name__: len(serialize_message(x)) for x in (m, Twist(), t, img)}
    print(out)
    return out


def tf():
    import tf2_ros

    out = {}
    v, w = 1.0, 1.5  # the mail robot in its curve would turn with 1.5 rad/s; here it also drives with 1 m/s
    exact = lambda t: (v / w * math.sin(w * t), v / w * (1 - math.cos(w * t)), w * t)
    for hz in (50, 10, 2):
        b = tf2_ros.Buffer()
        for i in range(int(5 * hz) + 1):
            x, y, yaw = exact(i / hz)
            f = TransformStamped()
            f.header.stamp = Time(seconds=100 + i / hz).to_msg()
            f.header.frame_id, f.child_frame_id = 'odom', 'base_link'
            f.transform.translation.x, f.transform.translation.y = x, y
            f.transform.rotation.z, f.transform.rotation.w = math.sin(yaw / 2), math.cos(yaw / 2)
            b.set_transform(f, 'me')
        worst = angle = 0
        for k in range(4000):
            t = k / 1000
            g = b.lookup_transform('odom', 'base_link', Time(seconds=100 + t)).transform
            x, y, yaw = exact(t)
            worst = max(worst, math.hypot(g.translation.x - x, g.translation.y - y))
            angle = max(angle, abs(math.remainder(2 * math.atan2(g.rotation.z, g.rotation.w) - yaw, 2 * math.pi)))
        rule = v * w / hz**2 / 8
        out[str(hz)] = dict(worst_mm=round(worst * 1000, 3), rule_mm=round(rule * 1000, 3), worst_angle_rad=round(angle, 6))
        print(hz, 'per second:', out[str(hz)])
    return out


def tfwait():
    import threading

    import tf2_ros

    out = {}
    for own in (False, True):
        p, r = Node('robot'), Node('mapper')
        br, scans = tf2_ros.TransformBroadcaster(p), p.create_publisher(LaserScan, 'scan', qos_profile_sensor_data)
        waiting = []

        def frame():
            f = TransformStamped()
            f.header.stamp = (p.get_clock().now()).to_msg()
            f.header.frame_id, f.child_frame_id = 'odom', 'laser_link'
            f.transform.rotation.w = 1.0
            waiting.append((time.time() + 0.04, f))  # leaves the program 40 ms late
            while waiting and waiting[0][0] <= time.time():
                br.sendTransform(waiting.pop(0)[1])

        def scan():
            m = LaserScan(ranges=[1.0] * 360)
            m.header.stamp = p.get_clock().now().to_msg()
            m.header.frame_id = 'laser_link'
            scans.publish(m)

        p.create_timer(0.01, frame)
        p.create_timer(0.1, scan)
        buffer = tf2_ros.Buffer()
        listener = tf2_ros.TransformListener(buffer, None, spin_thread=True) if own else tf2_ros.TransformListener(buffer, r)
        good, bad = [], []

        def on_scan(m):
            t = time.time()
            try:
                buffer.lookup_transform('odom', 'laser_link', Time.from_msg(m.header.stamp), timeout=Duration(seconds=0.1))
                good.append(time.time() - t)
            except Exception as e:
                bad.append(str(e)[:60])

        r.create_subscription(LaserScan, 'scan', on_scan, qos_profile_sensor_data)
        ex = SingleThreadedExecutor()
        th = threading.Thread(target=lambda: spin(ex, [p], 9), daemon=True)
        th.start()
        spin(SingleThreadedExecutor(), [r], 8)
        th.join()
        k = 'a worker of its own' if own else 'one worker'
        out[k] = dict(answered=len(good), asked=len(good) + len(bad), mean_wait_ms=round(1000 * sum(good) / len(good)) if good else None, error=bad[-1] if bad else '')
        print(k, out[k])
        del listener
    return out


for f in (gaps, order, queue, late, match, sizes, tf, tfwait):
    if not want or f.__name__ in want:
        print('---', f.__name__)
        result[f.__name__] = f()
result['where'] = 'ROS 2 Lyrical Luth (RoboStack), Fast DDS, macOS on Apple silicon, Python nodes, December 2026'
with open(OUT, 'w') as f:
    json.dump(result, f, indent=1)
rclpy.shutdown()
sys.stdout.flush()
os._exit(0)  # the listener with a worker of its own would keep the program alive
