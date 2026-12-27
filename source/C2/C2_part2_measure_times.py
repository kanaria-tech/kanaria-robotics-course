"""Computing times for C2, part 2.
Use: python3 C2/C2_part2_measure_times.py      writes C2/C2_part2_times.json, about 1 minute
1. one step of the robot dog (2 ms of simulated time), 1,000,000 times one after the other, each step timed: middle, slowest; four runs.
   The slowest steps depend on what else the computer does. 'load' is the number of programs that wanted to calculate at that time
2. one picture of 640 x 480 with all answers: colours, class of every pixel, distances"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start
import json, time, platform
import numpy as np, mujoco

out = {'computer': platform.processor() + ' ' + platform.machine(), 'load at the start': os.getloadavg()[0]}
m = mujoco.MjModel.from_xml_path(ROOT + '/models/mujoco_menagerie/unitree_go2/scene.xml')
d = mujoco.MjData(m)
mujoco.mj_resetDataKeyframe(m, d, 0)
for _ in range(2000):
    mujoco.mj_step(m, d)
n = 1_000_000
c = time.perf_counter_ns
s = mujoco.mj_step
out['robot dog, one step of 2 ms'] = []
for run in range(4):
    T = np.zeros(n)
    for i in range(n):
        a = c()
        s(m, d)
        T[i] = c() - a
    T /= 1e6
    out['robot dog, one step of 2 ms'].append(dict(load=os.getloadavg()[0], middle_ms=float(np.median(T)), slowest_of_1000_ms=float(np.quantile(T, 0.999)), slowest_ms=float(T.max()), later_than_2ms=int((T > 2).sum())))
    print(out['robot dog, one step of 2 ms'][-1])
from C2_part2_synthetic_images import *

s = Scene(640, 480, 2)
r = np.random.default_rng(1)
t = []
R = s.R
for i in range(60):
    a = time.perf_counter()
    s.sample(r, 'random')
    R.r.enable_segmentation_rendering()
    R.r.update_scene(s.d, R.cam, R.opt)
    R.r.render()
    R.r.disable_segmentation_rendering()
    R.r.enable_depth_rendering()
    R.r.update_scene(s.d, R.cam, R.opt)
    R.r.render()
    R.r.disable_depth_rendering()
    t.append(time.perf_counter() - a)
out['picture 640 x 480 with all answers'] = dict(middle_ms=float(np.median(t[10:]) * 1000))
out['load at the end'] = os.getloadavg()[0]
print(out)
json.dump(out, open(ROOT + '/C2/C2_part2_times.json', 'w'), indent=1)
