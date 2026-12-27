"""All ROS 2 measurements of lecture C1, part 2. Needs a sourced ROS 2 Lyrical with the three middlewares (for example from
RoboStack) and ros2_control, diff_drive_controller, twist_mux. Every program is started here and stopped again.

    python part2_measure.py            everything, about 15 minutes, writes ../C1_part2_measurements.json
    python part2_measure.py age loss   only these parts

age       age of a message at arrival: 4 sizes, 3 middlewares, two programs on ONE computer (no radio in between)
loss      the same with a middleware that throws away packets on purpose (test setting of Cyclone DDS): best effort, reliable
domain    who hears whom: the same and another ROS_DOMAIN_ID
mismatch  best effort sender, reliable reader: Fast DDS and Zenoh
discovery datagrams on this computer while 2, 4, 8 and 16 programs find each other
cost      memory and starting time of a small node, C++ and Python, and of the same work without ROS
clocks    what tf2 says if the laser computer is 200 ms ahead

This is a normal computer with other programs running, not a real-time system. Worst values belong to these runs only.
"""
import json
import os
import re
import signal
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, '..', 'C1_part2_measurements.json'))
FAST, CYCLONE, ZENOH = 'rmw_fastrtps_cpp', 'rmw_cyclonedds_cpp', 'rmw_zenoh_cpp'
SIZES = [1000, 100000, 921600, 2764800]
DOMAIN = int(os.environ.get('ROS_DOMAIN_ID', '78'))
CYCLONE_XML = ('<CycloneDDS><Domain id="any"><General><MaxMessageSize>1456B</MaxMessageSize><FragmentSize>1344B</FragmentSize></General>'
               '<Internal><SocketReceiveBufferSize min="4MB"/><Test><XmitLossiness>{}</XmitLossiness></Test></Internal></Domain></CycloneDDS>')


# ---------------------------------------------------------------- the small programs that are started from here
def role_pub(topic, size, rate, count, reliable, depth, pause=None):
    """sends `count` pictures of `size` bytes as soon as it sees a reader, or after a fixed pause, also without a reader"""
    import array

    import rclpy
    from rclpy.qos import QoSProfile, ReliabilityPolicy
    from sensor_msgs.msg import Image
    rclpy.init()
    n = rclpy.create_node('camera')
    q = QoSProfile(depth=int(depth), reliability=ReliabilityPolicy.RELIABLE if reliable == '1' else ReliabilityPolicy.BEST_EFFORT)
    p = n.create_publisher(Image, topic, q)
    end = time.time() + 15
    if pause is not None:
        end = time.time() + float(pause)
    while time.time() < end and (pause is not None or p.get_subscription_count() < 1):
        rclpy.spin_once(n, timeout_sec=0.05)
    print('MATCH', p.get_subscription_count(), flush=True)
    time.sleep(1)
    m = Image(data=array.array('B', bytes(int(size))))
    t0, period = time.time(), 1 / float(rate)
    for i in range(int(count)):
        m.height = i
        m.header.stamp = n.get_clock().now().to_msg()
        p.publish(m)
        time.sleep(max(0, t0 + (i + 1) * period - time.time()))
    time.sleep(3)
    print('SENT', count, flush=True)


def role_sub(topic, seconds, reliable, depth):
    """writes down the number and the age of every picture that arrives"""
    import rclpy
    from rclpy.qos import QoSProfile, ReliabilityPolicy
    from rclpy.time import Time
    from sensor_msgs.msg import Image
    rclpy.init()
    n, got = rclpy.create_node('viewer'), []
    q = QoSProfile(depth=int(depth), reliability=ReliabilityPolicy.RELIABLE if reliable == '1' else ReliabilityPolicy.BEST_EFFORT)
    n.create_subscription(Image, topic, lambda m: got.append((m.height, round((n.get_clock().now() - Time.from_msg(m.header.stamp)).nanoseconds * 1e-6, 3))), q)
    end = time.time() + float(seconds)
    while time.time() < end:
        rclpy.spin_once(n, timeout_sec=0.05)
    print('GOT', json.dumps(got), flush=True)


def role_hello():
    """the smallest useful node: one message at once, then one per second"""
    import rclpy
    from std_msgs.msg import String
    rclpy.init()
    n = rclpy.create_node('hello')
    p = n.create_publisher(String, 'hello', 10)
    while True:
        p.publish(String(data='hello'))
        print('hello', flush=True)
        time.sleep(1)


