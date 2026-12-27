"""The ros2_control measurements of lecture C1, part 2. The wheels are a simulated component (mock_components), so nothing moves.

    python part2_measure_control.py       about 2 minutes, adds "control" and "mux" to ../C1_part2_measurements.json

control   wheel speeds for v = 0.2 m/s and w = 0.5 rad/s, time from the last command to standing wheels (20 times),
          a second controller that wants the same wheels, and the statistics of the 100 Hz loop
mux       two programs send speeds at the same time: which one gets through, and what a lock does
"""
import json
import os
import re
import subprocess
import sys
import time

import rclpy
from geometry_msgs.msg import TwistStamped
from rclpy.qos import DurabilityPolicy, QoSProfile
from sensor_msgs.msg import JointState
from std_msgs.msg import Bool

from part2_measure import HERE, OUT, start, stop

os.chdir(HERE)


def run(*cmd, seconds=30):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=seconds)
        return (r.stdout + r.stderr).strip(), r.returncode
    except subprocess.TimeoutExpired:
        return 'timeout', -1


def control():
    from controller_manager_msgs.msg import ControllerManagerActivity  # noqa: F401  (fails early if ros2_control is missing)
    urdf = open('ctl.urdf').read()
    rsp = start('ros2', 'run', 'robot_state_publisher', 'robot_state_publisher', '--ros-args', '-p', 'robot_description:=' + urdf)
    cm = start('ros2', 'run', 'controller_manager', 'ros2_control_node', '--ros-args', '--params-file', 'controllers.yaml')
    out = {}
    try:
        time.sleep(6)
        for c in ('joint_state_broadcaster', 'base'):
            print(run('ros2', 'run', 'controller_manager', 'spawner', c, '--param-file', 'controllers.yaml'))
        out['interfaces'] = run('ros2', 'control', 'list_hardware_interfaces')[0]
        out['controllers'] = run('ros2', 'control', 'list_controllers')[0]
        text, code = run('ros2', 'run', 'controller_manager', 'spawner', 'second_base', '--param-file', 'controllers.yaml')
        out['second controller'] = dict(exit_code=code, text=text)
        out['controllers after the second one'] = run('ros2', 'control', 'list_controllers')[0]
        n = rclpy.create_node('driver')
        p, J = n.create_publisher(TwistStamped, '/base/cmd_vel', 10), []
        n.create_subscription(JointState, '/joint_states', lambda m: J.append((time.time(), dict(zip(m.name, m.velocity)))), 10)
        rows, last = [], 0
        for k in range(20):
            t0 = time.time()
            while time.time() < t0 + 1.0:
                m = TwistStamped()
                m.header.stamp = n.get_clock().now().to_msg()
                m.twist.linear.x, m.twist.angular.z = 0.2, 0.5
                p.publish(m)
                last = time.time()
                e = last + 0.05
                while time.time() < e:
                    rclpy.spin_once(n, timeout_sec=0.005)
            moving = dict(J[-1][1])
            while time.time() < last + 1.0:
                rclpy.spin_once(n, timeout_sec=0.005)
            still = [t for t, v in J if t > last and abs(v['left_wheel_joint']) < 1e-6]
            rows.append(round(1000 * (still[0] - last)) if still else None)
        out['wheel speeds'] = moving
        out['ms from the last command to standing wheels'] = rows
        out['joint states per second'] = round(len([1 for t, _ in J if t > J[-1][0] - 5]) / 5, 1)
        text, _ = run('ros2', 'topic', 'list')
        out['statistics topics'] = [x for x in text.splitlines() if 'statistic' in x or 'introspection' in x]
        names, _ = run('ros2', 'topic', 'echo', '--once', '/controller_manager/statistics/names', seconds=15)
        out['statistics names'] = names[:200]
        out['switch'] = run('ros2', 'control', 'switch_controllers', '--deactivate', 'base', '--activate', 'second_base')
        out['controllers after the switch'] = run('ros2', 'control', 'list_controllers')[0]
        diag = []
        from diagnostic_msgs.msg import DiagnosticArray
        n.create_subscription(DiagnosticArray, '/diagnostics', lambda m: diag.append(m), 10)
        e = time.time() + 4
        while time.time() < e:
            rclpy.spin_once(n, timeout_sec=0.05)
        out['diagnostics'] = {s.name + ' | ' + v.key: v.value for m in diag[-3:] for s in m.status for v in s.values if 'eriodicity' in v.key or 'xecution' in v.key}
        n.destroy_node()
    finally:
        log = stop(cm)
        stop(rsp)
    out['log'] = [re.sub(r'\[\d+\.\d+\] ', '', x) for x in log.splitlines() if re.search(r'claimed|real-time|RT |priority|memory|overrun|update rate', x, re.I)][:12]
    return out


