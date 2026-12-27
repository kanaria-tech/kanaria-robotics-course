ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"   # the main folder of this package
source "$ROOT/C1/C1_ros2_programs/environment.sh"
# The loop of the motors with pretended wheels (mock_components): nothing moves.
set -m                                                       # every program in the background gets a group of its own
ros2 launch ./ctl.launch.py > /tmp/robotics/C1/ctl.log 2>&1 & P=$!
trap 'kill -INT -- -$P 2> /dev/null' EXIT                    # as Ctrl-C: ends the launch file and all that it started
sleep 5
for c in joint_state_broadcaster base; do ros2 run controller_manager spawner $c --param-file controllers.yaml 2>&1 | tail -2; done
echo '$ ros2 control list_controllers'; ros2 control list_controllers
echo '$ ros2 control list_hardware_interfaces'; ros2 control list_hardware_interfaces
echo '$ a second controller for the same wheels'; ros2 run controller_manager spawner second_base --param-file controllers.yaml 2>&1 | tail -4
python drive.py
grep -a -i "error\|warn\|claim\|resource" /tmp/robotics/C1/ctl.log | head
