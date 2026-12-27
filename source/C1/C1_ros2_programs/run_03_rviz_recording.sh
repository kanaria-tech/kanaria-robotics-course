ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"   # the main folder of this package
source "$ROOT/C1/C1_ros2_programs/environment.sh"
rm -rf /tmp/robotics/C1/rv; mkdir -p /tmp/robotics/C1/rv
xvfb-run -a -s "-screen 0 1500x900x24" bash -c '
rviz2 -d post.rviz > /tmp/robotics/C1/rviz.log 2>&1 & P4=$!
sleep 6
ros2 launch ./post.launch.py > /tmp/robotics/C1/launch.log 2>&1 & P1=$!
timeout 22 ffmpeg -y -loglevel error -f x11grab -framerate 5 -video_size 1500x900 -i $DISPLAY -t 21 /tmp/robotics/C1/rv/%03d.png
ros2 node list; ros2 run tf2_ros tf2_echo map camera_link 2>/dev/null & sleep 3; kill %3 2>/dev/null
python late.py
timeout 12 ros2 run tf2_tools view_frames -o /tmp/robotics/C1/frames | tail -3
kill -INT $P1; sleep 1; kill $P4'
pkill -f robot.py; pkill -f safety_stop.py; head -20 /tmp/robotics/C1/launch.log; ls /tmp/robotics/C1/rv | wc -l; ls /tmp/robotics/C1/frames*
python execu.py; python late_join.py
