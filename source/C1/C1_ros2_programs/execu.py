"""10 Hz timer (safety) and a 0.35 s callback (vision, 1 Hz) in one executor or in two callback groups"""
import rclpy,time,sys
from rclpy.node import Node
from rclpy.callback_groups import MutuallyExclusiveCallbackGroup as G
from rclpy.executors import SingleThreadedExecutor as S, MultiThreadedExecutor as M
rclpy.init()
for name,Ex,two in (('one group, single thread',S,False),('two groups, two threads',lambda:M(num_threads=2),True)):
    n=Node('robot'); T=[]; a=G(); b=G() if two else a
    n.create_timer(.1,lambda:T.append(time.perf_counter()),callback_group=a); n.create_timer(1.,lambda:time.sleep(.35),callback_group=b); e=Ex(); e.add_node(n); t=time.time()
    while time.time()-t<6.2: e.spin_once(timeout_sec=.2)
    d=[y-x for x,y in zip(T,T[1:])]; print(name,'calls',len(T),'longest gap ms',round(max(d)*1000),'median',round(sorted(d)[len(d)//2]*1000)); print([round((x-T[0])*1000) for x in T[:32]]); n.destroy_node()
