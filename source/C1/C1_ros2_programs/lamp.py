import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool

class Lamp(Node):
    def __init__(self):
        super().__init__('lamp')
        self.create_service(SetBool, 'lamp', self.switch)

    def switch(self, request, response):
        response.success = True
        response.message = 'lamp is ' + ('on' if request.data else 'off')
        return response

rclpy.init()
rclpy.spin(Lamp())
