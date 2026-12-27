"""Pictures of lecture E6 (main part).   python3 E6/E6_pictures.py [name ...]     names: see do('...')"""
import json
import sys

from E6_draw import *

J = json.load(open(ROOT + '/E6/E6_numbers.json'))
do = lambda n: not sys.argv[1:] or n in sys.argv[1:]


def dark(w=1140, h=1180):
    return Cv(w, h, DARK)


# FIGURE E6_topic1_opener.png ... E6_topic6_opener.png | the six topic openers, on the dark background
if do('openers'):
    LIGHT = (0.88, 0.91, 0.94)
    # 1: a house with several doors, the robot inside
    c = dark()
    c.line([(170, 520), (570, 210), (970, 520)], LIGHT, 22)
    c.line([(230, 500), (230, 1010), (910, 1010), (910, 500)], LIGHT, 22)
    robot(c, 540, 995, 430, night=True)
    for x, y, col in ((230, 850, AMB), (910, 850, THINK), (230, 620, ACT), (910, 620, GRN)):
        c.rrect(x - 45, y - 85, 90, 160, 8, fill=col)
        c.circ(x + 22, y, 9, fill=WHITE)
    save(c, 'E6_topic1_opener.png')
    # 2: an identity card and a key
    c = dark()
    c.rrect(170, 300, 800, 500, 40, fill=LIGHT)
    c.rrect(230, 370, 260, 330, 20, fill=(0.76, 0.81, 0.85))
    person(c, 360, 690, 290, THINK)
    for i, w in enumerate((330, 260, 300)):
        c.rrect(550, 400 + 80 * i, w, 34, 17, fill=(0.62, 0.69, 0.75))
    tick(c, 850, 690, 60)
    key(c, 600, 960, 560, AMB)
    save(c, 'E6_topic2_opener.png')
    # 3: a sealed letter
    c = dark()
    c.rrect(150, 330, 840, 560, 30, fill=LIGHT)
    c.line([(190, 370), (570, 680), (950, 370)], (0.62, 0.69, 0.75), 14)
    seal(c, 570, 690, 135, THINK)
    save(c, 'E6_topic3_opener.png')
    # 4: a parcel with a seal, on the way into the robot
    c = dark()
    robot(c, 800, 1000, 700, tray=False, flip=-1, night=True)
    c.rrect(200, 305, 380, 330, 18, fill=(0.80, 0.62, 0.42))
    c.line([(200, 400), (580, 400)], (0.62, 0.45, 0.28), 12)
    c.line([(390, 305), (390, 635)], (0.62, 0.45, 0.28), 12)
    seal(c, 390, 470, 85, THINK)
    save(c, 'E6_topic4_opener.png')
    # 5: the red button, below all the locks
    c = dark()
    for i, x in enumerate((300, 570, 840)):
        lock(c, x, 380, 170, THINK, open_=True)
    c.rrect(290, 860, 560, 110, 26, fill=AMB)
    c.rrect(390, 760, 360, 120, 40, fill=INK)
    c.rrect(350, 640, 440, 160, 80, fill=RED)
    save(c, 'E6_topic5_opener.png')
    # 6: ten years of a robot
    c = dark()
    robot(c, 540, 800, 620, night=True)
    c.line([(130, 900), (1010, 900)], LIGHT, 14)
    for i in range(11):
        c.line([(130 + 88 * i, 870), (130 + 88 * i, 930)], LIGHT, 10)
    c.text(130, 1010, '0', 60, LIGHT, True, 'c')
    c.text(570, 1010, '5', 60, LIGHT, True, 'c')
    c.text(980, 1010, '10 years', 60, LIGHT, True, 'c')
    save(c, 'E6_topic6_opener.png')

