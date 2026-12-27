# Read by the run_*.sh files in this folder ("source environment.sh"). It
#   makes ROS 2 ready, if the terminal has not done it yet,
#   lets the programs look for other programs only on this computer (LOCALHOST),
#   makes the folder for the logs, and goes to this folder.
# LOCALHOST is no lock: a program on another computer that has the address of this one in its list can still connect. And the
# variable works for the DDS middlewares, not for Zenoh. The programs send speed commands. So use a computer that is in no
# network with a robot.
if ! command -v ros2 > /dev/null; then
    if [ -f /opt/ros/lyrical/setup.bash ]; then
        source /opt/ros/lyrical/setup.bash
    else
        echo "ROS 2 was not found. Make it ready in this terminal, then start the script again." >&2
        exit 1
    fi
fi
command -v python > /dev/null || python() { python3 "$@"; }          # Ubuntu has only python3
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
unset ROS_STATIC_PEERS ROS_DISCOVERY_SERVER                          # no addresses of other computers from this terminal
export ROS_DOMAIN_ID="${ROS_DOMAIN_ID:-78}"
mkdir -p /tmp/robotics/C1
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1
