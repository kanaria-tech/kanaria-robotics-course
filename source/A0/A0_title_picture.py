"""Title picture of lecture A0 and the opening picture of the book chapter: the arm with the pencil on squared paper, rendered with MuJoCo.
.venv/bin/python A0/A0_title_picture.py"""

import os, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from A0_draw import *

TMP = tempfile.mkdtemp()
x0, x1, y0, y1 = -9.0, 37.0, -8.0, 33.0  # the sheet in centimetres
K = 60  # pixels of the texture for one centimetre


def sheet_texture(fn):
    c = Cv(int((x1 - x0) * K), int((y1 - y0) * K), (0.975, 0.98, 0.985))
    X = lambda p: ((p[0] - x0) * K, (y1 - p[1]) * K)
    for i in range(math.ceil(x0), int(x1) + 1):
        c.line([X((i, y0)), X((i, y1))], (0.70, 0.80, 0.86), 6 if i % 5 == 0 else 2)
    for i in range(math.ceil(y0), int(y1) + 1):
        c.line([X((x0, i)), X((x1, i))], (0.70, 0.80, 0.86), 6 if i % 5 == 0 else 2)
    c.arrow(*X((0, 0)), *X((34, 0)), RED, 22, 90)
    c.arrow(*X((0, 0)), *X((0, 31)), GREEN, 22, 90)
    c.text(*X((34.4, -0.7)), 'x', 150, RED, True)
    c.text(*X((-2.3, 30)), 'y', 150, GREEN, True)
    for i in (10, 20, 30):
        c.text(*X((i, -2.4)), str(i), 110, GRY, False, 'c')
    for i in (10, 20):
        c.text(*X((-0.8, i - 0.6)), str(i), 110, GRY, False, 'r')
    e, p = elbow(37), pencil(37, 53)
    c.line([X((0, 0)), X((e[0], 0))], RED, 26, 0.9, [8, 60])
    c.line([X((e[0], 0)), X(e)], GREEN, 26, 0.9, [8, 60])
    way = [pencil(q, 90 + (53 - 90) * q / 37) for q in np.linspace(0, 37, 60)]
    c.line([X(w) for w in way], (0.95, 0.60, 0.12), 26)
    c.circ(*X((20, 15)), 34, fill=(0.95, 0.60, 0.12))
    arc(c, X((0, 0)), 6 * K, 0, 37, THINK, 24)
    c.text(*X((6.6, 1.5)), '37°', 150, THINK, True)
    arc(c, X(e), 5 * K, 37, 90, ACT, 24)
    c.line([X(e), X((e[0] + 8 * 0.8, e[1] + 8 * 0.6))], GRY, 12, 1, [10, 40])
    c.text(*X((e[0] + 5.0, e[1] + 5.2)), '53°', 150, ACT, True)
    c.text(*X((21.5, 25.2)), '(16, 27)', 170, INK, True)
    cv2.imwrite(fn, c.arr()[..., ::-1])


sheet_texture(TMP + '/sheet.png')
f = lambda *v: ' '.join(f'{q:.4f}' for q in v)
w, h = (x1 - x0) / 100, (y1 - y0) / 100
cx, cy = (x0 + x1) / 200, (y0 + y1) / 200
e, p = np.array(elbow(37)) / 100, np.array(pencil(37, 53)) / 100


def link(a, b, z, col, r=0.0125):
    m, d = (a + b) / 2, b - a
    n = np.hypot(*d)
    ang = math.degrees(math.atan2(d[1], d[0]))
    s = f'<geom type="box" size="{f(n / 2, r, 0.006)}" pos="{f(*m, z)}" euler="0 0 {ang:.3f}" rgba="{col}"/>'
    for q in (a, b):
        s += f'<geom type="cylinder" size="{f(r, 0.006)}" pos="{f(*q, z)}" rgba="{col}"/>'
    return s


xml = f"""<mujoco><compiler angle="degree"/><asset>
<texture name="sheet" type="2d" file="{TMP}/sheet.png"/><material name="sheet" texture="sheet" texuniform="false" specular="0.1" shininess="0.1"/>
</asset><worldbody>
<geom type="box" size="{f(w / 2, h / 2, 0.001)}" pos="{f(cx, cy, 0)}" material="sheet"/>
<geom type="cylinder" size="0.030 0.012" pos="0 0 0.012" rgba=".20 .27 .33 1"/>
{link(np.zeros(2), e, 0.032, '.16 .22 .28 1')}
{link(e, p, 0.046, '.043 .541 .561 1')}
<geom type="cylinder" size="0.0155 0.009" pos="0 0 0.040" rgba=".894 .341 .18 1"/>
<geom type="cylinder" size="0.0145 0.014" pos="{f(*e, 0.046)}" rgba=".894 .341 .18 1"/>
<geom type="cylinder" size="0.0150 0.009" pos="{f(*p, 0.046)}" rgba=".16 .22 .28 1"/>
<geom type="cylinder" size="0.0070 0.068" pos="{f(*p, 0.090)}" rgba=".95 .66 .22 1"/>
<geom type="cylinder" size="0.0072 0.006" pos="{f(*p, 0.164)}" rgba=".85 .23 .17 1"/>
<geom type="ellipsoid" size="0.0066 0.0066 0.021" pos="{f(*p, 0.022)}" rgba=".93 .80 .62 1"/>
<geom type="ellipsoid" size="0.0025 0.0025 0.006" pos="{f(*p, 0.007)}" rgba=".12 .12 .14 1"/>
</worldbody></mujoco>"""


def shot(W_, H_, view, fovy):
    r = Robot(None, W_, H_, 2, spec=mujoco.MjSpec.from_string(xml), fovy=fovy, amb=0.5)
    r.m.geom_group[:] = 0
    r.view(*view)
    im = r.frame()
    r.r.close()
    return im


def background(W_, H_, at):
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
    d = np.clip(1 - np.hypot((xx - at[0]) / (0.6 * W_), (yy - at[1]) / (0.72 * H_)), 0, 1)[..., None]
    return np.array([19, 29, 39.0]) + (np.array([48, 66, 80.0]) - np.array([19, 29, 39.0])) * d


# FIGURE A0_title_picture.jpg
#        A0, slide 1 "How do you calculate with a robot?" | Title picture
W_, H_ = 2000, 1125
im = shot(W_, H_, ([-0.098, 0.154, 0.0], 1.20, 68, -46), 30)
bg = background(W_, H_, (1450, 600))
sh = cv2.GaussianBlur(np.roll(im[..., 3].astype(np.float32) / 255, (26, 10), (0, 1)), (0, 0), 26)[..., None]
bg = bg * (1 - 0.55 * sh)
cv2.imwrite(AS + 'A0_title_picture.jpg', over(im, bg)[..., ::-1], [1, 93])

# FIGURE A0_book_opening.jpg
#        book, opening picture of the chapter A0
os.makedirs(os.path.dirname(ROOT) + '/book/fig/A0', exist_ok=True)
im = shot(2000, 1125, ([-0.292, 0.186, 0.0], 1.66, 64, -47), 30)  # the title of the chapter stands on the left half
bg = background(2000, 1125, (1450, 600))
sh = cv2.GaussianBlur(np.roll(im[..., 3].astype(np.float32) / 255, (26, 10), (0, 1)), (0, 0), 26)[..., None]
cv2.imwrite(os.path.dirname(ROOT) + '/book/fig/A0/hero.jpg', over(im, bg * (1 - 0.55 * sh))[..., ::-1], [1, 92])
print('title picture and book opening picture')
