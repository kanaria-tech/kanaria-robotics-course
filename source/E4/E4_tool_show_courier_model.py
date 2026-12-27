import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from E4_courier_robot_model import *

R = robot(700, 700, ss=2, fovy=28)
R.view([0.02, 0, 0.40], 2.6, 215, -16)
place(R, 0)
a = over(R.frame(), (255, 255, 255))
R.view([0.05, 0, 0.42], 3.4, 215, -16)
place(R, 1)
b = over(R.frame(), (34, 48, 60))
cv2.imwrite('/tmp/robotics/E4/t1.jpg', np.hstack([a, b])[..., ::-1])