def mux():
    m = start('ros2', 'run', 'twist_mux', 'twist_mux', '--ros-args', '--params-file', 'part2_twist_mux.yaml', '-r', 'cmd_vel_out:=cmd_vel')
    n, got, out, last = rclpy.create_node('two_drivers'), [], {}, {}
    nav, joy = n.create_publisher(TwistStamped, 'cmd_vel_nav', 10), n.create_publisher(TwistStamped, 'cmd_vel_joy', 10)
    lock = n.create_publisher(Bool, 'stop_all', QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL))
    n.create_subscription(TwistStamped, 'cmd_vel', lambda x: got.append((time.time(), round(x.twist.linear.x, 2))), 10)

    def phase(name, seconds, with_nav, with_joy, locked=False):
        """Since 27 December 2026 also the order of the speeds ("sequence": ms, speed) and the number of each speed are written down.
        This version was not run yet; the stored results have only the total number and the set of speeds."""
        got.clear()
        lock.publish(Bool(data=locked))
        end = time.time() + seconds
        t0 = time.time()
        while time.time() < end:
            for on, p, v in ((with_nav, nav, 0.3), (with_joy, joy, 0.1)):
                if on:
                    x = TwistStamped()
                    x.header.stamp = n.get_clock().now().to_msg()
                    x.twist.linear.x = v
                    p.publish(x)
                    last[v] = time.time()                       # when this sender spoke for the last time
            e = time.time() + 0.05
            while time.time() < e:
                rclpy.spin_once(n, timeout_sec=0.01)
        out[name] = dict(sequence=[(round(1000 * (t - t0)), v) for t, v in got], number_of_each={str(v): sum(1 for _, u in got if u == v) for v in {u for _, u in got}},
                         first_ms=round(1000 * (got[0][0] - t0)) if got else None, messages=len(got), speeds=sorted({v for _, v in got}),
                         first_with_new_speed_ms=round(1000 * next((t - t0 for t, v in got if v == got[-1][1]), 0)) if got else None)
        print(name, {k: v for k, v in out[name].items() if k != 'sequence'})
        return next((t for t, v in got if v == 0.3), None)               # first order of the navigator (a late one of the joystick does not count)

    try:
        time.sleep(4)
        phase('navigator alone', 2, True, False)
        phase('navigator and joystick', 2, True, True)
        phase('joystick released', 2, True, False)
        back = []                                                        # last order of the joystick -> first order of the navigator
        for i in range(20):
            phase('twenty times: both', 0.6, True, True)
            first = phase('twenty times: released', 0.7, True, False)
            back.append(round(1000 * (first - last[0.1])))
        out['navigator_back_after_last_joystick_ms'] = sorted(back)
        phase('lock pressed', 2, True, True, True)
        phase('lock released', 2, True, False, False)
    finally:
        n.destroy_node()
        stop(m)
    return out


if __name__ == '__main__':
    rclpy.init()
    for f in (control, mux):
        if not sys.argv[1:] or f.__name__ in sys.argv[1:]:
            r = f()
            result = json.load(open(OUT)) if os.path.exists(OUT) else {}
            result[f.__name__] = r
            json.dump(result, open(OUT, 'w'), indent=1)
            print(json.dumps(r, indent=1)[:9000])
