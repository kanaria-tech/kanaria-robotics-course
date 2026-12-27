import os

from launch import LaunchDescription
from launch_ros.actions import Node
def generate_launch_description():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))      # ctl.urdf and controllers.yaml are beside this file
    u=open('ctl.urdf').read()
    return LaunchDescription([Node(package='robot_state_publisher',executable='robot_state_publisher',parameters=[{'robot_description':u}]),Node(package='controller_manager',executable='ros2_control_node',parameters=['controllers.yaml'])])
