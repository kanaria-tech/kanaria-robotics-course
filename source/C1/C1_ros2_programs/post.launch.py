from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node

urdf = open('post.urdf').read()

def generate_launch_description():
    return LaunchDescription([
        ExecuteProcess(cmd=['python3', 'robot.py']),
        ExecuteProcess(cmd=['python3', 'safety_stop.py',
            '--ros-args', '-p', 'stop_at:=0.8']),
        Node(package='robot_state_publisher',
             executable='robot_state_publisher',
             parameters=[{'robot_description': urdf}]),
    ])
