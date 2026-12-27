import rclpy
from rclpy.executors import ExternalShutdownException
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

def main():
    try:
        with rclpy.init():                     # start, and shut down at the end
            rclpy.spin(Battery())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass                                   # Ctrl-C is a normal end

if __name__ == '__main__':
    main()