# FIGURE E6_topic1_four_things.png | "Four things are worth protecting"
if do('four'):
    c = Cv(W, 800)
    robot(c, 600, 640, 500)
    c.line([(420, 642), (820, 642)], LINE, 4)

    def box(x, y, t, sub, col):
        card(c, x, y, 380, 132, t, sub, col)

    box(20, 40, 'The people', 'who live and work here', ACT)
    box(840, 40, 'The pictures', 'of rooms and people', SENSE)
    box(20, 500, 'The movement', 'where, how fast, when', INK)
    box(840, 500, 'The program', 'with maps and settings', THINK)
    person(c, 160, 460, 250, AMB)
    c.line([(840, 110), (660, 220)], LINE, 4)
    c.line([(400, 560), (480, 590)], LINE, 4)
    c.line([(840, 560), (670, 420)], LINE, 4)
    # a camera picture of a room
    c.rrect(900, 215, 260, 190, 14, fill=DARK)
    c.rrect(918, 233, 224, 154, 6, fill=(0.80, 0.90, 0.91))
    c.rrect(940, 320, 170, 40, 6, fill=THINK)
    c.rrect(940, 296, 60, 30, 8, fill=WHITE)
    c.line([(935, 285), (935, 372)], DARK, 8)
    c.line([(1115, 320), (1115, 372)], DARK, 8)
    # an arrow on the floor
    c.arrow(80, 700, 360, 700, ACT, 12, 40)
    for i, w in enumerate((200, 260, 150)):
        c.rrect(900, 680 + 34 * i, w, 16, 8, fill=(0.75, 0.73, 0.90))
    save(c, 'E6_topic1_four_things.png')

# FIGURE E6_topic1_safety_and_security.png | "Safety looks out, security looks in"
if do('safety'):
    c = Cv(W, 790)
    for i, (t, sub, col) in enumerate((('Safety', 'The robot must not harm people', ACT), ('Security', 'Only the right people command the robot', THINK))):
        y = i * 400
        card(c, 0, y, W, 380, t, sub, col, sz=46, sz2=34)
        robot(c, 340, y + 368, 250)
        person(c, 890, y + 368, 220, AMB if i == 0 else (0.62, 0.69, 0.75))
        a, b = (520, 760) if i == 0 else (760, 520)
        c.arrow(a, y + 255, b, y + 255, col, 14, 44)
        if i:
            c.text(890, y + 180 + 28, '?', 60, WHITE, True, 'c')
        c.text(640, y + 218, 'faults' if i == 0 else 'wrong commands', 34, col, True, 'c')
    save(c, 'E6_topic1_safety_and_security.png')

# FIGURE E6_topic1_all_doors.png | "All doors of our robot" (over the full width)
if do('doors'):
    c = Cv(2140, 900)
    c.rrect(690, 60, 760, 780, 30, fill=LT)
    robot(c, 1050, 790, 610)
    D_ = [
        (0, 40, 'Network', 'tablet, other robots', GRN, 1),
        (0, 325, 'Radio', 'remote control, Bluetooth', SENSE, 1),
        (0, 610, 'Sockets', 'USB, network cable', AMB, 1),
        (1530, 40, 'Cloud', 'updates, orders, support', THINK, -1),
        (1530, 325, 'Service laptop', 'settings, repairs', GRY, -1),
        (1530, 610, 'Camera and microphone', 'signs, words, light', ACT, -1),
    ]
    for x, y, t, sub, col, f in D_:
        card(c, x, y, 610, 210, '', '', col)
        c.text(x + 30, y + 90, t, 48, INK, True)
        c.text(x + 30, y + 150, sub, 40, GRY)
        dx = 690 if f > 0 else 1450
        c.arrow(x + 610 + 4 if f > 0 else x - 4, y + 105, dx - f * 46, y + 105, col, 9, 30)
        c.rrect(dx - 34, y + 25, 68, 160, 8, fill=col)
        c.circ(dx + f * 16, y + 108, 8, fill=WHITE)
    save(c, 'E6_topic1_all_doors.png')

