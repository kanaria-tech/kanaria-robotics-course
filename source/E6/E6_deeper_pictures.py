"""Pictures of the Go deeper part of E6.   python3 E6/E6_deeper_pictures.py [name ...]"""
import json
import sys

from E6_draw import *

J = json.load(open(ROOT + '/E6/E6_numbers.json'))
do = lambda n: not sys.argv[1:] or n in sys.argv[1:]

# FIGURE E6_G2_zones.png | E6.G2
if do('zones'):
    c = Cv(2140, 780)
    Z = [(0, 420, "Guests", 'nothing that is ours', (0.62, 0.69, 0.75), ["guests' phones"]), (480, 420, 'Office', 'orders and lists', AMB, ['computers', 'order system']), (960, 520, 'Robots', 'orders for robots, state of robots', SENSE, ['fleet computer', 'tablets', 'robot 12']), (1560, 580, 'Inside robot 12', 'speeds, sensor data', ACT, ['planner', 'motor board'])]
    for x, w, t, sub, col, items in Z:
        c.rrect(x + 3, 90, w - 6, 520, 22, fill=LT, stroke=col, lw=6)
        c.text(x + w / 2, 152, t, 46, INK, True, 'c')
        c.text(x + w / 2, 198, sub, 34, GRY, al='c')
        for i, q in enumerate(items):
            c.rrect(x + 50, 240 + 118 * i, w - 100, 92, 14, fill=WHITE, stroke=LINE, lw=3)
            c.text(x + w / 2, 300 + 118 * i, q, 40, INK, True, 'c')
    for x, ok in ((450, 0), (930, 1), (1520, 1)):
        (tick if ok else cross)(c, x, 420, 32)
    for x, t, col in ((450, 'no rule, no way', RED), (930, 'orders only', GRN), (1520, 'goals and stop only', GRN)):
        c.line([(x, 462), (x, 650)], col, 5)
        c.text(x, 700, t, 40, col, True, 'c')
    c.text(1070, 40, 'Each zone has its own network. Between two zones stands one computer with a short list of rules.', 38, INK, False, 'c')
    c.text(1070, 762, 'The motor board accepts speeds from one program inside the robot, never from the network of the house.', 38, GRY, False, 'c')
    save(c, 'E6_G2_zones.png')

# FIGURE E6_G4_clock_of_33.png | E6.G4
if do('clock33'):
    c = Cv(W, 900)
    ox, oy, R = 620, 450, 350
    n = 33
    P = lambda k, r=R: (ox + r * math.sin(2 * math.pi * k / n), oy - r * math.cos(2 * math.pi * k / n))
    c.circ(ox, oy, R, stroke=LINE, w=6)
    st_ = J['rsa']['steps']
    for k in range(n):
        x, y = P(k)
        hot = k in (st_[0], st_[-1])
        c.circ(x, y, 34 if hot else 22, fill=THINK if k == st_[-1] else GRN if k == st_[0] else WHITE, stroke=None if hot else LINE, w=4)
        c.text(x, y + (14 if hot else 10), str(k), 40 if hot else 27, WHITE if hot else GRY, hot, 'c')
    for i, (a, b) in enumerate(zip(st_, st_[1:])):
        (x1, y1), (x2, y2) = P(a, R - 46), P(b, R - 46)
        c.arrow(x1, y1, x2, y2, THINK, 5, 24)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        c.circ(mx, my, 20, fill=WHITE)
        c.text(mx, my + 11, f'×5', 30, THINK, True, 'c')
    c.text(20, 60, 'A clock with 33 numbers', 42, INK, True)
    c.text(20, 105, 'after 32 comes 0 again', 34, GRY)
    c.text(20, 830, 'Start at 5.', 38, GRN, True)
    c.text(20, 876, 'Six times "times 5": 14.', 38, THINK, True)
    save(c, 'E6_G4_clock_of_33.png')

