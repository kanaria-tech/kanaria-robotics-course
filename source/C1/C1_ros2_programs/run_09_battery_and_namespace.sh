ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"   # the main folder of this package
source "$ROOT/C1/C1_ros2_programs/environment.sh"; export ROS_DOMAIN_ID=71
timeout 25 python battery.py & sleep 4; timeout 6 ros2 topic echo --once /voltage; timeout 5 ros2 topic info /voltage
timeout 6 ros2 topic echo --once /robot1/voltage & timeout 9 python battery.py --ros-args -r __ns:=/robot1 -r voltage:=power & sleep 4; ros2 node list; ros2 topic list | grep -v "rosout\|param"
ros2 interface show sensor_msgs/msg/LaserScan | grep -v "^ *#" | cut -c1-60
ros2 interface show std_srvs/srv/SetBool | cut -c1-70; ros2 interface list | wc -l; ros2 pkg list | wc -l; ros2 interface show nav_msgs/msg/Odometry | grep -v "#" | head -5
python --version
ros2 daemon stop; wait