# FIGURE E6_topic1_zones.png | "Not everything in the house has to reach the robot"
if do('zones'):
    c = Cv(W, 800)
    for x, w, t, sub, col in ((0, 380, "Guests' Wi-Fi", 'phones, games', (0.62, 0.69, 0.75)), (430, 380, 'Office', 'computers, printer', AMB), (860, 380, 'Robots', 'and their tablets', SENSE)):
        c.rrect(x + 3, 253, w - 6, 420, 22, fill=LT, stroke=col, lw=6)
        c.text(x + w / 2, 315, t, 42, INK, True, 'c')
        c.text(x + w / 2, 358, sub, 34, GRY, al='c')
    for k in range(3):
        c.rrect(80 + 82 * k, 470, 56, 104, 10, fill=(0.62, 0.69, 0.75))
    for k in range(2):
        c.rrect(480 + 150 * k, 455, 120, 84, 8, fill=DARK)
        c.rrect(520 + 150 * k, 545, 40, 26, 3, fill=DARK)
    robot(c, 960, 650, 260)
    tablet(c, 1150, 560, 140, GRN)
    # the cloud above
    for x, y, r in ((575, 100, 52), (650, 82, 66), (728, 103, 48)):
        c.circ(x, y, r, fill=(0.80, 0.78, 0.92))
    c.rrect(520, 88, 262, 66, 33, fill=(0.80, 0.78, 0.92))
    c.text(650, 125, 'outside', 36, INK, True, 'c')
    c.arrow(985, 250, 800, 130, GRN, 9, 30)
    c.text(925, 150, 'the robot calls out', 34, GRN, True)
    cross(c, 405, 463, 30)
    cross(c, 835, 463, 30)
    c.text(620, 745, 'Between two zones nothing passes, unless a rule allows it.', 38, INK, True, 'c')
    save(c, 'E6_topic1_zones.png')

# FIGURE E6_topic2_name_is_no_proof.png | "A name in a message is no proof"
if do('name'):
    c = Cv(W, 800)
    for y, col, who, sub in ((0, GRN, 'Our tablet', 'on this ward'), (400, RED, 'Another tablet', 'set up from a copy of ours')):
        c.rrect(0, y, W, 380, 18, fill=LT)
        tablet(c, 170, y + 165, 210, col)
        c.text(170, y + 318, who, 38, INK, True, 'c')
        c.text(170, y + 356, sub, 31, GRY, al='c')
        c.arrow(330, y + 175, 430, y + 175, GRY, 8, 28)
        message(c, 460, y + 55, 480, 250, [('from', 'tablet-1'), ('number', '418' if y == 0 else '30012'), ('speed', '0.45 m/s' if y == 0 else '0.40 m/s'), ('turn', '0.12 rad/s, left' if y == 0 else '1.20 rad/s, right')], GRY, sz=40)
        c.arrow(965, y + 175, 1055, y + 175, GRY, 8, 28)
        robot(c, 1130, y + 340, 260, tea=False, flip=-1)
    save(c, 'E6_topic2_name_is_no_proof.png')

# FIGURE E6_topic2_one_key_or_own_keys.png | "Every tablet gets its own key"
if do('keys'):
    c = Cv(W, 800)
    for i, (t, sub) in enumerate((('One key for the whole house', 'A tablet is lost: every device needs a new key'), ('A key for each device', 'A tablet is lost: one key is crossed out'))):
        y = i * 408
        card(c, 0, y, W, 392, t, sub, RED if i == 0 else GRN, sz=42, sz2=36)
        cols = [AMB] * 4 if i == 0 else [AMB, SENSE, ACT, THINK]
        for k, lab in enumerate(('tablet 1', 'tablet 2', 'tablet 3', 'laptop')):
            x = 170 + 300 * k
            lost = k == 1
            bad = lost or i == 0
            if k < 3:
                tablet(c, x - 55, y + 225, 150, (0.62, 0.69, 0.75) if lost else GRN)
            else:
                c.rrect(x - 105, y + 190, 100, 68, 8, fill=DARK)
                c.rrect(x - 119, y + 262, 128, 15, 7, fill=DARK)
            key(c, x + 75, y + 228, 130, cols[k])
            c.text(x, y + 355, lab + (' (lost)' if lost else ''), 34, RED if lost else INK, lost, 'c')
            if bad:
                cross(c, x + 130, y + 180, 24)
            else:
                tick(c, x + 130, y + 180, 24)
    save(c, 'E6_topic2_one_key_or_own_keys.png')

