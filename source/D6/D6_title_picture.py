"""Title picture of D6: the end of the program with the wrong order. The plates lie on the bowls, the arm is satisfied.

    .venv/bin/python D6/D6_title_picture.py          -> pictures/D6_title_picture.jpg and book/fig/D6/hero.jpg
    .venv/bin/python D6/D6_title_picture.py photo    photographs the scene again first (a hidden Webots, about one minute)

The scene is the exercise D6_dinner_for_two, photographed by a camera with 2000 x 1125 points in a copy of its world."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D6_draw import *  # noqa: E402,F403
import cv2  # noqa: E402
from PIL import Image  # noqa: E402

PHOTO = ROOT + '/D6/intermediate/title.png'
W, H = 2000, 1125
# the picture is wider than the table to the left: there stands the title
EYE, LOOK, FOV = (-0.70, -3.0, 1.45), (-0.70, 0.0, 0.24), 0.93

if 'photo' in sys.argv or not os.path.exists(PHOTO):
    import wb
    from webots_viewpoint import vp
    v = vp(EYE, LOOK, FOV)
    turn = re.search(r'orientation ([^;\n]+)', v).group(1)

    def prepare(copy):
        w = copy / 'worlds' / 'dinner_for_two.wbt'
        src = w.read_text(encoding='utf-8').replace('width 960 height 290', 'width 2 height 2')
        src = src.replace('skyColor [ 0.86 0.90 0.93 ] luminosity 0.6', 'skyColor [ 0.05 0.08 0.11 ] luminosity 0.6')      # evening
        src = src.replace('baseColor 0.47 0.53 0.58', 'baseColor 0.13 0.18 0.22').replace('size 4 4 0.02', 'size 40 40 0.02')
        src = '\n'.join(x if 'Sphere' in x else x.replace('0.13 0.19 0.24', '0.36 0.44 0.51') for x in src.split('\n'))   # the dark parts of the arm must not vanish
        w.write_text(src + '\nRobot { translation %s %s %s rotation %s name "shotcam" controller "shotcam" supervisor TRUE children [ Camera { name "photo" width %d height %d fieldOfView %s antiAliasing TRUE } ] }\n'
                     % (*EYE, turn, W, H, FOV), encoding='utf-8')
        (copy / 'controllers/shotcam').mkdir()
        (copy / 'controllers/shotcam/shotcam.py').write_text(f'''from controller import Supervisor
s = Supervisor()
t = int(s.getBasicTimeStep())
for i in range(740):
    s.step(t)
k = s.getDevice("photo")
k.enable(t)
s.step(t); s.step(t)
k.saveImage({PHOTO!r}, 100)
print("SHOTCAM has finished", flush=True)
while s.step(t) != -1:
    pass
''', encoding='utf-8')

    with wb.Run(ROOT + '/webots_exercises/D6_dinner_for_two/worlds/dinner_for_two.wbt', {'PROGRAMS': '"H"', 'SCENE': '"usual"'}, mode='fast', prepare=prepare) as r:
        print(r.wait('SHOTCAM has finished', 200), os.path.exists(PHOTO))

a = np.array(Image.open(PHOTO).convert('RGB')).astype(float)
print(a.shape)


def picture(name):
    """The photo, darker towards the left where the title stands"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    m = np.clip((xx / W - .22) / .30, 0, 1)[..., None] ** .8
    dark = np.array([15, 23, 31.0])
    c = from_arr(np.clip(255 * (a / 255) ** .78 * 1.18 * m + dark * (1 - m), 0, 255).astype(np.uint8))
    bubble(c, 1010, 90, 520, 110, ['The table is ready.'], 50, (1370, 330), al='c', bold=True)
    os.makedirs(os.path.dirname(name), exist_ok=True)
    cv2.imwrite(name, c.arr()[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 92])


picture(AS + 'D6_title_picture.jpg')
picture(ROOT + '/../book/fig/D6/hero.jpg')
