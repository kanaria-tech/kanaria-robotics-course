# Optional recipe: train SmolVLA further with your own demonstrations

**We have not run this recipe.** It is a short version of four pages of the LeRobot documentation, read on 27 December 2026:
`smolvla`, `il_robots`, `so101` and `rename_map` at https://huggingface.co/docs/lerobot/en/smolvla (the others are in the menu there).
Commands and names change. Compare them with the pages before you start.

## What you need

- A robot arm (the follower) and its light leader arm, for example the open SO-101. A person moves the leader. Its motors are not driven, so it is only
  a handle with angle sensors. Two cameras: one looks from above, one sits at the hand of the robot.
- A support on which the robot arm can lie, and a table that is larger than its reach.
- A Linux computer for the arm. For the training, one graphics card: the documentation gives about 4 hours on an NVIDIA A100 for 20,000 steps.
  There is also a notebook for Google Colab.
- A free account at Hugging Face, because LeRobot loads the model from there.

**Your pictures leave your computer.** LeRobot uploads recordings and trained networks to Hugging Face, unless you switch it off (steps 3 and 4).
Camera pictures can show faces, names and rooms. Ask everybody who could be in the picture, and point the cameras only at the table.

## Before you touch the robot arm

**Arm down on its support, power disconnected, checked.** An emergency stop is not enough. This holds for a screw, a cable, a camera and the calibration, and
also when you only put the lemon back between two trials.

- Nobody is within reach of the robot arm while it is switched on, also not the person at the leader. Nobody leads the robot arm itself by hand with a program of
  their own.
- When a LeRobot program ends, it switches the motors off. An arm that is not on its support then falls.
- Limits in a program protect the lemon, the table and the arm. They protect no person, and a low speed or a small force alone does not, either.

This list is for a small arm on a table. A larger robot, or one near other people, needs a risk assessment (lecture E3).

## Steps

1. **Install** LeRobot from a copy of its source code, with the extra packages for SmolVLA and for the motors of the SO-101:

       pip install -e ".[smolvla]"
       pip install -e ".[feetech]"

   Give the motors their numbers and calibrate both arms, as the page `so101` shows. For the calibration the joints are turned by hand. This is the
   one exception to the rule above: the power is on, and the program of LeRobot has switched the motors off. No other program runs, no face is near the arm, and an
   arm that you let go falls. So hold it, and lay it on its support at the end.

2. **Plan the recordings.** Take one clear task and one fixed sentence, for example "Put the lemon into the blue bowl".
   The documentation recommends about 50 demonstrations. Its example has 5 places of the object and 10 demonstrations for each place.
   With 25 demonstrations the result was bad. From our own exercise: also change what will change later, for example the light and other things on
   the table. Begin with few changes and add more when the robot succeeds. Make the last five recordings at other places than the first 45:
   step 4 keeps the last five back and measures the error on them.

3. **Record**, without an upload. The computer stores the recordings in `~/.cache/huggingface/lerobot/`.

       lerobot-record \
         --robot.type=so101_follower --robot.port=/dev/ttyACM0 --robot.id=my_follower \
         --robot.cameras="{ top: {type: opencv, index_or_path: 0, width: 640, height: 480, fps: 30}, wrist: {type: opencv, index_or_path: 1, width: 640, height: 480, fps: 30}}" \
         --teleop.type=so101_leader --teleop.port=/dev/ttyACM1 --teleop.id=my_leader \
         --dataset.repo_id=me/lemon --dataset.no_stamp=true \
         --dataset.num_episodes=50 --dataset.single_task="Put the lemon into the blue bowl" \
         --dataset.push_to_hub=False

   The left arrow key throws the present recording away and starts it again, the right arrow key ends it. Look at every recording before the training.

   Before you start, lay both arms on their supports, in the same pose: at the start the robot goes to the pose of the leader at once. End every recording with
   the robot arm on its support. In the 60 seconds after each recording the program stores nothing, but the robot still copies the leader. Use this time to carry the
   lemon to its next place **with the leader**. If a person must reach in: arm down, power disconnected, checked. If the program ends because of this, start it again
   with `--resume=true` and with `--dataset.num_episodes` = the number of recordings that are still missing (page `il_robots`).

4. **Train**, without an upload:

       lerobot-train \
         --policy.path=lerobot/smolvla_base \
         --dataset.repo_id=me/lemon \
         --rename_map='{"observation.images.top": "observation.images.camera1", "observation.images.wrist": "observation.images.camera2"}' \
         --dataset.eval_split=0.1 --eval_steps=1000 --save_freq=5000 \
         --batch_size=64 --steps=20000 \
         --output_dir=outputs/train/my_smolvla --job_name=my_smolvla \
         --policy.device=cuda --policy.push_to_hub=false