# FIGURE E6_G5_chain_of_certificates.png | E6.G5
if do('cert'):
    c = Cv(W, 900)

    def cert(x, y, w, h, who, rows, by, col):
        c.rrect(x, y, w, h, 16, fill=WHITE, stroke=col, lw=5)
        c.rrect(x, y, w, 66, 16, fill=col)
        c.text(x + 24, y + 47, who, 40, WHITE, True)
        for i, r in enumerate(rows):
            c.text(x + 24, y + 112 + 42 * i, r, 34, INK)
        c.text(x + 24, y + h - 24, 'signed by: ' + by, 34, THINK, True)

    cert(0, 10, 760, 230, 'Authority of the house', ['its public key, valid 10 years', 'its private key stays offline'], 'itself', DARK)
    cert(120, 330, 760, 230, 'Authority for tablets', ['its public key, valid 2 years', 'may sign for tablets, nothing else'], 'authority of the house', SENSE)
    cert(240, 650, 760, 240, 'tablet-1', ['its public key', 'may steer robots, valid until 1 March'], 'authority for tablets', GRN)
    for x, y in ((720, 240), (840, 560)):
        seal(c, x - 20, y + 45, 44, THINK)
        c.arrow(x - 80, y + 6, x - 80, y + 82, GRY, 9, 28)
    robot(c, 1100, 300, 270, tray=False, flip=-1)
    c.text(985, 350, 'The robot knows', 34, INK, True)
    c.text(985, 392, 'only this one key', 34, INK, True)
    c.text(985, 434, 'from the start.', 34, INK, True)
    c.arrow(1000, 125, 780, 125, GRN, 9, 30)
    save(c, 'E6_G5_chain_of_certificates.png')

# FIGURE E6_G6_window.png | E6.G6
if do('window'):
    c = Cv(2140, 520)
    q = J['window']
    X = lambda n: 90 + 150 * (n - 408)
    lo = q['top'] - q['size'] + 1
    c.rrect(X(lo) - 72, 96, X(q['top']) - X(lo) + 144, 200, 22, fill=PALE)
    c.text((X(lo) + X(q['top'])) / 2, 68, 'window: the last 8 numbers', 42, GRN, True, 'c')
    for n in range(408, 422):
        if X(n) > 2090:
            break
        x = X(n)
        got = n in q['seen']
        old = n < lo
        c.rrect(x - 58, 130, 116, 130, 14, fill=(0.62, 0.69, 0.75) if old else GRN if got else WHITE, stroke=None if got or old else (AMB if n > q['top'] else GRN), lw=6)
        c.text(x, 212, str(n), 48, WHITE if got or old else INK, True, 'c')
    for n, t1, t2, col in ((409, 'too old', 'refuse', RED), (415, 'seen before', 'refuse', RED), (416, 'late, but new', 'accept once', GRN), (419, 'higher', 'accept, move the window', GRN)):
        x = X(n)
        dy = 0 if n != 416 else 0
        c.line([(x, 268), (x, 340)], col, 6)
        al = 'c'
        xx = x + (-95 if n == 415 else 95 if n == 416 else 0)
        c.text(xx, 390, t1, 40, INK, True, al)
        c.text(xx, 440, t2, 38, col, True, al)
    save(c, 'E6_G6_window.png')

# FIGURE E6_G9_key_roles.png | E6.G9
if do('roles'):
    c = Cv(W, 900)
    rows = [('Root keys', 'say which other keys are valid', 'three keys, offline. Two of three must sign', DARK), ('Release key', 'signs one version', 'offline, used on release day', THINK), ('List key', 'says which versions belong together', 'on the update server', SENSE), ('Time key', 'says that the list is fresh', 'on the update server, valid for days', AMB)]
    for i, (a, b, d, col) in enumerate(rows):
        y = 10 + 222 * i
        c.rrect(0, y, W, 200, 18, fill=LT)
        c.rrect(0, y, 18, 200, 9, fill=col)
        key(c, 130, y + 95, 150, col)
        c.text(240, y + 66, a, 46, INK, True)
        c.text(240, y + 116, b, 38, INK)
        c.text(240, y + 164, d, 36, GRY)
    save(c, 'E6_G9_key_roles.png')