# FIGURE E6_topic2_least_rights.png | "Give the least that is enough"
if do('least'):
    c = Cv(W, 800)
    rows = [('Camera program', 'finds cups and doors', SENSE, [1, 0, 0]), ('Path planner', 'plans the way', THINK, [0, 1, 0]), ('Cloud service', 'brings updates', GRY, [0, 0, 1])]
    goals = [('List of things seen', SENSE), ('Speed of the wheels', ACT), ('Place for updates', AMB)]
    for i, (t, sub, col, ok) in enumerate(rows):
        y = 40 + 260 * i
        c.rrect(0, y, 440, 180, 18, fill=LT)
        c.rrect(0, y, 18, 180, 9, fill=col)
        c.text(44, y + 80, t, 42, INK, True)
        c.text(44, y + 130, sub, 34, GRY)
        g, gc = goals[i]
        c.rrect(800, y, 440, 180, 18, fill=gc)
        c.text(1020, y + 104, g, 42, INK if gc == AMB else WHITE, True, 'c')
        c.arrow(450, y + 90, 788, y + 90, GRN, 11, 36)
        tick(c, 620, y + 90, 30)
    for a, b in ((0, 1), (2, 1)):
        ya, yb = 40 + 260 * a + (150 if a < b else 30), 40 + 260 * b + (30 if a < b else 150)
        c.line([(450, ya), (788, yb)], RED, 6, 0.8, [6, 16])
        cross(c, 700, ya + (yb - ya) * 0.74, 26)
    save(c, 'E6_topic2_least_rights.png')

# FIGURE E6_topic2_a_right_ends.png | "A right has an end, too"
if do('ends'):
    c = Cv(W, 790)
    x0, x1 = 330, 1200
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
    X = lambda d: x0 + (x1 - x0) * d / 5
    for k, d in enumerate(days):
        c.rrect(X(k) + 4, 20, (x1 - x0) / 5 - 8, 60, 10, fill=LT)
        c.text(X(k + 0.5), 63, d, 38, INK, True, 'c')
    rows = [('Nurse', 'while she works here', 0, 5, GRN, ''), ('Technician', 'one visit', 1.35, 1.72, SENSE, 'ends by itself'), ('Lost tablet', 'reported Wednesday', 0, 2.45, RED, 'blocked at once'), ('Student', 'project until Thursday', 0, 4, THINK, 'ends by itself')]
    for i, (t, sub, a, b, col, end) in enumerate(rows):
        y = 120 + 168 * i
        c.line([(0, y + 150), (W, y + 150)], LINE, 2)
        c.text(0, y + 62, t, 42, INK, True)
        wrap(c, 0, y + 102, sub, 32, 310, GRY, step=1.1)
        c.rrect(X(a), y + 30, X(b) - X(a), 62, 14, fill=col)
        if b >= 5:
            c.arrow(X(5) - 60, y + 61, X(5) + 30, y + 61, col, 20, 50)
        if end:
            c.line([(X(b), y + 16), (X(b), y + 106)], INK, 6)
            c.text(X(b) + 18, y + 74, end, 35, INK, True)
    save(c, 'E6_topic2_a_right_ends.png')

# FIGURE E6_topic3_checksum.png | "A checksum finds noise"
if do('checksum'):
    c = Cv(W, 800)

    def digits(x, y, ds, hot=None, total=None, good=True):
        for k, d in enumerate(ds):
            c.rrect(x + 96 * k, y, 84, 110, 12, fill=WHITE, stroke=RED if k == hot else LINE, lw=6 if k == hot else 4)
            c.text(x + 96 * k + 42, y + 78, d, 66, RED if k == hot else INK, True, 'c')
        c.text(x + 96 * len(ds) + 20, y + 74, '→', 60, GRY)
        c.rrect(x + 96 * len(ds) + 100, y, 120, 110, 12, fill=THINK)
        c.text(x + 96 * len(ds) + 160, y + 78, str(total), 66, WHITE, True, 'c')

    card(c, 0, 0, W, 250, 'The sender adds up the digits', '', INK, sz=42)
    digits(60, 100, '0450', None, 9)
    c.text(760, 170, 'speed 0.450 m/s, sum 9', 40, GRY)
    card(c, 0, 270, W, 250, 'On the way, noise changes one digit', '', INK, sz=42)
    digits(60, 370, '0750', 1, 12)
    cross(c, 790, 425, 34)
    c.text(845, 440, '12 is not 9: refused', 40, RED, True)
    card(c, 0, 540, W, 250, 'Another tablet sends its own command', '', INK, sz=42)
    digits(60, 640, '0400', None, 4)
    tick(c, 790, 695, 34)
    c.text(845, 690, 'The sum is correct.', 40, INK, True)
    c.text(845, 738, 'The sender is not.', 40, RED, True)
    save(c, 'E6_topic3_checksum.png')