5. **Try it on the robot, but first read this.** Nobody has planned the movements of a network, and it can give any answer. So the protection must lie outside the network:

   - **Nobody is within reach of the arm**, also not with a hand, a tool or a camera. Nothing in reach can break or hurt. Glasses on.
   - One person outside the reach only watches and can cut the power with a switch. Try the switch before the first run, with the arm on its support, because
     without power the arm falls. Ctrl+C is no such switch. The switch is an additional measure and replaces no distance.
   - Small steps, low speed, low torque. `max_relative_target` below limits how far a joint may be sent from the place where it is now. Without it there is **no**
     limit. The value 5 is our suggestion for a first trial, and we have not tested it. It means 5 degrees for the five joints, and 5 parts of 100 for the gripper,
     whose scale goes from 0 (closed) to 100 (open). With 30 commands per second, 5 degrees each time are still up to 150 degrees per second. So it protects no person.
   - **Start with the arm lying on its support.** After the 30 seconds, and also after Ctrl+C, the arm moves once more by itself: it goes back to the pose of the
     start in 3 seconds, without looking. Then the motors switch off. Nobody reaches in before the power is disconnected.
   - Between two trials: arm down on its support, power disconnected, checked. Then put the lemon back. Everybody goes out of reach, and the power comes back last.
   - First above an empty table, then with something soft, then with the lemon.

   Use the same camera names, the same size of the pictures and the same sentence as in the recordings:

       lerobot-rollout --strategy.type=base \
         --robot.type=so101_follower --robot.port=/dev/ttyACM0 --robot.id=my_follower \
         --robot.max_relative_target=5 \
         --robot.cameras="{ top: {type: opencv, index_or_path: 0, width: 640, height: 480, fps: 30}, wrist: {type: opencv, index_or_path: 1, width: 640, height: 480, fps: 30}}" \
         --rename_map='{"observation.images.top": "observation.images.camera1", "observation.images.wrist": "observation.images.camera2"}' \
         --task="Put the lemon into the blue bowl" --duration=30 \
         --policy.path=outputs/train/my_smolvla/checkpoints/last/pretrained_model

6. **Test it as in the simulation:** standard, moved, light, stranger, camera. Make at least 20 trials for each test, and write down every trial.
   Decide before you begin what counts as a success and how many trials you will make. The rules of step 5 hold for every trial, also for the last one.

## What the options mean

| Option | Meaning |
| --- | --- |
| `--robot.port`, `--teleop.port` | Where the two arms are plugged in. `lerobot-find-port` helps to find the names |
| `--robot.id`, `--teleop.id` | The names of your two arms. The calibration is stored under these names, so never change them |
| `--dataset.repo_id` | Name of the recordings, always with a `/`. The first part is your name at Hugging Face if you want to upload them |
| `--dataset.no_stamp` | Without `true`, the date and the time are added to the name |
| `--dataset.push_to_hub=False` | No upload of the recordings. Without this line they are uploaded |
| `--robot.cameras` | Your names for the cameras (`top`, `wrist`), their numbers on the computer, and the size of the pictures |
| `--rename_map` | `smolvla_base` expects the camera names `camera1`, `camera2`, `camera3`. This option translates your names. Without it the training stops with an error |
| `--dataset.eval_split=0.1` | One tenth of the recordings is kept back and not used for the training: the last ones (of 50, the last five). Without this line nothing is kept back |
| `--eval_steps=1000` | Every 1,000 steps the program measures the error on the recordings that were kept back. Without this line it never does |
| `--save_freq=5000` | The network is saved every 5,000 steps, so you can compare four versions. Without this line it is saved every 20,000 steps |
| `--batch_size` | Examples for one step of the training. Not enough memory? Take a smaller number |
| `--steps` | Steps of the training. With a smaller `batch_size` you may need more |
| `--output_dir` | Folder for the trained network |
| `--policy.push_to_hub=false` | No upload of the network. If you want the upload, write `--policy.repo_id=NAME/my_smolvla` instead |
| `--robot.max_relative_target` | How far a joint may be sent from its present place: degrees for the joints, parts of 100 for the gripper. If you leave it out, there is no limit |
| `--duration` | After so many seconds the arm goes back to its start pose, and the motors switch off. Without this line it goes on until you press Ctrl+C |
