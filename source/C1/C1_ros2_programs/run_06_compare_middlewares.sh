ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"   # the main folder of this package
source "$ROOT/C1/C1_ros2_programs/environment.sh"
# Age of a message at arrival, five sizes, three middlewares, on one computer.
set -m
ls "${CONDA_PREFIX:-/opt/ros/lyrical}/lib" | grep -o "librmw_[a-z_]*cpp" | sort -u | tr '\n' ' '
python -c "import rclpy; rclpy.init(); print(rclpy.get_rmw_implementation_identifier())"
for r in rmw_fastrtps_cpp rmw_cyclonedds_cpp rmw_zenoh_cpp; do
    export RMW_IMPLEMENTATION=$r
    if [ $r = rmw_zenoh_cpp ]; then                          # Zenoh needs a router, here for this computer only
        ZENOH_CONFIG_OVERRIDE='listen/endpoints=["tcp/127.0.0.1:7447"]' ros2 run rmw_zenoh_cpp rmw_zenohd > /tmp/robotics/C1/z.log 2>&1 & Z=$!
        trap 'kill -INT -- -$Z 2> /dev/null' EXIT
        sleep 7
    fi
    python lat.py sub 16 & S=$!
    sleep .5; python lat.py pub; wait $S
done
