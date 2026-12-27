import rclpy,time
from rclpy.node import Node
from rclpy.qos import QoSProfile,DurabilityPolicy as D
from std_msgs.msg import String
rclpy.init()
for dur in (D.VOLATILE,D.TRANSIENT_LOCAL):
    q=QoSProfile(depth=1,durability=dur); p=Node('map_server'); pub=p.create_publisher(String,'map_'+dur.name.lower(),q); pub.publish(String(data='the map')); time.sleep(1); s=Node('navigator'); got=[]; s.create_subscription(String,'map_'+dur.name.lower(),lambda m:got.append(m.data),q); t=time.time()
    while time.time()-t<2.5: rclpy.spin_once(s,timeout_sec=.1); rclpy.spin_once(p,timeout_sec=.0)
    print(dur.name,'subscriber that comes 1 s later got',got)
