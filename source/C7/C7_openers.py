"""Dark pictures of the six topic openers of lecture C7 (background = colour of the slide).   .venv/bin/python C7/C7_openers.py"""
from C7_draw import *

DARK = (0x22 / 255, 0x30 / 255, 0x3C / 255)
SOFT = (0.62, 0.68, 0.74)
VIO = (0.62, 0.56, 0.98)
TEAL = (0.20, 0.72, 0.74)
S = 960


def sheet(h=S):
    c = Cv(S, h)
    c.rrect(-10, -10, S + 20, h + 20, 0, fill=DARK)
    return c


def small_bowl(c, x, y, r=110, tilt=0.0):
    """a bowl from the side; tilt in degrees"""
    t = math.tan(math.radians(tilt))
    pts = [(x + r * math.cos(a), y + r * math.sin(a)) for a in np.linspace(math.pi, 0, 40)]
    low = [(px, max(py, y + 22 + (px - x) * t)) for px, py in pts]
    c.line(low, SOUP, 1, 1, None, True, SOUP)
    c.line(pts, WHITE, 10)


# FIGURE C7_topic1_opener.png   three scales for one movement: guest, cook, owner
c = sheet()
for i, (t, u, v, col) in enumerate((('The guest', 'quick', 0.80, AMB), ('The cook', 'gentle', 0.35, ACT), ('The owner', 'nothing touched', 0.60, TEAL))):
    y = 150 + i * 270
    c.text(70, y, t, 58, WHITE, True)
    c.text(890, y, u, 46, col, True, 'r')
    c.rrect(70, y + 50, 820, 34, 17, fill=(0.24, 0.32, 0.39))
    c.rrect(70, y + 50, 820 * v, 34, 17, fill=col)
    c.circ(70 + 820 * v, y + 67, 34, fill=WHITE)
save(c, 'C7_topic1_opener.png')

# FIGURE C7_topic2_opener.png   a tilted bowl and the push below it
c = sheet()
small_bowl(c, 480, 330, 230, 14)
c.line([(230, 330), (730, 330)], SOFT, 4, 0.8, [14, 16])
c.arrow(260, 720, 700, 720, ACT, 22, 60)
c.text(480, 830, 'How strongly may it push?', 56, WHITE, True, 'c')
save(c, 'C7_topic2_opener.png')

# FIGURE C7_topic3_opener.png   a movement as a row of numbers, and one hand that turns one of them
c = sheet()
c.line([(60, 470), (900, 470)], SOFT, 4)
for i in range(16):
    v = 300 * math.cos(math.pi * i / 16) ** 1 * (1 if i < 8 else 0.8)
    x = 70 + i * 52
    c.rrect(x, 470 - max(v, 0), 38, max(abs(v), 6), 6, fill=ACT if i != 5 else WHITE)
c.arrow(70 + 5 * 52 + 19, 470 - 250, 70 + 5 * 52 + 19, 470 - 350, WHITE, 10, 32)
c.text(480, 830, 'Fifty numbers. Which one first?', 56, WHITE, True, 'c')
save(c, 'C7_topic3_opener.png')

# FIGURE C7_topic4_opener.png   three plans, one after the other; each begins where the robot is
c = sheet()
for i, (x, a) in enumerate(((90, 0.35), (270, 0.6), (450, 1.0))):
    y = 200 + i * 220
    c.line([(x + 60 + 26 * k, y - 60 * math.sin(k / 15 * 2.2) * (1 - i * 0.25)) for k in range(16)], VIO, 8, a)
    for k in range(1, 16, 2):
        c.circ(x + 60 + 26 * k, y - 60 * math.sin(k / 15 * 2.2) * (1 - i * 0.25), 12, fill=VIO, a=a)
    c.circ(x, y, 56, fill=(0.05, 0.08, 0.11), stroke=ACT, w=8, a=a)
    c.circ(x, y, 26, fill=SOUP, a=a)
c.text(480, 860, 'Plan, one step, plan again', 56, WHITE, True, 'c')
save(c, 'C7_topic4_opener.png')

# FIGURE C7_topic5_opener.png   the promised place and the real one
c = sheet()
c.line([(120, 640), (560, 250)], VIO, 9, 1, [18, 20])
c.circ(560, 250, 90, fill=(0.29, 0.31, 0.45), stroke=VIO, w=7)
c.line([(120, 640)] + [(120 + 640 * u, 640 - 390 * u * (1 - 0.28 * u)) for u in np.linspace(0, 1, 30)], ACT, 9)
c.circ(760, 360, 90, fill=(0.05, 0.08, 0.11), stroke=ACT, w=8)
c.circ(760, 360, 42, fill=SOUP)
c.text(560, 130, 'promised', 52, VIO, True, 'c')
c.text(760, 520, 'real', 52, ACT, True, 'c')
c.text(480, 830, 'When does it notice?', 56, WHITE, True, 'c')
save(c, 'C7_topic5_opener.png')

# FIGURE C7_topic6_opener.png   two ways to the same table
c = sheet()
for i, (t, u, col) in enumerate((('A fixed movement', 'and a rule: wait', TEAL), ('A new plan', 'ten times per second', VIO))):
    y = 90 + i * 330
    c.rrect(60, y, 840, 270, 26, fill=col)
    c.rrect(66, y + 6, 828, 258, 22, fill=(0.17, 0.24, 0.30))
    c.text(480, y + 120, t, 62, WHITE, True, 'c')
    c.text(480, y + 195, u, 48, col, True, 'c')
c.text(480, 850, 'Which one would you buy?', 56, WHITE, True, 'c')
save(c, 'C7_topic6_opener.png')
