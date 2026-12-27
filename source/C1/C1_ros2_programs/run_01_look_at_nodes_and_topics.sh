ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"   # the main folder of this package
source "$ROOT/C1/C1_ros2_programs/environment.sh"
python robot.py > /tmp/robotics/C1/robot.log 2>&1 & A=$!
python safety_stop.py > /tmp/robotics/C1/safety.log 2>&1 & B=$!
sleep 6
for c in "node list" "topic list -t" "topic info /scan -v" "node info /safety_stop" "param list" ; do echo "\$ ros2 $c"; timeout 15 ros2 $c 2>&1; done
timeout 8 ros2 topic hz /scan 2>&1 | tail -4; timeout 6 ros2 topic echo --once /cmd_vel
cat /tmp/robotics/C1/safety.log; kill $A $B; ros2 daemon stop
