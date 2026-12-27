import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from C4_part1_drawing import *

do = do_(sys.argv[1:])

# FIGURE C4_part1_topic4_rules.png
#        C4.4, "Rules that are painted on the map"
#        only this one: python3 C4/C4_part1_pictures_costmap_and_chart_data.py rules
if do('rules'):
    G = true_grid(0.05)
    W, H = 1240, 820
    c = Cv(W, H)
    V = View(20, 10, 1200)
    a = c.arr()
    V.paste(a, G)
    c = from_arr(a)

    def zone(x0, y0, x1, y1, col, t, u, tx=None):
        p = V((x0, y1))
        q = V((x1, y0))
        c.rrect(p[0], p[1], q[0] - p[0], q[1] - p[1], 8, fill=col, a=0.28)
        c.rrect(p[0], p[1], q[0] - p[0], q[1] - p[1], 8, stroke=col, lw=4)
        m = (p[0] + q[0]) / 2
        x = tx or m
        y = (p[1] + q[1]) / 2
        c.text(x, y, t, 36, INK, True, 'c')
        c.text(x, y + 40, u, 32, INK, False, 'c')

    zone(0.1, 4.6, 2.1, 8.6, ACT, 'keep out', 'dinosaur')
    zone(5.4, 6.6, 10.6, 8.75, AMB, 'slow: 0.3 m/s', 'many visitors')
    zone(11.3, 3.6, 14.4, 7.1, THINK, 'quiet zone', 'horn off')
    c.line([V((3.4, 2.0)), V((10.6, 2.0))], GRN, 10, 0.9)
    c.arrow(*V((9.6, 2.0)), *V((10.8, 2.0)), GRN, 10, 34)
    c.text(*V((7.0, 2.32)), 'preferred lane', 36, GRN, True, 'c')
    save('C4_part1_topic4_rules.png', c)

# FIGURE C4_part1_topic3_mapfile.png
#        C4.3, "The map is a picture and a small text file" | written by the exercise C4_1_museum_at_night | also in the book
#        only this one: python3 C4/C4_part1_pictures_costmap_and_chart_data.py pgm
if do('pgm'):
    im = cv2.imread((ROOT + '/C4/intermediate/museum.pgm'), 0)
    print(im.shape)
    im = cv2.copyMakeBorder(cv2.resize(im, None, fx=6, fy=6, interpolation=cv2.INTER_NEAREST), 4, 4, 4, 4, cv2.BORDER_CONSTANT, value=60)
    x, y = 4 + 6 * 100, 4 + 6 * (139 - 40)  # column 100, row 40 from below: the example of the slide
    im = cv2.cvtColor(im, cv2.COLOR_GRAY2RGB)
    cv2.rectangle(im, (x - 7, y - 7), (x + 12, y + 12), (228, 87, 46), 5)
    print('square (100, 40) has the grey value', cv2.imread(ROOT + '/C4/intermediate/museum.pgm', 0)[139 - 40, 100])
    save('C4_part1_topic3_mapfile.png', im)
