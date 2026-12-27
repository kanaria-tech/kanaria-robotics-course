ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"   # the main folder of this package
source "$ROOT/C1/C1_ros2_programs/environment.sh"; rm -rf /tmp/robotics/C1/rv /tmp/robotics/C1/bag; mkdir -p /tmp/robotics/C1/rv
xvfb-run -a -s "-screen 0 1500x900x24" bash -c '
rviz2 -d post.rviz > /tmp/robotics/C1/rviz.log 2>&1 & P4=$!
ros2 bag record -o /tmp/robotics/C1/bag --topics /scan /odom /tf /tf_static /cmd_vel > /tmp/robotics/C1/rec.log 2>&1 & P3=$!
sleep 7
ros2 launch ./post.launch.py > /tmp/robotics/C1/launch.log 2>&1 & P1=$!
sleep 1.5; timeout 24 ffmpeg -y -loglevel error -f x11grab -framerate 5 -video_size 1500x900 -draw_mouse 0 -i $DISPLAY -t 21 /tmp/robotics/C1/rv/%03d.png
kill $P3; pkill -INT -f "ros2 bag record"; sleep 1; kill $P1; pkill -f robot.py; pkill -f safety_stop.py; pkill -f robot_state_publisher; kill $P4; sleep 2'
ros2 bag info /tmp/robotics/C1/bag | head -14
# Only the scans are played. The bag also holds /cmd_vel: played on a robot, these old speeds would move it.
python judge.py 14 & sleep 1.5; ros2 bag play /tmp/robotics/C1/bag -r 2.0 --topics /scan > /tmp/robotics/C1/play.log 2>&1; sleep 3; tail -3 /tmp/robotics/C1/play.log
ros2 daemon stop; pkill -f ros2cli.daemon
