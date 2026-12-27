#!/bin/bash
# Downloads the robot models, the detector and the tracker that some figure scripts use. They are the work of other people and have their own licences,
# so they are not part of this package. The versions are the ones that were used for the course.
set -e
cd "$(dirname "${BASH_SOURCE[0]}")/.."
mkdir -p models C3/net D4/models

# Robot models for MuJoCo (one licence file in the folder of each robot)
if [ ! -d models/mujoco_menagerie ]; then
  git clone --filter=blob:none https://github.com/google-deepmind/mujoco_menagerie models/mujoco_menagerie
  git -C models/mujoco_menagerie checkout -q 0b8773ab17a2472e819ac366cd9f73d4df352435
fi

# TurtleBot3 (Apache License 2.0)
if [ ! -d models/turtlebot3 ]; then
  git clone --filter=blob:none https://github.com/ROBOTIS-GIT/turtlebot3 models/turtlebot3
  git -C models/turtlebot3 checkout -q 328f6c97d369e60ee237a49ee5362946e169954b
fi

# Object detector YOLOX (Apache License 2.0)
for m in nano tiny s; do
  [ -f C3/net/yolox_$m.onnx ] || curl -fL -o C3/net/yolox_$m.onnx https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_$m.onnx
  [ -f D4/models/yolox_$m.onnx ] || cp C3/net/yolox_$m.onnx D4/models/
done
# Tracker VitTrack from the OpenCV Zoo (Apache License 2.0), lecture C3_2
F=C3/net/object_tracking_vittrack_2023sep.onnx
[ -f $F ] || curl -fL -o $F https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/object_tracking_vittrack/object_tracking_vittrack_2023sep.onnx
SUM=2990f0b7cd44d92afa48cd97db6de7be113fc1d9594fddb74e2725c10478e91d
[ "$(python3 -c "import hashlib,sys; print(hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest())" $F)" = $SUM ] || echo "$F is not the version that was used for the course."
echo "Done."
