"""Recording of the exercise A1_first_loop to an animation (slide 6).

    python3 A1/A1_webots_recording_to_gif.py rec     runs a hidden copy of the exercise with one more camera in the room; pictures go to recordings/A1_first_loop
    python3 A1/A1_webots_recording_to_gif.py         makes the animation from them

Works on macOS, Linux and Windows with tools/run_exercise.py."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A1', ROOT + '/tools']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
import glob, re
from webots_viewpoint import vp

FRAMES, EVERY = 115, 6  # one picture every 6 steps (0.38 s); shown at 12.5 pictures per second this is about 5 times faster than real
OUT = ROOT + '/recordings/A1_first_loop'

CAMERAMAN = f'''from controller import Robot
robot = Robot()
camera = robot.getDevice("camera")
camera.enable(64)
for step in range({FRAMES * EVERY + 2}):
    if robot.step(64) == -1:
        break
    if step and step % {EVERY} == 0:
        camera.saveImage(r"{OUT}/%04d.png" % (step // {EVERY}), 100)
print("Pictures done", flush=True)
'''

if 'rec' in sys.argv[1:]:  # only on request, because it needs Webots
    from run_exercise import Run

    os.makedirs(OUT, exist_ok=True)
    view = vp(np.array([-2.0, -3.7, 2.9]), (0.75, -0.15, 0), 0.95)
    fov, turn, place = re.match(r'fieldOfView (\S+);orientation ([^;]+);position (.+)', view).groups()

    def with_camera(folder):
        os.makedirs(folder / 'controllers/cameraman')
        (folder / 'controllers/cameraman/cameraman.py').write_text(CAMERAMAN, encoding='utf-8')
        world = folder / 'worlds/first_loop.wbt'
        world.write_text(world.read_text(encoding='utf-8') + f'''
Robot {{
  translation {place}
  rotation {turn}
  name "cameraman"
  controller "cameraman"
  children [ Camera {{ fieldOfView {fov} width 1320 height 825 antiAliasing TRUE }} ]
}}
''', encoding='utf-8')

    with Run('A1_first_loop', prepare=with_camera) as run:
        assert run.wait('Pictures done', 300), run.output()[-600:]

# FIGURE A1_slide54_simulation_webots_run.gif
#        A1, slide 6 | the small robot drives between wooden boxes in the simulator
#        only this one: python3 A1/A1_webots_recording_to_gif.py
if len(sys.argv) == 1 or 'gif' in sys.argv[1:]:
    fr = [cv2.resize(cv2.imread(p)[:, :, ::-1], (880, 550), interpolation=cv2.INTER_AREA) for p in sorted(glob.glob(OUT + '/*.png'))[:FRAMES]]
    write_gif(fr, GIF + 'A1_slide54_simulation_webots_run.gif', 12.5, 128, dither='none', hold_last=0)
