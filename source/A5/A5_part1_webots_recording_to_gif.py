import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import glob


def clean(a, w, h):
    q = a[: h + 6, : w + 6].astype(int)
    cy = (q[..., 1] - q[..., 0] > 45) & (q[..., 2] > 200) & (q[..., 2] - q[..., 0] > 45)
    yy, xx = np.mgrid[0 : h + 6, 0 : w + 6]
    cy &= (xx > w - 18) | (yy < 4) | (yy > h - 18) | (xx < 4)
    a[: h + 6, : w + 6][cv2.dilate(cy.astype(np.uint8), np.ones((3, 3))) > 0] = (241, 244, 246)
    return a


if glob.glob(f'{ROOT}/A5/rec1a/*.jpg'):  # the pictures of the recording are not part of the package
    fr = []
    L = []
    for d in ('rec1a', 'rec1b'):
        L.append([clean(cv2.imread(p)[..., ::-1].copy(), 760, 200) for p in sorted(glob.glob(f'{ROOT}/A5/{d}/*.jpg'))[14:]])
    for S in L:
        SKY = np.median(S[0][:210, 1250:1590], axis=1, keepdims=True).astype(np.uint8)
        for q in S:
            q.flags.writeable or None
            q[:0] = 0
    PAN = [[q[4:198, 8:640].copy() for q in S] for S in L]
    for S in L:
        SKY = np.median(S[0][:210, 1250:1590], axis=1, keepdims=True).astype(np.uint8)
        for q in S:
            q[:210, :768] = SKY
    for n_, (a, b) in enumerate(zip(*L)):
        o = np.full((528, 1240, 3), 255, np.uint8)
        for i, q in enumerate((a, b)):
            v = q[70:735, 300:1560]
            m = PAN[i][n_]
            o[44:368, i * 626 : i * 626 + 614] = cv2.resize(v, (614, 324), interpolation=cv2.INTER_AREA)
            o[376:528, i * 626 : i * 626 + 614] = cv2.resize(m, (614, 152), interpolation=cv2.INTER_AREA)
        c = from_arr(o)
        c.text(4, 32, 'braking 4.5 m/s²', 32, GRN, True)
        c.text(630, 32, 'braking 10 m/s²', 32, ACT, True)
        fr.append(c.arr())
    # the pictures of the plot are black in the first frames of the recording: leave them out
    fr = [f for f in fr if (f[380:520].sum(2) < 30).mean() < 0.3]
    write_gif([fr[-1]] * 16 + fr, GIF + 'A5_part1_slide38_simulation_ex1.gif', 14, 128, dither='none')

# FIGURE A5_part1_slide38_simulation_ex1.gif
#        A5, part 1, slide 73 "Lifting is not yet falling" | Exercise and wrap-up

# FIGURE A5_part1_topic_sim_question.gif
#        A5, part 1, slide 69 "This week in simulation: the tall load" | Exercise and wrap-up
#        the same recording until the green line, made from the finished animation
from PIL import Image

im = Image.open(GIF + 'A5_part1_slide38_simulation_ex1.gif')
fr = []
for k in range(im.n_frames):
    im.seek(k)
    fr.append(np.asarray(im.convert('RGB')).copy())
clean_ = [f for f in fr if (f[380:520].sum(2) < 30).mean() < 0.3]
if len(clean_) < len(fr):  # an old version of the animation, still with black pictures
    write_gif(clean_, GIF + 'A5_part1_slide38_simulation_ex1.gif', 14, 128, dither='none')
fr = clean_[16:]
red = lambda f: ((f[390:520, :614, 0].astype(int) - f[390:520, :614, 1] > 90) & (f[390:520, :614, 2] < 120)).sum()
n = next(k for k, f in enumerate(fr) if red(f) > 0)  # here the braking begins
print('frames until the green line:', n)
out = [f[:372] for f in fr[:n]]
c = from_arr(out[-1].copy())
for x in (307, 933):
    c.text(x + 150, 210, '?', 150, INK, True, 'c')
write_gif([c.arr()] * 22 + out, GIF + 'A5_part1_topic_sim_question.gif', 14, 128, dither='none')