# FIGURE E6_topic3_two_keys.png | "Two keys: one seals, the other one checks"
if do('twokeys'):
    c = Cv(W, 800)
    card(c, 0, 0, W, 385, 'Private key: makes the seal', 'Only the maker has it', THINK, sz=42, sz2=36)
    person(c, 130, 360, 220, THINK)
    key(c, 300, 270, 180, THINK)
    c.arrow(420, 260, 520, 260, GRY, 9, 30)
    c.rrect(560, 165, 330, 190, 14, fill=(0.80, 0.62, 0.42))
    c.text(725, 235, 'update 7', 46, WHITE, True, 'c')
    seal(c, 850, 320, 56, THINK)
    c.text(930, 270, 'one person', 38, INK, True)
    c.text(930, 315, 'can seal', 38, INK, True)
    card(c, 0, 410, W, 385, 'Public key: only checks the seal', 'Everybody may have it', GRN, sz=42, sz2=36)
    for k in range(3):
        x = 150 + 290 * k
        robot(c, x - 20, 775, 230, tray=False)
        key(c, x + 110, 640, 110, GRN)
    c.text(930, 670, 'every robot', 38, INK, True)
    c.text(930, 715, 'can check', 38, INK, True)
    save(c, 'E6_topic3_two_keys.png')

# FIGURE E6_topic3_seal_first.png | "First the seal, then the number"
if do('order'):
    c = Cv(W, 800)

    def step(x, y, w, t, sub, col):
        c.rrect(x, y, w, 128, 18, fill=col)
        c.text(x + w / 2, y + (58 if sub else 78), t, 40, WHITE, True, 'c')
        if sub:
            c.text(x + w / 2, y + 102, sub, 32, WHITE, al='c')

    c.text(0, 45, 'In this order', 44, GRN, True)
    step(0, 80, 330, 'Seal correct?', '', THINK)
    c.arrow(335, 144, 415, 144, GRY, 8, 28)
    step(425, 80, 330, 'Number higher?', '', THINK)
    c.arrow(760, 144, 840, 144, GRY, 8, 28)
    step(850, 80, 390, 'Drive', 'and remember the number', GRN)
    for x in (165, 590):
        c.arrow(x, 212, x, 280, RED, 8, 28)
        c.text(x, 325, 'refuse', 38, RED, True, 'c')
    c.line([(0, 370), (W, 370)], LINE, 3)
    c.text(0, 440, 'Without a seal', 44, RED, True)
    rows = [('10,031', 'our tablet', 'drive', 1), ('50,012', 'the next ward', 'drive, remember 50,012', 1), ('10,032', 'our tablet', 'refused: too low', 0), ('10,033', 'our tablet', 'refused: too low', 0)]
    for i, (n, who, t, ok) in enumerate(rows):
        y = 470 + 82 * i
        c.rrect(0, y, W, 72, 12, fill=PINK if not ok else LT)
        c.text(30, y + 50, n, 42, INK, True)
        c.text(260, y + 50, who, 38, INK)
        (tick if ok else cross)(c, 620, y + 36, 24)
        c.text(670, y + 50, t, 38, INK if ok else RED, not ok)
    save(c, 'E6_topic3_seal_first.png')