def role_node(name, seconds):
    """a node with one topic in and one topic out, like most nodes of a small robot"""
    import rclpy
    from std_msgs.msg import String
    rclpy.init()
    n = rclpy.create_node(name)
    n.create_publisher(String, 'out_' + name, 10)
    n.create_subscription(String, 'in_' + name, print, 10)
    end = time.time() + float(seconds)
    seen = 0
    while time.time() < end:
        rclpy.spin_once(n, timeout_sec=0.05)
        k = len([x for x in n.get_node_names() if x.startswith('n')])
        if k > seen:
            seen = k
            print('SEES', k, round(time.time(), 3), flush=True)


# ---------------------------------------------------------------- tools
def start(*args, rmw=FAST, domain=DOMAIN, **env):
    e = dict(os.environ, RMW_IMPLEMENTATION=rmw, ROS_DOMAIN_ID=str(domain), ROS_AUTOMATIC_DISCOVERY_RANGE='LOCALHOST', PYTHONUNBUFFERED='1')
    e.update(env)
    cmd = [str(a) for a in args]
    if cmd[0].startswith('role_'):
        cmd = [sys.executable, os.path.abspath(__file__)] + cmd
    return subprocess.Popen(cmd, env=e, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, start_new_session=True)


def stop(p):
    if p.poll() is None:
        os.killpg(p.pid, signal.SIGINT)
        try:
            p.wait(5)
        except subprocess.TimeoutExpired:
            os.killpg(p.pid, signal.SIGKILL)
    return p.communicate()[0]


def router():
    """the Zenoh router, listening on this computer only"""
    from ament_index_python.packages import get_package_prefix
    exe = os.path.join(get_package_prefix('rmw_zenoh_cpp'), 'lib', 'rmw_zenoh_cpp', 'rmw_zenohd')
    p = start(exe, rmw=ZENOH, ZENOH_CONFIG_OVERRIDE='listen/endpoints=["tcp/127.0.0.1:7447"]')
    time.sleep(2)
    return p


