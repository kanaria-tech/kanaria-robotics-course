from math import isnan

import rclpy
from geometry_msgs.msg import Twist
from rclpy.duration import Duration
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan

class SafetyStop(Node):
    def __init__(self):
        super().__init__('safety_stop')
        self.declare_parameter('stop_at', 0.6)
        self.pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)
        self.last = self.get_clock().now()
        self.create_timer(0.1, self.on_check)

    def on_scan(self, scan):
        self.last = self.get_clock().now()
        good = [r for r in scan.ranges[160:200]
                if not isnan(r)]     # nan: failed. -inf (too near) stays: stop
        limit = self.get_parameter('stop_at').value
        cmd = Twist()
        if len(good) > 30 and min(good) > limit:
            cmd.linear.x = 0.3
        self.pub.publish(cmd)

    def on_check(self):
        age = self.get_clock().now() - self.last
        if age > Duration(seconds=0.3):
            self.pub.publish(Twist())          # silence: stop
            self.get_logger().warning('no scan', throttle_duration_sec=1.0)

def main():
    try:
        with rclpy.init():
            rclpy.spin(SafetyStop())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass

if __name__ == '__main__':
    main()
