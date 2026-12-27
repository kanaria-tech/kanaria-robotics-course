ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"   # the main folder of this package
source "$ROOT/C1/C1_ros2_programs/environment.sh"; export ROS_DOMAIN_ID=71
timeout 14 python lamp.py & sleep 3; timeout 9 ros2 service call /lamp std_srvs/srv/SetBool "{data: true}"; ros2 service list | grep lamp$; wait
