import rclpy,sys
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data as Q
from sensor_msgs.msg import LaserScan
rclpy.init(); n=Node('judge'); T=[]; D={}
def cb(m):
    t=m.header.stamp.sec+m.header.stamp.nanosec*1e-9; T.append(t); a=min(m.ranges[160:200])
    for s in (.4,.6,1.,1.5):
        if a<s and s not in D: D[s]=(round(t-T[0],1),round(a,2))
n.create_subscription(LaserScan,'scan',cb,Q)
import time; t=time.time()
while time.time()-t<float(sys.argv[1]): rclpy.spin_once(n,timeout_sec=.1)
print(len(T),'scans, seconds',round(T[-1]-T[0],1),D)
