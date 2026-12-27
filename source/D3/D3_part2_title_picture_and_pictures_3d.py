import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from figure_names import full_name
import sys

sys.argv0 = sys.argv[1:]
A_ = sys.argv[1:]
sys.argv = ['x', 'none']
from D3_part1_title_picture_and_animations_3d import *

do = do_(A_)
o = pickle.load(open('D3/intermediate/demo.pkl', 'rb'))

# FIGURE D3_part2_slide11_topic5_wam0.jpg
#        D3, part 2, slide "Does it help to predict the picture, too?" (D3.5) | also in the book
# FIGURE D3_part2_slide11_topic5_wam1.jpg
#        D3, part 2, slide "Does it help to predict the picture, too?" (D3.5) | also in the book
# FIGURE D3_part2_slide11_topic5_wam2.jpg
#        D3, part 2, slide "Does it help to predict the picture, too?" (D3.5) | also in the book
# FIGURE D3_part2_slide11_topic5_wam3.jpg
#        D3, part 2, slide "Does it help to predict the picture, too?" (D3.5) | also in the book
#        only this one: python3 D3/D3_part2_title_picture_and_pictures_3d.py wam
if do('wam'):
    R = Robot(spec=arm_scene(), w=640, h=480, ss=2, fovy=30, amb=0.42)
    R.view([0.185, 0.012, 0.085], 0.96, 152, -23)
    for j, k in enumerate((22, 50, 72, 95)):
        pose(R, o[k])
        im = over(R.frame(), (222, 228, 231))
        if j:
            im = cv2.GaussianBlur(cv2.resize(cv2.resize(im, (64, 48), interpolation=cv2.INTER_AREA), (640, 480), interpolation=cv2.INTER_CUBIC), (0, 0), 3)
        cv2.imwrite(AS + full_name(f'd3_wam{j}.jpg'), im[..., ::-1], [1, 92])

# The title picture and the picture with the five places are made by D3_part2_pictures_3d.py (parts hero and places).
