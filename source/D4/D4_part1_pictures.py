import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import json

do = do_(sys.argv[1:])
PCB = (0.05, 0.42, 0.44)
GOLD = (0.88, 0.72, 0.30)
SIL = (0.78, 0.82, 0.86)


def chipd(c, x, y, w, h, t='', col=INK, sz=26, r=8):
    c.rrect(x, y, w, h, r, fill=col)
    c.circ(x + 14, y + 14, 4, fill=GRY)
    c.text(x + w / 2, y + h / 2 + sz * 0.35, t, sz, WHITE, True, 'c') if t else None


def pins(c, x, y, n, d, vert=False, s=11):
    [c.rrect(x + (0 if vert else i * d), y + (i * d if vert else 0), s, s, 2, fill=GOLD) for i in range(n)]


# FIGURE D4_part1_slide06_topic1_b1.png
#        D4, part 1, slide 6 "Four kinds of computer" | topic D4.1 Computers on a robot
# FIGURE D4_part1_slide06_topic1_b2.png
#        D4, part 1, slide 6 "Four kinds of computer" | topic D4.1 Computers on a robot
# FIGURE D4_part1_slide06_topic1_b3.png
#        D4, part 1, slide 6 "Four kinds of computer" | topic D4.1 Computers on a robot
# FIGURE D4_part1_slide06_topic1_b4.png
#        D4, part 1, slide 6 "Four kinds of computer" | topic D4.1 Computers on a robot
#        only this one: python3 D4/D4_part1_pictures.py boards
if do('boards'):
    W, H = 620, 330
    c = Cv(W, H, LT)
    c.rrect(150, 95, 330, 140, 12, fill=PCB)
    pins(c, 166, 102, 16, 19)
    pins(c, 166, 217, 16, 19)
    chipd(c, 262, 122, 86, 86, '', INK)
    c.rrect(132, 142, 50, 46, 5, fill=SIL)
    chipd(c, 382, 140, 48, 44, '', INK)
    c.circ(222, 165, 11, fill=WHITE, stroke=GRY, w=3)
    save(np.dstack([c.arr(), np.full((H, W), 255, np.uint8)]), AS + 'D4_part1_slide06_topic1_b1.png')
    c = Cv(W, H, LT)
    c.rrect(90, 40, 430, 255, 16, fill=(0.13, 0.45, 0.27))
    pins(c, 120, 50, 20, 16)
    pins(c, 120, 64, 20, 16)
    chipd(c, 215, 120, 96, 96, '', SIL)
    chipd(c, 340, 130, 72, 80, '', INK)
    [c.rrect(478, y, 72, 56, 5, fill=SIL) for y in (80, 150, 220)]
    [c.rrect(x, 262, 60, 48, 5, fill=SIL) for x in (150, 236, 322)]
    c.rrect(72, 150, 40, 60, 4, fill=INK)
    [c.circ(x, y, 9, fill=LT) for x, y in ((106, 56), (504, 56), (106, 279), (440, 279))]
    save(np.dstack([c.arr(), np.full((H, W), 255, np.uint8)]), AS + 'D4_part1_slide06_topic1_b2.png')
    c = Cv(W, H, LT)
    c.rrect(80, 34, 460, 264, 14, fill=(0.10, 0.12, 0.15))
    c.rrect(170, 48, 250, 236, 12, fill=(0.22, 0.26, 0.30))
    [c.line([(182 + i * 15, 56), (182 + i * 15, 276)], (0.42, 0.48, 0.53), 6) for i in range(16)]
    c.circ(295, 166, 92, fill=(0.10, 0.12, 0.15))
    k = c.c
    for i in range(9):
        a = 2 * pi * i / 9
        k.move_to(295 + 26 * c_(a), 166 + 26 * s_(a))
        k.curve_to(
            295 + 60 * c_(a + 0.15), 166 + 60 * s_(a + 0.15), 295 + 76 * c_(a + 0.35), 166 + 76 * s_(a + 0.35), 295 + 86 * c_(a + 0.62), 166 + 86 * s_(a + 0.62)
        )
        k.set_line_width(13)
        c.col((0.50, 0.56, 0.62))
        k.stroke()
    c.circ(295, 166, 27, fill=(0.36, 0.42, 0.48))
    [c.rrect(488, y, 74, 52, 5, fill=SIL) for y in (62, 130, 198)]
    pins(c, 104, 70, 12, 17, True)
    pins(c, 120, 70, 12, 17, True)
    save(np.dstack([c.arr(), np.full((H, W), 255, np.uint8)]), AS + 'D4_part1_slide06_topic1_b3.png')
    c = Cv(W, H, LT)
    c.rrect(120, 70, 380, 190, 10, fill=(0.24, 0.22, 0.45))
    c.rrect(100, 110, 24, 110, 3, fill=GOLD)
    [c.line([(100, 116 + i * 9), (122, 116 + i * 9)], (0.24, 0.22, 0.45), 2) for i in range(12)]
    c.rrect(230, 92, 150, 146, 10, fill=INK)
    for i in range(6):
        for j in range(6):
            c.rrect(246 + i * 20, 104 + j * 20.5, 15, 15, 3, fill=[THINK, (0.52, 0.47, 0.86), (0.66, 0.62, 0.92)][(i * 2 + j * 3) % 3])
    chipd(c, 402, 120, 66, 90, '', INK)
    c.circ(150, 90, 8, fill=LT)
    c.circ(480, 240, 8, fill=LT)
    save(np.dstack([c.arr(), np.full((H, W), 255, np.uint8)]), AS + 'D4_part1_slide06_topic1_b4.png')

# FIGURE D4_part1_slide24_topic2_digit.png
#        D4, part 1, slide 24 "Distillation: a small one learns from a large one" | topic D4.2 Making a model fit | book: Figure 32.8 (page 492)
#        only this one: python3 D4/D4_part1_pictures.py soft
if do('soft'):
    J = json.load(open((ROOT + '/D4/D4_shared_small_network_experiments.json')))['soft']
    im = np.array(J['im'])
    c = Cv(520, 520, LT)
    for i in range(8):
        for j in range(8):
            v = 1 - im[i, j] / 16
            k = c.c
            k.rectangle(10 + j * 62.5, 10 + i * 62.5, 62.5, 62.5)
            c.col((v, v, v))
            k.fill()
    c.rrect(8, 8, 504, 504, 3, stroke=INK, lw=4)
    save(np.dstack([c.arr(), np.full((520, 520), 255, np.uint8)]), AS + 'D4_part1_slide24_topic2_digit.png')
    print([round(p, 2) for p in J['p']], J['y'])

# FIGURE D4_part1_slide03_opening_xray.jpg
#        D4, part 1, slide 3 "One robot, many computers" | Opening
#        only this one: python3 D4/D4_part1_pictures.py xray
if do('xray'):
    c = cv2.VideoCapture(GIF + 'D4_part1_slide05_topic1_opener.gif')
    [c.read() for _ in range(16)]
    ok, f = c.read()
    cv2.imwrite(AS + 'D4_part1_slide03_opening_xray.jpg', f[20:750, 60:700], [1, 92])
    print(f.shape)
