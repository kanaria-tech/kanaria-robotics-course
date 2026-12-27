import rclpy
from rclpy.duration import Duration
from rclpy.event_handler import SubscriptionEventCallbacks
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy
from sensor_msgs.msg import LaserScan

class Watch(Node):
    def __init__(self):
        super().__init__('watch')
        log = self.get_logger()
        events = SubscriptionEventCallbacks(
            deadline=lambda e: log.warning(f'late: {e.total_count} times'),
            incompatible_qos=lambda e: log.error('settings do not match'))
        q = QoSProfile(depth=5, reliability=ReliabilityPolicy.BEST_EFFORT, deadline=Duration(seconds=0.3))
        self.create_subscription(LaserScan, 'scan', lambda m: None, q, event_callbacks=events)

def main():
    try:
        with rclpy.init():
            rclpy.spin(Watch())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass

if __name__ == '__main__':
    main()
