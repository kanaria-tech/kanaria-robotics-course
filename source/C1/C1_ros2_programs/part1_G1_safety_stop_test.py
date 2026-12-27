"""Tests the safety stop of C1.G1 with nan, inf, -inf and silence. Start part1_G1_safety_stop.py first, then this file.

2 to 4 s: six beams nan and 24 beams inf (34 good beams: drive). 4 to 6 s: every beam nan (stop).
8 to 10 s: three beams -inf, a foot directly in front of the laser (stop). From 12 s: no scan (stop).
Result with ROS 2 Lyrical, December 2026: 0.3 m/s from the start, 0 from 4.0 s, 0.3 from 6.0 s, 0 from 8.0 s, 0.3 from 10.0 s, 0 from 12.2 s.
"""
import math
import time

import rclpy
from geometry_msgs.msg import Twist
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan

rclpy.init()
node = rclpy.create_node('laser')
pub = node.create_publisher(LaserScan, 'scan', qos_profile_sensor_data)
start, log = time.time(), []
node.create_subscription(Twist, 'cmd_vel', lambda m: log.append((round(time.time() - start, 1), m.linear.x)), 10)


def send():
    t = time.time() - start
    if t > 12:
        return
    r = [2.0] * 360
    if 2 < t < 4:
        r[160:190] = [math.nan] * 6 + [math.inf] * 24
    if 4 < t < 6:
        r = [math.nan] * 360
    if 8 < t < 10:
        r[178:181] = [-math.inf] * 3   # nearer than the laser can measure (REP 117)
    m = LaserScan(ranges=r, range_min=0.12, range_max=8.0)
    m.header.stamp = node.get_clock().now().to_msg()
    pub.publish(m)


node.create_timer(0.1, send)
while time.time() - start < 14:
    rclpy.spin_once(node, timeout_sec=0.05)
last = None
for t, v in log:
    if v != last:
        print(f'{t} s: {v} m/s')
        last = v
rclpy.shutdown()
