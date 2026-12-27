"""Listens to a replayed bag and tells how many scans came and when the wall in front was closer than 1.5 m and 1.0 m.

    python part1_replay_check.py 20 &  ros2 bag play drive -r 2 --topics /scan
The number is the time in seconds for which it listens. Play only /scan: the old speeds on /cmd_vel would move a robot.
All times are the recorded stamps in seconds since 1970. They depend neither on the speed of the replay nor on the first scan that arrives.
"""
import sys
import time

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan

stamps, first = [], {}


def on_scan(scan):
    stamps.append(scan.header.stamp.sec + scan.header.stamp.nanosec * 1e-9)
    ahead = min(scan.ranges[160:200])
    for limit in (1.5, 1.0):
        if ahead < limit:
            first.setdefault(limit, round(stamps[-1], 2))


def report():
    if not stamps:
        return 'no scan came'
    holes = [f'{a:.2f} to {b:.2f}' for a, b in zip(stamps, stamps[1:]) if b - a > 0.15]     # a scan every 0.1 s is normal
    return (f'{len(stamps)} scans, stamps {stamps[0]:.2f} to {stamps[-1]:.2f}\nholes in between: {", ".join(holes) or "none"}\n'
            f'closer than 1.5 m from {first.get(1.5)}, closer than 1.0 m from {first.get(1.0)}')


def main():
    rclpy.init()
    node = Node('judge')
    node.create_subscription(LaserScan, 'scan', on_scan, qos_profile_sensor_data)
    end = time.time() + float(sys.argv[1])
    while time.time() < end:
        rclpy.spin_once(node, timeout_sec=0.1)
    print(report())


if __name__ == '__main__':
    main()
