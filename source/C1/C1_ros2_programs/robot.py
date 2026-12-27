"""A simulated robot for real ROS 2: a corridor with a box, a laser at 10 Hz, wheels and odometry.

Two nodes in one process: base_driver (/cmd_vel in, /odom and the transform odom -> base_link out) and laser_driver (/scan out).
The place of the laser on the robot, base_link -> laser_link, stands only in post.urdf. robot_state_publisher publishes it,
and laser_driver reads it there too: a simulated laser must know where it sits. A real laser driver does not need this.
"""
import math
import os
import xml.etree.ElementTree as ET

import rclpy
from geometry_msgs.msg import TransformStamped, Twist
from nav_msgs.msg import Odometry
from rclpy.executors import ExternalShutdownException, SingleThreadedExecutor
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan
from tf2_ros import StaticTransformBroadcaster, TransformBroadcaster

WALLS = [((-1, 1.2), (7, 1.2)), ((-1, -1.2), (3, -1.2)), ((4.4, -1.2), (7, -1.2)), ((7, -1.2), (7, 1.2)),
         ((-1, -1.2), (-1, 1.2)), ((3, -1.2), (3, -3)), ((4.4, -1.2), (4.4, -3)), ((3, -3), (4.4, -3)),
         ((5.6, -0.35), (5.6, 0.35)), ((5.6, 0.35), (6.1, 0.35)), ((5.6, -0.35), (6.1, -0.35))]
URDF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "post.urdf")


def laser_place():
    """x and y of laser_link in base_link, from post.urdf. Only the place: a turned laser is not calculated here."""
    origin = ET.parse(URDF).find("joint[@name='laser_joint']/origin")
    x, y, _ = (float(number) for number in origin.get("xyz").split())
    return x, y


def ray(x, y, angle):
    """Distance from (x, y) to the first wall in this direction."""
    c, s, best = math.cos(angle), math.sin(angle), math.inf
    for (x1, y1), (x2, y2) in WALLS:
        dx, dy = x2 - x1, y2 - y1
        det = c * dy - s * dx
        if abs(det) > 1e-9:
            t = ((x1 - x) * dy - (y1 - y) * dx) / det
            u = ((x1 - x) * s - (y1 - y) * c) / det
            if t > 0 and 0 <= u <= 1:
                best = min(best, t)
    return best


def transform(stamp, parent, child, x=0.0, y=0.0, z=0.0, yaw=0.0):
    t = TransformStamped()
    t.header.stamp, t.header.frame_id, t.child_frame_id = stamp, parent, child
    t.transform.translation.x, t.transform.translation.y, t.transform.translation.z = x, y, z
    t.transform.rotation.z, t.transform.rotation.w = math.sin(yaw / 2), math.cos(yaw / 2)
    return t


class BaseDriver(Node):
    def __init__(self):
        super().__init__("base_driver")
        self.x = self.y = self.yaw = self.v = self.w = 0.0
        self.last = self.get_clock().now()                         # the pose x, y, yaw belongs to this moment
        self.create_subscription(Twist, "cmd_vel", self.on_command, 10)
        self.odom = self.create_publisher(Odometry, "odom", 10)
        self.tf = TransformBroadcaster(self)
        self.create_timer(0.02, self.move)

    def on_command(self, command):
        self.v, self.w = command.linear.x, command.angular.z

    def move(self):
        now = self.get_clock().now()
        dt, self.last = (now - self.last).nanoseconds * 1e-9, now
        self.x += self.v * math.cos(self.yaw) * dt
        self.y += self.v * math.sin(self.yaw) * dt
        self.yaw += self.w * dt
        t = transform(now.to_msg(), "odom", "base_link", self.x, self.y, yaw=self.yaw)
        self.tf.sendTransform(t)
        odom = Odometry()
        odom.header, odom.child_frame_id = t.header, "base_link"
        odom.pose.pose.position.x, odom.pose.pose.position.y = self.x, self.y
        odom.pose.pose.orientation = t.transform.rotation
        odom.twist.twist.linear.x, odom.twist.twist.angular.z = self.v, self.w
        self.odom.publish(odom)


class LaserDriver(Node):
    def __init__(self, base):
        super().__init__("laser_driver")
        self.base, self.place = base, laser_place()
        self.scans = self.create_publisher(LaserScan, "scan", qos_profile_sensor_data)
        self.static = StaticTransformBroadcaster(self)
        now = self.get_clock().now().to_msg()
        self.static.sendTransform(transform(now, "map", "odom"))     # no localisation: the drive starts at the origin of the map
        self.create_timer(0.1, self.measure)

    def measure(self):
        b, scan = self.base, LaserScan()
        scan.header.stamp, scan.header.frame_id = b.last.to_msg(), "laser_link"     # the moment of the pose that is used below
        scan.angle_min, scan.angle_increment = -math.pi, math.radians(1)
        scan.angle_max = scan.angle_min + 359 * scan.angle_increment              # the last of 360 beams: 179 degrees
        scan.scan_time, scan.range_min, scan.range_max = 0.1, 0.12, 8.0
        (lx, ly), c, s = self.place, math.cos(b.yaw), math.sin(b.yaw)
        x, y = b.x + lx * c - ly * s, b.y + lx * s + ly * c                       # where the laser is in the room
        scan.ranges = [ray(x, y, b.yaw + scan.angle_min + i * scan.angle_increment) for i in range(360)]
        scan.ranges = [r if r >= scan.range_min else -math.inf for r in scan.ranges]          # -inf means: too near to measure
        self.scans.publish(scan)


rclpy.init()
base = BaseDriver()
worker = SingleThreadedExecutor()
worker.add_node(base)
worker.add_node(LaserDriver(base))
try:
    worker.spin()
except (KeyboardInterrupt, ExternalShutdownException):
    pass
