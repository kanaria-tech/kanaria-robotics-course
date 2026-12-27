ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"   # the main folder of this package
source "$ROOT/C1/C1_ros2_programs/environment.sh"
# As run_04, with more of the log. Pretended wheels: nothing moves.
set -m
ros2 launch ./ctl.launch.py > /tmp/robotics/C1/ctl.log 2>&1 & P=$!
trap 'kill -INT -- -$P 2> /dev/null' EXIT
sleep 5
for c in joint_state_broadcaster base; do ros2 run controller_manager spawner $c --param-file controllers.yaml 2>&1 | tail -5; done
ros2 control list_controllers
ros2 control list_hardware_interfaces
ros2 run controller_manager spawner second_base --param-file controllers.yaml 2>&1 | tail -3
python drive.py
grep -a -i "error\|conflict\|claim\|not avail" /tmp/robotics/C1/ctl.log | tail -12
