"""ping between two processes: age of a message at arrival, by size"""
import rclpy,sys,time,json,os
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data as Q
from sensor_msgs.msg import Image
import array
rclpy.init(); role=sys.argv[1]
S=[1000,10000,100000,921600,2764800]
if role=='pub':
    n=Node('cam'); P={s:n.create_publisher(Image,f'img{s}',Q) for s in S}; time.sleep(3)
    for s in S:
        m=Image(); m.data=array.array('B',bytes(s))
        for i in range(60): m.header.stamp=n.get_clock().now().to_msg(); P[s].publish(m); time.sleep(.033)
    time.sleep(1)
else:
    n=Node('view'); R={s:[] for s in S}
    def cb(s):
        def f(m): a=n.get_clock().now().nanoseconds-(m.header.stamp.sec*10**9+m.header.stamp.nanosec); R[s].append(a*1e-6)
        return f
    for s in S: n.create_subscription(Image,f'img{s}',cb(s),Q)
    t=time.time()
    while time.time()-t<float(sys.argv[2]): rclpy.spin_once(n,timeout_sec=.1)
    print(os.environ.get('RMW_IMPLEMENTATION','default'),{s:(len(v),round(sorted(v)[len(v)//2],2)) for s,v in R.items() if v})
