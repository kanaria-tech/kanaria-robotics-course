import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class Battery(Node):
    def __init__(self):
        super().__init__('battery')
        self.pub = self.create_publisher(Float32, 'voltage', 10)
        self.create_timer(1.0, self.tick)
        self.volts = 12.6

    def tick(self):
        self.volts -= 0.01
        self.pub.publish(Float32(data=self.volts))

rclpy.init()
rclpy.spin(Battery())