# FIGURE E6_topic4_versions.png | "Back to yesterday, but not to last year"
if do('versions'):
    c = Cv(W, 790)
    X = lambda v: 100 + 208 * (v - 1)
    y = 380
    c.line([(40, y), (W - 20, y)], LINE, 8)
    c.rrect(0, 210, X(3) + 104, 330, 20, fill=PINK, a=0.8)
    c.rrect(X(3) + 116, 210, W - X(3) - 118, 330, 20, fill=PALE, a=0.9)
    c.line([(40, y), (W - 20, y)], (0.70, 0.75, 0.79), 8)
    for v in range(1, 7):
        good = v > 3
        c.circ(X(v), y, 58, fill=GRN if good else (0.62, 0.69, 0.75))
        c.text(X(v), y + 22, str(v), 62, WHITE, True, 'c')
    c.text(X(2), 270, 'known weak point', 38, RED, True, 'c')
    c.text(X(5), 270, 'allowed', 38, GRN, True, 'c')
    c.line([(X(3) + 110, 160), (X(3) + 110, 590)], INK, 7)
    c.text(X(3) + 110, 90, 'lowest allowed version: 4', 42, INK, True, 'c')
    c.text(X(3) + 110, 135, 'this number only goes up', 34, GRY, al='c')
    k = c.c
    for a, b, col, t, ok in ((6, 5, GRN, 'way back after a fault', 1), (6, 2, RED, 'refused, even with a correct seal', 0)):
        yy = 460 if ok else 470
        d = 120 if ok else 210
        k.move_to(X(a) - (0 if ok else -20), yy - 14)
        k.curve_to(X(a) - 10, yy + d, X(b) + 10, yy + d, X(b), yy)
        c.col(col)
        k.set_line_width(9)
        k.set_dash([] if ok else [4, 18])
        k.stroke()
        k.set_dash([])
        c.arrow(X(b) + 2, yy + 24, X(b), yy - 12, col, 9, 32)
    c.text(X(4.1), 505, 'after a fault', 38, GRN, True, 'c')
    cross(c, X(2) + 60, 715, 28)
    c.text(X(2) + 105, 729, 'refused, even with a correct seal', 40, RED, True)
    save(c, 'E6_topic4_versions.png')

# FIGURE E6_topic4_chain.png | "Each program checks the next one"
if do('chain'):
    c = Cv(W, 800)
    items = [('First program', 'fixed in the chip', INK), ('Boot loader', 'starts the system', THINK), ('Operating system', 'Linux and drivers', THINK), ('Robot programs', 'planner, control', THINK), ('Map, settings, network weights', 'files that programs read', SENSE)]
    for i, (t, sub, col) in enumerate(items):
        y = 8 + 158 * i
        x = 60 * i
        c.rrect(x, y, 760, 128, 16, fill=LT)
        c.rrect(x, y, 18, 128, 9, fill=col)
        c.text(x + 44, y + 58, t, 42, INK, True)
        c.text(x + 44, y + 102, sub, 34, GRY)
        if i:
            seal(c, x + 690, y + 64, 44, THINK)
        if i < 4:
            c.arrow(x + 780, y + 64, x + 838, y + 150, GRN, 9, 30)
            c.text(x + 850, y + 100, 'checks', 36, GRN, True)
        else:
            tick(c, x + 830, y + 64, 32)
    c.text(0, 480, '', 30)
    save(c, 'E6_topic4_chain.png')

# FIGURE E6_topic5_lowest_layer.png | "The lowest layer asks no name"
if do('layers'):
    c = Cv(W, 800)
    c.arrow(210, 8, 210, 60, GRY, 9, 28)
    c.text(245, 45, 'commands by radio', 38, GRY)
    L_ = [(70, 'The checks', 'Who? Real? Newer?', THINK, 'can be wrong or switched off'), (285, 'The plan', 'Where to, and how?', THINK, 'can have faults'), (500, 'The lowest layer', 'speed limit, watchdog, own sensors', ACT, 'cannot be changed by radio')]
    for y, t, sub, col, r in L_:
        c.rrect(0, y, 860, 170, 18, fill=col)
        c.text(36, y + 76, t, 50, WHITE, True)
        c.text(36, y + 130, sub, 38, WHITE)
        c.arrow(430, y + 174, 430, y + 211, GRY, 9, 28)
    c.rrect(0, 716, 860, 80, 18, fill=DARK)
    c.text(430, 770, 'wheels', 44, WHITE, True, 'c')
    # the stop button with its own wire
    c.line([(1050, 330), (1050, 756), (880, 756)], RED, 12)
    c.arrow(960, 756, 872, 756, RED, 12, 38)
    c.rrect(930, 285, 240, 60, 16, fill=AMB)
    c.rrect(960, 205, 180, 90, 44, fill=RED)
    c.text(1050, 140, 'stop button', 42, INK, True, 'c')
    c.text(1050, 180, 'with its own wire', 34, GRY, al='c')
    save(c, 'E6_topic5_lowest_layer.png')

