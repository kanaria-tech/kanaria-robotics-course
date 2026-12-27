ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"   # the main folder of this package
source "$ROOT/C1/C1_ros2_programs/environment.sh"
xvfb-run -a -n 77 -s "-screen 0 1500x900x24" bash -c '
python robot.py > /tmp/robotics/C1/robot.log 2>&1 & P1=$!
python safety_stop.py > /tmp/robotics/C1/safety.log 2>&1 & P2=$!
ros2 run robot_state_publisher robot_state_publisher post.urdf > /tmp/robotics/C1/rsp.log 2>&1 & P3=$!
rviz2 -d post.rviz > /tmp/robotics/C1/rviz.log 2>&1 & P4=$!
sleep 9
ffmpeg -y -loglevel error -f x11grab -video_size 1500x900 -i $DISPLAY -frames:v 1 /tmp/robotics/C1/rviz.png
kill $P4; sleep 1
(python -m rqt_graph.main 2>/dev/null || rqt_graph) > /tmp/robotics/C1/rqt.log 2>&1 & P5=$!
sleep 9
ffmpeg -y -loglevel error -f x11grab -video_size 1500x900 -i $DISPLAY -frames:v 1 /tmp/robotics/C1/rqt.png
kill $P5
echo "\$ ros2 param get"; ros2 param get /safety_stop stop_at; ros2 param set /safety_stop stop_at 1.0
echo "\$ hz"; timeout 7 ros2 topic hz /scan | tail -2; timeout 7 ros2 topic bw /scan | tail -2
echo echo; ros2 topic echo --once /odom | head -14
echo tf; timeout 4 ros2 run tf2_ros tf2_echo map laser_link | head -9
rm -rf /tmp/robotics/C1/bag; timeout -s INT 10 ros2 bag record -o /tmp/robotics/C1/bag --topics /scan /odom /tf /tf_static /cmd_vel 2>&1 | tail -6
ros2 bag info /tmp/robotics/C1/bag
kill $P1 $P2 $P3; sleep 1; pkill -P $$ ; ros2 daemon stop'