def pair(topic, size, rate, count, reliable, depth, rmw=FAST, **env):
    seconds = count / rate + 14
    s = start('role_sub', topic, seconds, reliable, depth, rmw=rmw, **env)
    p = start('role_pub', topic, size, rate, count, reliable, depth, rmw=rmw, **env)
    text = s.communicate()[0]
    sent = p.communicate()[0]
    got = json.loads(re.search(r'GOT (.*)', text).group(1))
    ages = sorted(a for _, a in got)
    r = dict(sent=count, arrived=len({i for i, _ in got}), rate=rate, matched=int(re.search(r'MATCH (\d+)', sent).group(1)))
    if ages:
        r.update(median_ms=round(ages[len(ages) // 2], 2), p95_ms=round(ages[int(.95 * (len(ages) - 1))], 2), p99_ms=round(ages[int(.99 * (len(ages) - 1))], 2), worst_ms=round(ages[-1], 2))
    return r, got


# ---------------------------------------------------------------- the measurements
def age():
    out = {}
    z = router()
    for rmw in (FAST, CYCLONE, ZENOH):
        out[rmw] = {}
        for size in SIZES:
            out[rmw][size], _ = pair(f'img{size}', size, 20, 400, 0, 5, rmw=rmw)
            print(rmw, size, out[rmw][size], flush=True)
    stop(z)
    return out


def loss():
    out = {}
    for name, size, rate, count in (('scan', 1504, 10, 300), ('jpeg', 60000, 10, 300), ('raw', 921600, 10, 300)):
        for reliable in (0, 1):
            for permille in (0, 1, 10, 50, 100, 200) if size < 900000 else (0, 1, 10):
                r, got = pair('img', size, rate, count, reliable, 10, rmw=CYCLONE, CYCLONEDDS_URI=CYCLONE_XML.format(permille))
                key = f'{name}, {"reliable" if reliable else "best effort"}, {permille / 10:g}%'
                out[key] = r
                if name == 'scan':
                    r['ages'] = got
                print(key, {k: v for k, v in r.items() if k != 'ages'}, flush=True)
    return out


def domain():
    """The writer sends all 60 messages after a fixed pause of 6 s, also if it sees no reader. The reader listens for 20 s.
    (Until 27 December 2026 the writer waited for a reader, and with another number it was stopped before it had sent anything.
    So that zero proved nothing, and it is no longer in the results. This version was not run yet.)"""
    out = {}
    for d in (DOMAIN, DOMAIN + 1):
        s = start('role_sub', 'scan', 20, 0, 5, domain=d)
        p = start('role_pub', 'scan', 1500, 20, 60, 0, 5, 6)
        got = json.loads(re.search(r'GOT (.*)', s.communicate()[0]).group(1))
        sent = re.search(r'SENT (\d+)', p.communicate()[0])
        out['same number' if d == DOMAIN else 'other number'] = dict(sent=int(sent.group(1)) if sent else 0, arrived=len(got))
    print(out)
    return out


def mismatch():
    out = {}
    z = router()
    for rmw in (FAST, CYCLONE, ZENOH):
        s = start('role_sub', 'scan', 20, 1, 5, rmw=rmw)
        p = start('role_pub', 'scan', 1500, 20, 60, 0, 5, rmw=rmw)
        text = s.communicate()[0]
        got = json.loads(re.search(r'GOT (.*)', text).group(1))
        out[rmw] = dict(sent=60, arrived=len(got), warning=[x for x in text.splitlines() if 'incompatible' in x][:1])
        stop(p)
        print(rmw, out[rmw])
    stop(z)
    return out


def datagrams():
    t = subprocess.run(['netstat', '-s', '-p', 'udp'], capture_output=True, text=True).stdout
    return int(re.search(r'(\d+) datagrams output', t).group(1))


def discovery():
    out = {}
    a = datagrams()
    time.sleep(12)
    quiet = datagrams() - a
    out['quiet, 12 s'] = quiet
    for n in (2, 4, 8, 16):
        a, t0 = datagrams(), time.time()
        ps = [start('role_node', f'n{i}', 12) for i in range(n)]
        time.sleep(12)
        d = datagrams() - a
        texts = [p.communicate()[0] for p in ps]
        times = [float(m.group(1)) - t0 for t in texts for m in [re.search(rf'SEES {n} (\S+)', t)] if m]
        out[str(n)] = dict(pairs=n * (n - 1) // 2, datagrams=d, minus_quiet=d - quiet, programs_that_saw_all=len(times), all_seen_after_s=round(max(times), 2) if times else None)
        print(n, out[str(n)], flush=True)
        time.sleep(3)
    return out


def cost():
    """memory of a small program that says hello once per second, and the time from the start to the first message"""
    out = {}
    from ament_index_python.packages import get_package_prefix
    cpp = os.path.join(get_package_prefix('demo_nodes_cpp'), 'lib', 'demo_nodes_cpp', 'talker')
    code = "import time\nwhile True:\n    print('hello', flush=True); time.sleep(1)"
    for name, cmd in (('C++ node', [cpp]), ('Python node', ['role_hello']), ('Python without ROS', [sys.executable, '-c', code])):
        rows = []
        for _ in range(11):
            t0 = time.time()
            p = start(*cmd)
            p.stdout.readline()
            t = time.time() - t0
            time.sleep(2)
            kb = int(subprocess.run(['ps', '-o', 'rss=', '-p', str(p.pid)], capture_output=True, text=True).stdout or 0)
            stop(p)
            rows.append((round(t, 3), round(kb / 1024, 1)))
        rows = rows[1:]                              # the first start also fills the caches of the disk
        out[name] = dict(memory_mb=sorted(r[1] for r in rows))
        if name != 'C++ node':                       # the C++ example waits one second before its first message: no fair time
            out[name]['first_message_after_s'] = sorted(r[0] for r in rows)
        print(name, out[name], flush=True)
    return out


def clocks():
    import rclpy
    from geometry_msgs.msg import TransformStamped
    from rclpy.duration import Duration
    from tf2_ros import Buffer
    b = Buffer()
    t = rclpy.time.Time(seconds=100, nanoseconds=0)
    for i in range(51):
        m = TransformStamped()
        m.header.stamp = (t + Duration(nanoseconds=int(i * 0.02e9))).to_msg()
        m.header.frame_id, m.child_frame_id = 'odom', 'base_link'
        m.transform.translation.x, m.transform.rotation.w = 0.3 * i * 0.02, 1.0
        b.set_transform(m, 'base_driver')
    out = {}
    for name, dt in (('clocks agree', -0.01), ('laser computer 200 ms ahead', 0.19), ('laser computer 200 ms behind', -0.21)):
        stamp = t + Duration(nanoseconds=int((1.0 + dt) * 1e9))
        try:
            out[name] = dict(x_m=round(b.lookup_transform('odom', 'base_link', stamp).transform.translation.x, 4))
        except Exception as e:
            out[name] = dict(error=type(e).__name__, text=str(e))
        print(name, out[name])
    return out


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1].startswith('role_'):
        try:
            globals()[sys.argv[1]](*sys.argv[2:])
        except KeyboardInterrupt:
            pass
        sys.exit()
    parts = [age, loss, domain, mismatch, discovery, cost, clocks]
    want = sys.argv[1:] or [f.__name__ for f in parts]
    for f in parts:
        if f.__name__ in want:
            result = json.load(open(OUT)) if os.path.exists(OUT) else {}
            r = f()
            result = json.load(open(OUT)) if os.path.exists(OUT) else {}
            result[f.__name__] = r
            json.dump(result, open(OUT, 'w'), indent=1)
