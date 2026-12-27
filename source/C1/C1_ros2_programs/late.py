import rclpy,time,math
from rclpy.node import Node
from rclpy.time import Time
from rclpy.duration import Duration
from tf2_ros import Buffer,TransformListener
rclpy.init(); n=Node('mapper'); b=Buffer(); l=TransformListener(b,n)
t=time.time()
while time.time()-t<2: rclpy.spin_once(n,timeout_sec=.05)
now=n.get_clock().now()
for name,when in (('latest',Time()),('0.5 s ago',now-Duration(seconds=.5)),('in 0.1 s',now+Duration(seconds=.1)),('30 s ago',now-Duration(seconds=30))):
    try: x=b.lookup_transform('odom','laser_link',when); print(name,'->',round(x.transform.translation.x,3))
    except Exception as e: print(name,'->',type(e).__name__,':',e)
try: b.lookup_transform('map','camera_optical',Time())
except Exception as e: print(type(e).__name__,e)
