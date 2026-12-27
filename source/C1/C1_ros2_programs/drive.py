import os; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # the main folder of this package
import rclpy,time,json
from rclpy.node import Node
from geometry_msgs.msg import TwistStamped
from sensor_msgs.msg import JointState
from nav_msgs.msg import Odometry
rclpy.init(); n=Node('driver'); p=n.create_publisher(TwistStamped,'/base/cmd_vel',10); J=[];O=[]; t0=time.time()
n.create_subscription(JointState,'/joint_states',lambda m:J.append((time.time()-t0,dict(zip(m.name,m.velocity)))),10); n.create_subscription(Odometry,'/base/odom',lambda m:O.append((time.time()-t0,m.pose.pose.position.x,m.pose.pose.position.y)),10)
def go():
    t=time.time()-t0
    if .5<t<3.5: m=TwistStamped(); m.header.stamp=n.get_clock().now().to_msg(); m.twist.linear.x=.2; m.twist.angular.z=.5 if t>2 else 0.; p.publish(m)
n.create_timer(.05,go)
while time.time()-t0<5: rclpy.spin_once(n,timeout_sec=.02)
json.dump(dict(O=O),open(ROOT + '/C1/C1_shared_ros2_control_log.json','w')); print(len(O),O[-1] if O else None)
for q in (.4,1,2,3,3.4,4): print(q,min(O,key=lambda a:abs(a[0]-q)))
