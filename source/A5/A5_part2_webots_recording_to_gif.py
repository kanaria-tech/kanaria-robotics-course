"""The recording of the exercise as an animation: python A5/A5_part2_webots_recording_to_gif.py folder (see A5_part2_webots_recording.py)"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
import glob


def clean(a, w, h):
    q = a[: h + 6, : w + 6].astype(int)
    cy = (q[..., 1] - q[..., 0] > 45) & (q[..., 2] > 200) & (q[..., 2] - q[..., 0] > 45)
    yy, xx = np.mgrid[0 : h + 6, 0 : w + 6]
    cy &= (xx > w - 24) | (yy < 4) | (yy > h - 24) | (xx < 4)
    a[: h + 6, : w + 6][cv2.dilate(cy.astype(np.uint8), np.ones((5, 5))) > 0] = (241, 244, 246)
    return a


fr = []
W, H = 1240, 600
for p in sorted(glob.glob(sys.argv[1] + '/*.jpg')):  # the pictures of A5_part2_webots_recording.py
    a = clean(cv2.imread(p)[..., ::-1].copy(), 900, 210)
    o = np.full((H, W, 3), 255, np.uint8)
    v = a[270:447]
    o[0:189] = cv2.resize(v, (W, 189), interpolation=cv2.INTER_AREA)
    m = a[6:207, 6:896].copy()
    m = cv2.resize(m, (W, int(201 * W / 890)), interpolation=cv2.INTER_CUBIC)
    hh = min(m.shape[0], H - 200)
    o[200 : 200 + hh] = m[:hh]
    fr.append(o[: 200 + hh])
print(fr[0].shape, len(fr))

# the last picture, with the result, for the book: Figure f:A5_2:sim
cv2.imwrite(ROOT + '/pictures/A5_part2_simulation.png', fr[-1][..., ::-1])

# the film for the slide stops on the way home, before the hill, and asks
from PIL import Image, ImageDraw, ImageFont

film = fr[:91]
q = Image.fromarray(film[-1])
ImageDraw.Draw(q).text((97, 199), 'Does it come home?', fill=(228, 87, 46), font=ImageFont.truetype(os.path.expanduser('~/Library/Fonts/Carlito-Bold.ttf'), 30))
film[-1] = np.asarray(q)

# FIGURE A5_part2_slide33_simulation_ex2.gif
#        A5, part 2, slide 69 "This week in simulation: home in time" | Exercise and wrap-up
write_gif([film[-1]] * 14 + film + [film[-1]] * 28, GIF + 'A5_part2_slide33_simulation_ex2.gif', 14, 96, dither='none')