# FIGURE E6_topic6_long_life.png | "A robot lives longer than a phone"
if do('life'):
    c = Cv(2140, 760)
    X = lambda t: 90 + 196 * t
    y = 400
    c.line([(X(0), y), (X(10), y)], INK, 10)
    for t in range(11):
        c.line([(X(t), y - 16), (X(t), y + 16)], INK, 6)
        c.text(X(t), y + 62, str(t) if t else 'year 0', 40, GRY, True, 'c')
    c.rrect(X(0), y - 60, X(7) - X(0), 34, 17, fill=GRN)
    c.rrect(X(7) + 8, y - 60, X(10) - X(7) - 8, 34, 17, fill=RED)
    c.text(X(3.5), y - 80, 'the maker sends updates', 38, GRN, True, 'c')
    c.text(X(8.5), y - 80, 'no more updates', 38, RED, True, 'c')
    E_ = [(0, 'New robot', 'own keys, own passwords', 1), (1.7, 'A nurse leaves', 'her right ends', 0), (3.1, 'A tablet is lost', 'one key is blocked', 1), (4.6, 'A weak point is found', 'update within days', 0), (7, 'Support ends', 'replace, or cut the network', 1), (9.55, 'The robot is sold', 'erase keys and pictures', 0)]
    for t, a, b, up in E_:
        w = 430
        x = max(0, min(2140 - w, X(t) - w / 2))
        yy = 60 if up else 560
        c.rrect(x, yy, w, 150, 16, fill=LT)
        c.text(x + w / 2, yy + 64, a, 42, INK, True, 'c')
        c.text(x + w / 2, yy + 114, b, 35, GRY, al='c')
        c.line([(X(t), yy + 150), (X(t), y - 120)] if up and t not in (0,) else ([(X(t), 210), (X(t), y - 66)] if up else [(X(t), y + 78), (X(t), 560)]), LINE, 5)
        c.circ(X(t), y, 17, fill=ACT)
    save(c, 'E6_topic6_long_life.png')

# FIGURE E6_topic6_report_clock.png | "The clock starts when you know it"
if do('clock'):
    c = Cv(2140, 610)
    y = 250
    c.arrow(60, y, 2110, y, INK, 10, 40)
    P_ = [(120, 'You learn of it', 'a weak point is used,', INK, 'start'), (640, 'Early warning', 'one short message', ACT, 'within 24 h'), (1160, 'Report', 'what is known, what helps', ACT, 'within 72 h'), (1740, 'Final report', 'cause and correction', GRN, 'within 14 days')]
    for x, t, sub, col, h in P_:
        c.circ(x, y, 24, fill=col)
        c.text(x, y - 60, h, 56, col, True, 'c')
        al = 'l' if x == 120 else 'c'
        xx = 60 if x == 120 else x
        c.text(xx, y + 90, t, 44, INK, True, al)
        c.text(xx, y + 140, sub, 36, GRY, al=al)
    c.text(60, y + 185, 'or a severe incident', 36, GRY)
    c.text(1740, y + 185, 'after a correction or a first measure', 36, GRY, al='c')
    c.text(1740, y + 235, 'severe incident: one month after the report', 36, GRY, al='c')
    c.rrect(60, 525, 2020, 70, 14, fill=PALE)
    c.text(1070, 573, 'At every moment: tell the people who use the robot what they can do now.', 40, INK, True, 'c')
    save(c, 'E6_topic6_report_clock.png')

