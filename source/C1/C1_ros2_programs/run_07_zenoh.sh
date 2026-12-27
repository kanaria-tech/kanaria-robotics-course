ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"   # the main folder of this package
source "$ROOT/C1/C1_ros2_programs/environment.sh"
# The router of Zenoh and two programs, on one computer. The router listens only to this computer (127.0.0.1).
export RMW_IMPLEMENTATION=rmw_zenoh_cpp
set -m
ZENOH_CONFIG_OVERRIDE='listen/endpoints=["tcp/127.0.0.1:7447"]' ros2 run rmw_zenoh_cpp rmw_zenohd > /tmp/robotics/C1/z.log 2>&1 & Z=$!
trap 'kill -INT -- -$Z 2> /dev/null' EXIT
sleep 8; tail -3 /tmp/robotics/C1/z.log | cut -c1-300
python lat.py sub 14 2> /dev/null & S=$!
sleep .5; python lat.py pub 2> /dev/null; wait $S
