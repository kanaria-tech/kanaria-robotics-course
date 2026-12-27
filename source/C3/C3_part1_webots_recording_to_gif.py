import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import glob

if len(sys.argv) == 1:
    sys.argv += [
        'rec1',
        'C3_part1_slide46_simulation_ex1.gif',
        '846',
        '246',
        '14',
        '200',
        '520',
    ]  # folder, animation, size of the overlay, frames per second, colours, lines of the picture
crop = int(sys.argv[7]) if len(sys.argv) > 7 else 9999
which, out, w1, h1, fps, cols = (
    sys.argv[1],
    sys.argv[2],
    int(sys.argv[3]),
    int(sys.argv[4]),
    float(sys.argv[5]),
    int(sys.argv[6]),
)  # folder, gif, size of the overlay
fr = []
for p in sorted(glob.glob(f'{ROOT}/C3/{which}/*.jpg')):
    a = cv2.imread(p)
    q = a[:h1, :w1].astype(int)
    mk = ((q[..., 2] - q[..., 1] > 60) & (q[..., 0] - q[..., 1] > 60) & (np.abs(q[..., 0] - q[..., 2]) < 70)) | (
        (q[..., 1] - q[..., 2] > 45) & (q[..., 0] - q[..., 2] > 45) & (q[..., 0] > 190)
    )
    mk = cv2.dilate(mk.astype(np.uint8), np.ones((3, 3), np.uint8))
    b = a.copy()
    b[:h1, :w1] = cv2.inpaint(a[:h1, :w1], mk, 4, cv2.INPAINT_TELEA)
    fr.append(cv2.resize(b, (1240, round(b.shape[0] * 1240 / b.shape[1])), interpolation=cv2.INTER_AREA)[:crop, :, ::-1])
print(len(fr), fr[0].shape)

# FIGURE C3_part1_slide46_simulation_ex1.gif
#        C3, part 1: "This week: find the charging station" | This week in simulation
write_gif([np.ascontiguousarray(x) for x in fr], GIF + out, fps, cols, hold_last=int(fps * 1.2))
cv2.imwrite('/tmp/robotics/C3/v1.jpg', np.vstack([np.hstack([fr[-1], fr[0]]), np.hstack([fr[len(fr) // 3], fr[2 * len(fr) // 3]])])[..., ::-1])