# FIGURE E6_topic3_old_command.png | "An old command has a correct seal"
if do('old'):
    c = Cv(W, 800)
    X = lambda t: 60 + 112 * (t - 20)
    c.text(0, 42, 'Our tablet sends', 40, GRN, True)
    c.text(0, 332, 'The robot hears', 40, INK, True)
    for y in (150, 440):
        c.line([(20, y + 60), (W, y + 60)], LINE, 4)
    for t in range(20, 31):
        silent = t in (22, 23)
        packet(c, X(t), 110, 76, GRN, 0.35 if silent else 1, sealed=True)
        c.text(X(t), 180, f'{t} s', 30, GRY, al='c')
        if not silent:
            packet(c, X(t), 400, 76, GRN, sealed=True)
        c.text(X(t), 480, f'{t} s', 30, GRY, al='c')
    c.text(X(22.5), 412, 'silence', 36, GRY, True, 'c')
    for t in (22, 23):
        packet(c, X(t + 5) + 24, 366, 76, RED, sealed=True)
        c.line([(X(t) + 14, 146), (X(t + 5) - 6, 330)], RED, 5, 0.9, [4, 14])
    c.text(X(27.0), 262, '5 seconds late', 38, RED, True)
    c.rrect(0, 530, W, 262, 18, fill=LT)
    c.text(30, 584, 'The old command, checked by the robot', 40, INK, True)
    for i, (a, b, ok) in enumerate((('name', 'tablet-1', 1), ('seal', 'made with our key', 1), ('number', '10,220, but the last one was 10,269', 0))):
        y = 634 + 58 * i
        (tick if ok else cross)(c, 58, y - 12, 23)
        c.text(100, y, a, 38, GRY)
        c.text(250, y, b, 38, RED if not ok else INK, not ok)
    save(c, 'E6_topic3_old_command.png')

# FIGURE E6_topic3_new_battery.png | "After a new battery, the nurse is locked out"
if do('battery'):
    c = Cv(W, 790)
    for i, (t, col, first, res, ok) in enumerate((('The tablet counts from one', RED, '1, 2, 3 ...', 'refused, by calculation for 17 minutes', 0), ('The tablet starts with the clock', GRN, '1,800,000,022,011 ...', 'the first undamaged command is accepted', 1))):
        y = 400 * i
        card(c, 0, y, W, 380, t, '', col, sz=44)
        tablet(c, 110, y + 220, 200, GRN)
        c.text(230, y + 150, 'before' , 36, GRY)
        c.text(230, y + 200, '10,199   10,200', 46, INK, True)
        c.text(230, y + 270, 'after the new battery', 36, GRY)
        c.text(230, y + 320, first, 46, col, True)
        (tick if ok else cross)(c, 800, y + 300, 34)
        wrap(c, 850, y + 270, res, 38, 390, col, True, 1.15)
    save(c, 'E6_topic3_new_battery.png')

# FIGURE E6_exercise_day.png | "Five small things go wrong on a normal day" | data: E6_webots_traces.json
if do('day'):
    D = json.load(open(ROOT + '/E6/E6_webots_traces.json'))['5 checks and lowest layer | day 1']['lines']
    c = Cv(W, 800)
    R_ = [('ours', 'our tablet', GRN), ('next ward', 'the next ward', RED), ('copy', 'copy of our tablet', RED), ('old', 'old commands', RED), ('damaged', 'damaged by noise', RED), ('too fast', 'the sleeve', AMB)]
    X = lambda t: 370 + 17.6 * t
    for i, (o, lab, col) in enumerate(R_):
        y = 60 + 112 * i
        c.rrect(355, y - 42, W - 355, 84, 10, fill=LT)
        c.text(0, y + 13, lab, 40, INK, True)
        for t, q, r in D:
            if q == o:
                c.rrect(X(t) - 2, y - 28, 6 if o != 'damaged' else 8, 56, 2, fill=col)
    for t in range(0, 50, 10):
        c.text(X(t), 745, f'{t} s', 36, GRY, al='c')
    ts = [t for t, q, r in D if q == 'ours']
    a, b = max(zip(ts, ts[1:]), key=lambda p: p[1] - p[0])
    c.text((X(a) + X(b)) / 2, 128 - 17 + 0, '', 30)
    print('longest gap of our tablet', round(a, 1), round(b, 1), {o: (min(t for t, q, r in D if q == o), max(t for t, q, r in D if q == o), sum(q == o for t, q, r in D)) for o, _, _ in R_})
    save(c, 'E6_exercise_day.png')
