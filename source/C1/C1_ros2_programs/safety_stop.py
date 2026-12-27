import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist
from rclpy.qos import qos_profile_sensor_data

class SafetyStop(Node):
    def __init__(self):
        super().__init__('safety_stop')
        self.declare_parameter('stop_at', 0.6)
        self.pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(LaserScan, 'scan', self.on_scan,
                                 qos_profile_sensor_data)

    def on_scan(self, scan):
        ahead = min(scan.ranges[160:200])
        cmd = Twist()
        if ahead > self.get_parameter('stop_at').value:
            cmd.linear.x = 0.3
        self.pub.publish(cmd)

rclpy.init()
rclpy.spin(SafetyStop())
