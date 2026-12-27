import sys
import time
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_srvs.srv import SetBool

class Asker(Node):
    def __init__(self, wrong):
        super().__init__('asker')
        self.client = self.create_client(SetBool, 'lamp')
        self.n = 0
        self.create_timer(1.0, self.wrong if wrong else self.tick)

    def tick(self):                            # right: ask, and go on
        self.n += 1
        if not self.client.service_is_ready():
            return self.get_logger().warning('lamp is not there')
        future = self.client.call_async(SetBool.Request(data=self.n % 2 == 1))
        future.add_done_callback(self.on_answer)
        self.get_logger().info(f'asked {self.n}')

    def on_answer(self, future):
        self.get_logger().info('answer: ' + future.result().message)

    def wrong(self):                           # wrong: ask, and wait in the callback
        self.n += 1
        self.get_logger().info(f'call {self.n}')
        r = self.client.call(SetBool.Request(data=True), timeout_sec=5.0 if 'timeout' in sys.argv else None)
        self.get_logger().info(f'after call: {r}')

def main():
    try:
        with rclpy.init():
            rclpy.spin(Asker('wrong' in sys.argv))
    except (KeyboardInterrupt, ExternalShutdownException):
        pass

if __name__ == '__main__':
    main()
