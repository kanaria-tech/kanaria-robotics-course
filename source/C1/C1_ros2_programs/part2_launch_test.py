"""A test that starts the real node and talks to it. Lecture C1, part 2, C1.G17.

launch_test part2_launch_test.py

Use a domain ID of your own and ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST: the test sends orders on /cmd_vel.
"""
import os
import sys
import time
import unittest

import launch
import launch_testing.actions
import rclpy
from geometry_msgs.msg import Twist
from launch.actions import ExecuteProcess
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan

HERE = os.path.dirname(os.path.abspath(__file__))


def generate_test_description():
    return launch.LaunchDescription([
        ExecuteProcess(cmd=[sys.executable, HERE + '/part1_G1_safety_stop.py']),
        launch_testing.actions.ReadyToTest()])


class TestSafetyStop(unittest.TestCase):
    def setUp(self):
        rclpy.init()
        self.node = rclpy.create_node('tester')
        self.orders = []                                         # (time, speed) of every order of the node
        self.node.create_subscription(Twist, 'cmd_vel', lambda m: self.orders.append((time.time(), m.linear.x)), 10)
        self.scans = self.node.create_publisher(LaserScan, 'scan', qos_profile_sensor_data)
        end = time.time() + 10
        while not self.connected() and time.time() < end:        # wait for the node instead of sleeping
            rclpy.spin_once(self.node, timeout_sec=0.1)
        self.assertTrue(self.connected(), 'the node did not appear within 10 s')

    def connected(self):
        return self.scans.get_subscription_count() > 0 and self.node.count_publishers('cmd_vel') > 0

    def tearDown(self):
        self.node.destroy_node()
        rclpy.shutdown()

    def listen(self, seconds):
        end = time.time() + seconds
        while time.time() < end:
            rclpy.spin_once(self.node, timeout_sec=0.01)

    def show(self, distance, scans=10, broken=0):
        """sends scans, ten per second; returns the orders that came back: (seconds after the first scan, speed)"""
        ranges = [float('nan')] * broken + [distance] * (360 - broken)
        self.orders.clear()
        start = time.time()
        for _ in range(scans):
            self.last_scan = time.time()
            self.scans.publish(LaserScan(ranges=ranges, range_min=0.12, range_max=8.0))
            self.listen(0.1)
        return [(t - start, v) for t, v in self.orders]

    def drive(self):
        """every test begins with a robot that drives; otherwise a zero would prove nothing"""
        self.show(3.0)
        self.assertEqual([v for _, v in self.orders[-3:]], [0.3] * 3)

    def test_free_way(self):
        self.drive()
        self.assertEqual({v for _, v in self.show(3.0)}, {0.3})  # and not one zero among them

    def test_box_behind_a_broken_beam(self):
        self.drive()
        orders = self.show(0.5, broken=161)
        self.assertLess(orders[0][0], 0.1)                       # the answer to the first scan, long before "silence"
        self.assertEqual({v for _, v in orders}, {0.0})

    def test_silence(self):
        self.drive()
        self.orders.clear()
        self.listen(1.0)
        zeros = [t - self.last_scan for t, v in self.orders if v == 0.0]
        self.assertTrue(0.3 < zeros[0] < 0.5, f'stopped {zeros[0]:.2f} s after the last scan')
