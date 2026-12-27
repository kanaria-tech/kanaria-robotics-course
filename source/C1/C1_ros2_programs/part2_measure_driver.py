"""Builds the example driver part2_two_wheels, loads it into ros2_control and lets its board stop answering after 6 s.
    python part2_measure_driver.py       adds "driver" to ../C1_part2_measurements.json   (C1, part 2, C1.G10)"""
import json
import os
import re
import subprocess
import tempfile
import time

import rclpy
from geometry_msgs.msg import TwistStamped
from sensor_msgs.msg import JointState

from part2_measure import HERE, OUT, start, stop
from part2_measure_control import run

os.chdir(HERE)
work = tempfile.mkdtemp()
b = subprocess.run(['colcon', '--log-base', work + '/log', 'build', '--paths', 'part2_two_wheels', '--build-base', work + '/build', '--install-base', work + '/install'], capture_output=True, text=True)
print((b.stdout + b.stderr)[-1500:])
prefix = work + '/install/two_wheels'
env = dict(AMENT_PREFIX_PATH=prefix + ':' + os.environ['AMENT_PREFIX_PATH'], DYLD_LIBRARY_PATH=prefix + '/lib')
out = {}
for fail_at in (0, 6):
    urdf = open('ctl.urdf').read().replace('mock_components/GenericSystem', 'two_wheels/TwoWheels').replace('<param name="calculate_dynamics">true</param>', f'<param name="fail_at">{fail_at}</param>')
    rsp = start('ros2', 'run', 'robot_state_publisher', 'robot_state_publisher', '--ros-args', '-p', 'robot_description:=' + urdf)
    cm = start('ros2', 'run', 'controller_manager', 'ros2_control_node', '--ros-args', '--params-file', 'controllers.yaml', **env)
    rclpy.init()
    n, J = rclpy.create_node('driver'), []
    p = n.create_publisher(TwistStamped, '/base/cmd_vel', 10)
    n.create_subscription(JointState, '/joint_states', lambda m: J.append((time.time(), dict(zip(m.name, m.velocity)))), 10)
    try:
        time.sleep(4)
        for c in ('joint_state_broadcaster', 'base'):
            run('ros2', 'run', 'controller_manager', 'spawner', c, '--param-file', 'controllers.yaml')
        end = time.time() + 8
        while time.time() < end:
            m = TwistStamped()
            m.header.stamp = n.get_clock().now().to_msg()
            m.twist.linear.x, m.twist.angular.z = 0.2, 0.5
            p.publish(m)
            e = time.time() + 0.05
            while time.time() < e:
                rclpy.spin_once(n, timeout_sec=0.005)
        r = dict(controllers=run('ros2', 'control', 'list_controllers')[0], hardware=run('ros2', 'control', 'list_hardware_components')[0], last=J[-1][1] if J else None, joint_states=len(J))
    finally:
        n.destroy_node()
        rclpy.shutdown()
        log = stop(cm)
        stop(rsp)
    r['log'] = [re.sub(r'\[\d+\.\d+\] ', '', x) for x in log.splitlines() if re.search(r'error|deactivat|fail|wheels', x, re.I)][-14:]
    out[f'fail_at {fail_at}'] = r
    print(json.dumps(r, indent=1))
result = json.load(open(OUT))
result['driver'] = out
json.dump(result, open(OUT, 'w'), indent=1)
