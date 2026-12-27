import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from D1_shared_table_scene import *
import glob

fr = [cv2.resize(cv2.imread(f)[:, :, ::-1], (1200, 586), interpolation=cv2.INTER_AREA) for f in sorted(glob.glob((ROOT + '/D1/rec1/*.jpg')))]

# FIGURE D1_part1_slide39_simulation_ex.gif
#        D1, part 1, slide 39 "This week in simulation: clear the table" | Exercise and summary | book: Figure 26.15 (page 406)
write_gif([fr[2]] * 8 + fr, GIF + 'D1_part1_slide39_simulation_ex.gif', 9, 160)

# FIGURE D1_notonslide_ex.jpg
#        not on a slide
cv2.imwrite(AS + 'D1_notonslide_ex.jpg', cv2.imread((ROOT + '/D1/rec1/002.jpg')), [1, 90])