# FIGURE E6_G10_way_of_a_report.png | E6.G10
if do('report'):
    c = Cv(2140, 620)
    S_ = [('Found', 'somebody notices\na weak point', INK), ('Reported', 'to the maker,\nnot to the public', THINK), ('Answered', 'thank you, and\na first date', SENSE), ('Repaired', 'update tested\nand signed', SENSE), ('Offered', 'the update waits\nfor all robots', GRN), ('Published', 'what it was, what\nto do, who helped', GRN)]
    for i, (t, sub, col) in enumerate(S_):
        x = 10 + 356 * i
        c.rrect(x, 70, 316, 290, 20, fill=LT)
        c.circ(x + 158, 70, 44, fill=col)
        c.text(x + 158, 88, str(i + 1), 50, WHITE, True, 'c')
        c.text(x + 158, 185, t, 46, INK, True, 'c')
        for k, q in enumerate(sub.split('\n')):
            c.text(x + 158, 250 + 44 * k, q, 34, GRY, al='c')
        if i < 5:
            c.arrow(x + 320, 215, x + 354, 215, GRY, 7, 22)
    c.rrect(366, 420, 1424, 130, 20, fill=PALE)
    c.text(1078, 475, 'Finder and maker agree on a date for step 6.', 44, INK, True, 'c')
    c.text(1078, 525, 'If they cannot agree, a neutral coordinator helps.', 38, GRY, al='c')
    save(c, 'E6_G10_way_of_a_report.png')

# FIGURE E6_G11_chain_of_lines.png | E6.G11
if do('hash'):
    c = Cv(W, 900)
    q = J['chain']
    short = q['lines']
    for j, (t, col, marks, y0) in enumerate((('The record as it was written', GRN, q['right'], 0), ('Later, somebody changes line 2', RED, q['second_line_changed'], 455))):
        c.text(0, y0 + 42, t, 42, col, True)
        for i, l in enumerate(short):
            y = y0 + 66 + 90 * i
            bad = j and i >= 1
            c.rrect(0, y, 780, 76, 12, fill=PINK if j and i == 1 else LT)
            c.text(24, y + 51, '14:02:12  all quiet' if j and i == 1 else l, 38, RED if j and i == 1 else INK, bool(j and i == 1))
            c.rrect(860, y, 380, 76, 12, fill=PINK if bad else PALE)
            c.text(1050, y + 51, m := marks[i], 40, RED if bad else INK, True, 'c')
            c.arrow(785, y + 38, 852, y + 38, GRY, 6, 20)
            if i:
                c.arrow(1215, y - 24, 1215, y + 14, GRY, 6, 18)
    save(c, 'E6_G11_chain_of_lines.png')

# FIGURE E6_G12_dates.png | E6.G12
if do('dates'):
    from datetime import date

    c = Cv(2140, 620)
    t0, t1 = date(2025, 1, 1), date(2028, 3, 1)
    X = lambda d: 60 + 2010 * (d - t0).days / (t1 - t0).days
    y = 310
    c.line([(60, y), (2110, y)], INK, 8)
    for yy in (2025, 2026, 2027, 2028):
        c.line([(X(date(yy, 1, 1)), y - 22), (X(date(yy, 1, 1)), y + 22)], INK, 6)
        c.text(X(date(yy, 1, 1)) + 12, y - 28, str(yy), 40, GRY, True)
    now = X(date(2026, 12, 27))
    c.line([(now, 24), (now, 596)], ACT, 6, 1, [4, 16])
    c.text(now - 14, 40, 'this lecture was written', 34, ACT, True, 'r')
    E_ = [(date(2025, 3, 19), 'Türkiye, law no. 7545', 'in force', 1, 'c', 150), (date(2025, 8, 1), 'Radio rules 2022/30', 'apply', 0, 'c', 0), (date(2026, 6, 11), 'Cyber Resilience Act', 'bodies that check products', 0, 'c', -20), (date(2026, 9, 11), 'Cyber Resilience Act', 'reports are a duty', 1, 'r', 40), (date(2027, 1, 20), 'Machinery Regulation', 'applies', 0, 'l', -12), (date(2027, 12, 11), 'Cyber Resilience Act', 'the rest applies', 1, 'c', -40), (date(2027, 12, 11), 'Radio rules 2022/30', 'end', 0, 'c', 0)]
    for d, a, b, up, al, dx in E_:
        x = X(d)
        c.circ(x, y, 18, fill=THINK if 'Radio' in a else GRN if '7545' in a else SENSE if 'Cyber' in a else AMB)
        yy = 110 if up else 460
        c.line([(x, y - 24 if up else y + 24), (x, 220 if up else 415)], LINE, 5)
        c.text(x + dx, yy, d.strftime('%-d %B %Y'), 38, INK, True, al)
        c.text(x + dx, yy + 46, a, 36, INK, False, al)
        c.text(x + dx, yy + 88, b, 36, GRY, False, al)
    save(c, 'E6_G12_dates.png')
